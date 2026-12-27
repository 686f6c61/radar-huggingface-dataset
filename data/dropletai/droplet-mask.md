# DropletAI/droplet-mask

## Resumen

Droplet Mask es un modelo de token classification para deteccion y enmascarado de informacion personal identificable (PII) en texto en ingles. Lo desarrolla Droplet Labs (DropletAI) y esta disenado para localizar datos privados antes de que el texto salga hacia otros sistemas, etiquetando cada pieza de palabra con una de nueve categorias: O, NAME, CONTACT, ADDRESS, BIRTH, ID, MONEY, SECRET y ONLINE.

Se trata de un modelo pequeno derivado de google/bert_uncased_L-4_H-256_A-4 (arquitectura BERT con 4 capas y dimension oculta de 256), con 11.107.081 parametros totales y un unico idioma soportado (ingles). Su relevancia practica radica en el despliegue en entornos con recursos muy limitados: la version cuantizada en 8 bits ocupa 11,3 MB y procesa una frase en 2,92 ms en un Apple M2 con dos hilos, lo que permite ejecutar redaccion de PII en el navegador o en local mediante ONNX y Transformers.js sin enviar datos a terceros.

El modelo se ha entrenado sobre dos conjuntos sinteticos de enmascarado de PII y se distribuye bajo licencia Apache 2.0, tanto en pesos completos (safetensors) como en formato ONNX cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con 4 capas y dimension oculta de 256, derivado de google/bert_uncased_L-4_H-256_A-4 |
| Parametros totales | 11.107.081 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la model card recomienda procesar en fragmentos de 400 caracteres como maximo |
| Tipos de cuantizacion | 8 bits (ONNX cuantizado); pesos completos en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (onnx/model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT compacto de 4 capas y dimension oculta de 256, afinado para token classification (pipeline token-classification). Emite una etiqueta por word piece entre nueve clases: O, NAME, CONTACT, ADDRESS, BIRTH, ID, MONEY, SECRET y ONLINE. La cabeza de clasificacion devuelve logits por token y la etiqueta se asigna mediante argmax.

El entrenamiento partio del checkpoint google/bert_uncased_L-4_H-256_A-4 y utilizo dos conjuntos de datos sinteticos: gretelai/gretel-pii-masking-en-v1 (licencia Apache 2.0) y aproximadamente 12.000 documentos de nvidia/Nemotron-PII (licencia CC BY 4.0). No se ha informado del numero total de tokens de entrenamiento, de la composicion exacta del dataset ni de si se emplearon tecnicas de RLHF o DPO. La model card si describe una regla de inferencia relevante: si cualquier pieza de una palabra se clasifica como privada, se enmascara la palabra completa.

El modelo se empaqueta en dos formatos: safetensors con precision completa, orientado a continuar el entrenamiento, y un ONNX cuantizado a 8 bits de 11,3 MB pensado para inferencia ligera (por ejemplo, con onnxruntime o Transformers.js en el navegador).

## Capacidades

- Deteccion y enmascarado de PII en texto en ingles mediante token classification, con nueve etiquetas (O, NAME, CONTACT, ADDRESS, BIRTH, ID, MONEY, SECRET, ONLINE).
- Redaccion previa al envio de texto a otros sistemas: marca los fragmentos privados para que puedan ocultarse o eliminarse.
- Ejecucion en el navegador o en local gracias a la exportacion ONNX y a la compatibilidad con Transformers.js.
- Inferencia muy rapida en hardware de consumo: 2,92 ms por frase en un Apple M2 con dos hilos usando el archivo ONNX de 8 bits.
- Entrada y salida estandar de tokenizacion (input_ids y attention_mask en int64, salida logits), con tokenizer.json para tokenizacion con la libreria tokenizers.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision ni audio segun la informacion disponible.

## Casos de uso

- Redaccion de documentos antes de enviarlos a LLM externos: el modelo clasifica cada token y permite sustituir nombres, telefonos, direcciones o identificadores por marcadores antes de que el texto salga de la infraestructura propia. Es adecuado por su baja latencia (2,92 ms por frase) y su tamano de 11,3 MB en ONNX cuantizado.
- Procesamiento en el navegador con Transformers.js: al ser un modelo de 11,3 MB en 8 bits, puede cargarse en una aplicacion web para enmascarar datos de formularios o mensajes en el cliente, sin enviar informacion personal al servidor.
- Filtrado de logs y telemetria: aplicado a registros de aplicaciones en ingles para detectar y ocultar correos, telefonos o identificadores antes de almacenarlos o reenviarlos a sistemas de analitica, aprovechando que el modelo cabe en el runtime de un servicio ligero con onnxruntime.
- Preliminar de cumplimiento en flujos de atencion al cliente: deteccion de datos personales en tickets o correos en ingles antes de que pasen a colas de agentes o de almacenamiento de largo plazo; la etiqueta por palabra permite marcar solo las palabras privadas sin alterar el resto del texto.
- Anonimizacion de conjuntos de datos para investigacion: procesado por lotes de corpus en ingles con la libreria transformers y la estrategia de agregacion por palabra para sustituir entidades privadas antes de compartir el dataset.
- Revision de contenido generado en aplicaciones de terceros: comprobacion de que las respuestas o plantillas en ingles no contienen datos de contacto o identificadores antes de mostrarlas o persistirlas en frontales con requisitos de privacidad.
- Uso como base para afinado adicional: el archivo safetensors en precision completa permite continuar el entrenamiento sobre dominios concretos (por ejemplo, documentos medicos o financieros en ingles) partiendo de un checkpoint de 4 capas.

## Benchmarks y rendimiento

La model card publica resultados sobre tres conjuntos de prueba separados del entrenamiento, medidos con el archivo ONNX cuantizado a 8 bits:

| Conjunto de prueba | Detalles | Totalmente ocultos | Palabras normales ocultas por error | Patrones fijos que oculta |
| --- | --- | --- | --- | --- |
| Gretel test documents | 3709 | 99,2% | 0,9% | 40,9% |
| Nemotron test documents | 3931 | 97,5% | 0,1% | 36,4% |
| Conjunto escrito a mano propio | 32 | 87,5% | 3,3% | 25,0% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el archivo ONNX cuantizado a 8 bits ocupa 11,3 MB. La precision completa de 11,1 millones de parametros ronda decenas de MB en safetensors (tamano total del repositorio: 0,1 GB).
- GPU recomendadas: no se han publicado requisitos especificos; el modelo esta pensado para CPU (medido en un Apple M2 con dos hilos), por lo que cualquier CPU moderna es suficiente. No requiere GPU de datacenter.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo; tambien funciona enteramente en CPU. No se han publicado cifras de throughput para GPU.
- Opciones de despliegue: transformers (pipeline token-classification con aggregation_strategy="first"), onnxruntime, Transformers.js y tokenizers para la tokenizacion con tokenizer.json.
- Latencia estimada: 2,92 ms para una frase en un Apple M2 con dos hilos usando el archivo ONNX de 8 bits. No hay datos de throughput para otros entornos.

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion proporcionada. Se ofrece como referencia la relacion con su modelo base:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| DropletAI/droplet-mask | 11.107.081 | no disponible; fragmentos de 400 caracteres recomendados | Token classification de PII en ingles | Apache 2.0 | Hugging Face (safetensors y ONNX) |
| google/bert_uncased_L-4_H-256_A-4 (base) | no disponible | no disponible | Modelo base de lenguaje enmascarado en ingles | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Se le escapan algunos detalles, incluidas fechas de nacimiento; la propia model card advierte de que no debe usarse en solitario cuando una fuga de datos pueda causar dano.
- Solo soporta ingles; el rendimiento en otros idiomas no esta evaluado ni garantizado.
- Ambas fuentes de entrenamiento son sinteticas y el conjunto de prueba escrito a mano es muy pequeno (32 ejemplos), con un 87,5% de ocultacion total y un 3,3% de palabras normales ocultas por error.
- Empleadores, cargos y fechas sin etiqueta especifica se dejan visibles de forma intencionada.
- En el conjunto de prueba Gretel, el 0,9% de palabras normales se oculta por error, lo que puede afectar a la legibilidad del texto tras la redaccion.
- Riesgo de que datos privados no reconocidos pasen sin enmascarar; no se ha documentado una evaluacion de sesgos.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones adicionales destacadas en la informacion disponible.
- Para produccion, conviene dividir el texto en fragmentos de 400 caracteres como maximo y ocultar palabras completas cuando cualquier pieza se clasifique como privada.

## Enlaces

- Hugging Face: https://huggingface.co/DropletAI/droplet-mask
- Pagina de modelos de Droplet Labs: https://droplet.ai/models#mask
- Modelo base: https://huggingface.co/google/bert_uncased_L-4_H-256_A-4
- Dataset Gretel PII masking: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset Nemotron PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
