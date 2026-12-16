# gump2049/APUS-Reflex-2.1-Think

## Resumen

APUS Reflex 2.1 Think es un modelo orientado a la toma de decisiones (decision-index) publicado por el usuario gump2049 en Hugging Face, derivado mediante fine-tuning del modelo base `apus-ailab/APUS-Reflex2.1` y con licencia Apache 2.0. A diferencia de un modelo generativo al uso, su propósito declarado es puntuar opciones disponibles y decidir si responde de inmediato, realiza una comprobación cruzada o redacta una solución breve y la relee antes de emitir la respuesta final. El servicio devuelve la decisión final junto con las probabilidades de cada opción.

El modelo se distribuye como snapshot completo de aproximadamente 106,3 GB en safetensors, con un runtime de decisión propio que se ejecuta en Linux x86-64 con Python 3.12 y GPU NVIDIA compatible. Soporta entradas de texto, hasta ocho imágenes estáticas ordenadas o un vídeo corto (máximo 60 segundos, muestreo de hasta 2 Hz y 32 fotogramas). El autor publica resultados de autoevaluación sobre un conjunto de texto público: Decision Index 0.3 de 74,46 y Raw de 80,52 sobre 140.620 peticiones completadas y 140.178 puntuadas tras las exclusiones estándar.

La relevancia de este lanzamiento es limitada pero específica: cubre un nicho de evaluación de decisiones estructuradas (selección entre opciones, juicios binarios y niveles ordenados) con un pipeline de enrutamiento y verificación interna, en lugar de centrarse en generación libre de texto. Los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; etiquetada como `qwen3_5_text` en los tags, con ruta de borrador mediante actualizaciones de rango 32 y cabeza de salida FP32 independiente para el lector de decisiones |
| Parametros totales | No disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el runtime distribuido usa safetensors en FP32 para la cabeza de salida; no se documentan cuantizaciones GGUF ni AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (snapshot completo de 106,3 GB) |

## Arquitectura y entrenamiento

La model card describe un esquema de dos componentes: una ruta de borrador (drafting path) que aplica actualizaciones de rango 32, y un lector de decisiones (decision reader) que puntúa las opciones con una cabeza de salida propia en FP32. El flujo de texto parte de puntuaciones iniciales, aplica un enrutamiento y, según el caso, responde directamente, ejecuta una comprobación cruzada (cross-check) o redacta una solución corta, la relee y aplica una comprobación de consistencia antes de emitir la respuesta. El flujo visual pasa por un codificador de visión, el lector de decisiones y la respuesta. Para reproducir los resultados públicos se indica usar la ruta de decisión `leaderboard_fast` por defecto.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El modelo es un fine-tuning del base `apus-ailab/APUS-Reflex2.1`, y se asocia a un dataset de evaluación propio (`gump2049/APUS-Reflex-2.1-Think-Eval`) con guía de evaluación y un fichero `requirements-text.txt` para reproducir la puntuación en un entorno separado. La innovación técnica destacable es el bucle de decisión con verificación interna (cross-check y relectura con comprobación de consistencia) y la separación entre ruta de borrador y lector de decisiones.

## Capacidades

- Puntuación de opciones y emisión de decisiones con probabilidades asociadas, mediante los tipos de pregunta `choice` (selección entre opciones nombradas), `noul` (decisión binaria) y `score` (niveles ordenados).
- Enrutamiento adaptativo: respuesta inmediata, comprobación cruzada o borrador con relectura y control de consistencia.
- Procesamiento multimodal de entrada: hasta ocho imágenes estáticas ordenadas (PNG, JPEG, WebP, GIF estático) o un vídeo corto (MP4, WebM) de hasta 60 segundos, con muestreo de hasta 2 Hz y máximo de 32 fotogramas.
- Servicio HTTP con endpoints `/livez`, `/health`, `/v1/models`, `/v1/systemone` y `/v1/decide`, con autenticación Bearer en todas las rutas salvo `/livez`.
- Soporte de peticiones por lotes en el endpoint `/v1/decide` con formato `apus/1.0` y respuestas indexadas por identificador de pregunta.
- Capacidades multilingües limitadas a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo de razonamiento explícito con etiquetas think, audio ni generación libre de texto como funcionalidad principal (la model card señala que generar texto por separado no ejecuta el flujo de decisión).

## Casos de uso

- Evaluación automatizada de opciones en exámenes o bancos de preguntas: el modelo puntúa alternativas mediante `choice`, `noul` o `score` y devuelve probabilidades, lo que permite construir pipelines de calificación con umbrales de confianza y revisión humana en los casos de baja certeza.
- Verificación de consistencia en pipelines de decisión: la ruta de comprobación cruzada y la relectura con control de consistencia permiten usar el modelo como segunda opinión sobre decisiones generadas por otro sistema antes de aplicarlas.
- Control de calidad visual en inspección industrial: con hasta ocho imágenes ordenadas por petición, se pueden plantear preguntas binarias (`noul`) del tipo "¿está presente la pieza?" o comparaciones de orden y posición entre imágenes antes y después de un proceso.
- Análisis de clips cortos de vigilancia o monitorización: el soporte de vídeo de hasta 60 segundos con muestreo a 2 Hz encaja en la detección de eventos gruesos (presencia de personas, cambios de estado), no en eventos breves que puedan caer entre fotogramas.
- Moderación o clasificación de contenido en inglés y chino: las preguntas de tipo `score` permiten asignar niveles ordenados de riesgo o gravedad sobre texto, con salida probabilística explotable por reglas posteriores.
- Servicio interno de decisiones con API HTTP: el despliegue incluido (`deploy.sh`, `verify.py`, `examples/client.py`) facilita integrar el modelo como microservicio con autenticación Bearer en una infraestructura local con GPU NVIDIA.
- Evaluación comparativa de sistemas de decisión: el kit de evaluación público (`APUS-Reflex-2.1-Think-Eval`) y la ruta `leaderboard_fast` permiten reproducir la puntuación declarada y comparar variantes del modelo en el mismo banco.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Decision Index 0.3 (suite de texto pública) | 74,46 | Medición del autor; 140.178 peticiones puntuadas de 140.620 completadas |
| Raw (suite de texto pública) | 80,52 | Medición del autor sobre la misma suite |
| Full (track privado) | No disponible | Evaluado por los mantenedores por separado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son autoevaluaciones del autor sobre su propia suite y no son comparables con benchmarks generales de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El snapshot completo ocupa 106,3 GB en disco y la model card exige unos 100 GiB de espacio libre; el recuento de parámetros no está verificado, por lo que no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: se indica únicamente "GPU NVIDIA compatible" con driver CUDA compatible; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible; no se documenta soporte para GPUs consumer ni cuantizaciones que reduzcan el requisito de memoria.
- Opciones de despliegue: runtime propio distribuido en el repositorio (`deploy.sh`, `run.sh demo`, `run.sh verify-media`, `verify_files.py`, `verify.py`), con servicio HTTP en 127.0.0.1:8000 por defecto y autenticación Bearer mediante la variable `APUS_TOKEN`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El cliente de ejemplo usa un timeout de 180 segundos por petición.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a una categoría poco habitual (lectores de decisiones con enrutamiento y verificación interna) y no se han facilitado alternativas de la misma familia, tamaño o tarea.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APUS Reflex 2.1 Think | No disponible | No disponible | Decision Index 0.3: 74,46 (suite propia) | Apache 2.0 | Hugging Face (gump2049/APUS-Reflex-2.1-Think) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al estar entrenado solo en inglés y chino, el comportamiento en otros idiomas no está caracterizado.
- Riesgo de alucinación: no se cuantifica. El flujo de comprobación cruzada y relectura está diseñado para mitigar inconsistencias, pero no se aportan métricas de fiabilidad fuera de la suite propia.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; los idiomas soportados son únicamente inglés y chino.
- Limitaciones visuales: no se soportan cajas delimitadoras (bounding boxes) ni seguimiento de objetos. El muestreo de vídeo a 2 Hz con máximo de 32 fotogramas puede perder eventos breves. Las comprobaciones visuales incluidas (color, posición, orden de imágenes y de vídeo) solo validan el servicio y no miden precisión visual general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de `apus-ailab/APUS-Reflex2.1`, cuyas condiciones deben verificarse por separado.
- Caveats para producción: el modelo no es un generador de texto general; generar texto sin ejecutar el flujo de decisión no reproduce el comportamiento evaluado. Los resultados publicados son autoevaluaciones del autor sobre su propia suite, no evaluaciones independientes. El despliegue requiere Linux x86-64, Python 3.12, unos 100 GiB de disco y una GPU NVIDIA compatible. El servicio escucha solo en 127.0.0.1 por defecto y todas las rutas salvo `/livez` exigen Bearer. El límite de petición codificada es de 48 MiB. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gump2049/APUS-Reflex-2.1-Think
- Dataset de evaluación: https://huggingface.co/datasets/gump2049/APUS-Reflex-2.1-Think-Eval
- Modelo base: https://huggingface.co/apus-ailab/APUS-Reflex2.1
