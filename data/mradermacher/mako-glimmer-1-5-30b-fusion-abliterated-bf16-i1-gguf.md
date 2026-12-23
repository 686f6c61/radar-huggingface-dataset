# mradermacher/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-i1-GGUF

## Resumen

Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-i1-GGUF es una coleccion de cuantizaciones GGUF con imatrix generada por mradermacher a partir del modelo SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16. Se trata de un modelo de lenguage conversacional de aproximadamente 27.850 millones de parametros (etiquetado como 30B), orientado a generacion de codigo, depuracion y tool calling, y modificado mediante tecnicas de "abliteration" para reducir los rechazos del modelo.

El modelo base combina datos de entrenamiento o ajuste de cuatro conjuntos centrados en codigo y depuracion (trazas de fable-5, destilados competitivos de DeepSeek-V4.1-Flash-Nemotron, y trazas de kimi-k3 y glm-5.2). La version que nos ocupa es la cuantizada por mradermacher usando pesos imatrix, con un rango de 6,6 GB (IQ1_S) hasta formatos de mayor calidad.

Es relevante ahora porque permite ejecutar un modelo de ~28B parametros en hardware consumer mediante cuantizacion agresiva, y porque su etiqueta de "vision model" en la model card sugiere que el modelo base cuenta con capacidades multimodales, aunque los ficheros mmproj no estan incluidos en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; tag "muse-glimmer") |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S (y superiores segun el reverse de tags: Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, etc.) |
| Idiomas soportados | Ingles (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion imatrix) |

## Arquitectura y entrenamiento

La arquitectura exacta del modelo base no se detalla en la informacion disponible. Los metadatos identifican el modelo con el tag "muse-glimmer" y lo describen como un modelo de proposito conversacional y de codigo, con soporte para tool calling. El modelo base fue cuantizado desde BF16 a GGUF mediante pesos imatrix, lo que suele mejorar la calidad de las cuantizaciones de baja precision en modelos de este tamano.

Los datos declarados para el ajuste o entrenamiento del modelo base incluyen cuatro conjuntos centrados en codigo y depuracion: fable-5-coding-and-debugging-traces, DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill, kimi-k3-coding-and-debugging-traces y glm-5.2-coding-and-debugging-traces. El sufijo "Abliterated" indica que el modelo ha sido sometido a tecnicas de abliteration para eliminar direcciones de rechazo, lo que reduce las negativas del modelo ante ciertas peticiones. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Generacion de codigo y depuracion (segun los datasets de entrenamiento declarados).
- Tool calling y function calling (segun los tags del modelo).
- Capacidades multimodalas potenciales: la model card indica "This is a vision model", aunque los ficheros mmproj no estan en este repositorio sino en el repositorio de cuantizaciones estaticas.
- Modo experimental: el autor lo etiqueta como "experimental".
- Soporte multilingue: no disponible (solo ingles declarado).

## Casos de uso

- Asistente de programacion local: el modelo puede usarse en entornos de desarrollo integrados o CLIs para autocompletado y generacion de codigo, gracias a sus ~28B parametros y su ajuste en trazas de codigo.
- Depuracion automatizada: dado su entrenamiento en trazas de depuracion, resulta adecuado para analizar errores, proponer correcciones y explicar mensajes de excepcion en pipelines de CI.
- Agente de tool calling en local: los tags de tool calling permiten integrarlo en arquitecturas de agentes que invocan APIs o funciones, ejecutandose en hardware consumer con cuantizaciones Q4 o superiores.
- Prototipado de aplicaciones conversacionales: al ser un modelo conversacional, sirve para desarrollar chatbots y asistentes en entornos con requisitos de privacidad, ejecutandolos localmente.
- Evaluacion de cuantizaciones: el repositorio ofrece un rango amplio de cuantizaciones (desde IQ1_S hasta formatos mas grandes), util para investigar el impacto de la precision en tareas de codigo y tool calling.
- Fine-tuning o experimentacion academica: la licencia Apache 2.0 y el formato GGUF facilitan experimentos de evaluacion y adaptacion, siempre que se respeten las limitaciones del modelo abliterated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,6 GB para IQ1_S hasta ~16,2 GB para Q4_K_S (solo pesos); para cuantizaciones superiores el requisito crece proporcionalmente.
- GPU recomendadas: para cuantizaciones bajas (IQ1/IQ2) puede ejecutarse en GPUs de 8-12 GB; para Q4 o superiores se recomienda al menos 16-24 GB de VRAM (RTX 3090/4090 o A100 si se busca mayor velocidad).
- Si cabe en consumer GPU: si, en tarjetas de 8 GB o mas con cuantizaciones IQ1/IQ2, y en 24 GB con cuantizaciones Q4 de calidad.
- Opciones de despliegue: llama.cpp, Ollama, y otros runtimes compatibles con GGUF; tambien puede usarse el endpoint indicado por el tag endpoints_compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-i1-GGUF | 27,85B | No disponible | Apache 2.0 | GGUF en HF |
| SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16 | 27,85B | No disponible | Apache 2.0 | BF16 en HF |
| mradermacher/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-GGUF (static) | 27,85B | No disponible | Apache 2.0 | GGUF estatico en HF |

No se dispone de comparaciones de rendimiento con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el proceso de abliteration puede eliminar salvaguardas y aumentar la probabilidad de respuestas inapropiadas.
- Riesgo de alucinacion: no se han publicado evaluaciones; como modelo generativo de 28B, existe riesgo de alucinacion, especialmente en cuantizaciones muy baja precision (IQ1, IQ2).
- Limitaciones de contexto: la longitud de contexto no esta especificada en la informacion disponible.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base y de los datasets utilizados.
- Caveats para produccion: el modelo esta etiquetado como "experimental"; las cuantizaciones IQ1/IQ2 pueden degradar significativamente la calidad; los ficheros mmproj para vision no estan en este repositorio (estan en el de cuantizaciones estaticas). No se deve asumir soporte de vision sin descargar los ficheros correspondientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-i1-GGUF
- Modelo base: https://huggingface.co/SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-GGUF
- Overview de cuantizaciones: https://hf.tst.eu/model#Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
