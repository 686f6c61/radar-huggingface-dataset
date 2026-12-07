# addiesam/SenseNova-Loop-9B-QVB8-5e-4

## Resumen

SenseNova-Loop-9B-QVB8-5e-4 es un paquete de pesos cuantizados del modelo multimodal SenseNova-Loop-9B de SenseNova, publicado por el investigador independiente addiesam (Dr. Addie Sam) bajo el formato propietario QVB8. No se trata de un modelo nuevo entrenado desde cero, sino de una compresion certificada del checkpoint original en bf16, disenada para ejecutarse exclusivamente en el motor de inferencia QVB8, que decodifica los pesos comprimidos en la GPU dentro de sus propios kernels CUDA.

La propuesta tecnica central es la compresion con cota L-infinito: para cada peso restaurado, el error maximo frente al valor bf16 original queda acotado por tau = 0.0005, verificado tensor por tensor tras el empaquetado y registrado en `manifest.json` mediante el campo `max_err`. El pack ocupa 8.7 GB en disco y el motor lo ejecuta con una huella de VRAM cercana a ese tamano, ademas de comprimir la cache KV para habilitar contextos largos en hardware modesto.

Su relevancia es doble: por un lado, demuestra un enfoque de cuantizacion que controla el peor caso en lugar de la media, evitando fallos puntuales que las metricas agregadas ocultan; por otro, permite ejecutar un modelo de 9B con torre de vision en GPUs de gama consumer. La contrapartida es la dependencia total del motor QVB8: el pack no carga en `transformers` ni en otros runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con vision tower; detalles internos del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | 460.243.056 (segun safetensors del pack; el modelo base se denomina 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el pack menciona cache KV comprimida que habilita contextos largos, sin cifra) |
| Tipos de cuantizacion | QVB8 con tau = 0.0005; 258 tensores comprimidos, media de 7,34 bits por peso; restauracion certificada para fp16 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | QVB8 (safetensors para la torre de vision sin comprimir); no cargable en transformers |

## Arquitectura y entrenamiento

El pack no incluye entrenamiento propio: deriva del checkpoint bf16 `sensenova/SenseNova-Loop-9B` (Apache-2.0) de SenseNova. La arquitectura subyacente es un modelo multimodal de tipo image-text-to-text con una torre de vision que, en este pack, se conserva sin comprimir en bf16 dentro de `model.safetensors`, de modo que las caracteristicas de imagen son exactas y el paquete es autocontenido (no lee nada del checkpoint original). Los detalles de la arquitectura del transformer del modelo base, el volumen de tokens de entrenamiento y el uso de RLHF o DPO no estan disponibles en la informacion proporcionada.

La innovacion tecnica esta en el metodo de compresion: cada matriz de pesos se empaqueta con un ancho de bits por fila y se verifica tras el empaquetado, registrando el error maximo por tensor en `manifest.json` sin que ningun tensor supere tau. El proceso no usa datos de calibracion y depende solo de los pesos. Ademas, el motor QVB8 comprime y decodifica la cache KV en la GPU, y el pack incluye `escape_tables.json`, que permite a las ejecuciones en fp16 leer solo la tabla fp16 para acelerar la decodificacion.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base SenseNova-Loop-9B.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con torre de vision en precision original bf16.
- Razonamiento y codigo: capacidades del modelo base no detalladas en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Ejecucion con contexto largo gracias a la cache KV comprimida del motor QVB8.
- Inferencia con restauracion certificada de pesos en fp16 o bf16.

## Casos de uso

- Despliegue de un modelo multimodal 9B en GPUs consumer: el pack de 8.7 GB se ejecuta con una huella de VRAM cercana a ese tamano en el motor QVB8, lo que permite prototipar aplicaciones de vision y lenguaje en una RTX 4090 o similar en lugar de requerir un checkpoint bf16 completo.
- Conversaciones de atencion al cliente con imagenes adjuntas: el modelo puede procesar capturas, fotos de productos o documentos escaneados junto con texto en un flujo multi-turno, aprovechando la torre de vision sin comprimir para preservar la calidad de las caracteristicas visuales.
- Investigacion sobre cuantizacion y robustez: util como banco de pruebas para estudiar el efecto de la cota L-infinito frente a metricas medias de perplexidad, comparando los packs tau = 5e-4 y tau = 1e-3 sobre el mismo modelo.
- Procesamiento de documentos de larga extension en hardware limitado: la cache KV comprimida del motor permite mantener contextos que no caberian en memoria con un motor estandar, adecuado para resumen o extraccion sobre lotes de documentos.
- Asistentes sobre imagenes en entornos con restricciones de memoria: escenarios de edge o estaciones de trabajo con una sola GPU donde el checkpoint bf16 completo no es viable pero se necesita capacidad multimodal.
- Evaluacion de motores de inferencia alternativos: permite medir latencia, throughput y calidad de salida del motor QVB8 frente a vLLM o llama.cpp con el modelo base, siempre que se disponga del checkpoint original para la comparacion.
- Reproducibilidad de experimentos: el registro de `max_err` por tensor en `manifest.json` facilita auditar la fidelidad de los pesos restaurados en entornos de investigacion que exigen trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8.7 GB, segun el autor, al ejecutar con el motor QVB8 que decodifica los pesos en la GPU; la cache KV comprimida reduce adicionalmente el consumo en contextos largos.
- GPU recomendadas: no se especifican modelos concretos en la informacion proporcionada; por la huella de VRAM, una GPU consumer con 12-16 GB o mas deberia ser suficiente, aunque no esta confirmado por el autor.
- Cabe en GPU consumer: si, segun la huella indicada, en tarjetas con al menos ~9-10 GB de VRAM disponible; modelos concretos no confirmados.
- Opciones de despliegue: exclusivamente el motor QVB8 v1.3.0 o posterior; no es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-QVB8-5e-4 | 460 M en safetensors del pack (base 9B) | no disponible | QVB8, 8.7 GB | Apache-2.0 | Solo QVB8 |
| SenseNova-Loop-9B-QVB8-1e-3 | mismo modelo base | no disponible | QVB8, 7.6 GB | Apache-2.0 | Solo QVB8 |
| sensenova/SenseNova-Loop-9B (bf16) | 9B (denominacion) | no disponible | safetensors bf16 | Apache-2.0 | transformers y otros |
| Cuantizaciones GGUF/AWQ del mismo base | no disponible | no disponible | GGUF, AWQ, etc. | Apache-2.0 | llama.cpp, vLLM, etc. |

## Limitaciones y advertencias

- Dependencia total del motor QVB8: el pack no carga en `transformers` ni en otros motores, lo que limita la portabilidad y ata el despliegue a un proyecto mantenido por un unico investigador.
- La cota L-infinito cubre solo los pesos almacenados; no garantiza que las respuestas del modelo sean identicas a las del original ni correctas. Diferencias en motores, tamanos de lote y orden de operaciones en coma flotante producen salidas distintas incluso con pesos sin cuantizar.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la compresion.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera de los idiomas del modelo original.
- Longitud de contexto no especificada en el pack; la afirmacion de "contexto largo" depende de la cache KV del motor y no de una cifra publicada.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantia alguna; conviene revisar el disclaimer completo del motor antes de produccion.
- El numero de parametros del safetensors del pack (460 M) no coincide con la denominacion 9B del modelo base; la discrepancia no se explica en la model card y debe verificarse antes de dimensionar infraestructura.
- Proyecto con 55 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/addiesam/SenseNova-Loop-9B-QVB8-5e-4
- Pack alternativo tau = 1e-3: https://huggingface.co/addiesam/SenseNova-Loop-9B-QVB8-1e-3
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Motor QVB8: https://github.com/addiesam/qvb8
- Release del motor v1.3.0: https://github.com/addiesam/qvb8/releases/tag/v1.3.0
- Paper: Sam, Chi Ngai. *Certified L∞-Bounded Compression for AI Models, I: The Contract and the Virtual-Band Index.* https://doi.org/10.5281/zenodo.23815007
- Patrocinio del autor: https://github.com/sponsors/addiesam
