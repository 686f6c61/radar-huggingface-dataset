# blackboxai-org/BLACKBOX-Guard-4B

## Resumen

BLACKBOX Guard 4B es un modelo de moderación de contenido derivado por fine-tuning de Qwen/Qwen3-4B-Instruct-2507, desarrollado por blackboxai-org. Su función es clasificar peticiones de usuario y respuestas de IA como seguras o inseguras, devolviendo una etiqueta de seguridad y una puntuación de riesgo. Está pensado como filtro ligero para pipelines de aplicaciones conversacionales que necesitan cribar tanto mensajes entrantes como salidas del modelo.

El modelo parte de la arquitectura transformer densa de Qwen3-4B (4.022.468.096 parámetros totales) y se especializa mediante un proceso de dos etapas descrito por el autor: un primer ajuste sobre 73.891 ejemplos en inglés y 60.000 traducciones, y una segunda etapa con un conjunto de replay de 15.000 ejemplos en el que la mitad se sustituye por 7.500 peticiones recién etiquetadas. Los pesos finales resultan de promediar dos ejecuciones independientes.

Su relevancia radica en la relación entre tamaño y rendimiento: según la model card, alcanza 89,62 de F1 en respuestas en inglés y 88,24 de F1 medio en inglés, superando a IBM Granite Guardian 3.1 8B con la mitad de parámetros. Está disponible en Hugging Face con licencia Apache 2.0 heredada de Qwen, aunque el repositorio no declara un campo de licencia propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 (heredada de Qwen, según la model card); campo de licencia del repo: no disponible |
| Formato de pesos | safetensors (tamaño del repo: 8,1 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning supervisado de Qwen3-4B-Instruct-2507, un transformer denso de 4B parámetros. No se documentan cambios arquitectónicos respecto al modelo base: la especialización se produce exclusivamente por ajuste de pesos. La tarea se formula como clasificación de seguridad con salida de etiqueta y puntuación de riesgo, aplicable tanto a peticiones aisladas como a pares petición-respuesta.

El entrenamiento se realizó sobre los splits oficiales de cinco conjuntos: nvidia/Aegis-AI-Content-Safety-Dataset-2.0 y nvidia/Nemotron-Safety-Guard-Dataset-v3 (CC BY 4.0), y PKU-Alignment/BeaverTails, lmsys/toxic-chat y PKU-Alignment/PKU-SafeRLHF (CC BY-NC 4.0). El autor describe un esquema de dos etapas con 73.891 ejemplos en inglés y 60.000 traducciones, seguido de una fase de replay de 15.000 ejemplos con 7.500 peticiones nuevas; el promediado de pesos de dos ejecuciones independientes mejoró el F1 medio en inglés entre 1,35 y 1,18 puntos según la ejecución. No se especifica el número total de tokens de entrenamiento ni si se aplicaron RLHF o DPO.

## Capacidades

- Clasificación de seguridad de peticiones de usuario: devuelve etiqueta de seguridad y puntuación de riesgo para un mensaje entrante.
- Clasificación de respuestas de IA en contexto: evalúa una respuesta junto con la petición original.
- Detección de contenido dañino en conversaciones multi-turno (pipeline conversational).
- Moderación en inglés, con evaluación específica sobre ToxicChat y sobre respuestas generadas.
- Integración con Transformers y con text-generation-inference; el repo declara endpoints_compatible.
- Soporte de ejecución mediante script de ejemplo (`example.py`) con argumentos `--prompt` y `--reply`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Moderación de salidas de un chatbot: el modelo se sitúa entre el LLM generador y el usuario para cribar respuestas antes de mostrarlas, aprovechando su F1 de 89,62 en respuestas en inglés.
- Filtrado de mensajes entrantes en atención al cliente: clasifica peticiones de usuario para derivar casos abusivos o peligrosos a revisión humana, con un F1 de 73,90 en ToxicChat.
- Guardrail en pipelines de generación aumentada: evalúa pares petición-respuesta antes de que el contenido llegue a la aplicación, integrándose vía Transformers o TGI.
- Moderación de comunidades y foros: cribado automático de mensajes en inglés con umbral de riesgo configurable para reducir falsos negativos (el autor reporta un 28,8 % menos de mensajes dañinos no detectados frente al modelo base en ToxicChat).
- Evaluación de seguridad en CI/CD de aplicaciones LLM: ejecución por lotes sobre conjuntos de prompts y respuestas de regresión para detectar degradaciones de seguridad entre versiones.
- Investigación en seguridad de IA: modelo de referencia pequeño y abierto para comparar técnicas de moderación y reproducir resultados de GuardBench.
- Filtro previo de bajo coste: al tener 4B parámetros, puede desplegarse en infraestructura modesta antes de escalar a un guardián mayor como BLACKBOX Guard 8B para los casos dudosos.

## Benchmarks y rendimiento

Datos publicados en la model card (F1, comparaciones a dos decimales):

| Modelo | English reply F1 | ToxicChat F1 | English mean F1 |
|---|---:|---:|---:|
| BLACKBOX Guard 4B | 89,62 | 73,90 | 88,24 |
| IBM Granite Guardian 3.1 8B | 84,83 | 67,47 | 87,59 |
| Qwen3-4B-Instruct-2507 (base) | 78,30 | 66,90 | 82,71 |

- Sobre 11.088 respuestas en inglés, supera a IBM Granite Guardian 3.1 8B en 4,79 puntos de F1 y a WildGuard 7B (86,88, mejor puntuación publicada en GuardBench) en 2,74 puntos.
- Sobre 5.083 mensajes de ToxicChat, reduce los fallos por omisión de 73 a 52 (-28,8 %) y las falsas alarmas de 213 a 167 (-21,6 %).
- Sobre 43.505 ejemplos en inglés, lidera a IBM por 0,65 puntos de F1 medio, con igual peso para el F1 de la clase insegura en 32.417 peticiones de 28 conjuntos y en 11.088 respuestas.
- En el subconjunto de 10.844 respuestas sin coincidencia de prefijo con entrenamiento, obtiene 89,77 frente a 85,01 de IBM.
- No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para contexto moderado.
- Cuantización a 8 bits: en torno a 4-5 GB de pesos; a 4 bits: en torno a 2,5-3 GB. No se documentan variantes cuantizadas oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con concurrencia; RTX 4090 y RTX 3090 para inferencia en FP16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y, con cuantización, en GPUs de 8 GB como RTX 3070.
- Opciones de despliegue: Transformers (soporte nativo), text-generation-inference (declarado endpoints_compatible), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | English mean F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BLACKBOX Guard 4B | 4,02B | no disponible | 88,24 | Apache 2.0 (heredada) | Hugging Face |
| IBM Granite Guardian 3.1 8B | 8B | no disponible | 87,59 | no disponible en la información | Hugging Face |
| WildGuard 7B | 7B | no disponible | 86,88 (mejor F1 publicado en respuestas en inglés) | no disponible en la información | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | 82,71 | Apache 2.0 | Hugging Face |

BLACKBOX Guard 4B ofrece el mejor F1 medio en inglés de la comparativa con la mitad de parámetros que IBM Granite Guardian 3.1 8B, lo que reduce los requisitos de VRAM y el coste por inferencia. Frente a WildGuard 7B, mejora en respuestas en inglés pero no se dispone de comparación en otros ejes (multilingüe, tool calling). El modelo base Qwen3-4B-Instruct-2507 queda 5,53 puntos por debajo en F1 medio, lo que cuantifica la ganancia del fine-tuning de moderación.

## Limitaciones y advertencias

- Solo soporta inglés de forma declarada; el rendimiento en otros idiomas no está evaluado, pese a que el entrenamiento incluyó 60.000 traducciones.
- Riesgo de alucinación en la clasificación: como modelo generativo adaptado a moderación, puede producir etiquetas o puntuaciones inconsistentes ante entradas ambiguas o adversariales.
- Sesgos potenciales heredados de los conjuntos de entrenamiento (Aegis 2.0, BeaverTails, ToxicChat, Nemotron Safety Guard v3, PKU-SafeRLHF), con posibles diferencias de sensibilidad entre dominios y registros.
- Dos de los cinco conjuntos de entrenamiento (BeaverTails, ToxicChat, PKU-SafeRLHF) tienen licencia CC BY-NC 4.0, lo que puede condicionar el uso comercial del modelo derivado; conviene revisar la procedencia de los datos antes de un despliegue en producción.
- La licencia Apache 2.0 se hereda de Qwen según la model card, pero el repositorio no declara el campo de licencia, lo que añade incertidumbre administrativa.
- No se documentan la longitud de contexto efectiva ni el comportamiento con conversaciones muy largas.
- Los resultados de benchmarks son los reportados por el autor; no se dispone de replicación independiente en la información proporcionada.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su uso como modelo generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- BLACKBOX Tool 4B: https://huggingface.co/blackboxai-org/BLACKBOX-Tool-4B
- BLACKBOX Guard 8B: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-8B
- Repositorio GuardBench: https://github.com/AmenRa/GuardBench
- Resultados publicados de GuardBench: https://huggingface.co/datasets/AmenRa/guardbench-results/tree/b6588a7b62f94f807329a4de1aa6e7a77915f653
- Resultados de WildGuard en GuardBench: https://huggingface.co/datasets/AmenRa/guardbench-results/blob/b6588a7b62f94f807329a4de1aa6e7a77915f653/allenai/wildguard/results.json
- Dataset Aegis 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset Nemotron Safety Guard v3: https://huggingface.co/datasets/nvidia/Nemotron-Safety-Guard-Dataset-v3
- Dataset BeaverTails: https://huggingface.co/datasets/PKU-Alignment/BeaverTails
- Dataset ToxicChat: https://huggingface.co/datasets/lmsys/toxic-chat
- Dataset PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
