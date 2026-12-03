# mradermacher/Tenet-35B-A3B-Qwen3.6-Unslop-v3-i1-GGUF

## Resumen

Tenet-35B-A3B-Qwen3.6-Unslop-v3-i1-GGUF es la cuantizacion en formato GGUF, generada con imatrix (importancia ponderada), del modelo Tenet-35B-A3B-Qwen3.6-Unslop-v3, desarrollado por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un modelo de lenguaje de gran tamano con arquitectura Mixture of Experts (MoE), con 35.505.251.456 parametros totales y aproximadamente 3B parametros activos por token (indicado por el sufijo A3B). El modelo base deriva de la familia Qwen3.6 y ha sido sometido a un proceso de ajuste denominado "Unslop", con tecnicas de GRPO y orientado a casos de uso agenticos, tool-use y programacion.

El modelo incorpora caracteristicas destacables como soporte de decodificacion especulativa mediante MTP (Multi-Token Prediction), capacidad de vision (se mencionan ficheros mmproj en el repositorio estatico), y un enfoque "abliterated/uncensored" que elimina ciertas restricciones de rechazo. Esta disponible bajo licencia Apache 2.0, lo que facilita su uso comercial, y soporta los idiomas ingles, chino y ruso segun la model card.

Esta version concreta es relevante para desarrolladores que necesitan desplegar el modelo en hardware de consumo o en entornos con recursos limitados, ya que ofrece un rango amplio de cuantizaciones (desde i1-Q2_K de 13,3 GB hasta i1-Q6_K de 29,3 GB) que permiten ajustar el equilibrio entre calidad y requisitos de memoria. El repositorio acumula 5290 descargas, lo que indica un interes moderado de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), basada en Qwen3.6, con soporte MTP (Multi-Token Prediction) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | Aproximadamente 3B (segun sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas imatrix) |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts (MoE) con 35.505.251.456 parametros totales y aproximadamente 3B parametros activos por token, lo que permite un coste computacional de inferencia mucho menor que un modelo denso del mismo tamano. Deriva de la familia Qwen3.6 e incorpora soporte de MTP (Multi-Token Prediction), util para decodificacion especulativa y aceleracion de la generacion. La model card menciona tambien capacidades de vision, con ficheros mmproj disponibles en el repositorio estatico, lo que sugiere un componente multimodal.

El entrenamiento del modelo base incluye tecnicas de GRPO (Group Relative Policy Optimization) y un proceso de ajuste denominado "Unslop", orientado a mejorar la calidad de las respuestas y reducir comportamientos no deseados. Se mencionan tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que indica un enfasis en tareas de SQL, razonamiento y evaluacion comparativa. El modelo es de tipo "abliterated/uncensored", lo que implica la eliminacion de capas de rechazo. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas complejos (soporte de modo "thinking" implicito en la familia Qwen3.6, aunque no confirmado explicitamente).
- Generacion de codigo y tareas de programacion (tag "coding").
- Tool calling / function calling (tag "tool-use").
- Capacidades agenticas y razonamiento multi-paso (tag "agentic").
- Soporte de SQL y tareas de datos (dataset Tenet-Incident-SQL-RLVR).
- Capacidades de vision (mencion de modelo de vision y ficheros mmproj).
- Multilingue: ingles, chino y ruso.
- Decodificacion especulativa mediante MTP (Multi-Token Prediction).
- Modelo "uncensored/abliterated": menor tendencia a rechazar peticiones.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, incidencias), aprovechando su naturaleza agentica y su capacidad de function calling.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD o asistentes de IDE, con soporte de tool calling para ejecutar tests y consultar documentacion.
- Agentes autonomos de resolucion de incidencias: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en diagnosticos SQL, adecuado para agentes que detectan y corrigen problemas en bases de datos.
- Analisis de documentos con vision: al disponer de componente multimodal (mmproj), puede procesar imagenes y documentos escaneados junto con texto.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q4_K_M (21,8 GB) e i1-Q3_K_M (17,3 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta con 24 GB de VRAM.
- Evaluacion comparativa y benchmarking interno: el dataset Tenet-Unslop-Arena-Bench indica que el modelo fue disenado para ser evaluado en arenas comparativas, util para seleccion de modelos en produccion.
- Traduccion y procesamiento multilingue en ingles, chino y ruso: adecuado para pipelines de localizacion o analisis de contenido en esos idiomas.
- Investigacion en alineacion y seguridad: al ser abliterated/uncensored, sirve como caso de estudio para analizar el comportamiento de modelos sin capas de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion):
  - i1-Q2_K: ~13,3 GB
  - i1-Q3_K_S / IQ3_S / IQ3_M: ~15,6-15,9 GB
  - i1-Q3_K_M: ~17,3 GB
  - i1-Q3_K_L: ~18,7 GB
  - i1-IQ4_XS: ~19,3 GB
  - i1-Q4_K_S: ~20,5 GB
  - i1-Q4_K_M: ~21,8 GB
  - i1-Q5_K_M: ~25,4 GB
  - i1-Q6_K: ~29,3 GB
- GPU recomendadas: para cuantizaciones Q4, una RTX 4090 (24 GB) es suficiente; para Q5/Q6 se recomienda A100 40 GB, H100 o RTX 6000 Ada. Para Q2/Q3, GPUs de 16-24 GB (RTX 4080, 4090, A5000).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones hasta i1-Q4_K_M; en RTX 4080 (16 GB) solo con cuantizaciones Q2/Q3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (para el modelo base en safetensors), TGI; el formato GGUF es compatible con llama.cpp y derivados.
- Latencia y throughput: no disponibles. Al ser MoE con ~3B parametros activos, se espera un throughput significativamente mayor que un modelo denso de 35B, pero no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-35B-A3B-Qwen3.6-Unslop-v3 (este) | ~35,5B | ~3B | no disponible | Apache 2.0 | GGUF, safetensors |
| Qwen3-30B-A3B (referencia de familia) | ~30B | ~3B | no disponible | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B | ~46,7B | ~12,9B | 32k | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | ~15,7B | ~2,4B | 32k | DeepSeek License | safetensors |

Nota: los datos de los modelos comparativos son de referencia general y pueden no coincidir exactamente con las versiones actuales; no se dispone de comparativas de rendimiento publicadas para este modelo concreto.

## Limitaciones y advertencias

- Modelo "abliterated/uncensored": puede generar contenido que otros modelos rechazarian; requiere moderacion adicional en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- Idiomas limitados a ingles, chino y ruso; el castellano no esta listado como idioma soportado, por lo que el rendimiento en espanol puede ser inferior.
- Longitud de contexto no documentada; no se puede garantizar el manejo de contextos largos sin verificacion empirica.
- No se han publicado benchmarks; el rendimiento real en tareas especificas es desconocido.
- Aunque la licencia es Apache 2.0, el modelo base deriva de Qwen3.6 y podria estar sujeto a terminos adicionales de la familia Qwen; conviene verificar antes de uso comercial.
- El proceso "Unslop" y el ajuste GRPO pueden introducir sesgos especificos no documentados.
- El repositorio tiene 0 likes y 5290 descargas, lo que sugiere validacion limitada por parte de la comunidad.
- La cuantizacion i1-Q2_K puede degradar notablemente la calidad; se recomienda Q4 o superior para produccion.

## Enlaces

- Hugging Face (este repositorio GGUF): https://huggingface.co/mradermacher/Tenet-35B-A3B-Qwen3.6-Unslop-v3-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Tenet-35B-A3B-Qwen3.6-Unslop-v3-GGUF
- Pagina de overview del cuantizador: https://hf.tst.eu/model#Tenet-35B-A3B-Qwen3.6-Unslop-v3-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- FAQ de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
