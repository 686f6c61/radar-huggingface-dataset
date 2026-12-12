# frsrcom/bursar-9b

## Resumen

Bursar-9B es un ajuste fino (fine-tune) de Qwen/Qwen3.5-9B publicado por el usuario frsrcom en Hugging Face, orientado a la ejecución de pagos en blockchain mediante un agente conversacional. El modelo incorpora, según la model card, una "computadora RISC-V compilada en sus pesos", lo que permite que las comprobaciones exactas de importes, tokens y destinatarios se realicen dentro de las propias capas del modelo en lugar de en código externo. El caso de uso declarado son los pagos x402 en Solana mainnet, con verificación previa a la firma de la transacción.

La propuesta técnica es poco habitual: en lugar de delegar la validación de transacciones a una librería externa, el autor afirma haber compilado una pequeña máquina virtual dentro de los pesos del transformer, de modo que el modelo ejecuta tool calls como `sol ui 5000 6` o `sol fee 2 20000 1` para obtener valores exactos. Según la model card, cada comprobación genera un recibo reproducible y el resultado se usa para decidir APPROVE o STOP antes de firmar con una clave almacenada en el llavero de macOS.

El modelo se distribuye en formato MLX (librería `mlx`), con un tamaño de repositorio de 0,2 GB, lo que sugiere pesos cuantizados o parciales más que el checkpoint completo de 9B. La licencia es Apache 2.0 y el modelo base declarado es Qwen/Qwen3.5-9B. La información pública disponible es escasa: cero descargas, cero likes, sin pipeline declarado y sin idiomas especificados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-9B) con "computadora compilada" en pesos según el autor; no disponible el detalle exacto |
| Parametros totales | 9B (heredados del modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo usa formato MLX; tamano de 0,2 GB sugiere cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (libreria `mlx`); no se indica GGUF ni safetensors |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repositorio | 0,2 GB |
| Fecha de creacion | 2026-11-06 |
| Ultima actualizacion | 2026-11-14 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de 9 mil millones de parametros. El autor no documenta en la model card el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO o SFT). La innovación declarada es la inclusión de una "computadora RISC-V compilada en las capas del modelo", que se invoca mediante tool calls y devuelve valores exactos calculados dentro de los pesos. Según la model card, las comprobaciones de firmware tardan alrededor de 794 ms a 1.062 ms en emulador, mientras que las ejecuciones en vivo sobre un Mac tardan entre 2,8 s y 4,5 s por operación, y hasta unos 55 s para el cálculo de una token account (ATA).

No se especifica si el ajuste fino se realizó con datos de pagos x402, con trazas de tool calling o con ambos. Tampoco se detalla la composición del dataset ni si se aplicaron técnicas de alineación. La model card menciona que el modelo "no ve" la clave de firma, que reside en el llavero de macOS, y que el CLI imprime cada tool call y su resultado para permitir la auditoría. La verificación de la transacción se describe como una comprobación de firmware que valida que haya exactamente un `TransferChecked` del mint y cantidad correctos al token account del destinatario.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.5-9B.
- Tool calling orientado a operaciones de pago: `sol x402 check`, `sol ui`, `sol fee`, `sol ata`, según los ejemplos de la model card.
- Ejecución de una "computadora RISC-V" embebida en los pesos para calcular importes en unidades atómicas, conversiones a unidades UI y fees.
- Verificación de transacciones x402 antes de la firma: comprobación de mint, cantidad, destinatario y fee.
- Decisión binaria APPROVE/STOP basada en reglas (destinatario conocido, límite por pago).
- Generación de recibos reproducibles por cada comprobación.
- Integración con el llavero de macOS para la firma (el modelo no accede a la clave).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Pagos automatizados en Solana mainnet mediante x402: el modelo recibe el 402 de un servidor, invoca sus tool calls para decodificar importe, token, destinatario y fee, y emite APPROVE o STOP antes de que el CLI firme. Es adecuado porque los valores exactos se calculan dentro de los pesos y no dependen de código externo que pueda ser manipulado.
- Defensa frente a prompt injection en respuestas de servidor: si un servidor hostil altera el precio, cambia el destinatario o modifica un carácter de la dirección, el modelo detiene el pago según las reglas. La model card documenta tres ataques de este tipo con resultado STOP.
- Agente de pagos para servicios de API de pago por uso (x402): el modelo puede gestionar el flujo completo de solicitud, verificación y pago de recursos como `citable.run`, con un límite por pago configurable.
- Auditoría y reproducibilidad de pagos: cada comprobación genera un recibo que puede reproducirse, lo que facilita la trazabilidad en entornos donde se exige justificar cada transacción.
- Integración en CLI de monedero para agentes: el modelo se invoca desde `bursar pay <url>` y devuelve una línea de decisión legible, lo que permite incorporarlo a pipelines de agentes que operan con claves en el llavero del sistema.
- Cálculo de token accounts (ATA) para nuevos destinatarios: el modelo computa la dirección de token account una vez y la cachea, de modo que los pagos posteriores la leen sin recalcular.
- Verificación de fees y conversiones de unidades: útil en flujos donde el importe llega en unidades atómicas y debe presentarse en unidades UI antes de la firma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente métricas de latencia de las comprobaciones:

| Operacion | Tiempo declarado |
|---|---|
| Comprobacion de firmware x402 (emulador) | 794 ms - 1.062 ms |
| `sol ui 5000 6` (modelo en vivo, Mac) | 2.881 ms |
| `sol fee 2 20000 1` (modelo en vivo, Mac) | 3.057 ms |
| `sol ui 10001 9` (modelo en vivo, Mac) | 4.556 ms |
| `sol ata` (token account, modelo en vivo, Mac) | 55.155 ms |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de evaluaciones de tool calling.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 0,2 GB en formato MLX, lo que sugiere una cuantización agresiva; un modelo de 9B en 4 bits requiere típicamente entre 5 y 7 GB de memoria unificada o VRAM.
- GPU recomendadas: no disponibles. El autor ejecuta las pruebas "live on a Mac", lo que indica inferencia en Apple Silicon con MLX.
- Compatibilidad con GPU de consumo: probable en Apple Silicon con memoria unificada suficiente; no se confirma para RTX 4090 u otras GPU NVIDIA.
- Opciones de despliegue: MLX (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: las latencias por tool call en vivo sobre Mac oscilan entre 2,8 s y 4,5 s, con 55 s para el cálculo de ATA. No se proporciona throughput agregado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de la misma categoría (agentes de pago o fine-tunes de Qwen3.5-9B). El modelo base Qwen/Qwen3.5-9B podría servir de referencia, pero no se aportan datos comparativos de rendimiento.

## Limitaciones y advertencias

- La model card es fundamentalmente una descripción de producto y una demostración; no incluye detalles de entrenamiento, dataset ni evaluación independiente.
- El repositorio tiene cero descargas y cero likes, y no hay pipeline declarado, lo que dificulta verificar la reproducibilidad de los resultados declarados.
- El tamaño del repositorio (0,2 GB) es muy inferior al esperado para un modelo de 9B en precisión completa, lo que sugiere cuantización o pesos parciales; conviene verificar qué se descarga exactamente.
- Las afirmaciones sobre una "computadora RISC-V compilada en los pesos" no están respaldadas por documentación técnica en la información disponible; deben tratarse como declaraciones del autor.
- No se especifican los idiomas soportados ni el comportamiento multilingüe.
- No se documentan sesgos conocidos ni tasas de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener sus propias condiciones que conviene revisar.
- El modelo está orientado a pagos con claves reales; cualquier fallo en la verificación tiene consecuencias económicas directas. La model card indica que la clave nunca llega al modelo, pero la seguridad del conjunto depende también del CLI y del llavero.
- Las latencias de 2,8-4,5 s por tool call y de 55 s para ATA pueden ser prohibitivas en flujos de pago con requisitos de tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/frsrcom/bursar-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Demo en video (YouTube): https://youtu.be/uNJsN67hZ2E
- Código, pruebas y verificación (GitHub): https://github.com/fraserbrownirl/bursar-near
- Agent briefing (llms.txt): https://github.com/fraserbrownirl/bursar-near/blob/main/llms.txt
- Transcripción del pago a citable.run: docs/runs/pay-citable.txt (en el repositorio de GitHub)
- Transcripción de ataques: docs/runs/attacks.txt (en el repositorio de GitHub)
- Transacción en Solana Explorer: https://explorer.solana.com/tx/2MSFP4BiqvhsxmwJUE9S2iqB8k2sZFAV7fK7rPCDKnxbPeSwfkFFQPp7QYuTHDtbiUNuBmT4aXtecxaMuQ3hiCGo
