# AmanoShizukikun/NSLM-2-90M-1224-ONNX

## Resumen

NSLM-2-90M-1224-ONNX es la exportación a formato ONNX de NSLM-2-90M-1224, un modelo de lenguaje pequeño de 90 millones de parámetros orientado a generación de texto y conversación en chino tradicional, inglés y japonés. Lo publica el usuario AmanoShizukikun bajo licencia Apache-2.0 y está pensado para ejecutarse en dispositivos con recursos limitados: móviles, placas embebidas, ordenadores convencionales y navegadores.

La relevancia de esta versión está en su despliegue: incluye grafos prefill y decode separados, un build int8 con cuantización por canal (7 bits) y un build fp16 para onnxruntime-web con soporte WebGPU. Con un repositorio de 1,0 GB y variantes de entre 161 MB y 425 MB, permite inferencia local en cliente sin servidor, cosa que los formatos estándar de pesos de PyTorch no facilitan.

La model card remite al modelo original para la descripción, los datos de entrenamiento, la evaluación y las limitaciones, por lo que varios detalles técnicos de arquitectura y entrenamiento no están disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformador de 90M segun el nombre del modelo; detalles no publicados en esta model card) |
| Parametros totales | 90M (segun el identificador NSLM-2-90M-1224) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 4.096 por defecto, hasta 65.536 (KV cache dinámico compartido); en el build WebAssembly para CPU, las capas locales retienen solo los últimos 128 tokens de KV |
| Tipos de cuantizacion | int8 por canal (7 bits), float32, float16 |
| Idiomas soportados | zh (chino tradicional), en, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos prefill y decode; `model.onnx.data` compartido en `web-fp16/`) |

Variantes publicadas en el repositorio:

| Ubicacion | Precision | Tamano | Concordanza de siguiente token con fp32 |
|---|---|---|---|
| Raiz | int8 (cuantizacion por canal, 7 bits) | 161 MB + 175 MB de grafo decode | 93,5% |
| `fp32/` | float32 | 425 MB + 17 MB de grafo decode | 100% (igual que PyTorch) |
| `web-fp16/` | float16 (navegador) | 188 MB (cuatro grafos comparten pesos) | CPU 100%, WebGPU 98,9% |

## Arquitectura y entrenamiento

No se han publicado en esta model card los detalles de arquitectura ni de entrenamiento; la documentación remite a la página del modelo base NSLM-2-90M-1224. Lo que sí se documenta es el empaquetado de inferencia: cada variante incluye un grafo `model.onnx` de prefill y un grafo `decode.onnx` opcional para generación token a token (más rápido, con mayor consumo de disco y memoria), con KV cache compartido de longitud dinámica.

La exportación web (`ns-onnx-web/3`, descrita en `ns_web.json`) separa `model.onnx`/`decode.onnx` para CPU con WebAssembly y `model.gpu.onnx`/`decode.gpu.onnx` para WebGPU, compartiendo los pesos en `model.onnx.data`. El repositorio incluye además `ns_export.json`, que describe los tensores de entrada, salida y estado, y `capabilities.json`, con la tabla de herramientas que el modelo ha aprendido.

Las cifras de fidelidad de la cuantización se midieron posición a posición frente a fp32: 384 tokens de 12 conversaciones para int8 y 181 posiciones de 6 conversaciones para `web-fp16/`.

## Capacidades

- Generación de texto y conversación multi-turno en chino tradicional, inglés y japonés.
- Tabla de herramientas aprendida (`capabilities.json`), lo que indica soporte de uso de herramientas o function calling, aunque no se detalla la interfaz.
- Inferencia en cliente en navegador mediante onnxruntime-web, con aceleración WebGPU o CPU (WebAssembly).
- Ejecución en Android y Windows mediante la aplicación NS-LM, y en Python con `nslm.runtime.engine.load_engine(<carpeta>, backend="onnx")`.
- Servidor de inferencia incluido en el repositorio (`scripts/deploy/nslm_server.py`).
- Contexto extensible hasta 65.536 tokens (4.096 por defecto) en los grafos ONNX, con la limitación de 128 tokens de KV en capas locales para el build WebAssembly.
- Etiquetado con la advertencia `not-for-all-audiences`, sin detalle del tipo de contenido que la motiva.

## Casos de uso

- Chat local en navegador: el build `web-fp16/` se carga con onnxruntime-web en páginas estáticas; con WebGPU usa la GPU del cliente y, si no está disponible, cae a CPU. Adecuado para demos sin backend, como la aplicación de chat publicada por el autor.
- Aplicaciones móviles offline: el build int8 (161 MB + 175 MB de decode) cabe en un APK o paquete de Windows y se puede ejecutar sin conexión con la app NS-LM, que verifica el hash de los archivos.
- Dispositivos embebidos y placas: los 90M de parámetros y las variantes de 161-425 MB permiten ejecución en placas con poca memoria usando onnxruntime y el grafo de decode para reducir trabajo por token.
- Prototipado de asistentes conversacionales en tres idiomas: el modelo cubre zh/en/ja y puede gestionar diálogos multi-turno con el KV cache de 4.096 tokens por defecto.
- Evaluación de pipelines con uso de herramientas: `capabilities.json` expone la tabla de herramientas aprendida, útil para probar integraciones de function calling en local antes de pasar a modelos mayores.
- Servicio de inferencia ligero en red interna: `scripts/deploy/nslm_server.py` permite levantar el modelo con backend ONNX y exponerlo para pruebas de integración o como fallback cuando no hay acceso a modelos en la nube.
- Control de calidad de cuantización: la comparación posición a posición con fp32 incluida en la documentación (93,5% para int8, 98,9%-100% para fp16) sirve como referencia para validar exportaciones propias con la misma metodología.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se documentan medidas de concordanza de la cuantización con fp32:

| Variante | Metrica | Valor |
|---|---|---|
| int8 (7 bits por canal) | Concordanza de siguiente token con fp32 | 93,5% (384 posiciones, 12 conversaciones) |
| `fp32/` | Concordanza de siguiente token con PyTorch fp32 | 100% |
| `web-fp16/` (CPU) | Concordanza con PyTorch fp32 | 100% (181 posiciones, 6 conversaciones) |
| `web-fp16/` (WebGPU) | Concordanza con PyTorch fp32 | 98,9% |

## Requisitos de hardware

- VRAM/RAM estimada: alrededor de 425 MB de pesos en fp32 más el grafo decode (17 MB) y el KV cache; 188 MB en `web-fp16/`; 161 MB en int8 más 175 MB de grafo decode.
- GPU recomendadas: no se especifican. La aceleración documentada es WebGPU en navegador; para escritorio o servidor se usa onnxruntime, sin listado de GPUs probadas.
- GPU de consumo: por tamaño, los builds caben con holgura en cualquier GPU de consumo e incluso en CPU; no hay datos de rendimiento específicos por modelo.
- Opciones de despliegue: onnxruntime (Python, con `backend="onnx"`), onnxruntime-web (CPU por WebAssembly y GPU por WebGPU), app NS-LM en Android y Windows, y servidor `scripts/deploy/nslm_server.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de benchmarks del modelo ni listado de alternativas en la información proporcionada, por lo que la comparativa de rendimiento no está disponible. A nivel de especificaciones publicadas:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NSLM-2-90M-1224-ONNX | 90M | 4.096 por defecto, 65.536 maximo (128 en capas locales WebAssembly) | Apache-2.0 | ONNX (int8, fp16, fp32) | Hugging Face, app Android/Windows, demo web |
| NSLM-2-90M-1224 | 90M (segun identificador) | no disponible | Apache-2.0 | no disponible en esta ficha | Hugging Face |
| Otros modelos de ~100M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Con 90M de parámetros, la capacidad de razonamiento, conocimiento factual y coherencia en contextos largos es previsiblemente limitada; no hay evaluación publicada que lo cuantifique.
- Riesgo de alucinación: no se documentan medidas de fiabilidad ni evaluación de alucinación.
- Idiomas: soporte declarado para zh (tradicional), en y ja; el español no figura entre los idiomas soportados.
- Contexto en navegador: el build WebAssembly para CPU retiene solo los últimos 128 tokens de KV en las capas locales, lo que recorta la memoria efectiva aunque el KV cache global admita hasta 65.536.
- Fidelidad de cuantización: int8 presenta un 6,5% de discrepancia de siguiente token frente a fp32; para máxima fidelidad al modelo original hay que usar `fp32/`.
- Etiqueta `not-for-all-audiences`: la model card no detalla el motivo, así que se debe revisar el modelo base antes de desplegar en productos con público general.
- Licencia: Apache-2.0 permite uso comercial con atribución y sin garantía; no hay restricciones adicionales declaradas.
- Documentación incompleta: arquitectura, datos de entrenamiento, benchmarks y limitaciones remiten al modelo base y no están cubiertos en esta ficha.
- Repositorio recién publicado (0 descargas, 0 likes en el momento de la consulta), sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmanoShizukikun/NSLM-2-90M-1224-ONNX
- Modelo base: https://huggingface.co/AmanoShizukikun/NSLM-2-90M-1224
- Demo en navegador (chat con Nagato Sakura): https://amanoshizukikun.github.io/apps/sakura-chat/
- Repositorio de código: https://github.com/AmanoShizukikun/NSLM-2
