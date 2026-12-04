# FabriRandon/clanpilot-redaccion-q4f32_1-MLC

## Resumen

ClanPilot · redacción de avisos es un ajuste fino mediante LoRA del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario FabriRandon y publicado en formato MLC (q4f32_1) para su ejecución en el navegador a través de WebLLM. Su tarea es muy concreta: reformular, frase por frase, los avisos que los líderes de clanes de Clash of Clans publican en el chat, manteniendo intacto el contenido pero adaptando el tono a un registro informal de chat. No es un modelo de propósito general, sino una herramienta de nicho para una comunidad de juego específica.

El modelo hereda la arquitectura transformer densa de Qwen2.5-1.5B-Instruct (1.500 millones de parámetros, ventana de contexto de 32.768 tokens en el modelo base) y la licencia Apache 2.0. Al estar cuantizado en q4f32_1 y empaquetado con la librería MLC-LLM, está pensado para descargarse y ejecutarse íntegramente en el cliente, sin backend, lo que reduce costes de infraestructura y mantiene los datos del usuario en su dispositivo.

Su relevancia es limitada fuera del ecosistema de Clash of Clans: se trata de un artefacto de demostración de cómo un modelo pequeño ajustado con LoRA puede resolver una tarea de estilo muy acotada y desplegarse en el navegador con WebLLM. Para desarrolladores interesados en pipelines de fine-tuning ligero y despliegue edge, sirve como ejemplo reproducible; para aplicaciones generales de redacción, es demasiado especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-1.5B-Instruct), ajuste LoRA |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | q4f32_1 (formato MLC-LLM, pesos de 4 bits con acumulacion en fp32) |
| Idiomas soportados | es (español) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC-LLM (compilado para WebLLM); el modelo base original en safetensors no se incluye en este repo |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con 1.500 millones de parámetros, atención con RoPE y ventana de contexto de 32.768 tokens en su versión original. Sobre esa base se aplicó un ajuste fino con LoRA (Low-Rank Adaptation), técnica que congela los pesos originales y entrena únicamente matrices de bajo rango, lo que reduce drásticamente el coste de entrenamiento y el tamaño del artefacto resultante. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO adicionales; solo indica que el objetivo es la reformulación frase por frase de avisos de clanes de Clash of Clans en tono informal sin alterar el contenido.

La innovación técnica relevante no está en el entrenamiento sino en el empaquetado: el modelo se distribuye en formato MLC-LLM con cuantización q4f32_1 y con la librería precompilada de Qwen2.5-1.5B-Instruct-q4f32_1-MLC, lo que permite ejecutarlo en el navegador mediante WebLLM (basado en WebGPU) sin servidor. El repositorio ocupa 0,9 GB, coherente con un modelo de 1,5B en 4 bits más los artefactos de compilación de MLC.

## Capacidades

- Reformulación de texto en español manteniendo el contenido semántico y cambiando el registro a tono informal de chat.
- Generación de texto general heredada del modelo base Qwen2.5-1.5B-Instruct, aunque degradada por el ajuste específico.
- Ejecución en el navegador del cliente mediante WebLLM y WebGPU, sin backend.
- Procesamiento frase por frase, adecuado para avisos cortos y mensajes de chat.
- Capacidades multilingües del modelo base potencialmente presentes, pero el ajuste está orientado a español.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido en esta variante.

## Casos de uso

- Redacción de avisos de clan en Clash of Clans: el modelo recibe un aviso formal o seco y devuelve una versión con tono informal de chat, útil para líderes que quieren comunicarse con un registro más cercano sin reescribir manualmente.
- Moderación de estilo en comunidades de juego: integrado en un bot de Discord o Telegram, puede normalizar el tono de los mensajes de anuncio antes de publicarlos, manteniendo el contenido intacto.
- Demostración de fine-tuning LoRA para desarrolladores: sirve como ejemplo reproducible de cómo adaptar un modelo de 1,5B a una tarea de estilo muy acotada con un dataset pequeño.
- Prueba de despliegue edge con WebLLM: caso de referencia para equipos que quieren evaluar la latencia y el consumo de un modelo cuantizado en 4 bits ejecutándose en el navegador.
- Prototipado de asistentes de redacción offline: al no requerir backend, encaja en herramientas que deben funcionar sin conexión o con requisitos de privacidad estrictos.
- Generación de variantes de un mismo aviso: útil para test A/B de mensajes en comunidades de juego, produciendo reformulaciones con el mismo contenido y distinto tono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB de pesos en formato q4f32_1; el consumo real depende del runtime WebGPU y del navegador, pero cabe holgadamente en GPUs integradas y dedicadas de gama baja.
- GPU recomendadas: cualquier GPU con soporte WebGPU (Intel integradas recientes, AMD Radeon, NVIDIA GTX 1060 o superior, Apple Silicon). Para servidor, no aplica porque el formato es MLC para navegador.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs con WebGPU; también en iGPUs modernas.
- Opciones de despliegue: WebLLM (mlc-ai/web-llm) en el navegador; MLC-LLM para runtime nativo si se compila desde el formato MLC.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| ClanPilot · redacción de avisos | 1,5B | no disponible (base 32k) | MLC q4f32_1 | Apache 2.0 | Ajuste LoRA para avisos de Clash of Clans en español |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | safetensors, GGUF | Apache 2.0 | Modelo base generalista multilingüe |
| Qwen2.5-1.5B-Instruct-q4f32_1-MLC | 1,5B | 32.768 tokens | MLC q4f32_1 | Apache 2.0 | Versión oficial cuantizada para WebLLM, sin ajuste |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | safetensors, GGUF | Apache 2.0 | Alternativa small generalista para edge |

La comparativa directa más justa es contra el propio Qwen2.5-1.5B-Instruct y su versión MLC oficial: ClanPilot añade especialización en una tarea de estilo muy concreta a costa de perder generalidad. No se dispone de datos de benchmarks que permitan comparar rendimiento cuantitativo.

## Limitaciones y advertencias

- Modelo de nicho: su utilidad fuera de la redacción de avisos de clanes de Clash of Clans es muy limitada; el ajuste LoRA puede degradar el rendimiento en tareas generales respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede introducir contenido no presente en el aviso original, lo que contradice su objetivo declarado de no cambiar el contenido; conviene validar la salida.
- Sesgos: no se documentan evaluaciones de sesgo; hereda los sesgos del modelo base y del dataset de ajuste, no publicado.
- Idiomas: el ajuste está orientado a español; el rendimiento en otros idiomas no está garantizado aunque el modelo base sea multilingüe.
- Contexto: no se especifica en la model card la ventana efectiva tras el ajuste; se asume la del modelo base (32.768 tokens), pero no está verificado.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5-1.5B-Instruct conviene revisar las condiciones del modelo base y citar la autoría original.
- Producción: al ser un artefacto de demostración con 27 descargas y sin benchmarks, no se recomienda su uso en producción sin una evaluación propia.
- Formato: solo se distribuye en MLC q4f32_1; no hay safetensors ni GGUF en este repositorio, lo que limita su uso fuera de WebLLM/MLC-LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FabriRandon/clanpilot-redaccion-q4f32_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- WebLLM (repositorio): https://github.com/mlc-ai/web-llm
- MLC-LLM (repositorio): https://github.com/mlc-ai/mlc-llm
