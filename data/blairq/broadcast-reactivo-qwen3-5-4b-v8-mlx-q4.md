# BlairQ/broadcast-reactivo-qwen3.5-4b-v8-mlx-q4

## Resumen
`broadcast-reactivo-qwen3.5-4b-v8-mlx-q4` es un ajuste fino del modelo base Qwen/Qwen3.5-4B, publicado por el usuario BlairQ, orientado exclusivamente a manejar el servidor MCP de la aplicación Broadcast Appliance (un aparato de emisión en vivo basado en GStreamer, WebRTC y rack de audio). El modelo recibe un prompt estructurado con el estado del aparato y una petición dictada en cabina, y devuelve la llamada completa a una de las 108 herramientas MCP disponibles, o bien deriva la petición al asistente grande, pide un dato faltante o responde charla.

La relevancia del modelo es operativa: está optimizado para latencia inferior a un segundo en hardware local (Mac M1 Pro con MLX), mediante reutilización de caché de una cabeza fija de ~8.200 tokens, lectura anticipada del estado y una cabeza MTP entrenada que genera hasta 3 tokens por paso. Se distribuye en formato MLX cuantizado a 4 bits (con las capas no cuantizadas en fp16) e incluye la torre de visión de Qwen3.5, por lo que puede procesar capturas de salida, fuentes o multiview.

El autor advierte explícitamente de que no es un modelo de uso general: fuera de Broadcast Appliance no funciona como chat ni como tool calling genérico, ya que espera el prompt, el estado y el catálogo de herramientas definidos en `prompt.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-4B, con torre de visión y cabeza MTP adicional |
| Parametros totales | 4B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la cabeza fija del prompt ocupa ~8.200 tokens) |
| Tipos de cuantizacion | MLX 4 bits, capas no cuantizadas en fp16; existe variante GGUF publicada aparte |
| Idiomas soportados | Español (castellano rioplatense de cabina) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más `mtp.safetensors` para la cabeza MTP |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con torre de visión. El ajuste fino se aplicó únicamente sobre la parte de texto, de modo que la torre de visión conserva el comportamiento del modelo base. Según la model card, el entrenamiento se realizó sobre el dominio específico de Broadcast Appliance: peticiones de cabina, estados del aparato y el catálogo de 108 herramientas MCP, con el formato nativo de tool calling de Qwen3.5.

Como innovaciones técnicas destacables, el autor menciona una cabeza MTP (multi-token prediction) entrenada específicamente para este modelo, que permite escribir hasta 3 tokens por paso, y el diseño del prompt en dos partes: una cabeza fija de ~8.200 tokens idéntica byte a byte que se procesa una sola vez y cuya caché se reutiliza en cada petición, más una cola variable con el estado y el pedido. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades
- Generación de llamadas completas a herramientas en el formato nativo de tool calling de Qwen3.5, con nombre de herramienta y argumentos.
- Selección entre 108 herramientas del servidor MCP del aparato (oradores, sala, cámaras, escenas, audio, gráficos, fuentes, salidas, YouTube, prompter, etc.).
- Derivación al asistente grande cuando la petición no es de su competencia.
- Solicitud de dato faltante (`falta_dato`) cuando la petición está incompleta.
- Respuesta en texto para charla conversacional.
- Capacidad de visión: procesa imágenes (capturas de salida, fuentes o multiview) con la torre de visión de Qwen3.5.
- Comprensión de castellano rioplatense de cabina.
- Decodificación acelerada mediante cabeza MTP (hasta 3 tokens por paso).

## Casos de uso
- Control de audio en directo: el operador dicta «bajale 4 a la música» y el modelo emite la llamada MCP con la herramienta de audio y el argumento relativo correspondiente; el aparato valida y aplica el cambio sobre el valor real.
- Cambio de fuentes y cámaras en emisión: peticiones como «poné la cámara 2» se traducen en la llamada MCP de conmutación de fuente, con latencia inferior a un segundo gracias a la caché de la cabeza fija.
- Gestión de escenas y gráficos: el modelo selecciona la herramienta de escena o gráfico adecuada entre las 108 disponibles y rellena los argumentos según el estado actual del aparato.
- Diagnóstico rápido de incidencias: ante «está acoplando», el modelo identifica la herramienta de audio pertinente o deriva al asistente grande si la resolución requiere razonamiento más complejo.
- Control de YouTube y prompter: peticiones sobre la salida de YouTube o el prompter se resuelven con llamadas directas a las herramientas MCP correspondientes.
- Inspección visual de la emisión: el modelo puede describir capturas de la salida, de una fuente o del multiview usando la torre de visión heredada de Qwen3.5-4B.
- Enrutamiento de peticiones fuera de dominio: cuando el operador pide algo que excede las herramientas locales, el modelo emite `derivar` para pasar la petición al asistente grande, evitando ejecuciones erróneas.

## Benchmarks y rendimiento
Resultados publicados en la model card (medidos contra plantillas apartadas con estados nuevos y un banco de orientación de 1.423 frases):

| Metrica | bf16 | MLX q4 |
|---|---:|---:|
| Argumentos exactos (plantillas nunca vistas) | 89,0 % | 90,2 % |
| Herramienta correcta (ídem) | 92,0 % | 91,5 % |
| Formato válido | 100,0 % | 100,0 % |
| `falta_dato` cuando corresponde | 83,3 % | 75,0 % |
| Banco · precisión al elegir | 76,5 % | 78,2 % |
| Banco · cobertura | 89,5 % | 89,4 % |
| Banco · derivado | 90,1 % | 90,2 % |
| Examen (105 casos) | 77,1 % | 76,2 % |

Latencia medida en una Mac M1 Pro con MLX sobre 92 pedidos reales (6 estados del aparato × 23 frases): primer token 332 ms y llamada completa 780 ms, frente a 1.412 ms sin las optimizaciones de caché de cabeza, lectura anticipada del estado y cabeza MTP. En charla general, la pérdida es de 0,42 por token sobre respuestas del modelo base no entrenadas, y contesta charla con una llamada en el 0 % de los casos.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 3,4 GB en formato MLX 4 bits, lo que da una referencia del espacio en memoria necesario para los pesos.
- GPU recomendadas: Apple Silicon con MLX (medido en Mac M1 Pro); para la variante GGUF, el autor indica soporte en Linux y Windows mediante llama.cpp.
- Cabe en GPU de consumo: sí, por el tamaño de 4B en 4 bits; no se especifican modelos concretos de GPU NVIDIA.
- Opciones de despliegue: MLX (`mlx_vlm.load` con imágenes, `mlx_lm.load` solo texto), `ba-modelo` (mlx-swift-lm) en la Mac con la cabeza MTP de `mtp.safetensors`, y llama.cpp mediante la variante GGUF publicada aparte.
- Latencia y throughput: primer token 332 ms y llamada completa 780 ms en Mac M1 Pro con MLX sobre 92 pedidos reales; sin las optimizaciones, 1.412 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| broadcast-reactivo-qwen3.5-4b-v8-mlx-q4 | 4B | no disponible | Tool calling MCP para Broadcast Appliance, multimodal | Apache 2.0 | Hugging Face (MLX) y variante GGUF |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo multimodal generalista | no disponible en la información | Hugging Face |
| broadcast-reactivo-qwen3.5-4b-v8-GGUF | 4B | no disponible | Misma especialización, para llama.cpp | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- No es un modelo de uso general: fuera de Broadcast Appliance no sirve como chat ni como tool calling genérico, ya que depende del prompt, el estado y el catálogo de herramientas definidos en `prompt.json`.
- El rendimiento inferior a un segundo exige procesar la cabeza fija una sola vez y reutilizar su caché; sin esa optimización cada petición vuelve a leer ~8.200 tokens.
- La métrica de `falta_dato` cae del 83,3 % en bf16 al 75,0 % en MLX q4, lo que indica una degradación notable en la detección de datos faltantes tras la cuantización.
- El modelo está entrenado para castellano rioplatense de cabina; no hay información sobre su comportamiento en otros idiomas o registros.
- Riesgo de alucinación en nombres de herramientas o argumentos: el aparato mitiga esto validando la llamada contra el esquema (`agent/ArgumentosLocales`) y bloqueando lo que no se puede validar, pero el modelo en sí no garantiza validez semántica.
- La huella del esquema de cada herramienta se compara con la del servidor MCP (`modelo.json`); si el esquema cambia, el modelo puede no conocer la herramienta actualizada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento fuera del dominio de entrenamiento.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BlairQ/broadcast-reactivo-qwen3.5-4b-v8-mlx-q4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante GGUF: https://huggingface.co/BlairQ/broadcast-reactivo-qwen3.5-4b-v8-GGUF
- Repositorio Broadcast Appliance: https://github.com/blairq/broadcast-appliance
- Documentación MCP: https://github.com/blairq/broadcast-appliance/blob/master/docs/funciones/MCP.md
- Documentación del modelo local: https://github.com/blairq/broadcast-appliance/blob/master/docs/modelos/voz-modelo-local.md
- Catálogo de modelos: https://github.com/blairq/broadcast-appliance/blob/master/datos/modelos-catalogo.json
