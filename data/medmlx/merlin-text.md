# MedMLX/merlin-text

## Resumen

Merlin text encoder es la parte textual del modelo multimodal Merlin, desarrollado por Louis Blankemeier, Ashwin Kumar y colegas en Stanford. Su funcion es proyectar informes radiologicos de tomografia computarizada (CT) a un espacio vectorial compartido de 512 dimensiones junto con las caracteristicas de imagen del modelo Merlin original. Este repositorio contiene el encoder de texto en FP32 y las proyecciones de imagen y texto, convertidas a MLX para su ejecucion en Apple Silicon.

El modelo resuelve un problema concreto: alinear semanticamente texto clinico (informes de radiologia) con estudios de imagen CT, de modo que se puedan calcular similitudes coseno entre descripciones textuales como "cirrhosis" o "normal liver" y un escaneo concreto. Es relevante para investigacion en imagen medica, recuperacion de informes, generacion asistida de hallazgos y evaluacion de modelos radiologicos, y permite ejecutar el encoder en hardware Apple sin GPU dedicada.

La arquitectura subyacente es un encoder Longformer (base, 4096) adaptado por Stanford en el checkpoint original `i3_resnet_clinical_longformer_best_clip`, con un limite de contexto de 1.024 tokens segun el `config.json` del repositorio. El pipeline declarado es `feature-extraction`, no generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Longformer encoder (base) con proyecciones contrastivas |
| Parametros totales | no disponible (repo de 0,5 GB en FP32; el fichero `text.safetensors` pesa 507 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (limite indicado en `config.json`) |
| Tipos de cuantizacion | FP32 (pesos originales del checkpoint convertidos a MLX); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (tokenizer BPE byte-level de Longformer base, sin lista de idiomas declarada) |
| Licencia | MIT (MIT para pesos y codigo original; Apache 2.0 para `tokenizer.json` procedente de allenai/longformer-base-4096) |
| Formato de pesos | safetensors (`text.safetensors`, `projection.safetensors`), libreria MLX |

## Arquitectura y entrenamiento

El modelo es un encoder Longformer base con atencion de ventana deslizante, disenado para secuencias largas. En el checkpoint original de Stanford (`i3_resnet_clinical_longformer_best_clip_04-02-2024_23-21-36_epoch_99.pt`), Merlin se entrena de forma contrastiva para emparejar cada CT con su informe de radiologia. Esta conversion selecciona el encoder `encode_text` y ambas proyecciones contrastivas (imagen y texto) y reordena los tensores para MLX. El espacio compartido resultante tiene 512 valores.

El tokenizer es el BPE byte-level de `allenai/longformer-base-4096`, cuyos vocabulario y merges coinciden con los del tokenizer Clinical-Longformer que carga el Merlin original. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO; el entrenamiento original es contrastivo (estilo CLIP) segun la descripcion del repositorio.

## Capacidades

- Extraccion de embeddings de texto clinico y radiologico (pipeline `feature-extraction`).
- Proyeccion de texto y de caracteristicas de imagen Merlin a un espacio compartido de 512 dimensiones.
- Calculo de similitud coseno entre frases o terminos y un estudio CT concreto.
- Procesamiento de secuencias de hasta 1.024 tokens mediante Longformer.
- Ejecucion en Apple Silicon via MLX (requiere `merlin-mlx>=0.2.0` y `medmlx[mcp]>=0.13.1`).
- No es un modelo generativo: no produce texto, codigo ni respuestas conversacionales.
- No se documentan capacidades de tool calling, agentes, vision directa ni modo thinking.

## Casos de uso

- Recuperacion de informes por similitud: dado un CT y un conjunto de informes candidatos, calcular la similitud coseno entre las caracteristicas de imagen (Merlin) y los embeddings de cada informe para ordenar los mas compatibles.
- Etiquetado zero-shot de hallazgos: comparar un escaneo con terminos como "cirrhosis", "normal liver" o "ascites" y usar la similitud relativa para priorizar hallazgos en investigacion.
- Evaluacion de modelos radiologicos: medir si las representaciones de imagen capturan conceptos clinicos comparando contra embeddings de texto de referencia.
- Filtrado y triaje de estudios en investigacion: agrupar CT por similitud textual con informes asociados en cohortes de TCIA como HCC-TACE-Seg.
- Busqueda semantica en repositorios clinicos: indexar informes mediante embeddings y recuperar estudios relacionados a partir de consultas textuales.
- Validacion de pipelines de imagen medica: usar el encoder de texto como referencia para comprobar que las caracteristicas de imagen Merlin se alinean con descripciones conocidas.
- Prototipado en portatil Apple: ejecutar extraccion de embeddings sin GPU dedicada gracias a la conversion MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla ilustrativa de similitud coseno con un escaneo concreto (HCC-TACE-Seg, CT HCC_063) que no constituye un benchmark comparativo:

| Texto | Similitud coseno con el escaneo |
|---|---:|
| cirrhosis | 0,49 |
| normal liver | 0,33 |
| ascites | 0,32 |

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 0,5 GB; `text.safetensors` pesa 507 MB en FP32. La inferencia en MLX requiere memoria unificada de Apple Silicon, no VRAM dedicada.
- GPU recomendadas: Apple Silicon (M-series) con MLX; no se documentan requisitos para GPU NVIDIA.
- Cabe en consumer hardware Apple: si, en equipos Apple Silicon con memoria unificada suficiente para cargar 507 MB de pesos mas activaciones.
- Opciones de despliegue: libreria MLX mediante `merlin-mlx>=0.2.0` y `medmlx[mcp]>=0.13.1`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/merlin-text | Longformer encoder de texto, 512 dim | 1.024 tokens | MIT (tokenizer Apache 2.0) | Hugging Face, MLX |
| Stanford MIMI Merlin (checkpoint original) | Modelo multimodal CT-texto completo | no disponible | MIT | Hugging Face (`stanfordmimi/Merlin`) |
| allenai/longformer-base-4096 | Longformer encoder generalista | 4.096 tokens | Apache 2.0 | Hugging Face |

La comparativa con otros encoders clinicos especializados no esta disponible en la informacion proporcionada. La diferencia clave frente al checkpoint original de Stanford es que este repositorio solo incluye el encoder de texto y las proyecciones, convertidos a MLX, sin la parte de imagen completa.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no genera informes ni respuestas.
- Las similitudes coseno no son probabilidades; deben compararse textos puntuados contra un mismo escaneo.
- Limite de contexto de 1.024 tokens segun `config.json`, inferior a los 4.096 del Longformer base original.
- No se documentan sesgos conocidos ni evaluaciones de robustez clinica en la informacion disponible.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si riesgo de interpretaciones erroneas de similitudes en contextos clinicos.
- Uso previsto de investigacion (`research` en los tags); no se declara validacion para uso clinico.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre uso clinico no esta cubierta por la documentacion.
- Depende de Apple Silicon y MLX; no hay versiones documentadas para CUDA ni otros backends.
- El modelo requiere caracteristicas de imagen Merlin para calcular similitudes; sin `features_path` solo devuelve embeddings de texto.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/merlin-text
- Repositorio de ficheros: https://huggingface.co/MedMLX/merlin-text/tree/main
- Modelo de imagen Merlin: https://huggingface.co/MedMLX/merlin
- Guia del modelo: https://medmlx.org/models/merlin-mlx/
- GitHub merlin-mlx: https://github.com/MedMLX/merlin-mlx#report-text
- Paper MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Paper Nature (Blankemeier et al., 2026): https://doi.org/10.1038/s41586-026-10181-8
- Checkpoint original Stanford MIMI: https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c
- Codigo original Merlin: https://github.com/StanfordMIMI/Merlin
- Tokenizer base: https://huggingface.co/allenai/longformer-base-4096/tree/301e6a42cb0d9976a6d6a26a079fef81c18aa895
- Dataset HCC-TACE-Seg: https://doi.org/10.7937/TCIA.5FNA-0924
