# disillusioned/Huihui-GLM-4.7-Flash-abliterated-NVFP4

## Resumen

Huihui-GLM-4.7-Flash-abliterated-NVFP4 es una cuantizacion de 4 bits en formato NVFP4 del modelo huihui-ai/Huihui-GLM-4.7-Flash-abliterated, a su vez una version "abliterated" (sin rechazos) de zai-org/GLM-4.7-Flash. El modelo lo publica el usuario disillusioned en Hugging Face y esta pensado para servir inferencia eficiente en GPUs NVIDIA Blackwell (sm_120, por ejemplo RTX 5090) mediante vLLM.

La cuantizacion se ha realizado con llm-compressor y compressed-tensors, empaquetando los pesos en float de 4 bits con escalas FP8-E4M3 y tamano de grupo 16. Solo se cuantizan los pesos: la arquitectura, el tokenizador y la plantilla de chat se mantienen identicos al modelo fuente, y se conserva la cabeza de borrador especulativo MTP (model_mtp.safetensors) para decodificacion especulativa.

Su relevancia actual radica en que permite ejecutar un modelo de la familia GLM-4.7 en formato MoE ligero con un consumo de memoria muy reducido y con soporte nativo de decodificacion especulativa y tool calling en vLLM, aunque con las advertencias propias de un modelo "abliterated" y de una cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm4_moe_lite (transformer MoE, segun el tag de arquitectura del repo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4-bit float empaquetado, grupo 16, escalas FP8-E4M3), compressed-tensors |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantizado, compressed-tensors) |

## Arquitectura y entrenamiento

El modelo subyacente es GLM-4.7-Flash en su variante glm4_moe_lite, una arquitectura de mezcla de expertos (MoE) ligera. Sobre esa base, huihui-ai aplico una tecnica de "abliteration" (eliminacion de rechazos) mediante una implementacion sencilla de prueba de concepto que no usa TransformerLens, segun indica su model card. Despues, disillusioned cuantizo los pesos a NVFP4 con llm-compressor y compressed-tensors, manteniendo intactos arquitectura, tokenizador y plantilla de chat.

Como innovacion tecnica destacable, el repo preserva la cabeza de borrador MTP (model_mtp.safetensors), lo que permite activar decodificacion especulativa en vLLM con el metodo "mtp" y un token especulativo. La cuantizacion NVFP4 esta disenada para aprovechar el hardware Blackwell (sm_120) y se detecta automaticamente a partir de quantization_config, sin necesidad de flags adicionales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo de pensamiento: la model card incluye un parser de razonamiento especifico (--reasoning-parser glm47) que procesa las etiquetas think del modelo.
- Soporte de tool calling / function calling mediante --enable-auto-tool-choice y --tool-call-parser glm47 en vLLM.
- Decodificacion especulativa con la cabeza MTP incluida, para acelerar la generacion.
- Comportamiento "uncensored": el proceso de abliteration elimina los rechazos tipicos del modelo original.
- Capacidades multilingues limitadas a en y zh segun los metadatos del repo.
- No se indica soporte de vision, audio ni otras modalidades.

## Casos de uso

- Servicio de chat conversacional en produccion sobre GPU Blackwell: el modelo puede desplegarse con vLLM en formato NVFP4, reduciendo el consumo de VRAM frente a los pesos en bfloat16 y manteniendo la plantilla de chat original.
- Asistentes con razonamiento explicito: el parser glm47 permite separar el bloque de pensamiento (etiquetas think) de la respuesta final, util en aplicaciones que necesitan trazas de razonamiento auditables.
- Agentes con uso de herramientas: el soporte de tool calling en vLLM permite integrar el modelo en flujos de agentes que llaman a APIs o funciones externas.
- Generacion acelerada en tiempo real: la cabeza MTP y la decodificacion especulativa reducen la latencia por token en tareas de generacion larga.
- Investigacion sobre seguridad y alineacion: al ser una version abliterated, es util para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con el modelo original.
- Aplicaciones en chino e ingles: el soporte bilingue lo hace adecuado para atencion al cliente o generacion de contenido en mercados de habla china y anglosajona.
- Evaluacion de cuantizacion NVFP4: sirve como referencia practica para medir el impacto de la cuantizacion de 4 bits en calidad y throughput sobre hardware Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el tamano del repo es de 21.9 GB, lo que da una cota superior aproximada del espacio de pesos cuantizados.
- GPU recomendadas: NVIDIA Blackwell (sm_120), como la RTX 5090, segun indica la model card para el formato NVFP4.
- Compatibilidad con GPU consumer: disenado explicitamente para GPU consumer Blackwell; no se garantiza funcionamiento en generaciones anteriores sin soporte NVFP4.
- Opciones de despliegue: vLLM (recomendado, con deteccion automatica de compressed-tensors); el modelo base dispone de version en Ollama (huihui_ai/glm-4.7-flash-abliterated), aunque no se confirma soporte NVFP4 en Ollama.
- Latencia y throughput estimados: no disponibles; se menciona la decodificacion especulativa MTP como mecanismo de aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-GLM-4.7-Flash-abliterated-NVFP4 | no disponible | no disponible | NVFP4 (4-bit) | MIT | Hugging Face |
| huihui-ai/Huihui-GLM-4.7-Flash-abliterated | no disponible | no disponible | bfloat16 (sin cuantizar) | MIT | Hugging Face, Ollama |
| zai-org/GLM-4.7-Flash | no disponible | no disponible | original | no disponible | Hugging Face |

La diferencia principal frente al modelo base abliterated es la cuantizacion NVFP4, que reduce el espacio de pesos a cambio de una posible perdida de precision; frente al GLM-4.7-Flash original, elimina los rechazos mediante abliteration. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El proceso de abliteration es una implementacion "cruda" de prueba de concepto, segun el autor original, por lo que puede degradar la calidad general del modelo.
- Al ser un modelo "uncensored", puede generar contenido inapropiado o danino; no es adecuado para aplicaciones con requisitos de moderacion sin capas adicionales de filtrado.
- La cuantizacion NVFP4 de 4 bits puede introducir perdida de precision frente a los pesos originales en bfloat16.
- El soporte multilingue se limita a ingles y chino; no se garantiza buen rendimiento en castellano.
- Requiere hardware NVIDIA Blackwell (sm_120) para aprovechar el formato NVFP4; en otras GPUs el rendimiento o la compatibilidad no estan garantizados.
- La licencia MIT permite uso comercial, pero el modelo hereda las implicaciones eticas de ser una version sin censura.
- No hay informacion sobre la longitud de contexto efectiva ni sobre sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/disillusioned/Huihui-GLM-4.7-Flash-abliterated-NVFP4
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-GLM-4.7-Flash-abliterated
- Modelo original: https://huggingface.co/zai-org/GLM-4.7-Flash
- Ollama: https://ollama.com/huihui_ai/glm-4.7-flash-abliterated
- Repositorio de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
