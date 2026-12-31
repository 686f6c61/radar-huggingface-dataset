# balticml/mmbert-small-pii-redaction

## Resumen

mmbert-small-pii-redaction es un modelo de etiquetado de entidades (token classification) especializado en la detección de datos personales (PII) para su posterior redacción o anonimización. Lo desarrolla balticml y está construido a partir de `jhu-clsp/mmBERT-small`, un encoder multilingüe tipo ModernBERT: concretamente, se han afinado las primeras 12 de sus 22 capas con etiquetas BIO a nivel de palabra.

El modelo resuelve un problema concreto de cumplimiento normativo (RGPD): localizar nombres, direcciones postales, fechas de nacimiento, correos electrónicos, teléfonos, IBAN, tarjetas de pago y documentos nacionales de identidad en inglés, polaco, alemán, francés, español y lituano. Está exportado a ONNX con cuantización int8 weight-only para transformers.js, con un tamaño de 36 MB más 1,6 MB de tokenizer, lo que permite ejecutarlo en navegador o en CPU sin GPU.

Su relevancia actual radica en la combinación de tamaño reducido, baja latencia (18 ms en CPU con 4 hilos según el autor) y cobertura de seis idiomas europeos, orientado a integrarse en flujos de redacción de texto antes de enviarlo a servicios externos o almacenarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (mmBERT-small), 12 de 22 capas afinadas |
| Parámetros totales | no disponible (repo de 0,0 GB; pesos ONNX int8 de 36 MB + tokenizer de 1,6 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX weight-only int8 (modelo y tokenizer podados para transformers.js); versión fp32 con vocabulario completo antes de la exportación |
| Idiomas soportados | inglés, polaco, alemán, francés, español, lituano |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small` y afina las primeras 12 de las 22 capas del encoder para una tarea de token classification con esquema BIO a nivel de palabra. La unidad de predicción no es el token BPE sino la palabra, definida como una secuencia de letras y dígitos o un carácter suelto, tokenizada junto con el espacio en blanco previo. Esta decisión de diseño reduce la fragmentación típica de las etiquetas PII y obliga a usar código propio (`web/model.js` y `src/pii_redaction/predict.py`) en lugar del pipeline genérico, que tokeniza el texto completo de una vez.

Los datos de entrenamiento son sintéticos y no contienen datos personales reales: un LLM local (gpt-oss-20b) generó 2.074 mensajes (correos de soporte, líneas de chat, notas de CRM, extractos de contratos, formularios) con marcadores de posición where van los detalles. Ocho de cada diez mensajes se rellenaron doce veces cada uno con nombres, direcciones e identificadores inventados con dígitos de control válidos, produciendo 17.914 textos de entrenamiento; el resto quedó como conjunto de evaluación. Se descartaron los mensajes en los que el LLM generó por sí mismo un detalle real o plausible. No se menciona el uso de RLHF ni de DPO, lo cual es coherente con una tarea supervisada de etiquetado.

## Capacidades

- Etiquetado de entidades PII a nivel de palabra con esquema BIO en seis idiomas: nombres, direcciones postales, fechas de nacimiento, correos electrónicos, teléfonos, IBAN, tarjetas de pago y documentos nacionales de identidad.
- Detección de identificadores con dígito de control (IBAN, tarjetas, PESEL y otros documentos), pensada para combinarse con una capa de reglas que valide esos dígitos.
- Ejecución en navegador y en CPU mediante ONNX/transformers.js, con latencia reportada de 18 ms con 4 hilos de CPU (ORT).
- Multilingüe en inglés, polaco, alemán, francés, español y lituano.
- Salida restringida a etiquetas BIO; no genera texto libre ni razonamiento.
- No dispone de tool calling, capacidad de agentes, visión ni modo de pensamiento.

## Casos de uso

- Redacción de PII en correos de atención al cliente: antes de archivar o reenviar un ticket a un proveedor externo, el modelo etiqueta nombres, teléfonos y direcciones y el sistema sustituye cada entidad por un marcador, aprovechando la latencia de 18 ms para hacerlo de forma transparente.
- Anonimización en formularios y contratos digitalizados: como el entrenamiento incluye extractos de contratos y formularios, el modelo localiza direcciones y fechas de nacimiento en campos de texto libre donde una búsqueda por patrón no basta.
- Cumplimiento del RGPD en pipelines de datos: integrado con una capa de reglas para IBAN, tarjetas y documentos nacionales con dígito de control, se obtiene una cobertura del 98,3 % de los detalles en el conjunto de evaluación del autor, frente al 39,0 % de las reglas solas.
- Enmascarado en el navegador con transformers.js: el modelo y tokenizer ocupan 36 MB + 1,6 MB en int8, por lo que puede cargarse en clientes web y redactar datos antes de que el texto salga del dispositivo, sin enviar contenido sensible a un servidor.
- Preprocesado para entrenamiento o análisis con modelos en la nube: antes de subir registros a un servicio de terceros, se aplica la redacción PII para reducir la exposición de datos suplantables.
- Redacción en áreas sanitarias y de seguros con texto libre: como limitación conocida los detalles de salud no se etiquetan, pero el modelo sí sirve para retirar identificadores directos (nombre, teléfono, dirección) de notas y transcripciones antes de su tratamiento agregado.
- Filtrado de datos en datasets multilingües: para investigaciones que mezclan mensajes en inglés, polaco, alemán, francés, español y lituano, el modelo detecta y retira identificadores personales en una pasada rápida en CPU.

## Benchmarks y rendimiento

Conjunto de evaluación propio: 60 mensajes redactados a mano (10 por idioma) con 172 detalles; "caught" indica que todas las letras y dígitos de un detalle quedan bajo una marca de redacción.

| Modelo o configuración | Detalles capturados (%) | Marcas sobre un detalle (%) | Latencia |
|---|---|---|---|
| Este modelo + reglas, int8 con tokenizer podado (widget) | 98,3 | 91,4 | 18 ms (ORT CPU, 4 hilos) |
| Este modelo + reglas antes de exportar (fp32, vocabulario completo) | 98,3 | 94,4 | no disponible |
| Reglas solas | 39,0 | 100,0 | no disponible |
| Qwen 2.5 7B instruct (int4, Ollama), pidiendo una lista JSON | 94,8 | 94,8 | 498 ms (GPU) |

El autor advierte que los mensajes de prueba los escribió la misma persona que redactó los prompts de los datos de entrenamiento, por lo que los resultados constituyen un límite superior. Las tablas por idioma y por tipo de entidad están en el README del repositorio.

## Requisitos de hardware

- VRAM/aproximación de memoria: pesos ONNX int8 de 36 MB más 1,6 MB de tokenizer; el consumo total de memoria es de decenas de MB, apto para cualquier máquina.
- GPU recomendadas: no es necesario GPU. La referencia del autor es ejecución en CPU con ORT y 4 hilos (18 ms por mensaje). Cualquier GPU (RTX 4090, A100, H100) puede ejecutarlo, pero no aporta una ventaja significativa frente a CPU.
- Cabe en GPU consumer: sí, y también en navegador y en dispositivos de gama baja.
- Despliegue: transformers.js (ONNX) en navegador o Node, ONNX Runtime en CPU; el código de referencia está en `web/model.js` y `src/pii_redaction/predict.py`. El pipeline genérico de transformers no se recomienda por la tokenización a nivel de palabra.
- Latencia y throughput: 18 ms por mensaje en CPU con 4 hilos (int8, tokenizer podado); 498 ms en GPU con Qwen 2.5 7B int4 como comparación del autor. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento PII (conjunto del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mmbert-small-pii-redaction (+ reglas) | Encoder de 12 capas; 36 MB int8 | no disponible | 98,3 % capturados, 91,4 % precisión de marcas, 18 ms CPU | Apache 2.0 | Hugging Face, ONNX, transformers.js |
| Reglas solas (dígito de control) | no aplica | no disponible | 39,0 % capturados, 100 % precisión de marcas | no disponible | Integrado en el repositorio del autor |
| Qwen 2.5 7B instruct (int4, Ollama) | 7B | no disponible | 94,8 % capturados, 94,8 % precisión de marcas, 498 ms GPU | no disponible en la información proporcionada | Ollama |

No se dispone de otras alternativas comparables (por ejemplo, modelos dedicados de redacción PII multilingüe) en la información proporcionada.

## Limitaciones y advertencias

- Solo se han probado seis idiomas (inglés, polaco, alemán, francés, español y lituano); no hay evidencia de comportamiento fuera de ese conjunto.
- No etiqueta nombres de empresas, números de cliente y pedido, matrículas ni detalles de salud; los números de cliente se etiquetan a veces como identificadores, lo que puede producir falsos positivos.
- Puede omitir detalles personales: el autor recomienda revisar el texto redactado antes de enviarlo, por lo que no debe usarse como único control en entornos sensibles.
- Los resultados de evaluación son un límite superior, porque los mensajes de prueba y los prompts de entrenamiento los redactó la misma persona.
- Los datos de entrenamiento son sintéticos (generados por gpt-oss-20b), por lo que la distribución real de los usuarios puede diferir.
- Hay que usar el código de tokenización a nivel de palabra del repositorio; el pipeline genérico de transformers tokeniza de otra forma y degrada el resultado.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no es una certificación de conformidad RGPD ni de seguridad; la redacción definitiva debe verificarse.
- La salida son etiquetas BIO, sin probabilidades calibradas publicadas ni capacidad de explicación; la integración con reglas de dígito de control es necesaria para identificar con fiabilidad IBAN, tarjetas y documentos nacionales.

## Enlaces

- Hugging Face: https://huggingface.co/balticml/mmbert-small-pii-redaction
- Repositorio GitHub del autor: https://github.com/balticml/pii-redaction
- Demo del widget en balticml.eu: https://balticml.eu/demos/pii-redaction/
- Modelo base: jhu-clsp/mmBERT-small (https://huggingface.co/jhu-clsp/mmBERT-small)
