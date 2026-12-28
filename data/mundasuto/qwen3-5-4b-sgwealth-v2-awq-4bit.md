# mundasuto/Qwen3.5-4B-SGWealth-v2-AWQ-4bit

## Resumen

Qwen3.5-4B-SGWealth-v2-AWQ-4bit es la cuantización de 4 bits (formato AWQ W4A16, empaquetada con `compressed-tensors`) del modelo ajustado `mundasuto/Qwen3.5-4B-SGWealth-v2`, publicado por el usuario `mundasuto`. El modelo base deriva de Qwen3.5-4B y está especializado en dominios de riqueza privada y cumplimiento normativo en Singapur: conversaciones multiturno de compliance, procesos KYC y tablas financieras. La versión cuantizada se ha calibrado con datos de ese dominio y está pensada para servirse en vLLM con un peso aproximado de 3,55 GiB.

La relevancia de esta variante es práctica: permite desplegar un modelo especializado de 4B en GPU con memoria reducida manteniendo el pipeline de tool calling de vLLM y el comportamiento de abstención ante alucinaciones que el autor tagüea como `hallucination-abstention`. Se distribuye bajo licencia Apache-2.0 y está etiquetada para inglés y chino.

El repositorio tiene un tamaño de 3,8 GB, con librería `vllm` y formato `safetensors`. El recuento de parámetros no está verificado en la información disponible, por lo que no se infiere tamaño de pesos ni VRAM a partir de ese dato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (familias `qwen3_5`), con capas `GatedDeltaNet` de enrutamiento de 32 dimensiones según la model card |
| Parametros totales | no disponible (recuento sin verificar; el nombre del modelo indica 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ 4-bit W4A16 con `compressed-tensors` (Marlin); `lm_head`, capas de visión y puertas `in_proj_a/b` de `GatedDeltaNet` mantenidas en BF16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 3,8 GB; ~3,55 GiB de pesos servidos en vLLM) |

## Arquitectura y entrenamiento

El modelo es una cuantización de 4 bits del modelo ajustado `mundasuto/Qwen3.5-4B-SGWealth-v2`, que a su vez parte de Qwen3.5-4B. La cuantización emplea AWQ en configuración W4A16 (pesos de 4 bits, activaciones de 16 bits) con el formato `compressed-tensors` y kernels Marlin de vLLM. Según la model card, se preservan en BF16 el `lm_head`, las capas de visión y las puertas de enrutamiento `in_proj_a/b` de 32 dimensiones de `GatedDeltaNet`, de modo que los tensores lineales cuantizados se alinean con los mosaicos Marlin de 64×128 de vLLM.

La calibración de la cuantización se realizó sobre conversaciones multiturno de cumplimiento normativo, KYC y tablas financieras de Singapur. No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset del ajuste fino ni sobre el uso de RLHF o DPO. El dataset asociado es `mundasuto/SGWealthBench`, y el modelo incluye etiquetas de abstención ante alucinaciones y de uso de herramientas.

## Capacidades

- Generación de texto y conversación multiturno en el dominio de riqueza privada y cumplimiento normativo en Singapur.
- Razonamiento sobre tablas financieras y documentos regulatorios.
- Tool calling y function calling, con soporte en vLLM mediante `--enable-auto-tool-choice` y el parser `qwen3_coder`.
- Comportamiento de abstención ante alucinaciones en el dominio financiero (etiqueta `hallucination-abstention`).
- Capacidades de visión: la model card menciona que se preservan las capas de visión en BF16, aunque el modelo se sirve con `--language-model-only` en el ejemplo de vLLM.
- Multilingüe limitado a inglés y chino.
- Modo de pensamiento configurable mediante `enable_thinking` en los kwargs de la plantilla de chat (ejemplo de la model card con `enable_thinking: false`).

## Casos de uso

- Atención al cliente en entidades de riqueza privada: el modelo puede mantener conversaciones multiturno sobre productos y requisitos de compliance, con el parser de tool calling de vLLM para consultar sistemas internos.
- KYC y verificación de cliente: el ajuste sobre conversaciones KYC permetría guiar la recogida de documentación y detectar información incompleta en flujos estructurados.
- Revisión de tablas financieras: el modelo está calibrado sobre tablas financieras, por lo que puede resumir o extraer datos de informes de cartera en conversaciones de análisis.
- Asistente de cumplimiento regulatorio: responder consultas sobre requisitos de Singapur (MAS, ABS, SDIC, CPF) con el comportamiento de abstención cuando falte información segura.
- Extracción y clasificación con tool calling: integrado en un orquestador que invoque funciones de consulta de bases de datos regulatorias mediante el parser `qwen3_coder` de vLLM.
- Despliegue en entornos con GPU limitada: el peso de ~3,55 GiB permite servir el modelo en tarjetas de gama media con vLLM, útil para prototipos o despliegues internos.
- Evaluación comparativa con SGWealthBench: el modelo sirve como referencia cuantizada para comparar contra el BF16 en la suite `SGWealthBench`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,55 GiB solo para pesos en el formato servido por vLLM, más memoria para la caché KV (no se indica la longitud de contexto, por lo que el consumo de KV no se puede estimar).
- GPU recomendadas: cualquier GPU compatible con kernels Marlin de vLLM; la model card no enumera modelos concretos.
- Encaje en GPU de consumo: los pesos de ~3,55 GiB caben en tarjetas consumer con 6-8 GB o más de VRAM, siempre que el backend soporte `compressed-tensors` y AWQ (no se aportan medidas concretas).
- Opciones de despliegue: vLLM >= 0.21.0 como opción principal, con el comando de la model card y `--language-model-only`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y `--default-chat-template-kwargs '{"enable_thinking": false}'`. La model card enlaza además una variante GGUF para Ollama/Mac y un adaptador LoRA de 163 MB.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-4B-SGWealth-v2-AWQ-4bit | 4B (sin verificar) | no disponible | Apache-2.0 | Hugging Face (vLLM, 4-bit AWQ) |
| Qwen3.5-4B-SGWealth-v2 (BF16) | 4B (sin verificar) | no disponible | Apache-2.0 | Hugging Face |
| Qwen3.5-4B-SGWealth-v2-GGUF | no disponible | no disponible | Apache-2.0 (según base) | Hugging Face (Ollama/Mac) |
| Qwen3.5-4B-SGWealth-v2-LoRA | adaptador de 163 MB | no disponible | Apache-2.0 (según base) | Hugging Face |
| Qwen3.5-4B base | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo altamente especializado en finanzas y compliance de Singapur; fuera de ese dominio el rendimiento puede degradarse respecto al modelo base.
- Idiomas limitados a inglés y chino; no se declara soporte de español.
- Riesgo de alucinación en consultas regulatorias o financieras: el autor incluye etiquetas y calibración de abstención, pero no se documentan métricas de tasa de error.
- La cuantización de 4 bits AWQ puede introducir pérdida de calidad frente al BF16; no se publican comparativas cuantitativas.
- Exención de responsabilidad explícita: el autor declara que es una investigación abierta independiente y no está afiliada a MAS, ABS, SDIC, CPF Board, SGX ni a ninguna institución financiera.
- No se indica la longitud de contexto ni la arquitectura completa del modelo base; deben verificarse antes de usarlo en producción con entradas largas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin historial de validación por terceros.
- Licencia Apache-2.0: permite uso comercial con atribución y avisos, pero el uso en asesoramiento financiero real requiere validación regulatoria independiente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-AWQ-4bit
- Modelo base BF16: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2
- Variante GGUF: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-GGUF
- Adaptador LoRA: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-LoRA
- Dataset de evaluación: https://huggingface.co/datasets/mundasuto/SGWealthBench
