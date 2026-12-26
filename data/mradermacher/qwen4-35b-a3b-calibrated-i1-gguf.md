# mradermacher/Qwen4-35B-A3B-calibrated-i1-GGUF

## Resumen

Qwen4-35B-A3B-calibrated-i1-GGUF es una coleccion de cuantizaciones GGUF con imatrix (metodo i1) del modelo abacusai/Qwen4-35B-A3B-calibrated, una variante calibrada del modelo Qwen4 con arquitectura MoE (Mixture of Experts) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La cuantizacion la realiza mradermacher, un autor conocido en el ecosistema de GGUF, y esta pensada para ejecutar el modelo en hardware con recursos limitados mediante llama.cpp y derivados.

El modelo base incorpora tecnicas de calibracion orientadas a reducir alucinaciones (etiquetas hallucination, calibration y dial en los metadatos), lo que lo hace relevante para aplicaciones conversacionales donde la fiabilidad factual es critica. Al ser una variante MoE con solo ~3B parametros activos, ofrece un equilibrio entre calidad de generacion y coste computacional por token, permitiendo inferencia en GPU de consumo con cuantizaciones agresivas.

El repositorio incluye 24 cuantizaciones que van desde IQ1_S (20,1 GB) hasta Q6_K (51,8 GB), ademas del fichero imatrix para generar cuantizaciones propias. El modelo base es multimodal (vision), aunque los ficheros mmproj se distribuyen en el repositorio estatico separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer, multimodal (vision) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); ~35B segun nombre del modelo |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (metodo i1 con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); fichero imatrix incluido |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de tipo transformer con capacidades multimodales (vision), segun la indicacion de la model card de que se trata de un "vision model". La denominacion 35B-A3B indica aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamano equivalente. Los metadatos del Hub registran 56.376.690.560 parametros en los pesos completos, cifra que puede incluir componentes adicionales como el encoder de vision.

La variante "calibrated" del modelo base (abacusai/Qwen4-35B-A3B-calibrated) incorpora tecnicas de calibracion orientadas a mitigar alucinaciones, segun las etiquetas hallucination, calibration y dial. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Las cuantizaciones de este repositorio emplean el metodo i1 con ficheros imatrix (importance matrix), que pondera los tensores segun su importancia para reducir la perdida de calidad en cuantizaciones de baja precision. El autor indica que las cuantizaciones IQ suelen ser preferibles frente a cuantizaciones no-IQ de tamano similar.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y generacion de codigo (capacidades inferidas del modelo base Qwen4, no detalladas en la informacion disponible).
- Capacidades multimodales de vision: la model card indica que es un modelo de vision; los ficheros mmproj se encuentran en el repositorio estatico.
- Calibracion anti-alucinacion: el modelo base incorpora tecnicas de calibracion orientadas a reducir alucinaciones.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language de la model card.

## Casos de uso

- Asistente conversacional en ingles con requisitos de fiabilidad factual: la calibracion anti-alucinacion del modelo base reduce la probabilidad de respuestas inventadas, adecuado para dominios donde la precision importa.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (36,7 GB) o IQ4_XS (31,6 GB) permiten ejecutar el modelo en GPUs de 24-48 GB de VRAM con llama.cpp.
- Prototipado rapido de aplicaciones MoE: el bajo numero de parametros activos (~3B) reduce la latencia por token frente a modelos densos equivalentes, adecuado para iteracion en desarrollo.
- Analisis de imagenes en local: al ser un modelo de vision, puede procesarse con los ficheros mmproj del repositorio estatico para tareas de descripcion o extraccion de informacion de imagenes.
- Evaluacion de cuantizaciones: el fichero imatrix incluido permite generar cuantizaciones propias adaptadas a un corpus especifico, util para equipos que quieren ajustar la precision a su dominio.
- Inferencia en entornos con memoria limitada: las cuantizaciones IQ2/IQ3 (22-31 GB) permiten ejecutar el modelo en GPUs de 24 GB sacrificando calidad, opcion para laboratorios con hardware restringido.
- Integracion en pipelines de generacion de texto en ingles: el formato GGUF es compatible con llama.cpp, Ollama y servidores compatibles con la API de endpoints, facilitando su inclusion en servicios existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 20 GB (IQ1_S) y 52 GB (Q6_K) solo para los pesos; anadir overhead de contexto KV cache (variable segun longitud de contexto, no disponible).
- Cuantizacion recomendada por el autor: Q4_K_M (36,7 GB, "fast, recommended") o Q4_K_S (35,3 GB, "optimal size/speed/quality").
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada para cuantizaciones Q5/Q6; RTX 4090 (24 GB) solo admite cuantizaciones IQ1/IQ2/IQ3 bajas con contexto corto.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones IQ1_S a IQ2_M (20-24 GB) y contexto reducido; en GPUs de 48 GB (RTX A6000, RTX 6000 Ada) caben Q4_K_S y Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con endpoints (el tag endpoints_compatible indica compatibilidad con APIs tipo OpenAI), y cualquier runtime que soporte GGUF.
- Latencia y throughput estimados: no disponible. El bajo numero de parametros activos (~3B) sugiere throughput superior a modelos densos de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-calibrated-i1-GGUF (este) | ~35B totales / ~3B activos | no disponible | apache-2.0 | GGUF i1 | Cuantizaciones con imatrix, calibracion anti-alucinacion |
| Qwen4-35B-A3B-calibrated (base) | ~35B totales / ~3B activos | no disponible | apache-2.0 | safetensors (inferido) | Modelo base sin cuantizar |
| Qwen4-35B-A3B-calibrated-GGUF (estatico) | ~35B totales / ~3B activos | no disponible | apache-2.0 | GGUF estatico | Cuantizaciones estaticas y ficheros mmproj |
| Otros modelos MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte para ingles; el rendimiento en castellano no esta garantizado.
- Alucinacion: aunque el modelo base incorpora calibracion anti-alucinacion, persiste el riesgo inherente de generacion de contenido incorrecto; la calibracion reduce pero no elimina el problema.
- Cuantizaciones agresivas: las variantes IQ1/IQ2 (20-24 GB) degradan notablemente la calidad; el autor las etiqueta como "for the desperate" o "very low quality". Para produccion se recomienda Q4_K_M o superior.
- Vision: los ficheros mmproj no estan en este repositorio sino en el estatico; hay que descargarlos por separado para usar las capacidades multimodales.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada; debe verificarse antes de disenar aplicaciones que dependan de ventanas largas.
- Licencia: apache-2.0 permite uso comercial con atribucion; verificar los terminos del modelo base abacusai/Qwen4-35B-A3B-calibrated por si anaden restricciones adicionales.
- Parametros totales: existe discrepancia entre el nombre del modelo (~35B) y los metadatos del Hub (56,4B); conviene confirmar el tamano real antes de planificar el despliegue.
- Fecha de creacion: el repositorio figura creado el 2026-12-23, lo que puede indicar un modelo muy reciente o metadatos atipicos; verificar la disponibilidad y estabilidad del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-calibrated-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/Qwen4-35B-A3B-calibrated
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen4-35B-A3B-calibrated-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-calibrated-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
