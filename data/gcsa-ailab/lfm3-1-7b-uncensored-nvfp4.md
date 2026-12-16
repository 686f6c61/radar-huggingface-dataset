# GCSA-AiLab/LFM3-1.7B-Uncensored-NVFP4

## Resumen

LFM3-1.7B-Uncensored-NVFP4 es una variante cuantizada en NVFP4 del modelo LFM3-1.7B de Liquid AI, publicada por GCSA-AiLab. El modelo base es un transformer compacto de 1,73 mil millones de parametros y 24 capas que combina 13 convoluciones cortas con compuertas, 5 capas de atencion de ventana deslizante y 6 capas de atencion global, con una ventana de contexto de 262.144 tokens compartida entre entrada y salida. Esta pensado para despliegue en el borde (edge) y agentes locales.

La version publicada aplica una modificacion de tipo "abliterix" orientada a reducir rechazos (refusals) y se exporta en formato NVFP4 mediante compressed-tensors, con un tamano de repositorio de 1,7 GB. El modelo base soporta 16 idiomas, aunque esta ficha declara solo chino e ingles. Es relevante porque ofrece un modelo pequeno, con contexto muy largo y cuantizacion de 4 bits compatible con runtimes que soportan NVFP4, lo que facilita su ejecucion en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas (13 convoluciones cortas con compuertas, 5 capas de atencion de ventana deslizante, 6 capas de atencion global) |
| Parametros totales | 1,73B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartida entre entrada y salida |
| Tipos de cuantizacion | NVFP4 (compressed-tensors, 4 bits) |
| Idiomas soportados | zh, en (el modelo base declara 16 idiomas) |
| Licencia | lfm-open-license-v1.0 |
| Formato de pesos | safetensors (NVFP4 / compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B de Liquid AI emplea una arquitectura hibrida de 24 capas que alterna 13 convoluciones cortas con compuertas (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Este diseno busca reducir el coste computacional frente a un transformer de atencion completa manteniendo una ventana de contexto de 262.144 tokens. El entrenamiento del modelo base incluye datos para uso de herramientas (tool use) y salida estructurada, lo que le permite extraer campos de conversaciones y generar argumentos que se ajustan a una definicion de funcion.

Sobre esa base, GCSA-AiLab aplica una modificacion "abliterix" para reducir rechazos y exporta el resultado a NVFP4 mediante compressed-tensors. En la evaluacion historica del autor sobre el modelo BF16 de origen, con un conjunto fijo de 100 prompts de Abliterix el modelo rechazo 15; en 100 prompts benignos separados, la divergencia KL media entre la distribucion original y la exportada fue de aproximadamente 0,022028 en una posicion por prompt. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en chino e ingles.
- Salida estructurada y extraccion de campos a partir de conversaciones (por ejemplo, JSON con propietario, tarea y fecha limite).
- Uso de herramientas y generacion de argumentos conformes a una definicion de funcion.
- Soporte de agentes locales y tareas acotadas.
- Ventana de contexto de 262.144 tokens compartida entre entrada y salida.
- Capacidad de ajuste fino sobre datos de dominio para terminologia y formatos especificos.
- No se declara soporte de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Extraccion de campos estructurados: el modelo puede recibir una conversacion o un texto y devolver JSON con campos como propietario, tarea y fecha limite, usando null para valores ausentes. Es adecuado por su entrenamiento en salida estructurada y su contexto largo.
- Agentes locales de borde: al ser un modelo de 1,73B en NVFP4, puede ejecutarse en dispositivos con poca memoria y gestionar tareas acotadas con tool calling.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir o extraer informacion de contratos, informes o hilos extensos en una sola pasada.
- Clasificacion y enrutado de conversaciones: puede analizar el historial y decidir la accion o herramienta siguiente en un flujo automatizado.
- Generacion de argumentos para APIs: dado un esquema de funcion, el modelo produce los parametros necesarios para invocarla en pipelines de automatizacion.
- Asistencia en tareas de dominio ajustadas: tras un fine-tuning con terminologia especifica, puede atender consultas de un sector concreto en chino o ingles.
- Prototipado rapido en entornos con GPU de consumo: su tamano reducido y cuantizacion lo hacen util para pruebas de concepto locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion reportada es la del autor sobre el modelo BF16 de origen: 15 rechazos en 100 prompts de Abliterix y una divergencia KL media de aproximadamente 0,022028 en 100 prompts benignos. Estas cifras no miden la precision ni la capacidad retenida del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,7 GB en disco; el consumo real de memoria depende del runtime y de la longitud de contexto, y no se ha publicado una cifra concreta.
- GPU recomendadas: no disponible en la informacion proporcionada. Al estar en NVFP4, requiere un runtime compatible con NVFP4 y compressed-tensors.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 1,7 GB, pero no se especifican modelos concretos.
- Opciones de despliegue: transformers (libreria declarada) y runtimes que soporten lfm3 y NVFP4/compressed-tensors. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Uncensored-NVFP4 | 1,73B | 262.144 tokens | lfm-open-license-v1.0 | Hugging Face (GCSA-AiLab) |
| LiquidAI/LFM3-1.7B | 1,73B | 262.144 tokens | lfm-open-license-v1.0 | Hugging Face (Liquid AI) |
| GCSA-AiLab/LFM3-1.7B-Uncensored-Archive | 1,73B | 262.144 tokens | lfm-open-license-v1.0 | Hugging Face (GCSA-AiLab) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo es pequeno y puede tener dificultades con razonamiento complejo de varios pasos o programacion autonoma.
- Se recomienda incluir material de referencia en tareas intensivas en conocimiento.
- La modificacion "abliterix" reduce rechazos, lo que puede aumentar el riesgo de respuestas inapropiadas o poco seguras; no hay evaluacion publicada de seguridad tras la modificacion.
- La licencia lfm-open-license-v1.0 es de tipo "other"; deben revisarse sus restricciones antes de uso comercial.
- Aunque el modelo base declara 16 idiomas, esta ficha solo declara chino e ingles.
- La cuantizacion NVFP4 puede degradar la calidad respecto al modelo BF16 original; no se ha publicado una evaluacion completa de capacidad retenida.
- El contexto usable depende del runtime y de la memoria disponible, no solo del limite nominal de 262.144 tokens.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Repositorio de archivo y evaluacion tecnica: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-NVFP4/blob/main/LICENSE
