# dnomia/porin-pii

## Resumen

Porin-PII es un modelo de clasificación de tokens (token classification) especializado en la detección de datos personales identificables (PII) en textos de comercio electrónico en turco e inglés. Lo desarrolla dnomia y se publica bajo licencia Apache-2.0. El modelo resuelve un problema concreto: las notas de pedido, mensajes de soporte e instrucciones de entrega suelen contener nombres, direcciones, teléfonos y números de identificación que deben enmascararse antes de que el texto se procese en otros sistemas, y los modelos de PII genéricos no están ajustados para este dominio ni para el turco.

Arquitectura y tamaño: el cuerpo es un MiniLMv2 L6-H384 multilingüe con arquitectura XLM-RoBERTa y un vocabulario SentencePiece de 250.002 piezas, sobre el que se monta una cabeza de clasificación de tokens con 11 clases BIO. El modelo tiene 106.850.315 parámetros y se distribuye en float32 (427 MB en safetensors). Es la versión completa, pensada para servidores y trabajos por lotes; la versión pequeña (`dnomia/porin-pii-small`, 18,6 MB en ONNX) se entrena a partir de esta y se ejecuta en el navegador.

La relevancia actual está en que la anonimización previa al envío de texto a otros servicios es un requisito habitual en cumplimiento de privacidad, y este modelo está afinado específicamente para el dominio del comercio electrónico turco, con reglas de formato complementarias para teléfonos, correos y números de identificación. Las métricas publicadas son internas, no auditadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa), cuerpo MiniLMv2 L6-H384 multilingüe con cabeza de clasificación de tokens (11 clases BIO) |
| Parametros totales | 106.850.315 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens posicionales del encoder; en la práctica se recomienda ventana de 254 piezas (textos más largos requieren windowing) |
| Tipos de cuantizacion | No disponible (se distribuye en float32; la versión pequeña usa ONNX) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 427.413.572 bytes, SHA-256 `542fa1db1647a9cd221d8b5a00bba7f2089ddec43ef75b98df17c00445f41610`); vocabulario SentencePiece en `sentencepiece.bpe.model` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo XLM-RoBERTa con un cuerpo MiniLMv2 L6-H384 (6 capas, dimensión oculta 384) y un vocabulario SentencePiece de 250.002 piezas, sobre el que se añade una cabeza de token classification con 11 clases BIO. Las etiquetas detectadas son PERSON, ADDRESS, PHONE, EMAIL e ID_NUMBER; deliberadamente se dejan visibles nombres de ciudades y provincias, marcas, transportistas y lugares públicos, incluso cuando llevan nombre de persona, para que la nota siga siendo útil tras el enmascaramiento.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO (no aplica típicamente a un modelo de clasificación). La model card indica que se realizaron tres entrenamientos y que las métricas corresponden a este archivo concreto. El pipeline de producción no es solo el modelo: incluye un decodificador de spans (una palabra se enmascara si cualquiera de sus piezas lo está) y reglas de formato para teléfonos, correos y números de identificación. La normalización de entrada elimina caracteres invisibles (U+200B, U+200C, U+200D, U+2060, U+FEFF, U+00AD), mapea espacios inusuales y ASCII de ancho completo, y devuelve las máscaras como offsets de byte del texto original; no debe pre-normalizarse el texto antes de pasarlo al modelo. No se distribuye `tokenizer.json`; el ejemplo usa el encoder SentencePiece directamente (id de pieza + 1, `<s>` 0, `</s>` 2, `<unk>` 3) y conserva el offset UTF-8 de cada pieza.

## Capacidades

- Detección de PII en texto libre: nombres y apellidos (PERSON), dirección privada (calle, número, edificio, piso, barrio, distrito, código postal), teléfonos fijos y móviles, correos electrónicos y números de identificación nacional, fiscal, pasaporte y permiso de conducir.
- Clasificación a nivel de pieza con offsets de byte en el texto original, apta para enmascaramiento selectivo.
- Soporte de turco e inglés en el mismo modelo.
- Enmascaramiento con reglas de formato complementarias para teléfonos, correos y números de identificación (el modelo solo no es el producto).
- Normalización de entrada integrada en el ejemplo (`normalise.py`) con vectores de conformidad (`normalise.vectors.json`) para portar el paso a otros lenguajes.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un modelo de clasificación, no generativo.
- Capacidad multilingüe limitada a los dos idiomas indicados; no se documenta cobertura de otros idiomas.

## Casos de uso

- Enmascaramiento previo al envío a terceros: antes de pasar notas de pedido o mensajes de soporte a un LLM, un sistema de tickets o un servicio de analítica, se ejecuta el modelo más las reglas de formato para sustituir nombres, direcciones, teléfonos, correos e identificadores por marcadores.
- Cumplimiento de privacidad en comercio electrónico: procesar por lotes los campos de texto libre de los pedidos (notas de entrega, instrucciones especiales) para eliminar PII antes de almacenarlos en almacenes de datos o exportarlos, usando la versión completa en servidor.
- Atención al cliente automatizada: limpiar conversaciones multi-turno de soporte antes de que se analicen o se envíen a un modelo generativo, conservando ciudades, marcas y transportistas para que el texto siga siendo útil.
- Anonimización en el navegador: con la versión pequeña ONNX (`dnomia/porin-pii-small`) y el pipeline JavaScript publicado en su carpeta `js/`, enmascarar PII en formularios web antes de que el texto salga del cliente.
- Preparación de datasets para entrenamiento: filtrar PII de corpus de notas de pedido turcas e inglesas antes de usarlos para ajuste fino de otros modelos, con ventana de 254 piezas para textos largos.
- Procesamiento de exportaciones CSV: enviar solo las columnas de texto libre al modelo y tratar las columnas estructuradas (nombre, teléfono, correo, dirección, ID) con reglas de columna, ya que el modelo lee cada texto de forma aislada y sin cabecera.
- Redacción de registros de soporte: aplicar el modelo a mensajes de soporte antes de archivarlos o compartirlos con equipos externos, con las reglas de formato reduciendo falsos positivos en números de referencia.

## Benchmarks y rendimiento

Las métricas son internas, no auditadas de forma independiente, y corresponden al modelo más las reglas de formato, sin lista de nombres de lugar. "Found" significa que se enmascaró cada carácter del valor.

| Conjunto | Encontrados | Daño (texto limpio enmascarado) |
|---|---|---|
| Notas de pedido independientes escritas por otro modelo, mitad de ajuste | 373 de 408 | 4 de 81 notas limpias |
| Mismo conjunto, mitad de control | 336 de 373 | No disponible |
| Conjunto de direcciones turcas | 139 de 157 direcciones | No disponible |
| Notas largas | 278 de 301 | 8 de 50 notas limpias |
| Notas con números de referencia de negocio, inglés | 56 de 56 valores personales | 23 de 296 números de referencia; 12 de 70 notas limpias |
| Mismo caso, turco | 22 de 22 valores personales | 15 de 144 números de referencia; 11 de 40 notas limpias |
| Notas turcas con IDs y teléfonos reales mezclados con referencias | IDs 100 de 101; teléfonos 84 de 85 | 20 de 141 números de referencia |
| Muestra OpenPII en inglés, 300 notas (EE. UU., GB), 1.069 valores | 917 de 1.069; IDs 174 de 253; 9,2 % de caracteres de datos personales no detectados | 0,5 % de otro texto enmascarado |

OpenPII corresponde a `ai4privacy/pii-masking-openpii-1.5m`, split de validación, CC BY 4.0, crédito a Ai4Privacy / Ai Suisse SA; no se usó para entrenamiento. Sus etiquetas GIVENNAME/SURNAME se mapearon a PERSON, STREET/BUILDINGNUM/ZIPCODE a ADDRESS, TELEPHONENUM a PHONE, EMAIL e ID a ID_NUMBER; otras etiquetas (CITY, DATE, AGE, números de tarjeta, etc.) quedaron fuera del recuento.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo en float32 ocupa 427 MB; en la práctica, con activaciones y overhead, menos de 1 GB de VRAM para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo, que también funciona en CPU para trabajos por lotes.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU.
- Opciones de despliegue: inferencia con PyTorch y `transformers` (`AutoModelForTokenClassification`), el ejemplo con SentencePiece incluido; la versión pequeña usa ONNX y el pipeline JavaScript publicado en `dnomia/porin-pii-small`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de clasificación de este tamaño).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| dnomia/porin-pii | 106,85 M | 512 (ventana práctica de 254 piezas) | tr, en | Apache-2.0 | PII en comercio electrónico |
| dnomia/porin-pii-small | No disponible (18,6 MB ONNX) | No disponible | tr, en | Apache-2.0 (según el modelo padre) | Misma tarea, en navegador |
| Modelos generales de PII (p. ej. basados en XLM-R o BERT) | Variable | Variable | Variable | Variable | PII genérica |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada; la model card indica que, en texto inglés general, un modelo de PII de propósito general más grande encontrará más datos personales.

## Limitaciones y advertencias

- Solo debe usarse en campos de texto libre (notas de pedido, mensajes de soporte, instrucciones de entrega); lee cada texto de forma aislada y sin cabecera de columna, por lo que celdas cortas como nombres de producto, marca o ciudad a menudo se enmascaran como persona.
- Para exportaciones CSV o de hoja de cálculo, enviar solo las columnas de texto libre al modelo y tratar las columnas estructuradas con reglas de columna.
- Está construido para texto corto de comercio electrónico en turco e inglés; en inglés general un modelo de PII de propósito general más grande encontrará más.
- Los números de pedido, seguimiento y factura deben quedar visibles, pero aproximadamente uno de cada diez se enmascara, sobre todo como ID_NUMBER. Números de cliente, reclamación y empleado, nombres de usuario y contraseñas están fuera del alcance y suelen quedar visibles.
- Fuera de alcance: fechas, edades, números de tarjeta, matrículas, dispositivos y datos similares.
- Las métricas son internas y no auditadas de forma independiente.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí hay riesgo de falsos positivos y falsos negativos en la detección.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0, permisiva para uso comercial; el vocabulario SentencePiece es MIT.
- Textos de más de 254 piezas requieren windowing; no se distribuye `tokenizer.json`, hay que usar el encoder de `example.py`.
- Pasar el texto original sin pre-normalizar (sin NFKC ni similares).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dnomia/porin-pii
- Versión pequeña en navegador: https://huggingface.co/dnomia/porin-pii-small
- Dataset OpenPII usado para evaluación: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
