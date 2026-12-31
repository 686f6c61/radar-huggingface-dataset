# belumind/Qwen3.6-35B-A3B-Uniform-3bit

## Resumen

Qwen3.6-35B-A3B-Uniform-3bit es una cuantizacion GGUF de 3 bits del modelo Qwen/Qwen3.6-35B-A3B, preparada por el usuario belumind para ejecutar el modelo en local con llama.cpp. El modelo base es un Mixture of Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con 40 capas y 256 expertos por capa (8 enrutados y 1 compartido). Su contexto nativo es de 262.144 tokens.

El objetivo de esta build es ofrecer una version compacta (16,52 GB, frente a los 36,9 GB de la version original en 8 bits) orientada a generacion de codigo y tool calling, sin eliminar ningun experto. La cuantizacion aplica Q3_K uniforme a todos los expertos enrutados y mantiene los tensores restantes en Q8_0, con redondeo de expertos asistido por compensacion de error al estilo GPTQ y calibrado sobre texto de codigo y de llamadas a herramientas.

Su relevancia actual radica en que permite ejecutar un MoE de 35B en GPUs de 24 GB (por ejemplo, NVIDIA L4) con un rendimiento evaluado practicamente equivalente al original de 8 bits en tareas de codigo y tool calling (262 de 338 tareas resueltas frente a 257), lo que facilita agentes de codigo locales sin renunciar al modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), 40 capas, 256 expertos por capa (8 enrutados + 1 compartido por token) |
| Parametros totales | 34.660.610.688 (aproximadamente 35B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 262.144 tokens (modelo base) |
| Tipos de cuantizacion | Expertos enrutados en Q3_K uniforme; otros tensores cuantizados en Q8_0 (formato GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Qwen3.6-35B-A3B-Uniform-Q3_K.gguf, 16,52 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 35B parametros totales y unos 3B activos por token, 40 capas y 256 expertos por capa (8 enrutados y 1 compartido). Esta build no reentrena ni ajusta el modelo: se genera a partir de un GGUF de 8 bits de Unsloth, no de los pesos en precision completa, aplicando cuantizacion Q3_K uniforme a todos los expertos enrutados y manteniendo el resto de tensores cuantizados en Q8_0.

El redondeo de los expertos utiliza compensacion de error al estilo GPTQ, con calibracion sobre texto de codigo y de tool calling. Las tareas de calibracion provienen de las mismas familias de benchmark que la evaluacion publicada, aunque no se usaron las tareas evaluadas ni sus muestras de texto. El resultado es un archivo Q3_K estandar compatible con versiones estandar de llama.cpp, sin necesidad de forks ni parches. No se ha realizado RLHF, DPO ni ajuste adicional en esta build.

## Capacidades

- Generacion de texto conversacional y de codigo.
- Tool calling y function calling, con especial orientacion a agentes de codigo.
- Uso en llama.cpp mediante llama-server con soporte de plantilla de chat (--jinja).
- Compatibilidad con endpoints (tag endpoints_compatible en el Hub).
- Entrada y salida exclusivamente de texto; no incluye vision.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: existente en el modelo base, pero no evaluado en esta build.
- Razonamiento de multiple paso y agentes: orientado a tool calling, sin evaluacion especifica de tareas de agente largas en la informacion disponible.

## Casos de uso

- Asistente de codigo local en estacion de trabajo o portatil con 24 GB de memoria unificada o GPU: el archivo de 15,4 GiB deja margen para contexto y sistema operativo, y el modelo mantiene rendimiento comparable al de 8 bits en codigo. Adecuado para autocompletado, explicacion y refactorizacion sin salida a la nube.
- Agente de codigo con acceso a herramientas en local: con 240 de 270 tareas de Berkeley Function Calling Leaderboard v3 resueltas, el modelo es apto para agentes que invocan funciones o APIs en pipelines de desarrollo.
- Integracion en CI/CD para revision de codigo o generacion de pruebas unitarias: llama-server expone una API compatible con llamadas locales; la licencia Apache 2.0 no restringe el uso comercial.
- Despliegue en servidores con GPU de 24 GB (por ejemplo, L4): con los expertos de 4 capas en CPU (-n-cpu-moe 4) se obtiene un throughput de aproximadamente 63 tokens por segundo en una peticion individual, util para herramientas internas de baja concurrencia.
- Prototipado de asistentes que requieren contexto largo: hereda la ventana de 262.144 tokens del modelo base, aunque esta build no ha sido evaluada en contexto largo, por lo que conviene verificarla antes de fiarse de ella en produccion.
- Entornos con requisitos de soberania de datos o sin conexion: al ejecutarse en local con llama.cpp no requiere servicios externos, lo que encaja en desarrollo de software sujeto a restricciones de confidencialidad.
- Experimentacion en investigacion sobre cuantizacion: la build documenta metricas de divergencia KL frente al original de 8 bits y frente a UD-Q3_K_M, lo que la hace util como referencia reproducible en estudios de cuantizacion de MoE.

## Benchmarks y rendimiento

La evaluacion proporcionada se realizo con llama.cpp, decodificacion voraz y thinking desactivado, sobre un subconjunto de 338 tareas (68 de BigCodeBench-Hard y 270 de Berkeley Function Calling Leaderboard v3), calificado con el comprobador propio del autor.

| Test | Original 8-bit (36,9 GB) | Unsloth UD-Q3_K_M (16,60 GB) | Esta build (16,52 GB) |
|---|---|---|---|
| Codigo: 68 tareas de BigCodeBench-Hard | 22 | 23 | 22 |
| Tool calling: 270 tareas de BFCL v3 | 235 | 237 | 240 |
| Total: 338 tareas | 257 | 260 | 262 |

Las diferencias estan dentro del ruido estadistico segun el autor (p = 0,33 frente al original de 8 bits; p = 0,82 frente a UD-Q3_K_M). No deben compararse con puntuaciones publicas de los leaderboards.

Distancia al original de 8 bits (divergencia KL, menor es mejor) sobre muestras pequenas de texto:

| Muestra | Unsloth UD-Q3_K_M | Esta build |
|---|---|---|
| Codigo | 0,0158 | 0,0150 |
| Tool calling | 0,0947 | 0,0752 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni mediciones de contexto largo, thinking mode, otros idiomas o conocimiento general.

## Requisitos de hardware

- VRAM/memoria recomendada: 24 GB o mas de GPU o memoria unificada. El archivo ocupa 15,4 GiB (16,52 GB) y necesita memoria adicional para contexto, runtime y sistema.
- Maquinas con 16-18 GB (por ejemplo, un MacBook de 18 GB): no recomendadas por el autor, ya que apenas queda margen.
- GPUs con menos memoria: se pueden mantener los expertos de algunas capas en RAM del sistema, por ejemplo con --n-cpu-moe 4; es mas lento.
- Build probada unicamente en una NVIDIA L4 (24 GB).
- Rendimiento observado: aproximadamente 63 tokens por segundo en una peticion individual en una NVIDIA L4 con los expertos de 4 capas en CPU (medido con la primera version del archivo, de mismo formato y tamano).
- Opciones de despliegue: llama.cpp (llama-server con --jinja y -ngl 99); no se mencionan otras opciones (vLLM, Ollama, TGI) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en 338 tareas | Tamano del archivo | Licencia |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B original 8-bit (Unsloth) | 35B (3B activos) | 262.144 tokens | 257/338 | 36,9 GB | Apache 2.0 |
| Qwen3.6-35B-A3B UD-Q3_K_M (Unsloth) | 35B (3B activos) | 262.144 tokens | 260/338 | 16,60 GB | Apache 2.0 |
| Qwen3.6-35B-A3B Uniform-3bit (esta build) | 35B (3B activos) | 262.144 tokens | 262/338 | 16,52 GB | Apache 2.0 |

Las tres builds ofrecen diferencias dentro del ruido segun las pruebas del autor. No se dispone de datos de comparativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 3 bits altera las salidas respecto a los pesos originales; debe probarse en las tareas propias antes de confiar en ella.
- La build es solo de texto: no incluye entrada de imagen ni de video.
- Hereda las limitaciones y sesgos del modelo base Qwen3.6-35B-A3B.
- El contexto largo, el modo thinking, otros idiomas y el conocimiento general no se han medido; el uso en esos escenarios no esta validado.
- Las tareas de calibracion proceden de las mismas familias de benchmark que la evaluacion; aunque no se usaron las tareas evaluadas, puede existir un sesgo optimista en los resultados publicados.
- Las puntuaciones de la evaluacion las ha calculado el autor con su propio comprobador y no son comparables con leaderboards oficiales.
- Requiere al menos 24 GB de memoria GPU o unificada para un uso comodo; en menos memoria es necesario descargar expertos a CPU y el rendimiento cae.
- La build es independiente y no esta afiliada ni respaldada por Qwen ni por Unsloth.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar los avisos de atribucion al modelo base y al GGUF de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/belumind/Qwen3.6-35B-A3B-Uniform-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Archivo GGUF directo en el repositorio: Qwen3.6-35B-A3B-Uniform-Q3_K.gguf
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
