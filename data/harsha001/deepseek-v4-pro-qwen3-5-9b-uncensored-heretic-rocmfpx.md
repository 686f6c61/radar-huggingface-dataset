# Harsha001/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-ROCmFPX

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-ROCmFPX es una cuantización en formato GGUF realizada por Harsha001 sobre la versión sin censura del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, a su vez derivado de Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, un ajuste fino de Qwen3.5-9B destilado a partir de respuestas de DeepSeek-V4-Pro y orientado a matemáticas y STEM. El modelo base es un modelo de razonamiento y visión-lenguaje de 9B parámetros.

La aportación principal de esta ficha es el formato de cuantización ROCmFPX, diseñado para GPUs AMD (en particular Strix Halo) y para el fork HV3002/ROCmFPX de llama.cpp, con variantes de 8, 6 y 4 bits más el codificador de visión en F16. Según las mediciones del autor, la variante de 8 bits presenta una divergencia KL de 0,00018 frente a BF16 y un 99,3% de coincidencia en el token top, valores mejores que los de un Q8_0 estándar.

Es relevante ahora porque demuestra que las cuantizaciones específicas para AMD pueden igualar o superar a las cuantizaciones estándar de llama.cpp en fidelidad numérica, aunque con la contrapartida de requerir un fork concreto del runtime. No obstante, los archivos fueron retirados el 31 de diciembre de 2026 y la página permanece solo como documentación; el modelo no puede descargarse en la actualidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base Qwen3.5-9B, con cabeza de predicción multi-token de una capa, MTP) |
| Parametros totales | 9B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmFPX 8 bits (Q8_0_ROCMFPX), ROCmFPX 6 bits (Q6_K_ROCMFPX / Q6_0_ROCMFPX), ROCmFP4-FAST 4 bits con atención y salida en 8 bits (Q4_0_ROCMFP4_STRIX_O8), codificador de visión en F16 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen3.5-9B destilado a partir de respuestas de DeepSeek-V4-Pro, orientado a matemáticas y STEM, y ampliado con capacidades de visión-lenguaje (pipeline image-text-to-text). Incluye una cabeza de predicción multi-token (MTP) de una capa, presente en los archivos cuantizados aunque, según el autor, no fue probada.

Sobre esa base, xtools-at aplicó el proceso Heretic para eliminar el comportamiento de rechazo (abliteración), y Harsha001 generó las cuantizaciones ROCmFPX. La evaluación de fidelidad se realizó con llama.cpp `llama-perplexity --kl-divergence` frente a un GGUF BF16 (perplejidad 7,13), usando 40 fragmentos de 512 tokens de texto de Wikipedia en inglés (wikitext-2) en una GPU NVIDIA GB10 tras expandir cada archivo a F16. No se detallan datos de composición del dataset, número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con bloque de pensamiento (etiquetas think) previo a la respuesta.
- Razonamiento matemático y de STEM en el modelo base.
- Visión-lenguaje: interpretación de imágenes mediante el codificador mmproj en F16 (descripción de objetos y escenas).
- Capacidades multilingües en inglés, chino, coreano, japonés, español y ruso.
- Comportamiento sin rechazo: el proceso Heretic elimina los mecanismos de negativa del modelo.
- No se documentan soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Análisis de imágenes en local sobre hardware AMD: el modelo puede describir objetos y escenas usando el codificador de visión en F16, y las cuantizaciones ROCmFPX están optimizadas para GPUs AMD como Strix Halo.
- Asistencia de matemáticas y STEM: al ser un ajuste fino destilado de DeepSeek-V4-Pro orientado a matemáticas, puede resolver problemas paso a paso con bloque de razonamiento.
- Aplicaciones multilingües: cubre inglés, chino, coreano, japonés, español y ruso, útil para prototipos de asistencia técnica en esos idiomas.
- Investigación sobre cuantización en AMD: los archivos ROCmFPX (con KL medida frente a BF16) sirven para estudiar la fidelidad de cuantizaciones específicas para ROCm frente a Q8_0 o Q6_K estándar.
- Evaluación de seguridad en entornos controlados: al ser una variante sin mecanismos de rechazo, es adecuado para estudiar comportamiento de modelos abliterados y calibrar capas de moderación propias.
- Prototipado offline en equipos con GPU AMD y runtime HV3002/ROCmFPX: permite ejecutar un modelo multimodal de 9B en local sin depender de cuantizaciones estándar de llama.cpp.

## Benchmarks y rendimiento

| Modelo / archivo | Tamaño | KL a BF16 | Mismo token top |
|---|---:|---:|---:|
| ROCmFPX Q8_0 | 9,6 GB | 0,00018 | 99,3% |
| ROCmFPX Q6_K (Q6_0_ROCMFPX) | 7,6 GB | 0,0020 | 97,7% |
| ROCmFP4-FAST Strix 4 bits | 6,8 GB | no medida | no disponible |
| Q6_K estándar (referencia) | 7,6 GB | 0,0019 | 97,8% |
| Q8_0 estándar (referencia) | 9,9 GB | 0,00026 | 99,2% |
| Q4_K_M estándar (referencia) | 5,8 GB | 0,014 | 94,4% |

Medición con llama.cpp `llama-perplexity --kl-divergence` frente a un GGUF BF16 (perplejidad 7,13), 40 fragmentos de 512 tokens de wikitext-2 en inglés, en una GPU NVIDIA GB10 expandiendo cada archivo a F16. El autor advierte que esta medición es de texto general en inglés y no mide los benchmarks STEM del modelo original. No se publican resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~9,6 GB para Q8_0_ROCMFPX, ~7,6 GB para Q6_K_ROCMFPX, ~6,8 GB para la variante 4 bits de Strix Halo, más ~0,9 GB para el codificador de visión (mmproj F16). El repositorio completo ocupa 32,4 GB.
- GPUs recomendadas: GPUs AMD (el autor menciona específicamente Strix Halo); las mediciones de fidelidad se hicieron en una NVIDIA GB10, pero los archivos están pensados para kernels AMD del fork ROCmFPX.
- Compatibilidad con GPU de consumo: la variante de 4 bits de Strix está orientada a memoria unificada de Strix Halo; no se indica compatibilidad con RTX 4090 u otras GPUs de consumo en la información disponible.
- Opciones de despliegue: únicamente el fork HV3002/ROCmFPX (compilado a partir del 7 de noviembre de 2026). Stock llama.cpp, LM Studio, Ollama y versiones antiguas de ROCmFPX no cargan estos archivos.
- Latencia y throughput: no hay datos medidos de este repositorio. El autor enlaza una medición comunitaria de ~21 tokens por segundo para DeepSeek-V4.1-Flash-1214 en Strix Halo de 128 GB, pero pertenece a otro modelo.
- Advertencia del autor: los archivos no habían sido probados en hardware AMD en el momento de publicación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (ROCmFPX, este repo) | 9B | no disponible | ROCmFPX 8/6/4 bits | Apache-2.0 | Retirado (31-12-2026) |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9B | no disponible | BF16 y otras | Apache-2.0 | Disponible en Hugging Face |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B (original) | 9B | no disponible | no disponible | Apache-2.0 | Disponible en Hugging Face |
| Cuantizaciones estándar de llama.cpp (Q8_0, Q6_K, Q4_K_M) | 9B | no disponible | GGUF estándar | Apache-2.0 | Requieren convertirlas desde el modelo base |

La ventaja de este repositorio era la mayor fidelidad de ROCmFPX Q8 (KL 0,00018 frente a 0,00026 de Q8_0 estándar) con menor tamaño; la desventaja, la dependencia de un fork concreto de llama.cpp y la imposibilidad actual de descargarlo.

## Limitaciones y advertencias

- Archivos retirados: la model card indica que los pesos se eliminaron el 31 de diciembre de 2026 (8.080 descargas totales hasta ese momento), por lo que el modelo no puede descargarse.
- Sin entrenamiento de seguridad: el proceso Heretic elimina los mecanismos de rechazo y el modelo puede responder a solicitudes dañinas, poco éticas, ofensivas o ilegales; el usuario es responsable del uso y del cumplimiento legal, y no debería exponerse a usuarios finales sin capas propias de moderación.
- Compatibilidad restringida: solo funciona con el fork HV3002/ROCmFPX (builds del 7 de noviembre de 2026 o posteriores); stock llama.cpp, LM Studio y Ollama no lo cargan.
- Sin pruebas en AMD: el autor advierte que los archivos no se habían probado en hardware AMD al publicarlos.
- Cabeza MTP no probada: los archivos incluyen una cabeza de predicción multi-token de una capa que no fue evaluada.
- La medición KL se hizo con texto general en inglés (wikitext-2), por lo que no refleja directamente el rendimiento en matemáticas o razonamiento.
- Sesgos y alucinaciones: no hay información disponible sobre sesgos conocidos; el riesgo de alucinación, como en cualquier modelo de 9B, no está cuantificado en la información disponible.
- Longitud de contexto no especificada: no se indica la ventana de contexto, lo que limita su uso en tareas de contexto largo sin verificación previa.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad por contenido inapropiado recae en el usuario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-ROCmFPX
- Modelo base cuantizado (versión decensurada): https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Modelo original de Jackrong: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Repositorio del fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Modelo relacionado del mismo autor (Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
