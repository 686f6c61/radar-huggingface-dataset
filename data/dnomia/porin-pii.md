# dnomia/porin-pii

## Resumen

Porin-PII es un modelo de clasificación de tokens especializado en la detección de datos personales (PII) en notas de pedidos, mensajes de soporte e instrucciones de entrega del ámbito del comercio electrónico, en turco e inglés. Lo desarrolla dnomia y se publica bajo licencia Apache-2.0. Su función es localizar entidades como nombres, direcciones, teléfonos, correos electrónicos y números de identificación para que puedan enmascararse antes de que el texto salga del sistema.

El modelo parte de Microsoft Multilingual-MiniLMv2-L6-H384, un cuerpo transformer de 6 capas y 384 dimensiones de ocultación con arquitectura XLM-R y un vocabulario SentencePiece de 250.002 piezas, al que se añade una cabeza de clasificación de tokens sobre 11 clases BIO. Con 106.850.315 parámetros y un fichero de pesos de 427 MB en float32, está pensado para servidores y trabajos por lotes; el autor publica además una versión reducida en ONNX de 18,6 MB para ejecución en navegador.

Su relevancia radica en la especialización: no es un detector de PII genérico, sino uno ajustado deliberadamente a un dominio concreto (notas de pedido de comercio electrónico) y con una política de enmascaramiento selectiva que preserva ciudades, marcas, transportistas e instituciones públicas para que la nota siga siendo útil tras el anonimizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-R / MiniLMv2 L6-H384) con cabeza de clasificación de tokens |
| Parámetros totales | 106.850.315 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el autor indica que los textos de más de 254 piezas requieren ventana deslizante |
| Tipos de cuantización | No disponible (pesos publicados en float32; la versión pequeña es ONNX) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 427.413.572 bytes) |

## Arquitectura y entrenamiento

El modelo reutiliza el cuerpo de Microsoft Multilingual-MiniLMv2-L6-H384 (licencia MIT), un encoder transformer de 6 capas y 384 dimensiones con vocabulario XLM-R de 250.002 piezas, sobre el que se monta una cabeza de token classification con 11 clases BIO correspondientes a las etiquetas PERSON, ADDRESS, PHONE, EMAIL e ID_NUMBER. Los pesos se distribuyen en un único `model.safetensors` de 427 MB en float32, cargable con `AutoModelForTokenClassification`. El repositorio incluye el vocabulario SentencePiece original de XLM-R sin modificar.

El entrenamiento se realizó exclusivamente con datos sintéticos: notas de pedido generadas por los propios generadores del autor y por modelos de lenguaje locales, con personas, direcciones y contactos inventados. No se emplearon datos de clientes reales. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo de clasificación). El autor advierte que las mediciones publicadas corresponden a uno de tres entrenamientos y no han sido auditadas de forma independiente.

Una particularidad técnica relevante es que el repositorio no incluye `tokenizer.json`: el uso debe hacerse codificando el texto con `sentencepiece` directamente (id de pieza + 1, `<s>` = 0, `</s>` = 2, `<unk>` = 3) y conservando el desplazamiento en bytes UTF-8 de cada pieza, tal como muestra `example.py`.

## Capacidades

- Detección de entidades PERSON (nombres y apellidos de clientes, destinatarios y contactos).
- Detección de ADDRESS (calle, número, edificio, piso, barrio, distrito y código postal).
- Detección de PHONE (fijos y móviles).
- Detección de EMAIL.
- Detección de ID_NUMBER (identificación nacional, fiscal, pasaporte y permiso de conducir).
- Clasificación a nivel de pieza con etiquetas BIO, pensada para combinarse con un decodificador de spans (se enmascara una palabra si cualquiera de sus piezas está marcada) y con reglas de formato para teléfonos, correos y números de identificación.
- Preservación deliberada de ciudades, provincias, marcas, transportistas e instituciones públicas, incluso cuando llevan nombre de persona.
- Soporte bilingüe turco-inglés.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es un modelo exclusivamente extractivo de etiquetado.

## Casos de uso

- Anonimizado previo a registro en soporte al cliente: el modelo procesa mensajes de ayuda multi-turno y enmascara nombres, direcciones y contactos antes de que el texto se almacene o se envíe a un sistema externo, manteniendo visible la ciudad y la marca para conservar el contexto operativo.
- Cumplimiento de privacidad en pipelines de pedidos: integrado como paso previo al envío de notas de pedido a herramientas de analítica o a modelos de lenguaje de terceros, reduce la exposición de PII sin destruir la información logística útil.
- Enmascarado en instrucciones de entrega: las notas de reparto contienen direcciones y teléfonos que pueden filtrarse a transportistas o aplicaciones de seguimiento; el modelo aísla la parte privada de la dirección y deja intactos el nombre del transportista y los puntos de referencia públicos.
- Procesamiento por lotes en servidor: con 427 MB en float32 y 106,8 millones de parámetros, puede ejecutarse en CPU o GPU modesta para anonimizar grandes volúmenes de notas históricas antes de exportarlas o compartirlas con equipos de análisis.
- Preprocesado para entrenamiento de modelos: al limpiar PII de corpus de comercio electrónico en turco e inglés, permite construir datasets internos sin datos personales reales.
- Filtro de privacidad en herramientas de atención automatizada: como etapa de preprocesado antes de un chatbot o de un sistema de tickets, evita que datos personales lleguen a servicios de terceros y facilita la revisión humana posterior.
- Auditoría de fugas de datos: ejecutado sobre muestras de notas ya almacenadas, permite estimar qué proporción de textos contienen PII y priorizar su saneamiento.

## Benchmarks y rendimiento

Las mediciones son internas, no auditadas de forma independiente, y corresponden al modelo combinado con el decodificador de spans y las reglas de formato (no al modelo aislado). "Found" significa que se enmascaró cada carácter del valor.

| Conjunto | Encontrados | Daño (falsos positivos) |
|---|---|---|
| Notas de pedido independientes escritas por otro modelo, mitad de ajuste | 373 de 408 | 4 de 81 notas limpias enmascaradas |
| Mismo conjunto, mitad de control | 336 de 373 | No disponible |
| Conjunto de direcciones turcas | 139 de 157 direcciones | No disponible |
| Notas largas | 278 de 301 | 8 de 50 notas limpias enmascaradas |
| Notas con muchos números de referencia (pedido, seguimiento, factura, cliente), inglés | 56 de 56 valores personales | 33 de 296 números de referencia enmascarados; 15 de 70 notas limpias enmascaradas |
| Mismo caso, turco | 22 de 22 valores personales | 17 de 144 números de referencia enmascarados; 12 de 40 notas limpias enmascaradas |
| Notas turcas con IDs y teléfonos reales mezclados con referencias | IDs 100 de 101; teléfonos 84 de 85 | 32 de 141 números de referencia enmascarados |
| Muestra OpenPII en inglés, 300 notas (EE. UU., Reino Unido), 1.069 valores | 922 de 1.069; IDs 179 de 253; 8,9 % de caracteres de datos personales no detectados | 0,5 % del resto del texto enmascarado |

El conjunto OpenPII corresponde a `ai4privacy/pii-masking-openpii-1.5m` (split de validación, CC BY 4.0, crédito a Ai4Privacy / Ai Suisse SA) y no se usó para entrenamiento; sus etiquetas GIVENNAME/SURNAME se mapearon a PERSON, STREET/BUILDINGNUM/ZIPCODE a ADDRESS, TELEPHONENUM a PHONE y las de tipo ID a ID_NUMBER, dejando fuera ciudad, fecha, edad, tarjetas y otras.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en float32 para los pesos (427 MB); en float16 o int8 bajaría a unos 0,2-0,3 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; una RTX 4090 o A100 queda muy sobredimensionada para este modelo. Es viable en CPU para trabajos por lotes.
- Cabe en cualquier GPU de consumo, incluidas GTX 1650, RTX 3050 o superiores, y también en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForTokenClassification` y `sentencepiece` (no hay `tokenizer.json`; debe usarse el encoder de `example.py`); también ONNX a través de la versión pequeña `dnomia/porin-pii-small`. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un modelo de clasificación.
- Latencia y throughput: no disponibles. El límite práctico es la ventana de 254 piezas, que obliga a trocear textos largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| dnomia/porin-pii | 106,8 M | ~254 piezas por ventana | tr, en | Apache-2.0 | PII en comercio electrónico |
| dnomia/porin-pii-small | No disponible (18,6 MB en ONNX) | No disponible | tr, en | Apache-2.0 | Misma tarea, ejecución en navegador |
| Microsoft Multilingual-MiniLMv2-L6-H384 | 106,8 M (cuerpo base) | 512 tokens | Multilingüe | MIT | Encoder general, sin cabeza de PII |
| Detectores de PII genéricos (p. ej. basados en XLM-R large) | Cientos de millones | 512 tokens | Multilingüe | Variable | PII general, mayor cobertura fuera de dominio |

No se dispone de datos de benchmarks comparativos directos con otros detectores de PII en la información proporcionada.

## Limitaciones y advertencias

- Diseñado para texto corto de comercio electrónico en turco e inglés; en texto general en inglés un modelo de PII de propósito general encontrará más entidades.
- Los números de pedido, seguimiento y factura deberían quedar visibles, pero aproximadamente uno de cada nueve se enmascara igualmente, sobre todo como ID_NUMBER.
- Números de cliente, reclamación y empleado, nombres de usuario y contraseñas quedan fuera de alcance y en su mayoría permanecen visibles.
- Fuera de alcance: fechas, edades, números de tarjeta, matrículas, números de dispositivo y de empleado, y números escritos con letras.
- Puede pasar por alto nombres de pila sueltos en minúscula dentro de texto corrido y formas de nombre poco habituales; a veces enmascara palabras mayúsculas ordinarias como si fueran personas.
- Entrenamiento y pruebas con datos sintéticos; no constituye una garantía de cumplimiento legal y la salida debe revisarse antes de confiar en ella.
- No incluye `tokenizer.json`; un uso incorrecto del tokenizador degrada los resultados.
- Las métricas publicadas son internas y no han sido auditadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dnomia/porin-pii
- Versión pequeña en navegador: https://huggingface.co/dnomia/porin-pii-small
- Modelo base: https://huggingface.co/microsoft/Multilingual-MiniLMv2-L6-H384
- Conjunto OpenPII usado solo para evaluación: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
