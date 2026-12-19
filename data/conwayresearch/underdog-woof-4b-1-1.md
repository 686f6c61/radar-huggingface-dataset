# ConwayResearch/Underdog-Woof-4B-1.1

## Resumen

Underdog-Woof-4B-1.1 es un modelo de generacion de texto de 4.000 millones de parametros desarrollado por ConwayResearch (bajo la marca Loyal AI), derivado de Qwen 3 4B y ajustado mediante post-entrenamiento para funcionar mejor dentro del harness propietario de Loyal. Se distribuye cuantizado a 4 bits en formato MLX, lo que lo hace adecuado para inferencia en hardware Apple Silicon.

El modelo esta orientado a generacion de texto y conversacion en ingles, con una licencia CC BY-NC 4.0 que restringe el uso comercial sin acuerdo adicional. Su relevancia actual radica en ser un ejemplo de modelo pequeno especializado en un entorno de ejecucion concreto (el harness de Loyal), lo que ilustra la tendencia a adaptar modelos base abiertos a stacks de agentes o herramientas especificos.

La informacion publicada es limitada: no se detallan datos de entrenamiento, benchmarks ni la arquitectura exacta mas alla de la referencia a Qwen 3 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen 3 4B (transformer; detalles de la arquitectura base no disponibles) |
| Parametros totales | 4B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-NC 4.0 (uso comercial requiere licencia separada) |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen 3 4B, un transformer de 4.000 millones de parametros, y ha sido post-entrenado por ConwayResearch para mejorar su comportamiento dentro del harness de Loyal. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal es la especializacion en un harness concreto, lo que sugiere ajuste fino orientado a tool calling o flujos de agente propios de Loyal. El modelo se distribuye unicamente en cuantizacion 4-bit MLX, lo que implica que el proceso de cuantizacion forma parte del artefacto publicado y no se ofrecen versiones en precision completa.

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno.
- Post-entrenamiento orientado a funcionar en el harness de Loyal (se infiere soporte de tool calling o flujos de agente, aunque no se detalla explicitamente).
- Razonamiento y generacion de codigo heredados de la base Qwen 3 4B (no documentado en la model card).
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno gracias a su base Qwen 3 4B, aunque la longitud de contexto no esta documentada y debe verificarse antes de desplegar.
- Integracion en el harness de Loyal: es el caso de uso principal para el que fue post-entrenado, por lo que se espera un rendimiento superior al de la base Qwen 3 4B dentro de ese entorno.
- Prototipado en Apple Silicon: al distribuirse en 4-bit MLX, permite ejecutar un modelo de 4B en Macs con memoria unificada moderada para pruebas de concepto.
- Generacion de codigo en local: la base Qwen 3 4B tiene capacidades de codigo, por lo que puede usarse en entornos de desarrollo con MLX para autocompletado o generacion de fragmentos.
- Educacion e investigacion no comercial: la licencia CC BY-NC 4.0 permite uso academico y experimental con atribucion.
- Evaluacion de tecnicas de post-entrenamiento: sirve como caso de estudio de ajuste de un modelo base abierto a un harness especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 2,4 GB en 4-bit MLX; se estima un consumo de memoria unificado en torno a 2,5-3 GB para inferencia, aunque no hay datos oficiales.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4) con memoria unificada suficiente para cargar 2,4 GB de pesos mas el contexto.
- Cabe en GPU consumer: si, en Macs con al menos 8 GB de memoria unificada; no se distribuye en formatos CUDA (GGUF, safetensors estandar) en la informacion disponible.
- Opciones de despliegue: MLX (libreria nativa del modelo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Underdog-Woof-4B-1.1 | 4B | no disponible | CC BY-NC 4.0 | MLX 4-bit | Hugging Face |
| Qwen 3 4B (base) | 4B | no disponible en esta ficha | Apache 2.0 (segun Qwen) | safetensors, GGUF | Hugging Face |
| Llama 3.2 3B | 3B | 128K (segun documentacion publica) | Llama Community License | safetensors, GGUF | Hugging Face |
| Phi-3.5-mini | 3,8B | 128K (segun documentacion publica) | MIT | safetensors, GGUF | Hugging Face |

La principal diferencia frente a la base Qwen 3 4B es el post-entrenamiento para el harness de Loyal y la distribucion exclusiva en MLX 4-bit, a cambio de una licencia no comercial.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin licencia separada (contacto: license@conway.tech).
- Solo ingles: no se garantiza rendimiento en otros idiomas.
- Longitud de contexto no documentada: riesgo en aplicaciones que requieran ventanas largas.
- Recuento de parametros sin verificar: el tamano de 4B proviene del nombre y puede no corresponder exactamente a los pesos publicados.
- Cuantizacion 4-bit: posible perdida de calidad frente a la version en precision completa de la base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Riesgo de alucinacion inherente a modelos de 4B sin datos de evaluacion.
- Dependencia de MLX: no hay formatos alternativos para despliegue en CUDA o CPU no-Apple.
- Post-entrenamiento especifico para el harness de Loyal: el rendimiento fuera de ese entorno puede degradarse respecto a la base.

## Enlaces

- Hugging Face: https://huggingface.co/ConwayResearch/Underdog-Woof-4B-1.1
- Loyal AI: https://loyal.ai/
- Contacto de licencia comercial: license@conway.tech
