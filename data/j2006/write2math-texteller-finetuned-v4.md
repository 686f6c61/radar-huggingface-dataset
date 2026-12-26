# J2006/write2math-texteller-finetuned-v4

## Resumen

Write2Math TexTeller v4 es un checkpoint de reconocimiento de matematicas manuscritas a LaTeX, ajustado por el usuario J2006 a partir del modelo base Ji-Ha/TexTeller3. Su tarea concreta es convertir imagenes de expresiones matematicas escritas a mano en codigo LaTeX, un problema habitual en digitalizacion de apuntes, cuadernos y examenes academicos.

La relevancia del modelo reside en su empaquetado: el repositorio no distribuye pesos en safetensors, sino artefactos ONNX cuantizados a int8 en partes de 8 MiB o menos, pensados para ejecutarse en CPU mediante ONNX Runtime desde un backend Vercel. Esto lo orienta a despliegues serverless con memoria y latencia restringidas, no a entrenamiento o investigacion de arquitecturas.

El autor reporta una validacion interna sobre un conjunto de 240 expresiones manuscritas: 223 aciertos exactos (92,9 %) con el checkpoint PyTorch y 221/240 (92,1 %) con los artefactos ONNX cuantizados en CPU. No hay resultados publicados en benchmarks academicos estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ViT para imagen + precomputo de K/V para atencion cruzada + decoder autorregresivo paso a paso (según los artefactos ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (rango de 7 bits por canal en el decoder) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | ONNX cuantizado en partes `.part` (encoder.int8.onnx, cross_kv.int8.onnx, decoder_step_pcr.int8.onnx); checkpoint PyTorch citado solo en resultados de validacion, no distribuido en el repo |

## Arquitectura y entrenamiento

El modelo sigue el esquema de TexTeller3: un encoder de vision (ViT) que procesa la imagen de entrada, un modulo `cross_kv` que precomputa las claves y valores de la atencion cruzada, y un decoder que genera tokens autorregresivamente. El repositorio desglosa tres artefactos: `encoder.int8.onnx` (11 partes, 88.781.046 bytes), `cross_kv.int8.onnx` (3 partes, 19.129.955 bytes) y `pcr/decoder_step_pcr.int8.onnx` (26 partes, 209.749.568 bytes), todos con cuantizacion int8 y ficheros de como maximo 8 MiB que el backend recupera y ensambla en orden.

Las condiciones de inferencia documentadas son: imagen de entrada en escala de grises de 448x448 normalizada con media 0.9545467 y desviacion estandar 0.15394445; el decoder arranca en el token 0 y termina en el token 2. No se han publicado detalles sobre volumen de datos de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni hiperparametros del ajuste fino sobre TexTeller3. Los ficheros incluidos son `tokenizer.json`, `tokenizer_config.json`, `generation_config.json`, `manifest.json` y `README.md`, con un tamano de repositorio de 0,3 GB.

## Capacidades

- Reconocimiento optico de expresiones matematicas manuscritas y transcripcion a LaTeX.
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- Procesamiento de imagen en escala de grises a 448x448 con normalizacion fija.
- Generacion autorregresiva de secuencias LaTeX con token de inicio 0 y token de parada 2.
- Carga modular por partes (`.part`) para entornos con limites de tamano por descarga.
- Soporte de ingles como idioma declarado (las expresiones LaTeX son independientes del idioma del texto, aunque no se documenta soporte multilingue de texto).
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, vision general fuera de formulas matematicas, audio ni modo de pensamiento.

## Casos de uso

- Digitalizacion de apuntes manuscritos: el modelo convierte formulas de cuadernos escaneados o fotografiados en LaTeX listo para insertar en documentos academicos, aprovechando su entrenamiento especifico en escritura manual.
- Correccion y revision de examenes: integrado en una pipeline de escaneo, transcribe respuestas matematicas manuscritas para compararlas posteriormente con una plantilla o con un evaluador automatico.
- Creacion de bancos de problemas: extrae formula por formula el contenido de cuadernos y fichas antiguas y los exporta a LaTeX para reconstruir enunciados.
- Funcionalidad de extension en aplicaciones de toma de notas: el empaquetado ONNX int8 en partes permite ejecutar el modelo desde un backend serverless (como el Vercel citado en la model card) al abrir un editor de notas con camara.
- Backend de un servicio web de conversion imagen-LaTeX: el backend descarga las 40 partes ONNX y las ensambla en orden, con inferencia en CPU sin GPU dedicada.
- Investigacion sobre OCR matematico: sirve como baseline de ajuste fino y como referencia cuantizada para comparar el impacto de int8 frente al checkpoint PyTorch (92,9 % frente a 92,1 % en la validacion del autor).
- Digitalizacion de archivo historico cientifico: transcripcion de manuscritos con notacion matematica con vistas a un corpus LaTeX indexable.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| Write2Math held-out handwriting (PyTorch) | 223/240 exactos (92,9 %) | Validacion interna del autor |
| Write2Math held-out handwriting (ONNX int8 CPU con preprocesado del backend) | 221/240 exactos (92,1 %) | Validacion interna del autor |
| v3 (comparacion del propio autor) | 215/240 | Checkpoint anterior |
| v2 (comparacion del propio autor) | 214/240 | Checkpoint anterior |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K u otros) ni comparativas con modelos externos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime: los tres artefactos suman aproximadamente 317,7 MB descomprimidos y estan disenados para ese escenario.
- No se recomienda ni documenta VRAM especifica; no se indican GPUs compatibles (A100, H100, RTX 4090 u otras).
- Cabe en GPU de consumo si se reempaquetan los ONNX para un runtime con soporte CUDA, pero no es un escenario documentado ni validado por el autor.
- Opciones de despliegue: ONNX Runtime en CPU con ensamblado manual de las partes `.part`; el backend Vercel citado en la model card es el unico despliegue conocido. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card no publica tiempos de inferencia ni metricas de rendimiento por imagen.

## Comparativa con modelos similares

| Modelo | Enfoque | Tamano repo | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| J2006/write2math-texteller-finetuned-v4 | OCR matematico manuscrito a LaTeX | 0,3 GB | int8 ONNX en partes | MIT | Repo HF con 0 descargas y 0 likes |
| Ji-Ha/TexTeller3 (modelo base) | Reconocimiento matematico a LaTeX | no disponible | no disponible en esta ficha | no disponible | Referenciado como base_model en HF |
| v2 y v3 del mismo autor | Versiones previas del mismo ajuste | no disponible | no disponible | MIT (segun la model card) | Citados solo en la validacion de v4 |
| Otros OCR matematicos (p. ej. pix2tex/LaTeX-OCR) | No evaluado; no hay datos comparativos en la informacion disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas de rendimiento con modelos externos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta ajustado exclusivamente a expresiones matematicas manuscritas; el rendimiento puede degradarse con escritura ambigua, notacion inusual o imagenes no recortadas ajustadamente alrededor de la expresion (advertencia explicita de la model card).
- El preprocesado es fijo: escala de grises 448x448 con media 0.9545467 y desviacion estandar 0.15394445. Desviarse de esta normalizacion invalida el resultado.
- Riesgo de alucinacion en simbolos LaTeX: no hay datos publicados sobre tasas de error por tipo de simbolo ni sobre comportamiento ante entradas fuera de dominio.
- Idioma declarado unico: ingles. No se garantiza el tratamiento de texto o anotaciones no inglesas en la imagen.
- La validacion (92,9 % y 92,1 %) procede de un conjunto interno de 240 muestras del autor, sin publicacion de la composicion, procedencia o protocolo de evaluacion; no es un benchmark independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de consulta y fue creado el 2026-12-26, por lo que no existe validacion externa ni uso en produccion verificable fuera del backend citado.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y inclusion del texto de licencia; debe conservarse el aviso de copyright.
- Se distribuyen solo artefactos ONNX en partes (no safetensors ni pesos completos de PyTorch); no es apto para reentrenamiento directo sin recuperar el checkpoint desde el modelo base.
- Riesgo operativo en el ensamblado de 40 ficheros `.part`: cualquier descarga incompleta o desordenada produce un modelo corrupto; el backend debe verificar el ensamblado segun `manifest.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/J2006/write2math-texteller-finetuned-v4
- Modelo base: https://huggingface.co/Ji-Ha/TexTeller3
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
