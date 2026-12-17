# maheshbob/calibre-qwen3-4b-forecast-lora

## Resumen

`maheshbob/calibre-qwen3-4b-forecast-lora` es un adaptador LoRA de rango 32 entrenado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`. Lo desarrolla el usuario de Hugging Face `maheshbob` (equipo liderado por @MaheshMannava) como experimento de investigación para la White Circle Halo Competition, una competición centrada en la predicción de eventos futuros en mercados de predicción.

El adaptador intenta que el modelo base, dado un enunciado de mercado, sus criterios de resolución y la evidencia disponible en un punto de corte temporal, evalúe la evidencia, estime la probabilidad de que ocurra el evento (YES) y emita una decisión final en formato estructurado con `\boxed{YES}` o `\boxed{NO}`.

Es relevante como caso de estudio negativo: el propio autor documenta que el entrenamiento con GRPO en línea mejoró la tasa de formato válido (de 84,1 % a 88,9 %) y la coherencia entre decisión y probabilidad (de 84,1 % a 87,3 %), pero **no mejoró la precisión de las decisiones ni la calidad de las probabilidades** (el Brier score empeoró de 0,3812 a 0,4023). El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador PEFT en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 32 sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (solo se publican los pesos del adaptador LoRA, 0,1 GB; el modelo base Qwen3-4B tiene ~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (safetensors del adaptador; la cuantizacion dependera del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Libreria | peft |
| Dataset de entrenamiento | maheshbob/calibre-forecasting-data |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 24 descargas, 0 likes (a fecha de la consulta) |
| Fecha de creacion | 2026-12-13 |
| Fecha de actualizacion | 2026-12-16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 ajustado sobre `Qwen3-4B-Instruct-2507`, un transformer denso de ~4B de parametros de la familia Qwen3. El entrenamiento se realizo con Halo 1.3.0 usando GRPO en linea (online GRPO) sobre 681 ejemplos binarios de forecasting. Los datos combinaron 210 ejemplos de pg320 y 471 ejemplos de GDELT tras un cribado de solapamiento. Las recompensas cubrian tres componentes: la decision final YES/NO, el formato de la respuesta y una puntuacion de probabilidad derivada del resultado resuelto.

Se compararon seis checkpoints elegibles sobre 47 preguntas de validacion. El checkpoint seleccionado fue el paso 100 de la ejecucion sin recompensa de White Circle, elegido por Brier score de validacion. Una ejecucion separada incorporo seis comprobaciones de integridad de White Circle. El entrenamiento no modifico los pesos del modelo base: solo se publican los pesos del adaptador, que deben cargarse sobre `Qwen/Qwen3-4B-Instruct-2507`.

## Capacidades

- Evaluacion de evidencia textual sobre eventos futuros y estimacion de probabilidad de que ocurra un evento binario (YES/NO).
- Generacion de respuestas en un formato estructurado fijo con cuatro campos: evaluacion de evidencia, comprobacion de criterios de resolucion, probabilidad YES entre 0 y 1 y decision final en `\boxed{YES}` o `\boxed{NO}`.
- Razonamiento multi-paso sobre la informacion proporcionada en el prompt (evaluacion de evidencia, contraste con criterios de resolucion, emision de decision).
- Capacidad multilingue: no disponible en la informacion proporcionada (heredada del modelo base, no documentada para el adaptador).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Modo thinking: no disponible en la informacion proporcionada (el modelo base Qwen3-Instruct puede tener etiquetas think, pero no se documenta para el adaptador).
- Vision, audio: no disponibles.
- El adaptador no recupera evidencia en vivo ni verifica hechos por si mismo; depende de la evidencia incluida en el prompt.

## Casos de uso

- Evaluacion experimental de post-entrenamiento con RL para forecasting: el adaptador y su script de evaluacion (`evaluation/evaluate_calibre.py`) sirven como referencia reproducible para comparar un modelo base frente a un LoRA ajustado con GRPO en tareas de estimacion de probabilidad.
- Investigacion sobre calibracion de probabilidades: el repositorio documenta metricas de calibracion (Brier score, log loss, expected calibration error) y permite reproducir el protocolo con tres semillas sobre el split de test de 63 preguntas.
- Generacion de respuestas estructuradas para mercados de prediccion: el formato de salida fijo con `\boxed{YES}`/`\boxed{NO}` puede integrarse en pipelines que necesiten parsear decisiones binarias de forma automatica, siempre que se valide el formato.
- Analisis de evidencia documental con punto de corte temporal: dado un conjunto de articulos o informes fechados antes de un cutoff, el modelo produce una evaluacion de evidencia y una probabilidad, util para estudios retrospectivos de eventos historicos.
- Benchmark de metodologias de RL en modelos pequenos (4B): el caso documenta que GRPO en linea sobre 681 ejemplos mejora el formato pero no la precision, lo que puede servir como linea base para disenar experimentos con mas datos o recompensas mejor disenadas.
- Prototipado de asistentes de analisis de mercados: como componente de un sistema mayor que aporte la evidencia recuperada externamente, el adaptador puede generar una primera estimacion de probabilidad y una justificacion estructurada para revision humana.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 63 preguntas de test, con tres semillas de muestreo y media de las generaciones repetidas:

| Metrica | Qwen3 base | Calibre |
|---|---:|---:|
| Tasa de formato valido (↑) | 84,1 % | 88,9 % |
| Decision y probabilidad coherentes (↑) | 84,1 % | 87,3 % |
| Precision de la decision (↑) | 45,5 % | 45,5 % |
| Brier score (↓) | 0,3812 | 0,4023 |
| Log loss (↓) | 3,6936 | 3,7923 |
| Expected calibration error (↓) | 0,3533 | 0,3838 |

Notas del autor: el Brier score mide el error cuadratico de la probabilidad predicha (menor es mejor); un pronostico constante del 50 % obtiene 0,25 en este conjunto binario. Las probabilidades ausentes se puntuan como 0,5 y las decisiones boxed ausentes como incorrectas. El conjunto de test es pequeno, experimentos exploratorios previos ya lo usaron y los resultados historicos pueden estar presentes en el pretraining del modelo base. La evaluacion no establece ventaja sobre los precios de mercado ni una estrategia de trading rentable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador LoRA sobre Qwen3-4B-Instruct-2507, los requisitos son los del modelo base (~8-9 GB en fp16/bf16, ~2,5-3 GB en cuantizacion de 4 bits, estimacion orientativa no publicada en la informacion proporcionada).
- GPU recomendadas: el autor ejecuta la evaluacion en una H200; no se documentan otras GPU.
- Cabe en GPU consumer: no disponible en la informacion proporcionada (dependera del modelo base y de la cuantizacion elegida).
- Opciones de despliegue: el adaptador se carga con la libreria `peft` sobre el modelo base; el script de evaluacion usa `huggingface_hub.snapshot_download` y ejecucion en Python. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entorno de reproduccion: imagen publica Halo Hopper 1.3.0 sobre una H200, con `--batch-size 8`, tres semillas y salida en `/tmp/calibre-eval`.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. La unica comparacion documentada es frente a su propio modelo base, `Qwen/Qwen3-4B-Instruct-2507`:

| Modelo | Parametros | Contexto | Precision decision | Brier score | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | 45,5 % | 0,3812 | no disponible | Hugging Face |
| calibre-qwen3-4b-forecast-lora | adaptador LoRA rango 32 sobre 4B | no disponible | 45,5 % | 0,4023 | no disponible | Hugging Face |

## Limitaciones y advertencias

- El propio autor declara que el adaptador **no mejora la precision del forecasting ni la calidad de las probabilidades**; el Brier score, el log loss y el expected calibration error empeoran respecto al modelo base.
- El conjunto de test es pequeno (63 preguntas), experimentos exploratorios previos ya lo usaron y los resultados historicos pueden estar en el pretraining del modelo base, lo que invalida conclusiones fuertes.
- La evaluacion no demuestra ventaja sobre los precios de mercado ni una estrategia de trading rentable; se requiere test con eventos nuevos.
- El adaptador no recupera evidencia en vivo ni verifica hechos; la salida debe comprobarse de forma independiente.
- Riesgo de alucinacion: no documentado explicitamente, pero el modelo base es un LLM generativo y el adaptador no incorpora mecanismos de verificacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponibles; dependen del modelo base.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial; debe consultarse la licencia del modelo base Qwen3-4B-Instruct-2507 y del repositorio del adaptador.
- El adaptador es un artefacto de investigacion de una competicion; no hay evidencia de robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maheshbob/calibre-qwen3-4b-forecast-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/maheshbob/calibre-forecasting-data
- Informe del proyecto (Space): https://huggingface.co/spaces/maheshbob/calibre-forecasting
- Codigo y resultados (GitHub): https://github.com/MaheshMannava/halo/tree/work/competition/calibre
- Submission (GitHub): https://github.com/MaheshMannava/halo/blob/work/competition/SUBMISSION.md
- Actividad del autor: https://huggingface.co/maheshbob/activity/all
- Spaces del autor: https://huggingface.co/maheshbob/spaces
