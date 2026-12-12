# laskar-ks/farm-lfm2.5-350m

## Resumen

Farm AI es un ajuste fino del modelo base LiquidAI/LFM2.5-350M, publicado por el usuario laskar-ks en Hugging Face. Se trata de un modelo especializado en tool calling con un contrato de comportamiento muy concreto: una única decisión por llamada, compuesta por una frase corta y una llamada a herramienta que contiene la acción y la ruta completa. El modelo está pensado para integrarse en un backend de simulación agrícola (de ahí el nombre "farm") mediante un conjunto de 8 herramientas definidas en un fichero de especificación.

El modelo hereda la arquitectura y el tamaño del LFM2.5-350M de LiquidAI, con 354.483.968 parámetros totales según los pesos en safetensors. El repositorio ocupa 0,7 GB e incluye pesos en safetensors y cuantizaciones GGUF (q8_0 y q4_k_m) listas para su uso con `llama-server --jinja`. La model card es extremadamente escueta y no proporciona información sobre licencia, idiomas, pipeline ni detalles de entrenamiento.

La relevancia de este modelo es acotada: no es un modelo de propósito general, sino un artefacto de dominio específico para un contrato de herramientas concreto. Resulta útil como ejemplo de ajuste fino orientado a agentes con salida estructurada y como caso práctico de destilación de un teacher hacia un modelo pequeño de 350M parámetros para tareas de decisión con tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de LiquidAI/LFM2.5-350M; presumiblemente transformer, sin confirmar) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0, q4_k_m (GGUF); safetensors en precision original no especificada |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura en la model card. El modelo es un ajuste fino de LiquidAI/LFM2.5-350M, por lo que hereda la arquitectura del modelo base, que no se describe en la información proporcionada. El tamaño de 354 millones de parámetros lo sitúa en la categoría de modelos pequeños, aptos para inferencia en CPU o GPU de consumo.

El entrenamiento se realizó con un esquema de teacher y simulador: el repositorio incluye `farm_env.py` y `farm_data.py`, que contienen el simulador, el teacher, el formato de prompt y la evaluación. Esto sugiere un proceso de destilación o generación de datos sintéticos a partir de un modelo teacher sobre un entorno simulado de granja, con un formato de prompt concreto (recogido en `sample_prompt.txt`) que debe coincidir con el de producción. El contrato de salida es rígido: una frase corta más exactamente una llamada a herramienta con la acción y la ruta completa. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Tool calling con un contrato estricto: una única llamada a herramienta por invocación, con acción y ruta completa.
- Soporte de 8 herramientas definidas en `farm_spec.json`, que incluye el system prompt y las definiciones del backend.
- Generación de una frase corta de decisión junto con la llamada estructurada.
- Integración con `llama-server --jinja` mediante los ficheros GGUF incluidos.
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidad conversacional (tag `conversational`).
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni razonamiento multi-paso más allá del contrato de una decisión por llamada.

## Casos de uso

- Automatización de decisiones en un simulador agrícola: el modelo recibe el estado del entorno y emite una acción concreta con su ruta, encajando directamente en el backend de 8 herramientas definido en `farm_spec.json`.
- Agente de una sola decisión por turno: útil en pipelines donde cada paso debe ser atómico y auditable, ya que el contrato impide múltiples llamadas en una misma respuesta.
- Despliegue en entornos con recursos limitados: con 350M parámetros y cuantización q4_k_m, puede ejecutarse en CPU o en GPU de consumo mediante llama.cpp u Ollama.
- Prototipado de agentes con salida estructurada: sirve como referencia para diseñar contratos de herramientas rígidos y evaluar su cumplimiento con `farm_data.py`.
- Sustitución de un teacher en producción: al haberse entrenado contra un teacher y un simulador, puede desplegarse como política ligera una vez validada la coincidencia de formato con `sample_prompt.txt`.
- Investigación sobre destilación de tool calling: el repositorio incluye simulador, teacher y evaluación, lo que facilita reproducir y medir el ajuste en tareas de decisión.
- Integración en servidores compatibles con la API de OpenAI mediante `llama-server --jinja`, para conectar el modelo a orquestadores de agentes existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en q4_k_m, aproximadamente 0,2-0,3 GB de pesos, con overhead adicional de contexto; en q8_0, en torno a 0,4 GB. Cifras orientativas a partir del tamaño del repo (0,7 GB) y de los 354M parámetros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de gama baja o integrada, así como en CPU.
- Opciones de despliegue: `llama-server --jinja` con los GGUF incluidos; también llama.cpp, Ollama u otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| farm-lfm2.5-350m | 354M | no disponible | Sí, contrato de 8 herramientas | no disponible | Hugging Face (safetensors, GGUF) |
| LiquidAI/LFM2.5-350M (base) | 350M | no disponible | no disponible | no disponible | Hugging Face |
| Otros ajustes de tool calling de ~350M | no disponible | no disponible | variable | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card no especifica licencia, lo que impide confirmar si el uso comercial está permitido; debe verificarse antes de producción.
- No se documentan los idiomas soportados; el ajuste está orientado a un contrato de herramientas concreto y probablemente en inglés.
- El contrato de una sola decisión por llamada limita el razonamiento multi-paso y las tareas que requieran varias herramientas encadenadas.
- Riesgo de alucinación en la ruta o la acción si el estado de entrada se desvía del formato de `sample_prompt.txt`; el autor indica que el prompt de producción debe coincidir con el de entrenamiento.
- El modelo está acoplado a las 8 herramientas de `farm_spec.json`; fuera de ese backend su utilidad es dudosa.
- No hay información sobre sesgos, datos de entrenamiento ni evaluación independiente.
- Al ser un ajuste fino de un modelo de 350M, su capacidad de generalización y de manejo de contextos largos es limitada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laskar-ks/farm-lfm2.5-350m
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
