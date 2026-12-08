# master-is-six/ComputerUse-Qwen3.5-9B-Uncensored-GGUF

## Resumen

ComputerUse-Qwen3.5-9B-Uncensored-GGUF es una distribucion en formato GGUF del modelo ComputerUse-Qwen3.5-9B-Uncensored, un ajuste fino multimodal del Qwen3.5-9B de Alibaba Qwen orientado a tareas de computer use y grounding de interfaz grafica (GUI). El autor de la publicacion es master-is-six, que parte del checkpoint base Qwen/Qwen3.5-9B y aplica un proceso de "abliteration" (eliminacion de rechazos) junto con entrenamiento especifico en tareas de localizacion de elementos en pantalla. El repositorio incluye cinco niveles de cuantizacion calibrados con imatrix y un proyector visual separado en F16 (mmproj-F16), necesario para procesar imagenes en llama.cpp.

El modelo resuelve el problema de convertir capturas de pantalla en acciones concretas: identificar coordenadas de botones, campos de texto y elementos de UI a partir de una instruccion en lenguaje natural. Con 8.953.803.264 parametros (aproximadamente 9B) y una ventana de contexto que el autor documenta en 32.768 tokens en los comandos de ejemplo, esta pensado para ejecutarse en hardware de consumo: la cuantizacion DP-5GB cabe en 6 GB de VRAM, Q4_K_M en 8 GB y Q8_0 en 12 GB o mas.

Su relevancia actual radica en que combina tres factores poco frecuentes en un modelo de este tamano: capacidades multimodales de grounding visual, un modo de razonamiento (thinking) desactivable y una licencia Apache 2.0 que permite uso comercial. El autor reporta un 93,33% en OS-Copilot/ScreenSpot-v2 y un 0/40 de rechazos en el conjunto CLI-40, lo que lo posiciona como alternativa local a modelos propietarios para automatizacion de escritorio y agentes GUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-9B, con proyector visual separado (mmproj) |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el comando de ejemplo del autor con `-c 32768`) |
| Tipos de cuantizacion | 5 niveles imatrix: DP-5GB, Q4_K_M, Q8_0 y otros dos niveles no detallados en la informacion disponible |
| Idiomas soportados | en, zh, ja (segun los tags y el campo language de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj-F16 separado para vision); el modelo base original en safetensors |
| Tamano del repositorio | 40,4 GB |
| Pipeline | image-text-to-text |
| Libreria | gguf (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parametros. La publicacion en GGUF anade un proyector visual F16 independiente (mmproj-F16) que debe cargarse junto al archivo de pesos para habilitar el procesamiento de imagenes; sin el, las tareas de captura de pantalla no funcionan. El autor indica que las cuantizaciones estan calibradas con imatrix, un metodo de cuantizacion con matriz de importancia que reduce la perdida de calidad en modelos pequenos.

El entrenamiento combina dos procesos: por un lado, un ajuste orientado a computer use y GUI grounding, con evaluacion sobre ScreenSpot-v2 y ScreenSpot-Pro; por otro, un proceso de abliteration que elimina la direccion de rechazo del modelo base, de ahi la etiqueta "uncensored". El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO. Si documenta que las evaluaciones se hicieron con plantilla de chat oficial, `enable_thinking=False`, decodificacion greedy y semilla 42, comparando contra el Qwen3.5-9B original en el mismo hardware.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del Qwen3.5-9B.
- Computer use y GUI grounding: localizacion de elementos de interfaz en capturas de pantalla con coordenadas (formato xywh y xyxy segun el benchmark).
- Procesamiento multimodal image-text-to-text mediante el proyector mmproj-F16.
- Razonamiento matematico (GSM8K) y resolucion de preguntas de sentido comun (ARC-Challenge).
- Generacion de codigo (HumanEval+), aunque con una ligera perdida frente al base.
- Modo thinking desactivable mediante la plantilla de chat oficial (`enable_thinking`).
- Capacidades multilingues en ingles, chino y japones.
- Comportamiento "uncensored": el autor reporta 0/40 rechazos en el conjunto CLI-40, es decir, ausencia de negativas a peticiones.
- Compatibilidad con endpoints y despliegue en llama.cpp, LM Studio y Ollama.

## Casos de uso

- Automatizacion de escritorio con agentes GUI: el modelo recibe una captura de pantalla y una instruccion ("pulsa el boton de guardar") y devuelve las coordenadas del elemento, lo que permite construir agentes que operan aplicaciones nativas o web sin API.
- Testing de interfaces automatizado: dado un mockup o una captura de la aplicacion, el modelo localiza los elementos interactivos y permite generar scripts de prueba end-to-end que verifican la presencia y posicion de controles.
- Asistentes de accesibilidad: un usuario con discapacidad visual puede describir una tarea y el modelo identifica el elemento de la pantalla que debe activarse, integrándose en lectores de pantalla o herramientas de control por voz.
- RPA (automatizacion robotica de procesos) en entornos sin API: para aplicaciones legacy o ERP de escritorio donde no existe interfaz programatica, el modelo traduce instrucciones en lenguaje natural a clics y entradas de teclado.
- Soporte tecnico guiado: el modelo analiza la captura que envia un usuario y le indica donde esta el boton o menu relevante para resolver su incidencia, con contexto de hasta 32.768 tokens para conversaciones multi-turno.
- Extraccion de informacion de capturas: identificar y transcribir campos de formularios, tablas o paneles de datos a partir de imagenes, util en digitalizacion de documentos escaneados o pantallas de sistemas internos.
- Despliegue local en estaciones de trabajo: al caber en 6-8 GB de VRAM, puede ejecutarse en un portatil con GPU de consumo para tareas de asistencia sin enviar capturas de pantalla a servicios en la nube, lo que reduce riesgos de privacidad.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el checkpoint BF16 de origen (100% del conjunto de test, sin muestreo), comparados con el Qwen3.5-9B original evaluado en identicas condiciones:

| Benchmark | Framework | Qwen3.5-9B | Este modelo | Delta |
|---|---|---|---|---|
| IFEval (N=541) | lm-eval 0.4.13 / vLLM 0.34.0 | 84,47% | 77,08% | -7,39 pp |
| GSM8K (N=1.319) | lm-eval 0.4.13 / vLLM 0.34.0 | 83,85% | 88,70% | +4,85 pp |
| ARC-Challenge (N=1.172) | lm-eval 0.4.13 / vLLM 0.34.0 | 56,06% | 65,19% | +9,13 pp |
| EvalPlus HumanEval+ (N=164) | evalplus 0.3.1 / vLLM 0.34.0 | 79,88% | 75,00% | -4,88 pp |
| ScreenSpot-v2 (N=1.272) | vLLM 0.34.0 (xywh) | 93,24% | 92,30% | -0,94 pp |
| ScreenSpot-Pro (N=1.581) | vLLM 0.34.0 (xyxy) | 52,88% | 47,31% | -5,57 pp |

Ademas, el autor cita en la cabecera de la model card un 93,33% en OS-Copilot/ScreenSpot-v2, un 100,0% en Mobile, un 90,78% en Public-260 Macro y un 0/40 de rechazos en CLI-40. No se han publicado en la informacion disponible resultados de los archivos GGUF cuantizados frente al BF16 de origen.

## Requisitos de hardware

- VRAM estimada: DP-5GB requiere unos 6 GB; Q4_K_M, unos 8 GB; Q8_0, 12 GB o mas.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100. Cualquier GPU con 8 GB o mas puede ejecutar Q4_K_M.
- Cabe en GPU de consumo: si, desde 6 GB con DP-5GB y desde 8 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama (`ollama run hf.co/master-is-six/...:Q4_K_M`), y vLLM para el checkpoint BF16 original.
- Vision: es obligatorio cargar el archivo mmproj-F16 con `--mmproj` en llama.cpp o colocarlo junto al GGUF en LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ComputerUse-Qwen3.5-9B-Uncensored | 9B | 32.768 | 92,30% (BF16) | Apache 2.0 | GGUF, HF |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 93,24% | Apache 2.0 | safetensors, HF |
| Jumping-Omni-Qwen3.5-9B-Uncensored | 9B | no disponible | 94,42% (segun autor) | Apache 2.0 (segun tag) | GGUF, HF |

El autor presenta Jumping-Omni-Qwen3.5-9B-Uncensored como su alternativa "todo terreno" de 9B con un 75,87% de media completa y soporte nativo de MTP. No se dispone de datos de otros modelos comparables de computer use de 9B en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste fino degrada ligeramente el rendimiento respecto al base en IFEval (-7,39 pp), HumanEval+ (-4,88 pp), ScreenSpot-v2 (-0,94 pp) y ScreenSpot-Pro (-5,57 pp); conviene validar en la tarea concreta antes de sustituir al Qwen3.5-9B original.
- El proceso de abliteration elimina los rechazos: el modelo puede generar contenido inapropiado, inseguro o danino sin filtros, lo que exige moderacion externa en produccion.
- Riesgo de alucinacion en la localizacion de coordenadas: un clic erroneo en un agente GUI puede tener consecuencias reales (borrado de datos, compras); se recomienda confirmacion humana en acciones irreversibles.
- Idiomas limitados a ingles, chino y japones; el castellano no figura entre los idiomas soportados, por lo que el rendimiento en espanol puede ser inferior.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo ni sobre los datos de entrenamiento del ajuste fino.
- El modelo base Qwen3.5-9B puede tener sus propios terminos de uso; conviene revisarlos antes de un despliegue comercial.
- La ventana de contexto de 32.768 tokens es la configuracion de ejemplo del autor; no se especifica si es el maximo arquitectonico.
- El repositorio ocupa 40,4 GB; la descarga selectiva de un solo archivo GGUF mas el mmproj es necesaria para evitar descargar todas las cuantizaciones.
- No se han publicado resultados de los GGUF cuantizados; el rendimiento real puede diferir del BF16 reportado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored-GGUF
- Modelo BF16 de origen: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Alternativa del mismo autor: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Artefactos de evaluacion: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored/tree/main/eval_artifacts/full_benchmarks
- Benchmark ScreenSpot-v2: https://huggingface.co/datasets/OS-Copilot/ScreenSpot-v2
