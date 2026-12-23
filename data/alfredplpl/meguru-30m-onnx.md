# alfredplpl/Meguru-30M-onnx

## Resumen

Meguru-30M-onnx es la version cuantizada a INT8 y exportada a ONNX del modelo de conversacion en japones Meguru-30M, desarrollado por el usuario alfredplpl. Se trata de un modelo de 30 millones de parametros con arquitectura de tipo "looped transformer" (meguru_looped), pensado para generar respuestas de dialogo en japones en entornos con recursos muy limitados. El modelo base fue entrenado sobre los datasets nu-dialogue/real-persona-chat y KantaHayashiAI/ClimbMix-Ja.

La relevancia de esta variante radica en su huella: el archivo ONNX pesa 40,8 MB frente a los 116,5 MB del checkpoint FP32 original (una reduccion aproximada del 65%). Funciona con el execution provider de CPU de ONNX Runtime, sin necesidad de PyTorch, lo que permite ejecutar un chatbot japones en practicamente cualquier maquina. Su contexto maximo es de 512 tokens (entrada mas salida) y el vocabulario tiene 20.000 tokens. Es un modelo experimental, no un asistente de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles compartidos (meguru_looped), 42 capas, 8 cabezas de atencion, dimension de cabeza 64 |
| Parametros totales | 30M (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrada + salida) |
| Tipos de cuantizacion | INT8 dinamica (ONNX Runtime); el modelo base esta en FP32 |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 18), 40,8 MB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer con pesos compartidos entre bucles ("looped"), con 42 capas, 8 cabezas de atencion y dimension de cabeza 64. La exportacion a ONNX consolida en un unico initializer los pesos que cada bucle comparte, generando un grafo de opset 18 que posteriormente se cuantiza de forma dinamica a INT8 con ONNX Runtime. El modelo base se entreno sobre dos datasets: nu-dialogue/real-persona-chat (dialogos con persona) y KantaHayashiAI/ClimbMix-Ja. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La interfaz ONNX expone cuatro tensores: `ids` (int64, `[1, input_tokens]`), `past` (float32, `[42, 2, 1, 8, cached_tokens, 64]`), `logits` (float32, `[1, 20000]`) y `present` (float32, `[42, 2, 1, 8, cached_tokens + input_tokens, 64]`). El segundo eje del cache KV corresponde a K y V en ese orden. En la primera pasada se alimenta el prompt completo con un `past` de longitud 0; en las siguientes se pasa un token generado y el `present` anterior. El script `chat.py` ejecuta un turno por argumento y referencia como maximo las dos ultimas idas y vueltas en el formato de rol japones del modelo original.

## Capacidades

- Generacion de texto en japones orientada a dialogo conversacional.
- Gestion de conversaciones multi-turno con cache KV y hasta dos intercambios previos de contexto.
- Formato de rol japones para estructurar turnos de usuario y asistente.
- Control de muestreo mediante temperatura, top-k y numero maximo de tokens nuevos.
- Ejecucion en CPU sin dependencias de PyTorch, solo con ONNX Runtime.
- No dispone de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Chatbot japones embebido en dispositivos de bajo consumo: el modelo cabe en 40,8 MB y corre en CPU, por lo que puede integrarse en Raspberry Pi, moviles o navegadores mediante ONNX Runtime Web para un asistente conversacional basico en japones.
- Prototipado rapido de interfaces de dialogo: sirve para validar pipelines de chat (formato de turnos, cache KV, muestreo) antes de escalar a modelos mayores, gracias a su baja latencia y a la ausencia de requisitos de GPU.
- Educacion y demostraciones de transformers: con 30M de parametros y pesos compartidos entre bucles, es un caso de estudio manejable para explicar arquitecturas looped y cuantizacion dinamica INT8.
- Generacion de respuestas de personaje en japones: entrenado sobre real-persona-chat, puede usarse en juegos de texto o demos de角色 conversacional con personalidad fija y contexto corto.
- Filtrado o clasificacion ligera de turnos conversacionales: su bajo coste permite ejecutarlo en paralelo para tareas auxiliares de generacion de respuestas candidatas en japones.
- Pruebas de cuantizacion y comparativas de calidad: util como banco de pruebas para medir el impacto de la cuantizacion INT8 frente al modelo FP32 original en tareas de dialogo japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en ejecucion CPU; en GPU el modelo ocupa menos de 100 MB en INT8.
- GPU recomendadas: cualquiera con soporte ONNX Runtime (no se especifican modelos concretos); el modelo esta disenado para CPU.
- Cabe en cualquier GPU consumer y en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU execution provider), con el script `chat.py` incluido; compatible con cualquier runtime que cargue ONNX opset 18.
- Latencia y throughput estimados: no disponibles; por el tamano (30M, INT8) se espera inferencia en milisegundos por token en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Meguru-30M-onnx | 30M | 512 | ja | MIT | ONNX INT8 |
| Meguru-30M (base) | 30M | 512 | ja | MIT | safetensors/PyTorch FP32 (116,5 MB) |
| Modelos de dialogo japones de menor tamano | no disponible | no disponible | ja | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de dialogo japones de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de 30M de parametros: la calidad de las respuestas es limitada y no apta para produccion sin evaluacion previa.
- La cuantizacion INT8 puede alterar el texto de las respuestas respecto al modelo FP32 original.
- Contexto maximo de 512 tokens (entrada + salida) y solo dos intercambios previos de referencia: insuficiente para conversaciones largas.
- Solo soporta japones; no hay capacidades multilingues.
- Riesgo de alucinacion y de respuestas incoherentes por el tamano reducido y los datos de dialogo.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las restricciones de atribucion y uso de los datasets de entrenamiento en la model card del modelo base.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/alfredplpl/Meguru-30M-onnx
- Modelo base: https://huggingface.co/alfredplpl/Meguru-30M
- Revision fija del modelo base: https://huggingface.co/alfredplpl/Meguru-30M/tree/90894a32ae5ab74d409dac4329a35d0581270236
- Dataset nu-dialogue/real-persona-chat: https://huggingface.co/datasets/nu-dialogue/real-persona-chat
- Dataset KantaHayashiAI/ClimbMix-Ja: https://huggingface.co/datasets/KantaHayashiAI/ClimbMix-Ja
