# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-E-1ep

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Point-E-1ep es un modelo de vision-lenguaje especializado en robótica, desarrollado por el usuario de Hugging Face jungwook2358 mediante ajuste supervisado (SFT) sobre Qwen/Qwen3.5-4B. Su función es predecir escalares espaciales (coordenadas y valores numéricos) que completan llamadas a herramientas en Python para el control de robots manipuladores, trabajando conjuntamente con un modelo hermano ("Code-E-1ep") que genera el esqueleto de código.

El modelo se entrenó sobre un corpus de 1.717 pares de tarea y semilla procedentes de la colección LIBERO, con 11.268 ejemplos por época y 353 actualizaciones de optimizador en una sola época. El encoder de visión y el merger quedaron congelados durante el entrenamiento, manteniendo la capacidad de percepción visual heredada del modelo base mientras se especializaba la cabeza de predicción numérica.

Es relevante porque propone una arquitectura de inferencia en dos etapas (planificación semántica con etiquetas `<PLAN>`/`<SEM>` y resolución numérica de slots) para generar acciones robóticas válidas directamente como código Python, un enfoque que combina razonamiento lingüístico y control de bajo nivel sin necesidad de un planificador separado. El repositorio contiene pesos finales en BF16 con un tamaño de 9,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 con encoder de visión y merger (congelados durante el ajuste) |
| Parametros totales | 4.539.265.536 (aproximadamente 4,54 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El repositorio distribuye pesos BF16; no se especifican cuantizaciones oficiales. Compatible con cuantización estándar de transformers (INT8, INT4 mediante bitsandbytes o GPTQ/AWQ no anunciadas) |
| Idiomas soportados | No disponible (la model card no enumera idiomas; las instrucciones de rol están en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16), con procesador incluido en el repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, una arquitectura transformer multimodal con encoder de visión que procesa entradas de tipo image-text-to-text. Durante el SFT se mantuvieron congelados tanto el encoder de visión como el merger, de modo que el ajuste se concentró en la capa de lenguaje y la capacidad de mapear observaciones visuales y texto estructurado a valores numéricos.

El entrenamiento se realizó por supervisión sobre 1.717 pares de tarea y semilla de LIBERO, generando 11.268 ejemplos por época con un batch global de 32 (incluyendo un batch final parcial). Se ejecutó una única época que completó 353 actualizaciones de optimizador. La innovación central es el protocolo de decodificación en dos fases: el modelo recibe una llamada a herramienta enmascarada con etiquetas semánticas `<PLAN>action|target|strategy</PLAN>` y `<SEM>role|reference|constraint</SEM>`, resuelve referencias usando observaciones y acciones previas, y luego, dado un prefijo de Python que contiene los valores ya generados sin etiquetas, emite el siguiente escalar espacial seguido del token `<NUM>`. No se reporta uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de acciones robóticas como código Python: predice escalares espaciales que sustituyen slots en un prefijo de código, en el orden correcto.
- Comprensión de instrucciones estructuradas con etiquetas semánticas `<PLAN>` y `<SEM>`, resolviendo referencias a partir de observaciones y acciones previas.
- Razonamiento multi-paso restringido: cada paso del bucle resuelve un slot numérico condicionado a los valores ya generados.
- Percepción visual entrada de imagen y texto (pipeline image-text-to-text), heredada del modelo base Qwen3.5-4B.
- Manejo de restricciones laterales y verticales separadas en el plan de la tarea.
- Interpretación de los valores ausentes marcados con signo de interrogación como no especificados.
- Capacidad de razonamiento lingüístico general y código heredada del modelo base (no evaluada de forma específica en la model card).
- No se documenta soporte explícito de tool calling, agentes generales, audio ni modo "thinking" en la información disponible.

## Casos de uso

- Control de robots manipuladores en entornos simulados: el modelo se integra en un bucle donde el modelo hermano "Code-E-1ep" genera el esqueleto Python y este modelo rellena cada escalar espacial con `<NUM>`; las acciones resultantes se validan en un simulador antes de ejecutar en hardware.
- Investigación en aprendizaje robotico con LIBERO: permite entrenar y evaluar políticas de manipulación que operan sobre tareas y semillas de la colección LIBERO, reproduciendo el corpus de 1.717 pares.
- Generación de planes con restricciones separadas: útil en tareas donde la estrategia lateral (por ejemplo, aproximación) y la vertical (por ejemplo, agarre) se definen de forma independiente y deben traducirse a coordenadas.
- Resolución de referencias visuales: al recibir observaciones y acciones previas, el modelo puede asignar coordenadas a objetos citados en `<SEM>`, facilitando la reutilización de referencias en tareas largas.
- Evaluación de protocolos de decodificación: sirve como referencia para investigar la interacción entre lenguaje natural estructurado y predicción numérica en sistemas de control.
- Preprocesado en pipelines de robótica: puede actuar como módulo de traducción de instrucciones semánticas a parámetros numéricos consumibles por scripts de simulación Python.
- Validación antes de hardware: la generación de código Python editable permite revisar y ejecutar en el simulador sin requerir acceso directo al robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta métricas numéricas de eval (MMLU, HumanEval, GSM8K, tasas de éxito en LIBERO, etc.).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9-10 GB solo para pesos (4,54 mil millones de parámetros a 2 bytes por parámetro más activaciones y KV cache), coherente con un repositorio de 9,1 GB.
- En cuantización INT8: aproximadamente 5 GB de pesos; en INT4 (bitsandbytes) alrededor de 3 GB, con margen para activaciones y contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumo, RTX 4090 (24 GB) permite BF16 con contexto moderado y holgura en INT8/INT4, y RTX 3090 24 GB en cuantización. Cabe en GPUs consumer de 8-12 GB solo con cuantización agresiva (INT4) y contexto reducido, no garantizado en la información disponible.
- Opciones de despliegue: transformers (librería oficial del repositorio); vLLM y TGI son compatibles en principio por ser un modelo transformer estándar de Qwen, aunque no se documentan configuraciones oficiales; llama.cpp y Ollama requieren conversión a GGUF no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Point-E-1ep | 4,54 mil millones | No disponible | Predicción numérica espacial en robótica sobre Qwen3.5-4B | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B | Aproximadamente 4 mil millones (modelo base) | No disponible en esta ficha | Vision-lenguaje general | Licencia Qwen (no disponible en detalle) | Hugging Face |
| jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-E-1ep | No disponible | No disponible | Generación del esqueleto de código complementario | No disponible | Hugging Face |

Alternativas específicas de modelos robóticos del mismo tamaño no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un dominio muy estrecho (LIBERO y tareas robóticas concretas); el rendimiento fuera de ese dominio no está caracterizado.
- La model card advierte de que el corpus incluye 66 episodios con índices de estado inicial 25 o 26, lo que puede sesgar las comparaciones hacia esas tareas y entornos.
- Riesgo de alucinación: los escalares espaciales generados pueden ser incoherentes con la escena si las observaciones no se interpretan correctamente; la validación en simulador es obligatoria antes de cualquier uso en hardware.
- Requiere emparejarse con el modelo "Code-E-1ep" y una instrucción de rol concreta; fuera de ese protocolo (incluyendo etiquetas `<PLAN>` y `<SEM>`) el rendimiento no está garantizado.
- Los idiomas soportados no están documentados; las instrucciones de rol están en inglés y las métricas multilingües están sin datos.
- No se aportan datos de sesgos.
- Restricciones de licencia: Apache-2.0 permite uso comercial siempre que se conserve la licencia y los avisos de atribución, pero debe revisarse también la licencia del modelo base Qwen3.5-4B.
- La model card exige descartar todas las etiquetas semánticas y validar el Python totalmente sustituido antes de ejecutarlo; ejecutar código generado sin validación entraña riesgo de seguridad.
- No hay evidencia de evaluación en hardware real; todo el entrenamiento y evaluación se refiere a simulaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-E-1ep
- Modelo complementario Code-E-1ep: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-E-1ep
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Perfil del autor: https://huggingface.co/jungwook2358
