# Lythri/Lythri-Gala-7B

## Resumen

Lythri-Gala-7B es un modelo de lenguaje de la familia Lythri 2.0, desarrollado por Lythri, orientado a conversacion natural, comprension emocional y escritura creativa. Se construye como un fine-tuning de google/gemma-4-E4B y cuenta con 7.463 millones de parametros totales, de los cuales 4.5 mil millones estan activos, lo que indica una arquitectura de mezcla de expertos (MoE) derivada del modelo base. El modelo responde de forma directa, sin fase de razonamiento previa, lo que reduce la latencia en inferencia conversacional.

La propuesta de valor del modelo es combinar inteligencia general y personalidad en un unico modelo local: mejora de forma notable las capacidades generales respecto a su predecesor Lythri-Tada-4B (66.71 en MMLU frente a 55.41; 65.81 en GSM8K frente a 27.45; 49.39 en HumanEval frente a 24.39) y alcanza 57.67 en IFEval, lo que supone una mejora de 18.48 puntos sobre Tada. Ademas, obtiene una puntuacion de 38.1 en el EQ-Bench Slop Score, la mas baja de los modelos comparados en su model card, lo que indica menor dependencia de frases tipicas de IA en escritura creativa.

El modelo esta publicado con licencia Apache 2.0, en formato safetensors y con soporte para transformers. Su orientacion a despliegue on-device y conversacion cotidiana lo hace relevante para aplicaciones de acompanamiento, asistencia personal y generacion creativa que requieran ejecucion local con requisitos moderados de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de google/gemma-4-E4B |
| Parametros totales | 7.463.013.418 |
| Parametros activos | 4.5 mil millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Lythri-Gala-7B se construye sobre google/gemma-4-E4B, un modelo de arquitectura transformer con mezcla de expertos. El modelo resultante declara 7.46 mil millones de parametros totales y 4.5 mil millones de parametros activos por token, lo que sugiere que conserva el enrutamiento disperso del modelo base y anade capacidad mediante fine-tuning. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos figuran como no disponibles.

La innovacion principal declarada es la eliminacion de la fase de razonamiento previa: Gala responde directamente sin etiquetas think, lo que simplifica el pipeline de inferencia y reduce el coste por respuesta en escenarios conversacionales. El entrenamiento se orienta explicitamente a tres ejes: capacidades generales (con mejoras sustanciales en matematicas y codigo), seguimiento de instrucciones (con soporte para system prompts que definen personas, estilos de escritura y reglas de aplicacion) y naturalidad en escritura creativa, medida mediante el EQ-Bench Slop Score.

## Capacidades

- Generacion de texto conversacional multi-turno con respuesta directa, sin fase de razonamiento intermedia.
- Razonamiento general y conocimiento factual, con 66.71 en MMLU y 65.78 en ARC-C.
- Matematicas: 65.81 en GSM8K con coincidencia flexible de respuestas.
- Generacion de codigo: 49.39 en HumanEval.
- Seguimiento de instrucciones: 57.67 en IFEval a nivel de prompt y 40.85 en IFStruct.
- Soporte de system prompts para definir personas, estilos de escritura y reglas especificas de aplicacion.
- Escritura creativa: dialogo expresivo, relatos y guiones, con un Slop Score de 38.1.
- Comprension emocional y soporte emocional, segun las etiquetas declaradas por el autor (emotional-support, companion, emotion).
- Capacidad multimodal de entrada imagen-texto segun la etiqueta image-text-to-text del repositorio; la model card no detalla el alcance de esta capacidad.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Aplicaciones de acompanamiento emocional y soporte conversacional: el modelo esta entrenado especificamente para conversacion natural y comprension emocional, lo que permite mantener dialogos de apoyo con respuestas directas y sin latencia adicional de razonamiento.
- Asistente personal local en dispositivos: con 4.5 mil millones de parametros activos y orientacion on-device, puede desplegarse en equipos de consumo para tareas de conversacion diaria sin depender de servicios en la nube.
- Escritura creativa asistida: generacion de dialogos, relatos y guiones con baja dependencia de frases tipicas de IA (Slop Score de 38.1), adecuado para autores que necesiten borradores con voz propia.
- Definicion de personajes conversacionales: el soporte de system prompts permite configurar personas, estilos de escritura y reglas de aplicacion para bots de personaje o simulaciones de rol.
- Prototipado de chatbots con requisitos de instrucciones estrictas: con 57.67 en IFEval, el modelo sigue formatos y restricciones de prompt de forma fiable en aplicaciones de atencion al cliente o asistentes de formularios.
- Tareas practicas de codigo y matematicas en entornos locales: con 49.39 en HumanEval y 65.81 en GSM8K, puede asistir en scripts, calculos y explicaciones tecnicas dentro de herramientas de desarrollo sin conexion.
- Educacion y tutoria conversacional: su combinacion de conocimiento general (66.71 en MMLU) y dialogo natural permite explicar conceptos y mantener conversaciones pedagogicas multi-turno.

## Benchmarks y rendimiento

| Benchmark | Lythri-Wink-2B | Lythri-Tada-4B | Lythri-Gala-7B |
|---|---|---|---|
| MMLU | 39.32 | 55.41 | 66.71 |
| ARC-C | 41.13 | 56.57 | 65.78 |
| HellaSwag | 58.65 | 74.23 | 78.51 |
| SocialIQA | 45.24 | 51.43 | 46.21 |
| GPQA Diamond | 23.23 | 21.21 | 34.85 |
| GSM8K | 13.04 | 27.45 | 65.81 |
| HumanEval | 7.93 | 24.39 | 49.39 |
| IFEval | 23.48 | 39.19 | 57.67 |
| IFStruct | no disponible | 19.30 | 40.85 |

Datos adicionales de la model card:

| Metrica | Lythri-Gala-7B | Referencia |
|---|---|---|
| IFEval (prompt-level strict) | 57.67 | Gemma-4-E4B-it: 44.4 (evaluacion de OpenBMB); Gemma-4-E2B-it: 31.4 |
| EQ-Bench Slop Score (menor es mejor) | 38.1 | GPT-4o: 47.7; Qwen3-4B: 62.2; DeepSeek-R1: 67.9; Gemma-3-4B: 85.2 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 7.46 mil millones de parametros en precision de 16 bits requiere aproximadamente 15 GB de VRAM solo para los pesos, cantidad que puede reducirse con cuantizacion, aunque el autor no publica cifras oficiales.
- GPU recomendadas: no disponible. Por tamano, cabria esperar ejecucion en GPUs de consumo de gama alta con cuantizacion, y en GPUs de datacenter (A100, H100) en precision completa, pero no hay datos publicados que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada por el autor; la orientacion on-device del modelo sugiere que se diseno pensando en este escenario, pero no se especifican modelos concretos.
- Opciones de despliegue: el repositorio declara compatibilidad con transformers y con endpoints compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | IFEval | Slop Score | Licencia |
|---|---|---|---|---|---|---|
| Lythri-Gala-7B | 7.46B totales / 4.5B activos | no disponible | 66.71 | 57.67 | 38.1 | Apache 2.0 |
| Lythri-Tada-4B | no disponible | no disponible | 55.41 | 39.19 | 39.0 | no disponible |
| Gemma-4-E4B-it | no disponible | no disponible | no disponible | 44.4 | no disponible | no disponible |
| Qwen3-4B | no disponible | no disponible | no disponible | no disponible | 62.2 | no disponible |

La comparativa se limita a los datos publicados en la model card. No se dispone de informacion sobre contexto, licencia ni otros benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de Gemma, puede heredar sesgos del modelo base, pero no hay evaluacion publicada al respecto.
- Riesgo de alucinacion: no se cuantifica. Los resultados en GPQA Diamond (34.85) y MMLU (66.71) indican margen de error en conocimiento especializado y cientifico.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide garantizar un comportamiento fiable en contextos largos o en castellano.
- Restricciones de licencia: la licencia es Apache 2.0, que permite uso comercial, pero el modelo deriva de google/gemma-4-E4B y deben verificarse las condiciones del modelo base y de sus terminos de uso.
- Despliegue en produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad. La ausencia de datos sobre cuantizacion, contexto y tool calling limita la planificacion de un despliegue productivo.
- Capacidad multimodal: la etiqueta image-text-to-text sugiere entrada de imagen, pero la model card no detalla su alcance ni su calidad; no debe asumirse un rendimiento equiparable al de modelos especializados en vision.
- Respuesta sin razonamiento: al no emplear fase de pensamiento, puede ser menos fiable en tareas que requieran deduccion compleja en comparacion con modelos que si la incluyen.

## Enlaces

- Hugging Face: https://huggingface.co/Lythri/Lythri-Gala-7B
- Perfil del autor en Hugging Face: https://huggingface.co/Lythri
- Perfil en ModelScope: https://www.modelscope.cn/profile/Spike8086
- Informe tecnico (Zenodo): https://zenodo.org/records/23179312
- DOI: 10.5281/zenodo.23179311
- Modelo predecesor Lythri-Tada-4B: https://huggingface.co/Lythri/Lythri-Tada-4B
- Evaluacion de OpenBMB (MiniCPM5-2B): https://huggingface.co/openbmb/MiniCPM5-2B
- EQ-Bench Slop Score: https://eqbench.com/slop-score.html
- Modelo base google/gemma-4-E4B: https://huggingface.co/google/gemma-4-E4B
