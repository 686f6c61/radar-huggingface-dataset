# Gnasherrr/DeepSeek-V4.1-Flash-1017-RE

## Resumen

DeepSeek-V4.1-Flash-1017-RE (conocido como `1017-RE`) es un paquete de adaptadores LoRA post-entrenados para el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`, orientado a tareas de ingeniería inversa agéntica, análisis de binarios y protocolos, y trabajo de sistemas. Lo publica el usuario `Gnasherrr` en Hugging Face y se sirve con vLLM sobre una única noda de `8× NVIDIA CMP 170HX` (sm_80, 64 GB de HBM2e por tarjeta), con un presupuesto de cuantización efectivo de 3,19 bpw.

El modelo añade adaptadores LoRA de rango 64 sobre las capas de atención y expertos compartidos L24–39 (125,57 M de parámetros, unos 480 MB) que se pliegan directamente sobre los pesos BF16 al arrancar. Esta operación no añade latencia ni VRAM en tiempo de ejecución respecto al modelo base sin modificar (`Stock 1017`), lo que permite desplegarlo en el modo que el autor denomina Zero-Overhead Single-Pass (T=1) con 131.072 tokens de contexto y decodificación especulativa MTP.

Su relevancia actual radica en los resultados de la evaluación que acompaña al proyecto: supera al modelo base en las 6 pruebas de agentes publicadas y alcanza 47/52 (90,4 %) en el conjunto Cusp-52, empatando con modelos frontera cerrados como Claude Opus 5.5 o Gemini 4 Hydrogen. Los adaptadores se distribuyen con licencia MIT y el repositorio ocupa 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion y expertos compartidos; adaptador LoRA rank-64 sobre capas L24-39 del modelo base |
| Parametros totales | 125,57 M parametros de adaptador (el modelo base no desglosa su conteo en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (modo T=1) |
| Tipos de cuantizacion | MXFP4 nativo (4,25 bpw), FITQ 1.0 SyAv (3,00 bpw), FP8 y BF16 para atencion y expertos compartidos; bpw efectivo 3,19 |
| Idiomas soportados | en, code |
| Licencia | MIT |
| Formato de pesos | safetensors / adaptadores LoRA; despliegue con vLLM |
| Tamano del repositorio | 0,9 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Biblioteca de despliegue | vLLM |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `deepseek-ai/DeepSeek-V4.1-Flash-1017` y añade un conjunto de adaptadores LoRA de rango 64 sobre las capas 24 a 39 (atención y expertos compartidos), con dos componentes identificados como `core_p0` y `coda`. El total de parámetros entrenados asciende a 125,57 M y los pesos del adaptador suman 480 MB. En modo Zero-Overhead Single-Pass los adaptadores se fusionan con los pesos BF16 del modelo base al iniciar el servidor, de modo que la inferencia en producción no carga latencia ni memoria adicional sobre `Stock 1017`.

El entrenamiento combina SFT con un procedimiento que el autor denomina Step-RPO (recipe publicada en el repositorio `repeaterdroid/dsv41-flash-re`). La cuantización se organiza en la configuración `hyb6mx-34t3`: 6 capas en MXFP4 nativo a 4,25 bpw y 34 capas en FITQ 1.0 SyAv a 3,00 bpw, con atención y expertos compartidos en FP8/BF16 exactos y un sistema de memoria Engram sobre SSD de 188,8 GiB. El despliegue emplea decodificación especulativa MTP DSpark de 3 capas, Automatic Prefix Caching y paralelismo de pipeline PP=20,20.

Según la model card, el autor verificó que no había solapamiento entre las tareas de los benchmarks y los conjuntos de entrenamiento en los 17 conjuntos evaluados, y que las ejecuciones se completaron sin errores de API ni del arnés de evaluación.

## Capacidades

- Generación de texto en inglés y código fuente.
- Ingeniería inversa agéntica: análisis de binarios, protocolos y componentes cerrados en escenarios multi-paso.
- Razonamiento matemático (AIME 2025) y científico (GPQA Diamond).
- Programación y generación de código, incluyendo entornos interactivos de ejecución de tests.
- Uso de herramientas y agentes con arnés de evaluación tipo `agy`, con trazabilidad multi-paso.
- Operación en ventanas de contexto largas: 131.072 tokens con rendimiento del 100 % según la evaluación RULER 128K.
- Decodificación especulativa MTP DSpark con 3 capas para acelerar la generación.
- Monotonía en el escalado de esfuerzo (effort-scaling) sin fugas detectadas.
- Formato de salida controlado verificado con IFEval (89,65 % estricto).
- Capacidad de análisis de shaders y código de consola (Console-Shader-Bench).

## Casos de uso

- Análisis forense y auditoría de binarios: el adaptador está entrenado específicamente para ingeniería inversa agéntica y ha obtenido 29/32 en Cusp-52 RE-32, por lo que es adecuado para tareas de reconstrucción de protocolos y flujos de ejecución donde el modelo necesita razonar sobre artefactos opacos.
- Revisión de código en pipelines de CI/CD: la ejecución interactiva de tests en BigCodeBench (8/8) sugiere que puede cerrar el bucle con un arnés de pruebas real, lo que permite integrarlo en etapas de pre-merge o generación automatizada de parches.
- Asistencia de operaciones sobre terminal: Terminal-Bench 2.0 con 60/89 y el menor número de timeouts (14) lo hacen apto para agentes que ejecutan comandos y depuran fallos sobre sistemas Unix.
- Investigación matemática asistida: AIME 2025 al 100 % (90/90) permite usarlo como componente de resolución de problemas en pipelines de investigación o generación de datasets de razonamiento.
- Evaluación de shaders y código gráfico de bajo nivel: Console-Shader-Bench con 18/30 en modo zero-shot y mejora particular en hardware GCN 1/2/4 (de 2/12 a 8/12) lo orienta a tareas de análisis y reescritura de shaders.
- Automatización de tareas de sistemas con contexto largo: con 131.072 tokens de ventana y RULER 128K al 100 %, puede procesar trazas extensas, logs o repositorios grandes en una sola pasada.
- Despliegue en hardware no estándar: la cuantización de 3,19 bpw y la pila de vLLM para `8× CMP 170HX` permiten servir el modelo en nodos con HBM2e usada o tarjetas de datacenter antiguas a 200 W por tarjeta.
- Generación verificable de código con benchmark de alto nivel: IFEval en el entorno del 90 % y GPQA Diamond en 91,4 % permiten usarlo en cadenas de evaluación de calidad.

## Benchmarks y rendimiento

Los resultados publicados por el autor se han obtenido con arneses idénticos (`agy`) y 0 errores de API o del arnés. Se comparan con modelos frontera cerrados de forma directa y con el modelo base `Stock 1017`.
| Benchmark | 1017-RE | Stock 1017 | Referencia frontera |
|---|---:|---:|---:|
| Cusp-52 (52 tareas) | 47/52 (90,4 %) | 45/52 | Gemini 4 Carbon (High) 49/52; Claude Opus 5.5 y Gemini 4 Hydrogen 47/52 |
| Cusp-52 RE-32 | 29/32 (90,6 %) | 26/32 (81,2 %) | Claude Opus 5.5 29/32; Gemini 4 Hydrogen 29/32 |
| Frontier-RE-Agent-Bench v0.4 | 58/120 (48,3 %) | 50/120 | no disponible |
| Extremo (Extreme) v0.4 | 14/60 (23,3 %) | no disponible | no disponible |
| Console-Shader-Bench | 18/30 (60,0 %) | 11/30 | Gemini 4 Helium (High) 16/30 |
| v0.3 agy_unified_120 | 78/120 (65,0 %) | 75/120 | 1214 MXFP4 77/120 |
| Terminal-Bench 2.0 | 60/89 (67,4 %) | 59/89 | 1214 MXFP4 57/89 |
| AIME 2025 | 90/90 (100 %) | igual | no disponible |
| LiveCodeBench v6 Full | 158/175 (90,3 %) | empate | no disponible |
| LiveCodeBench v6 all33 | 92/99 (92,9 %) | empate | no disponible |
| GPQA Diamond | 181/198 (91,4 %) | no disponible | no disponible |
| IFEval | 89,65 % estricto / 92,24 % laxo | no disponible | no disponible |
| RULER 128K | 24/24 (100 %) | no disponible | no disponible |
| BigCodeBench-Hard (single-shot) | -6,1 pp vs base (p=0,049) | referencia | no disponible |
| Effort-scaling monotonicity | 0 fugas | no disponible | no disponible |

Además, en Frontier-RE-Agent-Bench v0.4 el modelo mejora al base en 6,7 pp (58/120 frente a 50/120) con una relación de victorias 13 a 5. Mejora en Console-Shader-Bench 23,3 pp sobre el base y cuadruplica el resultado del base en hardware GCN 1/2/4 (de 2/12 a 8/12).

## Requisitos de hardware

- Nodo de referencia: `8× NVIDIA CMP 170HX` con `sm_80` y 64 GB de HBM2e por tarjeta, a 200 W por tarjeta.
- Configuración de cuantización: 3,19 bpw efectivos (`hyb6mx-34t3`), con 6 capas en MXFP4 a 4,25 bpw y 34 capas en FITQ 1.0 SyAv a 3,00 bpw, más atención y expertos compartidos en FP8/BF16.
- Memoria de almacenamiento adicional: sistema Engram en SSD de 188,8 GiB.
- Paralelismo: pipeline paralelo PP=20,20 y Automatic Prefix Caching activado.
- VRAM estimada para inferencia: el autor no publica el consumo exacto de VRAM en la model card, pero el nodo completo dispone de 512 GB de HBM2e agregada; el contenedor requiere el conjunto de tarjetas `sm_80` compatibles.
- GPU recomendadas: `CMP 170HX` es la plataforma validada. No se publican resultados en A100, H100, RTX 4090 ni en GPUs de consumo.
- Despliegue: vLLM como librería principal; el repositorio `repeaterdroid/dsv41-cmp170hx-serving` (v1.0.0) contiene la pila de servicio.
- Throughput medido en modo T=1 con decodificación especulativa DSpark (3 capas): 257,5 tok/s con concurrencia 1, 617,9 tok/s con concurrencia 4 y 874,1 tok/s con concurrencia 8, a 200 W por tarjeta.
- Latencia: no disponible de forma desglosada en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cusp-52 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-RE | 125,57 M (adaptador) | 131.072 | 47/52 (90,4 %) | MIT | Hugging Face (repo 0,9 GB) |
| DeepSeek-V4.1-Flash-1017 (Stock) | no disponible en la ficha | 131.072 en modo T=1 | 45/52 (86,5 %) | según el modelo base | modelo base de DeepSeek |
| Gemini 4 Carbon (High) | cerrado | no disponible | 49/52 (94,2 %) | propietaria | API de terceros |
| Claude Opus 5.5 (High) | cerrado | no disponible | 47/52 (90,4 %) | propietaria | API de terceros |
| 1214 MXFP4 | no disponible | no disponible | 40/52 (76,9 %) en v0.3 | no disponible | no disponible |

En el conjunto Cusp-52 los tres modelos cerrados de referencia (Gemini 4 Carbon, Claude Opus 5.5, Gemini 4 Hydrogen) quedan por encima, empatados o en el entorno de 1017-RE, lo que sitúa al adaptador en el rango de rendimiento de modelos frontera en tareas de ingeniería inversa agéntica, aunque el comparativo solo se ha realizado con la versión cuantizada a 3,19 bpw.

## Limitaciones y advertencias

- El modelo solo cubre inglés y código; no anuncia soporte multilingüe amplio. Cualquier uso fuera de `en` o código debe considerarse no avalado por la evaluación publicada.
- El paquete es un adaptador LoRA, no un modelo independiente: requiere `deepseek-ai/DeepSeek-V4.1-Flash-1017` y vLLM para funcionar. No se han publicado pesos en GGUF ni instrucciones para llama.cpp u Ollama.
- Los resultados de rendimiento se han medido en un nodo concreto de `8× CMP 170HX` a 200 W por tarjeta; no se han publicado cifras en A100, H100 o GPUs de consumo, por lo que la traslación a otras plataformas no está verificada.
- La evaluación se ha realizado con el arnés `agy` del autor; el arnés no es un estándar externo, de modo que las comparaciones con modelos cerrados deben interpretarse con cautela.
- Existe un retroceso medido de -6,1 pp en BigCodeBench-Hard en modalidad single-shot (p=0,049), que desaparece cuando la prueba es interactiva (8/8).
- No se documentan sesgos concretos, tasas de alucinación ni evaluaciones de seguridad en la information disponible.
- La licencia MIT del adaptador no sustituye las condiciones del modelo base, que deben verificarse en el repositorio de `deepseek-ai/DeepSeek-V4.1-Flash-1017`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria de terceros.
- El modelo está orientado a tareas de ingeniería inversa y análisis de sistemas; su uso en producción debe contemplar controles de contenido y trazabilidad propios.

## Enlaces

- Hugging Face: https://huggingface.co/Gnasherrr/DeepSeek-V4.1-Flash-1017-RE
- Repositorio SFT + Step-RPO y evaluación de 17 conjuntos: https://github.com/repeaterdroid/dsv41-flash-re (release `v1.0-1017-re`)
- Pila de servicio vLLM para `8× CMP 170HX` (sm_80): https://github.com/repeaterdroid/dsv41-cmp170hx-serving (release `v1.0.0`)
- Benchmark Frontier-RE-Agent: https://github.com/repeaterdroid/frontier-re-agent-bench (release `v0.4`)
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
