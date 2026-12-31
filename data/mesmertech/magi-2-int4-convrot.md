# mesmertech/MAGI-2-INT4-ConvRot

## Resumen

MAGI-2-INT4-ConvRot es una cuantizacion no oficial en INT4 con rotacion de canales (ConvRot) del modelo de generacion de video sand-ai/MAGI-2, publicada por el usuario mesmertech el 28 de diciembre de 2026. Se trata de un modelo de difusion de tipo mixture-of-experts (MoE) para generacion de video a partir de texto e imagen, con generacion de audio estereo, que en su version original cuenta con aproximadamente 241.954 millones de parametros segun los metadatos del Hub.

La relevancia de esta variante radica en que reduce el peso del transformer a 244,85 GB en disco (228,04 GiB), lo que permite ejecutar un modelo de esa escala en GPU de gama profesional con 96 GB de VRAM, como la RTX PRO 6000 Blackwell, mediante el cargador de streaming de ComfyUI desarrollado por el mismo autor. El modelo incluye ejemplos de video generado con audio estereo y benchmarks de tiempo de ejecucion en escritorio.

La distribucion se realiza bajo la MAGI Model Community License Agreement v1.0, de uso exclusivamente no comercial, e incorpora restricciones adicionales sobre el uso de las salidas para entrenar o mejorar otros modelos de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con mixture-of-experts (MoE), segun etiquetas del Hub; detalles de capas no disponibles |
| Parametros totales | 241.954.287.616 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 con ConvRot (rotacion de canales); el repositorio referencia NVFP4, W4A8 ConvRot e INT8 ConvRot como variantes separadas |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (uso no comercial) |
| Formato de pesos | safetensors (shards cuantizados con sus escalas), 244,85 GB en disco |

## Arquitectura y entrenamiento

El modelo base MAGI-2 emplea una arquitectura de difusion con bloques de mezcla de expertos (MoE), orientada a la generacion conjunta de video y audio estereo a partir de texto o imagen. Esta variante sustituye los pesos del transformer por versiones cuantizadas a 4 bits con la tecnica ConvRot (rotacion de canales previa a la cuantizacion), que busca mitigar los valores atipicos en los canales de activacion y reducir la perdida de calidad respecto a la cuantizacion directa. Los shards contienen pesos cuantizados y sus escalas, y los indices de pesos describen los tensores convertidos.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del entrenamiento. La model card indica que la conversion es una modificacion no oficial basada en una revision concreta del repositorio de Sand AI y que no implica respaldo del autor original.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con audio estereo.
- Generacion de video a partir de imagen (image-to-video).
- Generacion de audio estereo integrada en el pipeline de video.
- Ejecucion de 16 pasos de denoising a 848 x 480 y 12,5 fps en los ejemplos publicados.
- Integracion con ComfyUI mediante el nodo ComfyUI-MAGI2Wrapper, con flujos de trabajo de ejemplo para T2V e I2V.
- Soporte de codificador de texto externo: Qwen3.5-27B en BF16 o en GGUF Q4_K_M (16,74 GB).
- Soporte de carga en streaming para modelos que exceden la VRAM disponible.
- Capacidades de tool calling, agentes, razonamiento o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de clips publicitarios cortos: el modelo produce videos de 5 a 10 segundos con audio estereo a 848 x 480 y 12,5 fps, adecuado para piezas de redes sociales o prototipos de anuncios, siempre que el uso sea no comercial o se obtenga licencia comercial de Sand AI.
- Prototipado de storyboards animados: a partir de una imagen de referencia (image-to-video), el modelo anima fotogramas clave para previsualizar secuencias antes de una produccion mayor, usando los flujos de trabajo I2V del wrapper de ComfyUI.
- Generacion de video con audio sincronizado para investigacion en multimodal: el modelo genera video y audio estereo conjuntamente, lo que permite estudiar coherencia audiovisual en pipelines de difusion.
- Experimentacion academica con modelos MoE cuantizados: al reducir el transformer a 244,85 GB en INT4, universidades y grupos de investigacion con una RTX PRO 6000 Blackwell 96 GB pueden ejecutar un modelo de 241.954 millones de parametros que en BF16 requeriria varias GPU.
- Evaluacion comparativa de esquemas de cuantizacion: el repositorio publica clips generados con INT4 ConvRot, NVFP4, W4A8 ConvRot e INT8 ConvRot bajo las mismas condiciones (848 x 480, 12,5 fps, 16 pasos), lo que permite comparar calidad y tiempos de denoising en un marco controlado.
- Integracion en pipelines de ComfyUI para artistas tecnicos: el wrapper ofrece nodos y flujos JSON de ejemplo (t2v.json, i2v.json) que se pueden importar directamente en ComfyUI, con benchmarking documentado en RTX 4090 y RTX 5090 para configuraciones de cache menores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se publican tiempos de ejecucion medidos en los ejemplos:

| Clip | Cuantizacion | GPU | Resolucion y fps | Pasos | Tiempo total | Denoising |
|---|---|---|---|---|---|---|
| Leviathan (5,2 s) | INT4 ConvRot | RTX PRO 6000 Blackwell 96 GB | 848 x 480, 12,5 fps | 16 | 11 m 57 s | 10 m 12 s |
| Inside the barrel (5,2 s) | INT4 ConvRot | RTX PRO 6000 Blackwell 96 GB | 848 x 480, 12,5 fps | 16 | 11 m 01 s | 10 m 06 s |
| Museum escape (10,0 s) | NVFP4 | RTX PRO 6000 Blackwell 96 GB | 848 x 480, 12,5 fps | 16 | 13 m 29 s | 12 m 49 s |
| Rain courtyard duel (5,2 s) | W4A8 ConvRot | RTX PRO 6000 Blackwell 96 GB | 848 x 480, 12,5 fps | 16 | 8 m 53 s | 8 m 24 s |

Los tiempos incluyen la ejecucion en ComfyUI y excluyen la cola. Los clips de Leviathan e Inside the barrel usan los pesos INT4 ConvRot de este repositorio; el resto son comparativas con otras cuantizaciones. Rain courtyard duel y Tango usaron el codificador Qwen3.5-27B Q4_K_M; los demas, Qwen3.5-27B en BF16.

## Requisitos de hardware

- VRAM estimada: el transformer pesa 244,85 GB en disco en INT4. Con carga en streaming cabe en una GPU de 96 GB (RTX PRO 6000 Blackwell), que es la configuracion usada en todos los ejemplos publicados.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB para ejecucion completa con el wrapper; existen benchmarks de escritorio con RTX 4090 y RTX 5090 usando configuraciones de cache menores, documentados en BENCHMARKS.md del repositorio del wrapper.
- Cabe en GPU de consumo: solo mediante streaming con cache reducida; no cabe completo en ninguna GPU de consumo actual.
- Opciones de despliegue: ComfyUI con ComfyUI-MAGI2Wrapper (carga en streaming), flujos de trabajo T2V e I2V incluidos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de difusion de este tipo.
- Latencia y throughput: 11 m 01 s a 11 m 57 s por clip de 5,2 segundos a 848 x 480 y 12,5 fps con 16 pasos en RTX PRO 6000 Blackwell 96 GB, incluyendo ejecucion de ComfyUI.
- Codificador de texto: Qwen3.5-27B en BF16 o GGUF Q4_K_M (16,74 GB), descargable mediante el comando `--text-encoder q4_k_m` del wrapper.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-INT4-ConvRot | 241.954 M (metadatos) | INT4 ConvRot | no disponible | MAGI Model Community License (no comercial) | Hugging Face, repo 244,9 GB |
| MAGI-2-INT4-ConvRot (NVFP4) | no disponible | NVFP4 | no disponible | MAGI Model Community License | Hugging Face (mesmertech), referencia en la model card |
| MAGI-2-INT4-ConvRot (W4A8 ConvRot) | no disponible | W4A8 ConvRot | no disponible | MAGI Model Community License | Hugging Face (mesmertech), referencia en la model card |
| MAGI-2-INT4-ConvRot (INT8 ConvRot) | no disponible | INT8 ConvRot | no disponible | MAGI Model Community License | Hugging Face (mesmertech), referencia en la model card |
| sand-ai/MAGI-2 | no disponible | BF16 (original) | no disponible | MAGI Model Community License | Hugging Face (sand-ai) |

Las variantes cuantizadas del mismo autor permiten comparar calidad y velocidad bajo condiciones identicas. No se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: el uso comercial del modelo o de sus salidas, incluido el uso por o para organizaciones con animo de lucro y la oferta de inferencia alojada a terceros, incluso gratuita, requiere una licencia escrita separada de Sand AI (opensource@sand.ai).
- La seccion V.2 de la licencia prohibe usar el modelo o sus salidas para desarrollar o mejorar otros modelos de IA sin autorizacion previa por escrito; la excepcion cubre derivados no comerciales basados en los pesos de MAGI-2.
- La redistribucion solo se permite bajo la seccion IV: conservar la licencia, el aviso y la atribucion, identificar modificaciones e informar a los destinatarios de las mismas restricciones.
- Se trata de una modificacion no oficial: la cuantizacion INT4 ConvRot puede introducir degradaciones de calidad frente al modelo en BF16, no cuantificadas en la informacion disponible.
- Riesgo de alucinacion visual y de audio no evaluado en la informacion proporcionada; no hay benchmarks de fidelidad publicados.
- El modelo no cabe en GPU de consumo sin streaming con cache reducida, y los tiempos de generacion por clip rondan los 9 a 13 minutos incluso en una RTX PRO 6000 Blackwell.
- Los idiomas soportados no estan documentados.
- Los ejemplos publicados corresponden a clips de 5,2 y 10,0 segundos; el comportamiento fuera de esas duraciones no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mesmertech/MAGI-2-INT4-ConvRot
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Licencia: https://huggingface.co/mesmertech/MAGI-2-INT4-ConvRot/blob/main/LICENSE
- Aviso legal: https://huggingface.co/mesmertech/MAGI-2-INT4-ConvRot/blob/main/NOTICE
- Galeria de ejemplos: https://mesmer.tools/blog/magi-2
- Wrapper de ComfyUI: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper
- Flujo T2V: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/t2v.json
- Flujo I2V: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/i2v.json
- Benchmarks en escritorio: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/BENCHMARKS.md
- Codificador de texto Qwen3.5-27B Q4_K_M: https://huggingface.co/unsloth/Qwen3.5-27B-GGUF/blob/main/Qwen3.5-27B-Q4_K_M.gguf
- Ejemplo de video Leviathan: https://huggingface.co/mesmertech/MAGI-2-INT4-ConvRot/resolve/main/examples/leviathan.mp4
