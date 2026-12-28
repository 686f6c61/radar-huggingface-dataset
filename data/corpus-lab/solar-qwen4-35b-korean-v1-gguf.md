# Corpus-Lab/Solar-Qwen4-35B-Korean-v1-GGUF

## Resumen

Solar-Qwen4-35B-Korean-v1-GGUF es una cuantización Q4_K_M en formato GGUF de un ajuste fino en coreano del modelo Qwen4-35B-A3B, publicado por el laboratorio independiente Corpus-Lab. El objetivo declarado es reducir la mezcla de caracteres CJK y japoneses en las respuestas en coreano, un problema observado en el modelo base cuando genera texto en ese idioma. El ajuste se realizó con datos sintéticos en coreano generados localmente con Upstage Solar-Open2-250B, mediante SFT y DPO.

El modelo mantiene la arquitectura del base (Qwen4-35B-A3B, presumiblemente un transformer con mezcla de expertos, aunque la model card no detalla la arquitectura interna) y se distribuye como pesos GGUF listos para llama.cpp, junto con un arnés de ejecución propio: un lanzador proxy compatible con la API de OpenAI (`qwen4_ko_serve.py`), scripts de arranque para macOS/Linux/Windows, un `Modelfile` para Ollama, ajustes recomendados para LM Studio y un `mmproj` para entrada de imagen. Los metadatos del Hub indican 55.518.065.792 parámetros de pesos completos y un tamaño de repositorio de 33,5 GB.

Es relevante para desarrolladores que despliegan modelos en coreano en local y necesitan mitigar la contaminación lingüística sin depender de un servicio en la nube. El autor advierte explícitamente de que no es un sustituto general del modelo base: reduce la mezcla CJK (de 29,0 % a 7,6 % de respuestas afectadas en su evaluación) a costa de regresiones en código Python y de respuestas más cortas.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivada de Qwen4-35B-A3B (etiqueta `qwen4exp`), con mezcla de expertos según el nombre A3B |
| Parámetros totales | 55.518.065.792 (metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el arnés de referencia lanza llama-server con `-c 32768` |
| Tipos de cuantización | Q4_K_M (única incluida en el repositorio) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Upstage Solar License (`other`), con obligaciones de atribución Apache 2.0 del modelo base Qwen |
| Formato de pesos | GGUF (llama.cpp); incluye `mmproj` en Q8_0 para multimodalidad |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base Qwen4-35B-A3B más allá de las etiquetas `qwen4` y `qwen4exp`, y de la convención A3B que sugiere un transformer con mezcla de expertos. Tampoco se indica el número de tokens de entrenamiento del ajuste ni la composición exacta del conjunto de datos.

El ajuste fino se realizó con datos sintéticos en coreano generados localmente con Upstage Solar-Open2-250B, empleando SFT y DPO (las etiquetas del repositorio incluyen `sft`, `dpo` y `distillation`). El autor describe el proceso como un experimento de reducción de mezcla CJK en coreano y señala que el modelo se entrenó bajo la licencia Upstage Solar License, por lo que el nombre debe empezar por "Solar-" y debe indicarse "Built with Solar". La cuantización Q4_K_M se generó con `llama-quantize` sobre 882 tensores sin imatrix, según el método descrito para el grupo de control.

## Capacidades

- Generación de texto conversacional en coreano e inglés, con mitigación de mezcla de caracteres CJK y japoneses.
- Entrada de imagen y texto: el pipeline declarado es `image-text-to-text` y el repositorio incluye `mmproj-Qwen4-35B-A3B-Korean-Q8_0.gguf`.
- Modo de razonamiento desactivable mediante `enable_thinking: false`, recomendado en los ajustes de LM Studio y en el `Modelfile`.
- Integración con la API compatible con OpenAI a través del lanzador incluido (`qwen4_ko_serve.py`), con autenticación por `QWEN4_API_KEY`/`LLAMA_API_KEY` y protección Slowloris.
- Guarda de posprocesado para caracteres hanja entre paréntesis y texto en idiomas extranjeros, activable o desactivable por perfil.
- No hay información en la model card sobre soporte de tool calling, function calling ni razonamiento multi-paso con agentes.

## Casos de uso

- Atención al cliente en coreano: el arnés incluido expone un endpoint compatible con OpenAI en un único puerto, de modo que se puede conectar directamente a Open WebUI o a un SDK y desplegar un asistente conversacional con la guarda de mezcla CJK activada.
- Redacción de contenido en coreano: el perfil `writing` (temperatura 0,35, top_p 0,90, presence_penalty 0,8, repeat_penalty 1,05) está pensado para generar prosa coreana con menor contaminación de caracteres chinos, y la evaluación del autor reporta una reducción del 100 % al 5,0 % en la métrica de prosa larga.
- Procesamiento de documentos y extracción de texto: el perfil `document` (temperatura 0,0, guarda desactivada) permite ejecutar el modelo en modo determinista para tareas de extracción, aunque el autor recomienda para este caso su modelo v2 (StepD93).
- Evaluación comparativa de calidad lingüística: el repositorio incluye un conjunto de 16 grupos de pruebas propias (`test_guard_and_launcher.py`) que validan la guarda, el proxy y la seguridad, útil como base para integrar pruebas de regresión en un pipeline de CI.
- Investigación sobre contaminación lingüística de modelos multilingües: el autor publica la metodología con un grupo de control Q4_K_M del modelo base y métricas con intervalos de confianza, lo que permite reproducir el experimento en un entorno local con llama.cpp.
- Despliegue local en estaciones de trabajo: al ser un único archivo GGUF de Q4_K_M con scripts de arranque, se puede levantar en una máquina con GPU mediante llama.cpp, Ollama o LM Studio sin infraestructura de servidor.
- Asistencia multimodal básica: la inclusión del `mmproj` permite describir imágenes o responder preguntas sobre ellas en coreano, aunque la model card no detalla el rendimiento en esta modalidad.

## Benchmarks y rendimiento

El autor publica una evaluación propia con n = 1.172, ejecutada con la guarda desactivada y el mismo motor `llama-server` para el modelo y su grupo de control. Las cifras son de conjuntos parciales y no son comparables con los rankings públicos completos.

| Métrica | Qwen4 base Q4_K_M | Solar-Qwen4-Korean-v1 Q4_K_M | Cambio |
|---|---|---|---|
| Mezcla CJK/japonés en 262 respuestas | 76/262 (29,0 %) | 20/262 (7,6 %) | -21,4 pp (p = 1,35e-11) |
| Densidad de caracteres CJK sin hanja entre paréntesis | 37,68 por 10.000 caracteres | 16,79 por 10.000 caracteres | -55,4 % |
| WMT24++ (mezcla CJK) | 30/200 | 13/200 | -56,7 % (p = 3,33e-3) |
| Prosa larga (mezcla CJK) | 20/20 (100 %) | 1/20 (5,0 %) | -95 pp |
| HumanEval Python | 80/80 | 75/80 | -5 casos (p = 0,0625) |
| Longitud de salida LogicKor | 2.291 caracteres | 1.026 caracteres | -55,2 % |
| Longitud de salida en prosa larga | 1.545 caracteres | 850 caracteres | -45,0 % |

No se han publicado resultados de benchmarks en la información disponible para otros conjuntos como KMMLU, HAE-RAE o GSM8K, aunque aparecen mencionados en la configuración de evaluación.

## Requisitos de hardware

- El repositorio ocupa 33,5 GB; el archivo GGUF Q4_K_M necesita aproximadamente esa cantidad de memoria disponible para cargarse.
- No cabe en GPU de consumo con 24 GB de VRAM (RTX 4090) de forma completa; requeriría descarga parcial a RAM o cuantizaciones menores no incluidas en el repositorio.
- Para carga completa se necesitan GPU de 40-80 GB de VRAM, como A100 40/80 GB, H100 o A6000, o bien una configuración con RAM del sistema suficiente para offload.
- Opciones de despliegue documentadas: llama.cpp b12977 o superior (`llama-server`), Ollama mediante el `Modelfile` incluido y LM Studio con el archivo de ajustes recomendado.
- El arnés de referencia lanza `llama-server` con `-ngl 999 -c 32768 -np 4 --jinja -fa on`, lo que indica que el autor espera cargar todas las capas en GPU con una ventana de 32.768 tokens.
- Latencia y throughput estimados: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Solar-Qwen4-35B-Korean-v1-GGUF | 55,5 B (metadatos) | No disponible (32.768 en el arnés) | Upstage Solar License + Apache 2.0 | Ajuste en coreano con reducción de mezcla CJK; regresión en HumanEval |
| Qwen4-35B-A3B (base) | 55,5 B (metadatos) | No disponible | Apache 2.0 | Mejor en Python según el autor; mayor mezcla CJK en coreano |
| Corpus-Lab/Qwen4-35B-A3B-Korean-v2-GGUF (StepD93) | No disponible | No disponible | No disponible | Ajuste previo especializado en extracción de documentos; recomendado por el autor para esa tarea |

## Limitaciones y advertencias

- El autor advierte que el modelo no sustituye al Qwen4 base en todas las tareas: se observa regresión en HumanEval Python (80/80 a 75/80, p = 0,0625).
- Las respuestas son notablemente más cortas que las del base (LogicKor de 2.291 a 1.026 caracteres), lo que puede ser indeseable en tareas que requieren detalle.
- Persiste un 7,6 % de mezcla CJK en las respuestas evaluadas y se detectaron tres casos de repetición errónea de dos caracteres chinos.
- El modelo es experimental y la model card no documenta sesgos conocidos ni tasas de alucinación.
- La licencia Upstage Solar License impone obligaciones de atribución ("Built with Solar", nombre con prefijo "Solar-", distribución de ambas licencias); no se ha verificado aquí si permite uso comercial sin restricciones adicionales.
- El autor declara no estar afiliado ni respaldado por Upstage ni por el equipo de Qwen.
- Los benchmarks son de conjuntos parciales y no deben compararse con los rankings públicos completos.
- No hay información sobre soporte de tool calling ni sobre el rendimiento real en la modalidad de imagen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Corpus-Lab/Solar-Qwen4-35B-Korean-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo v2 de Corpus-Lab: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-GGUF
- Vídeo de comparación: https://huggingface.co/Corpus-Lab/Solar-Qwen4-35B-Korean-v1-GGUF/resolve/main/assets/Solar_Qwen4_vs_v2_4Way_1080p60.mp4
