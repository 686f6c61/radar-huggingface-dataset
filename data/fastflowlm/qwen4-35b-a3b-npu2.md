# FastFlowLM/Qwen4-35B-A3B-NPU2

## Resumen

Qwen4-35B-A3B-NPU2 es una cuantizacion del modelo Qwen4-35B-A3B del equipo Qwen (Alibaba Cloud), empaquetada por FastFlowLM para ejecutarse en la NPU AMD XDNA 2 mediante el runtime `flm`. El modelo base es un transformer hibrido de tipo MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, complementado con una tabla de embeddings n-gram de 10 millones de filas (engram). Esta version emplea el formato propietario `q4nx` de FLM, por lo que no es cargable por otros runtimes como llama.cpp, vLLM u Ollama.

La relevancia de este paquete reside en que demuestra la viabilidad de ejecutar un modelo de 35B con capacidades multimodales (texto e imagen) sobre hardware consumer con NPU integrada, en concreto el AMD Ryzen AI MAX+ PRO 395 (Strix Halo) con 128 GB de memoria unificada. El paquete completo ocupa 45 GB, pero solo se cargan 22,2 GB en memoria, y la tabla n-gram (21,8 GB) se lee desde disco token a token.

La arquitectura combina 40 capas organizadas en 10 grupos, cada uno con 3 capas Gated DeltaNet y 1 capa de atencion dispersa, con 4 flujos de hiperconexion y 256 expertos enrutados (8 activos mas uno compartido). Soporta contexto de 128K tokens, entrada de texto e imagen, tool calling y niveles de esfuerzo de razonamiento configurables por peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con capas Gated DeltaNet y atencion dispersa (40 capas en 10 grupos de 3+1), 4 flujos de hiperconexion |
| Parametros totales | 35B (mas embedding n-gram de 10M filas) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 128K tokens (por defecto) |
| Tipos de cuantizacion | Q4_K (expertos enrutados, 4,5 bits/peso), Q8_0 (atencion, proyecciones Gated DeltaNet, mixers de hiperconexion, experto compartido, lm_head), Q5_K (embedding de tokens), Q8_0 (embedding n-gram), BF16 (indexer, mixer n-gram, normas, vision tower) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `q4nx` (formato propietario de FastFlowLM); tabla n-gram en GGUF Q8_0 |
| Tamano del paquete | 45 GB total; 22,2 GB cargados en memoria (`model.q4nx`) |
| Vision tower | 27 capas, 1152 de ancho, patch merger 2x2, BF16 (1,0 GB) |
| Runtime requerido | FLM >= v1.0.15 |
| Hardware objetivo | NPU AMD XDNA 2 (Ryzen AI MAX+ PRO 395 / Strix Halo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que alterna capas Gated DeltaNet (un tipo de atencion lineal con estado recurrente) con capas de atencion dispersa, organizadas en 10 grupos de 4 capas (3 Gated DeltaNet + 1 atencion dispersa). Incorpora 4 flujos de hiperconexion y una capa MoE con 256 expertos enrutados, de los cuales 8 se activan por token, mas un experto compartido siempre activo. Ademas, el modelo base incluye una cabeza de prediccion multi-token que no forma parte de este paquete cuantizado.

La cuantizacion de FastFlowLM aplica Q4_K unicamente a los expertos enrutados (unos 0,55 GB leidos por token) y Q8_0 al resto de matrices, una eleccion justificada por mediciones de divergencia KL: frente a cuantizar todo con Q4_K (20,4 GB, KLD 0,078) o usar el GGUF UD-Q4_K_M de unsloth (23,7 GB, KLD 0,026), este paquete logra 21,6 GB con KLD 0,033 y un 92,8% de coincidencia en el token superior. Las escalas Q4_K se eligieron con una importance matrix que fusiona la publicada por unsloth con una calculada sobre 67 x 4096 tokens de texto publico de calibracion (`calibration_data_v5_rc`) y WikiText-2. La tabla de embeddings n-gram proviene sin modificar de unsloth/Qwen4-35B-A3B-GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 128K tokens.
- Razonamiento con esfuerzo configurable por peticion: `off`, `low`, `high` (por defecto) o `xhigh`.
- Entrada de imagen y texto, salida de texto (pipeline image-text-to-text); cada celda de 32x32 pixeles equivale a un token de imagen.
- Tool calling / function calling.
- Capacidades de agente y razonamiento multi-paso (segun los tags del modelo: conversational, tool-calling).
- Ejecucion de las multiplicaciones de matrices de prefill y de todo el paso de decodificacion (expertos, proyecciones densas y lm_head) en la NPU.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con Ryzen AI MAX+ PRO 395: el modelo gestiona dialogos multi-turno con hasta 128K tokens de contexto, ejecutandose integramente en la NPU y liberando la CPU y la GPU para otras tareas.
- Analisis de documentos e imagenes en local: con entrada image-text-to-text, permite describir o extraer informacion de capturas, diagramas o documentos escaneados sin enviar datos a la nube; el tiempo hasta el primer token es de 3,1 s a 720p y 13,6 s a 1440p.
- Agentes con tool calling en entornos de desarrollo: el soporte de function calling y de esfuerzo de razonamiento configurable permite orquestar llamadas a APIs o scripts con distintos niveles de profundidad segun la complejidad de la tarea.
- Prototipado de aplicaciones de IA en hardware sin GPU dedicada: al ejecutarse sobre NPU con 22,2 GB cargados, es adecuado para equipos de desarrollo que quieran validar flujos multimodales en portatiles o mini-PC de gama alta.
- Resumen y question answering sobre corpus largos: la ventana de 128K tokens permite procesar informes extensos o transcripciones completas en una sola pasada, con un prefill sostenido de 625-735 tokens/s hasta 32K de contexto.
- Generacion asistida de codigo y matematicas en local: el modelo soporta razonamiento de varios pasos y tool calling, lo que permite integrarlo en editores o scripts de automatizacion que requieran ejecucion de codigo intermedia sin conexion externa.
- Servicio local via `flm serve`: el comando `flm serve qwen4:35b-a3b` expone el modelo como servicio para integrarlo en aplicaciones internas con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de rendimiento publicados son de calidad de cuantizacion y velocidad de inferencia.

Calidad de cuantizacion (frente al modelo BF16, 21 x 2048 tokens de WikiText-2 y UltraChat, KLD menor es mejor):

| Pesos | Tamano (sin tabla n-gram) | KLD media | Mismo token superior | Perplejidad vs BF16 |
|---|---:|---:|---:|---:|
| unsloth UD-Q4_K_M GGUF (expertos Q5_K/Q6_K) | 23,7 GB | 0,026 | 93,8% | +0,08% |
| Este paquete (expertos Q4_K, resto Q8_0, imatrix fusionada) | 21,6 GB | 0,033 | 92,8% | +0,39% |
| Todo Q4_K con imatrix fusionada | 20,4 GB | 0,078 | 88,3% | +1,68% |

Velocidad en AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 128 GB), FLM v1.0.15, modo Performance, media de 3 ejecuciones:

| Contexto | 1K | 2K | 4K | 8K | 16K | 32K |
|---|---:|---:|---:|---:|---:|---:|
| Prefill (tokens/s) | 625 | 735 | 682 | 670 | 658 | 643 |
| Decodificacion (tokens/s) | 15,1 | 15,0 | 14,9 | 14,5 | 14,4 | 14,1 |

En NPU (computo bf16), sobre 1120 posiciones generadas de chat, matematicas e imagenes, la divergencia KL media frente a una ejecucion en CPU con los mismos pesos es de 0,043 y el token superior coincide en el 97,4% de las posiciones. Tiempo hasta el primer token con imagen: 3,1 s a 720p, 6,5 s a 1080p, 13,6 s a 1440p y 43,2 s a 2160p.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria; el hardware de referencia es el AMD Ryzen AI MAX+ PRO 395 (Strix Halo) con 128 GB de memoria unificada.
- Memoria: 22,2 GB cargados en memoria (`model.q4nx`) mas 21,8 GB de tabla n-gram leida desde disco token a token; el paquete completo ocupa 45 GB en disco.
- No es compatible con GPU NVIDIA/AMD convencionales ni con CPU como runtime de destino: el formato `q4nx` solo lo carga FastFlowLM.
- Opciones de despliegue: exclusivamente el runtime `flm` (version >= v1.0.15), mediante `flm run qwen4:35b-a3b` o `flm serve qwen4:35b-a3b`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: prefill de 625-735 tokens/s y decodificacion de 14,1-15,1 tokens/s segun contexto (1K-32K), con modo de energia Performance por defecto.
- No cabe en GPUs consumer convencionales por formato y tamano; el requisito real es un equipo con NPU XDNA 2 y memoria unificada suficiente.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NPU2 (este) | 35B | ~3B | 128K | `q4nx` / FLM en NPU XDNA 2 | Apache 2.0 | Hugging Face (FastFlowLM) |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3B | 128K | safetensors / BF16, multiples runtimes | Apache 2.0 | Hugging Face (Qwen) |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | ~3B | 128K | GGUF / llama.cpp | Apache 2.0 | Hugging Face (unsloth) |

No se dispone de datos de benchmarks de tareas para establecer comparaciones de rendimiento con alternativas de la misma categoria; la comparacion disponible se limita a formato, runtime y calidad de cuantizacion medida por KLD.

## Limitaciones y advertencias

- El formato `q4nx` es propietario de FastFlowLM: los pesos no se pueden cargar en llama.cpp, vLLM, Ollama, TGI ni en otras herramientas estandar, lo que limita la portabilidad.
- Requiere hardware muy especifico (NPU AMD XDNA 2) y FLM >= v1.0.15; no funciona en GPU convencionales ni en CPU como destino.
- La cabeza de prediccion multi-token del modelo base no esta incluida en este paquete, por lo que no se puede aprovechar esa capacidad.
- La cuantizacion introduce una degradacion medible: KLD de 0,033 frente al BF16 y un 7,2% de posiciones donde el token superior difiere; en usos sensibles a la fidelidad exacta conviene validar frente al modelo base.
- La tabla n-gram de 21,8 GB se lee desde disco en cada token, lo que exige almacenamiento rapido y puede afectar la latencia si el disco es lento.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de sesgo o robustez en la informacion disponible.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingue equivalente al del modelo base sin evaluacion adicional.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del runtime FLM y del formato `q4nx` deben verificarse por separado en el repositorio del proyecto.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre su comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-NPU2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio de FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- GGUF e importance matrix de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
