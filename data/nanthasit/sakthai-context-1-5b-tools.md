# Nanthasit/sakthai-context-1.5b-tools

## Resumen

SakThai Context 1.5B Tools es un adaptador PEFT LoRA entrenado sobre Qwen/Qwen2.5-1.5B-Instruct por el usuario Nanthasit, dentro de la coleccion SakThai Model Family. Su objetivo es ensenar al modelo base a emitir llamadas a herramientas (tool calling) estructuradas: seleccion de la funcion adecuada, generacion de argumentos en formato JSON y comportamiento consciente de bloques `<tools>`. El adaptador pesa 8,75 MB y se distribuye como `adapter_model.safetensors`, pensado para fusionarse con el modelo base y no para inferencia autonoma.

El modelo resuelve un problema concreto: los modelos pequenos de 1.5B tienen dificultades para seguir protocolos de function calling de forma consistente, especialmente cuando hay que discriminar entre multiples herramientas o decidir que ninguna aplica. Este adaptador se entrena con datos propios (`sakthai-combined-v6`, `sakthai-combined-v7` y `sakthai-irrelevance-supplement`) para cubrir tanto la seleccion de herramientas como los casos de irrelevancia.

Es relevante ahora porque demuestra que un ajuste LoRA de bajo coste (0,56 % de parametros entrenables) puede mejorar el comportamiento de tool calling en modelos de 1.5B aptos para entornos con recursos limitados. No obstante, el propio autor lo marca como **DEPRECATED (v1)**, sustituido por `sakthai-context-1.5b-tools-sft-v7`, que obtiene 65,6 % en BFCL v3 AST frente a los resultados inferiores de esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) + adaptador PEFT LoRA |
| Parametros totales | 1,54B (modelo base); adaptador ~8,6M entrenables (0,56 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (el adaptador es safetensors; las cuantizaciones se aplican al modelo fusionado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,54B parametros. El ajuste se realiza con PEFT LoRA de rango 16, alpha 32 y dropout 0,1, con los modulos objetivo `q_proj`, `k_proj`, `v_proj` y `o_proj` (las proyecciones de atencion). El entrenamiento es un SFT con *prompt masking*, es decir, la perdida se calcula solo sobre las respuestas del asistente y no sobre los turnos del usuario o del sistema.

Los datos de entrenamiento provienen de tres datasets propios del autor: `sakthai-combined-v6`, `sakthai-combined-v7` y `sakthai-irrelevance-supplement`. Este ultimo esta orientado a ensenar al modelo a no invocar herramientas cuando la consulta no es relevante, un fallo frecuente en modelos pequenos. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si hubo fases de RLHF o DPO posteriores.

## Capacidades

- Generacion de llamadas a herramientas en formato estructurado con etiquetas `<tool_call>` y argumentos JSON.
- Seleccion de herramientas entre un conjunto de funciones disponibles, con comportamiento consciente de bloques `<tools>`.
- Manejo de casos de irrelevancia (no invocar ninguna herramienta cuando la consulta no lo requiere), gracias al dataset de suplemento de irrelevancia.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de conversaciones multi-turno mediante plantilla de chat de Qwen.
- Capacidades multilingues: solo ingles declarado.
- No se documentan capacidades de vision, audio, modo thinking ni razonamiento multi-paso explicito.

## Casos de uso

- **Agentes de atencion al cliente con funciones acotadas**: el adaptador permite que un modelo de 1.5B decida que funcion invocar (consulta de pedido, cambio de direccion, etc.) y genere los argumentos JSON, con la ventaja de caber en GPU de consumo.
- **Asistentes de automatizacion de tareas internas**: integracion en pipelines donde el modelo recibe un bloque `<tools>` con funciones de la empresa y debe elegir la adecuada; el entrenamiento con `sakthai-irrelevance-supplement` reduce las invocaciones espurias.
- **Prototipado rapido de function calling en local**: al ser un adaptador de 8,75 MB sobre un modelo de 1.5B, permite iterar en portatil o estacion de trabajo sin GPU de datacenter.
- **Enrutamiento de consultas a APIs**: el modelo puede clasificar una peticion de usuario y mapearla a una herramienta concreta antes de que un sistema mayor procese la llamada.
- **Evaluacion de pipelines de agentes**: util como modelo de referencia de bajo coste para comparar tecnicas de tool calling antes de escalar a modelos mayores.
- **Despliegue en el borde (edge)**: fusionado con el base y cuantizado, es candidato para entornos con 1-2 GB de VRAM donde no caben modelos de 7B o superiores.

## Benchmarks y rendimiento

Resultados declarados por el autor en SakThai Bench v2 (500 filas, scorer `multiset-selection-v2`). Todos los valores aparecen con `verified: false` en el model-index:

| Metrica | Valor |
|---|---|
| Selection Accuracy | 55,8 |
| Arguments Accuracy | 11,0 |
| Strict Accuracy | 11,0 |
| Held-Out Tool Accuracy | 31,7 |
| Degenerate Outputs | 0 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar. El autor indica ademas que esta version esta superada por `sakthai-context-1.5b-tools-sft-v7`, con 65,6 % en BFCL v3 AST (1.240 filas externas) y 90,6 % en bench-v2 selection.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el modelo base Qwen2.5-1.5B-Instruct en bf16 ocupa aproximadamente 3 GB de pesos; en cuantizacion de 4 bits baja a alrededor de 1 GB. El adaptador anade solo 8,75 MB.
- **GPU recomendadas**: cualquier GPU con 4 GB o mas de VRAM para bf16; GPU de datacenter (A100, H100) no son necesarias para este tamano.
- **Cabe en GPU de consumo**: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso integradas con suficiente memoria compartida en cuantizacion 4 bits.
- **Opciones de despliegue**: transformers + peft para cargar el adaptador; tras fusionar con el base, es compatible con vLLM, llama.cpp, Ollama y TGI (sujeto a la conversion a GGUF del modelo fusionado). El adaptador en si no es desplegable de forma autonoma.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada. La model card sugiere `temperature: 0.3`, `max_new_tokens: 128` y `top_p: 0.9` como parametros de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | BFCL v3 AST | Bench-v2 selection | Licencia |
|---|---|---|---|---|---|---|
| sakthai-context-1.5b-tools (este) | 1,5B | LoRA adapter | No disponible | No disponible | 55,8 | Apache-2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | LoRA adapter | No disponible | 65,6 % | 90,6 % | Apache-2.0 |
| sakthai-context-3b-merged-v6 | 3B | Pesos completos | No disponible | 77,3 % | 89,4 % | Apache-2.0 |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | No disponible | 47,6 % | 84,4 % | Apache-2.0 |

Los datos de BFCL v3 AST y bench-v2 selection de los modelos hermanos provienen de la tabla comparativa de la propia model card. No se dispone de comparativas con modelos externos de la misma categoria (por ejemplo, otros adaptadores de tool calling sobre Qwen2.5-1.5B) en la informacion proporcionada.

## Limitaciones y advertencias

- **Estado deprecado**: la model card marca explicitamente esta version como DEPRECATED (v1); el autor recomienda usar `sakthai-context-1.5b-tools-sft-v7` para trabajo nuevo.
- **Adaptador, no modelo completo**: requiere cargar Qwen/Qwen2.5-1.5B-Instruct y fusionar o aplicar el LoRA; no puede usarse de forma autonoma.
- **Rendimiento bajo en argumentos**: Arguments Accuracy y Strict Accuracy son del 11,0 %, lo que indica que la generacion exacta de argumentos JSON es un punto debil de esta version.
- **Solo ingles**: el campo `language` declara unicamente `en`; el comportamiento en castellano no esta evaluado.
- **Riesgo de alucinacion**: como modelo de 1.5B con SFT, puede inventar nombres de herramientas o argumentos cuando el bloque `<tools>` es ambiguo; el dato de Held-Out Tool Accuracy (31,7 %) sugiere generalizacion limitada a herramientas no vistas.
- **Benchmarks no verificados**: todos los resultados del model-index tienen `verified: false`, por lo que proceden del propio autor y no han sido auditados externamente.
- **Licencia Apache-2.0**: permisiva para uso comercial, pero conviene revisar la licencia del modelo base Qwen2.5-1.5B-Instruct (tambien Apache-2.0) y de los datasets de entrenamiento antes de produccion.
- **Contexto no documentado**: al no indicarse la longitud de contexto en la model card, no se puede garantizar el comportamiento con bloques `<tools>` extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Version recomendada (sft-v7): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo merged recomendado para inferencia: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset sakthai-combined-v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset sakthai-combined-v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset sakthai-irrelevance-supplement: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Benchmark SakThai Bench v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
