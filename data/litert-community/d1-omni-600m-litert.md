# litert-community/d1-omni-600M-LiteRT

## Resumen

d1-omni-600M es un modelo de decisión desarrollado por LiquidAI, post-entrenado para realizar decisiones de una sola pasada sobre texto, imágenes y audio. No es un modelo generativo al uso: recibe un estado (texto, imagen o audio) y un conjunto de preguntas con opciones nombradas, y devuelve una respuesta por pregunta leída directamente de la distribución de probabilidad del modelo sobre las opciones, sin generar texto libre. Esta ficha cubre la conversión a LiteRT publicada por litert-community, que empaqueta el modelo base en formato `.tflite` para inferencia en dispositivo.

La relevancia de esta conversión radica en su orientación a edge y on-device: los grafos están cuantizados en fp16 para los pesos con cómputo en float32, y el repositorio incluye un host de referencia en Python que gestiona las llamadas `system_one()` y `probabilities()`. Con 600M parámetros y un tamaño de repositorio de 6,5 GB (aunque solo se descargan los grafos necesarios), el modelo está pensado para clasificación y enrutamiento de decisiones en entornos con recursos limitados.

El modelo base es LiquidAI/d1-omni-600M, y esta versión LiteRT mantiene el tokenizador original sin cambios. Soporta 15 idiomas y se distribuye bajo la licencia LFM Open License v1.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decisión basado en LFM2 (Liquid AI), con torre de visión SigLIP2 y encoder de audio; convertido a LiteRT (`.tflite`) |
| Parametros totales | 600M (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 4.096 posiciones (buckets de 128, 256, 512, 1.024, 2.048 y 4.096) |
| Tipos de cuantizacion | Pesos en fp16, cómputo en float32; tabla de embeddings en float32 en los grafos de decisión |
| Idiomas soportados | en, de, es, fr, it, nl, pl, pt, ar, hi, ja, ru, tr, vi, zh |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | `.tflite` (LiteRT); el modelo base también se publica en GGUF |

## Arquitectura y entrenamiento

El modelo base es un modelo de decisión de LiquidAI construido sobre la familia LFM2, post-entrenado específicamente para decisiones de una sola pasada sobre texto, imágenes y audio. La conversión a LiteRT separa el modelo en doce grafos: seis grafos de decisión con distintas longitudes máximas (de 128 a 4.096 posiciones), una torre de visión SigLIP2 (171,6 MB), un proyector de visión (16,8 MB) y cuatro encoders de audio para clips de hasta 5, 10, 20 y 30 segundos (entre 221,1 y 242,9 MB). Todos los grafos almacenan los pesos de las capas totalmente conectadas en fp16 y computan en float32; en los grafos de decisión, la tabla de embeddings se mantiene en float32. Las capas de normalización que desbordan fp16 se reescriben en una forma segura para fp16.

El entrenamiento del modelo base no está detallado en la información disponible (número de tokens, composición del dataset, uso de RLHF/DPO). La innovación técnica destacable es el paradigma de decisión: en lugar de generar texto, el modelo lee cada respuesta de su distribución sobre las opciones de la pregunta, usando marcadores de máscara en posiciones concretas de la secuencia de entrada. El host de referencia construye una fila de identificadores por pregunta con la estructura `<|startoftext|> <|reserved_7|> estado <|reserved_8|> instrucciones`, seguida de las opciones y sus máscaras, y selecciona el bucket de longitud más pequeño que cubre la petición.

## Capacidades

- Decisión de una sola pasada sobre texto: clasificación y enrutamiento mediante preguntas con opciones nombradas (tipo `noul` para sí/no o `choice` para selección entre criterios).
- Decisión sobre imágenes: la torre de visión SigLIP2 procesa un recorte por llamada y el proyector lo integra en la secuencia.
- Decisión sobre audio: encoders dedicados para clips de hasta 5, 10, 20 y 30 segundos.
- Salida de distribuciones de probabilidad crudas por pregunta mediante `probabilities()`, en el orden de las opciones.
- Multilingüe: 15 idiomas (en, de, es, fr, it, nl, pl, pt, ar, hi, ja, ru, tr, vi, zh).
- No genera texto libre: `output_tokens` es siempre 0; las respuestas se leen de la distribución.
- Ejecución en CPU con XNNPACK (4 hilos por defecto) o en acelerador GPU, abriendo cada grafo a la precisión que indica `contract.json`.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del cliente y preguntas de tipo `choice` con criterios (facturación, técnico, fraude) y devuelve el equipo asignado; es adecuado porque la decisión es de una sola pasada y no requiere generación de texto.
- Clasificación de intención en asistentes de voz: con el encoder de audio de hasta 5 o 10 segundos, se puede determinar si el hablante pide una acción concreta (pregunta tipo `noul`) en un dispositivo con recursos limitados.
- Moderación de contenido visual: la torre SigLIP2 y el proyector permiten responder preguntas sobre una imagen (por ejemplo, qué animal aparece) mediante opciones predefinidas, útil en pipelines de verificación automática.
- Detección de solicitudes de reembolso: con una pregunta `noul` sobre el estado de texto, el modelo decide si el cliente pide un reembolso, integrándose en flujos de atención al cliente con contexto de hasta 4.096 posiciones.
- Filtrado y triaje en edge: al ejecutarse con LiteRT en CPU o GPU de dispositivo, puede clasificar entradas localmente sin enviar datos a la nube, lo que reduce latencia y mejora la privacidad.
- Verificación de calidad de conversión: el repositorio incluye `verify.py`, que ejecuta los fixtures públicos y compara con las probabilidades float32 del proveedor, útil para validar despliegues en producción antes de sustituir el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio incluye un conjunto de comprobación público con las probabilidades float32 del proveedor: 242 registros de texto, 5 de imagen y 6 de audio. El criterio de aceptación de la conversión es max |Δp| ≤ 0,02, media |Δp| ≤ 0,002, el mismo argmax en toda fila cuyo margen top-2 de referencia supere 0,02 y ausencia de valores no finitos.

## Requisitos de hardware

- VRAM estimada: cada grafo de decisión ocupa aproximadamente 896 MB en disco (fp16); la torre de visión 171,6 MB, el proyector 16,8 MB y los encoders de audio entre 221 y 243 MB. Solo es necesario cargar los grafos que usen las peticiones.
- GPU recomendadas: no se especifican modelos concretos; el host permite `accelerator="gpu"` para abrir cada grafo a la precisión indicada en `contract.json`.
- CPU: ejecución con XNNPACK y 4 hilos por defecto, sin necesidad de PyTorch (dependencias: numpy, tokenizers, Pillow, soundfile, ai-edge-litert).
- Cabe en GPU de consumo: el tamaño de los grafos (menos de 1 GB cada uno) sugiere que es viable en GPUs consumer, aunque no se detallan modelos concretos.
- Opciones de despliegue: LiteRT (`.tflite`) con el host de referencia en Python; el modelo base también está disponible en GGUF para otras herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| d1-omni-600M-LiteRT | 600M | 4.096 | `.tflite` | LFM Open License v1.0 | Decisión multimodal on-device |
| LiquidAI/d1-omni-600M | 600M | no disponible | safetensors (modelo base) | LFM Open License v1.0 | Modelo original del que deriva esta conversión |
| LiquidAI/d1-omni-600M-GGUF | 600M | no disponible | GGUF | LFM Open License v1.0 | Misma familia en formato GGUF para otras herramientas |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: solo responde a preguntas con opciones predefinidas; no es adecuado para tareas generativas.
- Las respuestas se leen de la distribución sobre las opciones, por lo que la calidad depende del diseño de las preguntas y criterios.
- Una fila de más de 4.096 posiciones no está soportada (el bucket máximo es 4.096).
- La licencia LFM Open License v1.0 impone restricciones que deben revisarse antes de uso comercial.
- No se detallan sesgos conocidos ni tasas de alucinación en la información disponible; al no generar texto, el riesgo de alucinación se traslada a la selección de opciones.
- El repositorio ocupa 6,5 GB en total, aunque solo se necesitan los grafos utilizados; conviene planificar el almacenamiento en dispositivos edge.
- La conversión se valida con tolerancias (max |Δp| ≤ 0,02), por lo que puede haber diferencias menores frente al modelo original en float32.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/d1-omni-600M-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
- Versión GGUF: https://huggingface.co/LiquidAI/d1-omni-600M-GGUF
