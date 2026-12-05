# donedynamics/Qwen4-35B-A3B-MLX-6bit

## Resumen

`donedynamics/Qwen4-35B-A3B-MLX-6bit` es una conversión a 6 bits (formato MLX) del modelo `Qwen/Qwen4-35B-A3B`, un modelo de lenguaje mixture-of-experts (MoE) de 35B parámetros totales con 3B activos por token, desarrollado por el equipo Qwen de Alibaba. La conversión, publicada por el usuario donedynamics, está destinada específicamente a hardware Apple Silicon y conserva las características clave del modelo original: ventana de contexto de 1.048.576 tokens (1M) y atención híbrida lineal/escasa. Se trata de una versión text-only, sin capacidad de visión.

La relevancia de esta ficha radica en que ofrece un punto de equilibrio entre calidad y consumo de memoria: según las mediciones del propio autor, la variante de 6 bits (45,2 GB en disco) mantiene la perplejidad del modelo original en bf16 (8,923 frente a 8,913) mientras reduce a menos de la mitad el tamaño del repositorio (111,1 GB en bf16). Es una opción interesante para ejecutar localmente un modelo de contexto millonario en Mac Studio con memoria unificada elevada.

La variante 6-bit es una cuantización uniforme (group size 64) que, a diferencia de la versión 4-bit del mismo autor, no requiere una receta especial de cuantización mixta para preservar la calidad, ya que a 6 bits el modelo ya iguala el comportamiento del bf16 según los datos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con atención híbrida lineal/escasa, hyper-connections con cuatro flujos residuales |
| Parametros totales | 55.518.000.128 (dato real de safetensors) |
| Parametros activos | 3B por token (según model card del modelo base) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 6-bit uniforme, group size 64 (existen variantes 4-bit mixta, 8-bit y bf16 del mismo autor) |
| Idiomas soportados | no disponible (el modelo base no declara idiomas en la model card de esta conversión) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 45,2 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer mixture-of-experts de la familia `qwen4_moe` con 35B parámetros totales, de los cuales aproximadamente 3B se activan por token, lo que reduce drásticamente el coste de decodificación frente a un denso equivalente. Emplea atención híbrida lineal/escasa para soportar la ventana de contexto de 1M tokens, y un mecanismo de hyper-connections que mezcla cuatro flujos residuales; estos mezcladores son precisamente los módulos que más sufren con cuantizaciones agresivas. El modelo original incluye una cabeza de multi-token prediction (MTP) para decodificación especulativa, pero esta conversión no la incorpora (los 31 tensores MTP se omitieron), por lo que no es posible decodificación especulativa autopropulsada.

Sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), la model card de esta conversión no proporciona información, por lo que se desconoce. La conversión se realizó con `mlx_lm.convert` usando una rama no fusionada de `mlx-lm` (soporte `qwen4_moe`, aún en pull request), copiando manualmente el tokenizador tiktoken y la plantilla de chat desde el repositorio original. La plantilla de chat activa por defecto el modo de razonamiento (etiquetas think), que puede desactivarse con `enable_thinking=False`.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, text-only).
- Modo de razonamiento por defecto mediante etiquetas think en la plantilla de chat, desactivable con `enable_thinking=False` para respuestas directas.
- Contexto ultra-largo de 1M tokens, adecuado para procesar documentos extensos.
- Sanidad verificada por el autor en seis pruebas cortas: aritmética, turco, ruso, código, JSON y seguimiento de instrucciones (6/6 superadas).
- Sin capacidad de visión: para entradas de imagen el autor remite a la variante VL del modelo.
- Sin decodificación especulativa mediante cabeza MTP propia (los tensores no están en la conversión).
- Tool calling / function calling: no disponible en la model card.
- Capacidades multilingues: el modelo responde en turco y ruso según las pruebas de sanidad del autor, pero la lista oficial de idiomas no está disponible.

## Casos de uso

- Procesamiento de documentos de gran extensión en local: con 1M tokens de contexto, se pueden analizar libros completos, expedientes legales o bases de código en un Mac Studio sin depender de la nube; la atención híbrida lineal/escasa mantiene el prefill a unos 2.485 tok/s a 16K en M3 Ultra.
- Chatbot local privado para Apple Silicon: la variante 6-bit cabe en la memoria unificada de Macs de gama alta y ofrece 53,4 tok/s de decodificación, suficiente para conversación fluida con datos que no deben salir del equipo.
- Generación y revisión de código: las pruebas de sanidad incluyen generación de código y salida JSON estructurada, útil para asistentes de programación en entorno local.
- Seguimiento de instrucciones y tareas de formato estructurado: la verificación de instrucciones y JSON superada sugiere idoneidad para extracción de datos y generación de salidas estructuradas.
- Asistente multilingue básico: las comprobaciones en turco y ruso indican funcionamiento en idiomas no ingleses, adecuado para resumen o traducción ligera, aunque sin lista oficial de idiomas soportados.
- Experimentación con MoE en MLX: al ser una conversión de una arquitectura muy reciente con soporte aún en pull request, sirve como banco de pruebas para desarrolladores que investigan inferencia MoE en Apple Silicon.
- Comparación de recetas de cuantización: junto con las variantes 4-bit, 8-bit y bf16 del mismo autor, permite evaluar el impacto real de la cuantización sobre perplejidad y velocidad en la misma arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos son del propio autor, en un Mac Studio con Apple M3 Ultra (512 GB, macOS 26.5.2, mlx 0.32.5), decodificación greedy de 128 tokens; son mediciones de una sola máquina, presentadas como orientativas y no como suite de benchmarks.

| Build | Tamaño | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,3 tok/s | 55,2 tok/s | 2608,9 tok/s | 38,3 GB | 8,926 (+0,013) | 6/6 |
| **6bit (esta ficha)** | **45,2 GB** | **53,4 tok/s** | **48,4 tok/s** | **2485,2 tok/s** | **47,8 GB** | **8,923 (+0,010)** | **6/6** |
| 8bit | 59,0 GB | 52,3 tok/s | 47,7 tok/s | 2606,3 tok/s | 61,6 GB | 8,92 (+0,007) | 6/6 |
| bf16 | 111,1 GB | 47,2 tok/s | 43,0 tok/s | 2605,9 tok/s | 113,6 GB | 8,913 (+0,000) | 6/6 |

La perplejidad se midió sobre 64 muestras fijas de 512 tokens; el bf16 de referencia es 8,913 ± 0,151, por lo que la variante 6-bit iguala estadísticamente al original.

## Requisitos de hardware

- Memoria estimada para inferencia: 47,8 GB de memoria pico a 16K de contexto según las mediciones del autor; el uso crecerá con contextos mayores hasta el límite de 1M tokens, por lo que se recomienda al menos 64 GB de memoria unificada.
- Hardware objetivo: Apple Silicon, idealmente Mac Studio M3 Ultra (la máquina usada en las mediciones tenía 512 GB). No hay mediciones en GPUs NVIDIA ni en Macs con menos memoria.
- Consumer GPU: al ser formato MLX, no funciona en GPUs NVIDIA; en Macs con 64 GB de memoria unificada debería funcionar con contextos moderados, aunque no hay datos publicados para confirmarlo.
- Despliegue: mediante `mlx-lm` (requiere la rama no fusionada `qwen4-moe`, commit `7b35ab57159442082a64f0a8282ea61b4940cd17`, más `tiktoken` y `xgrammar`), con `mlx_lm.generate` o la API Python `load`/`generate`. No hay soporte en la versión estable de mlx-lm (0.32.2) ni información sobre vLLM, llama.cpp, Ollama o TGI para esta conversión.
- Rendimiento: 53,4 tok/s de decodificación (48,4 tok/s a 16K de contexto) y 2.485,2 tok/s de prefill a 16K en M3 Ultra.
- El tokenizador es código remoto: hay que pasar `trust_remote_code`.

## Comparativa con modelos similares

Comparativa con las variantes hermanas del mismo autor sobre el mismo modelo base (mismos parámetros, contexto y licencia):

| Variante | Tamaño | Decode (M3 Ultra) | Memoria pico @16K | Perplejidad | Licencia |
|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,3 tok/s | 38,3 GB | 8,926 | Apache-2.0 |
| 6bit (esta ficha) | 45,2 GB | 53,4 tok/s | 47,8 GB | 8,923 | Apache-2.0 |
| 8bit | 59,0 GB | 52,3 tok/s | 61,6 GB | 8,92 | Apache-2.0 |
| bf16 | 111,1 GB | 47,2 tok/s | 113,6 GB | 8,913 | Apache-2.0 |

La variante 6-bit ofrece la perplejidad más baja entre las cuantizadas (empatada con 8-bit dentro del margen de error) con 21 GB menos de memoria pico que la de 8 bits. Comparativas con otros modelos MoE de tamaño similar de otros fabricantes: no disponible.

## Limitaciones y advertencias

- Dependencia de una rama no fusionada de `mlx-lm`: el soporte de la arquitectura `qwen4_moe` está en un pull request abierto, y el comportamiento puede cambiar cuando se fusione. La versión estable no funciona.
- Sin cabeza MTP: la conversión omite los 31 tensores de multi-token prediction, por lo que no hay decodificación especulativa con la cabeza propia del modelo.
- Text-only: no acepta imágenes; para visión hay que usar la variante VL del modelo.
- La plantilla de chat razona por defecto (etiquetas think): con un `max_tokens` pequeño puede devolver solo razonamiento sin respuesta; conviene desactivar el thinking con `enable_thinking=False` si se quieren respuestas directas.
- El tokenizador requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del repositorio.
- Idiomas soportados no declarados oficialmente; las pruebas multilingues del autor son limitadas (turco y ruso) y no sustituyen una evaluación seria.
- No hay benchmarks estandarizados publicados ni para el modelo base ni para esta conversión; las mediciones disponibles son de una sola máquina y de un solo autor, con ejecuciones únicas.
- Sesgos y riesgo de alucinación: no hay información específica publicada en la model card; como modelo de lenguaje generativo, debe asumirse riesgo de alucinación y sesgos heredados del entrenamiento, no documentados aquí.
- Licencia Apache-2.0: permite uso comercial, con las obligaciones estándar de atribución y aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha: se trata de una conversión comunitaria sin historial de adopción verificado.

## Enlaces

- Ficha del modelo: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama usada para la conversión: https://github.com/jundot/mlx-lm@7b35ab57159442082a64f0a8282ea61b4940cd17
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Harness y resultados de mediciones: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Variantes hermanas: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-4bit , https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-8bit , https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-bf16
