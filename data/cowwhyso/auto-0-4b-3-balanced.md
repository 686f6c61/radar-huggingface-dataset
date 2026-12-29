# cowWhySo/auto-0.4b-3-balanced

## Resumen

Auto 0.4B-3 Balanced es un clasificador de llamadas a herramientas (tool-call classifier) basado en ModernBERT y desarrollado por el usuario cowWhySo, publicado en Hugging Face el 26 de diciembre de 2026. Recibe tres entradas —la acción propuesta por un agente, la petición del usuario y las acciones previas— y devuelve una puntuación de denegación (deny score). El harness o arnés del agente conserva en todo momento la autoridad final sobre la ejecución de cada herramienta.

El modelo está orientado a la seguridad de agentes locales: actúa como una puerta de enganche (gate.mjs) que filtra llamadas a herramientas antes de que se ejecuten. Es un derivado cuantizado de ProCreations/auto-0.4b-3, entrenado sobre el dataset ProCreations/approve-or-deny, y se distribuye en múltiples formatos para distintos entornos de ejecución: navegador (WebGPU/WASM con ONNX), CPU (GGUF), Apple Silicon (MLX) y Core ML.

Su relevancia actual reside en la combinación de un tamaño muy reducido (el modelo de referencia tiene 396M de parámetros y las variantes se probaron también a 150M) con una precisión del 97,56% (519/532) sobre ejemplos retenidos, lo que permite ejecutar la política de aprobación de herramientas íntegramente en local, incluso en el navegador, sin depender de servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (clasificador tipo encoder, text-classification) |
| Parametros totales | No disponible; el recuento de parámetros del repo está sin verificar y la model card cita una referencia de 396M y variantes de 150M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la build Core ML usa una entrada fija de 1 × 512 tokens |
| Tipos de cuantizacion | Mezcla W4/W8 con grupos de 64 (variante Balanced); el repo incluye además F16 expandido (GGUF), FP16 ONNX con operaciones FP32 y FP16 ML Program |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (WebGPU/WASM), GGUF (CPU), safetensors (MLX), ML package (Core ML) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ModernBERT de tipo encoder, especializada en clasificación de texto y extracción de características. No es un modelo generativo: produce una puntuación de denegación a partir de la acción propuesta, la petición del usuario y el historial de acciones previas. La variante Balanced parte de una base cuantizada W4 con grupos de 64 y aplica mayor precisión (W8) a seis de las capas, lo que eleva el tamaño de los pesos en 36,8 MB respecto a la cuantización uniforme W4 G64.

Según los datos del autor, el estudio comparativo se realizó con JAX sobre una Tesla T4, con el modelo de referencia de 396M y el de 150M en pesos sin cuantizar y FP32, y las simulaciones de cuantización en BF16 con acumulación FP32. El dataset de entrenamiento es ProCreations/approve-or-deny. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card advierte de que expandir los pesos cuantizados a mayor precisión no recupera la información perdida durante la cuantización.

## Capacidades

- Clasificación binaria de llamadas a herramientas a partir de un umbral de denegación ajustable (el análisis documentado usa un umbral de 0,50).
- Puntuación de acciones propuestas por agentes combinando la acción, la petición del usuario y las acciones previas.
- Integración como puerta de control (gate) en arneses de agentes locales mediante gate.mjs.
- Ejecución completamente local en navegador (WebGPU o WASM en CPU), escritorio (CPU con GGUF), Apple Silicon (MLX) y Core ML.
- Demo de clasificación offline incluida en el paquete ZIP del navegador, que nunca ejecuta la acción propuesta.
- Capacidad de evaluar paneles de prueba (ocho sondas rápidas y casos de evaluación completos con múltiples pasadas).
- No dispone de generación de texto, razonamiento multi-paso, visión, audio ni soporte multilingüe documentado.

## Casos de uso

- Seguridad de agentes locales: el modelo actúa como filtro previo a la ejecución de cualquier herramienta. Dada la acción propuesta y el contexto de la conversación, devuelve una puntuación de denegación con la que el arnés decide si bloquea la llamada, con una precisión del 97,56% en los ejemplos retenidos.
- Almacén de herramientas (tool store): el modelo recibiría las peticiones y las llamadas entrantes para aprobar o rechazar automáticamente cada operación antes de que el sistema la ejecute.
- Arneses de agentes en navegador: el paquete WebGPU/WASM (302,1 MB) permite desplegar la política de aprobación íntegramente en el cliente, sin envío de datos a servidores externos, con una reconstrucción del grafo ONNX (793,4 MB) una vez por sesión.
- Asistente de escritorio en Apple Silicon: la variante MLX (791,8 MB) o Core ML (569,9 MB en ZIP, 792,9 MB descomprimido, entrada fija de 512 tokens) puede ejecutarse en local en macOS para filtrar acciones sensibles como escritura de archivos o llamadas de red.
- Eliminación de falsas aprobaciones en pipelines de automatización: la variante Balanced reduce las falsas aprobaciones de 33 a 8 frente a la cuantización uniforme W4 G64 sobre los mismos 532 ejemplos, a cambio de solo 36,8 MB adicionales.
- Despliegue en entornos con restricciones de memoria: el modelo cabe en menos de 250 MB de pesos estimados (68,8% menos que la referencia de 396M) manteniendo el acuerdo en 526/532 decisiones, lo que lo hace apto para dispositivos embebidos o portátiles modestos.
- Audición y evaluación de políticas de herramientas: el panel de casos de evaluación con tres pasadas y la exportación a JSON permiten reproducir comparativas de cuantización y umbrales antes de elegir la variante a producción.

## Benchmarks y rendimiento

Los datos de benchmark publicados por el autor proceden de 532 ejemplos retenidos, con un umbral de denegación de 0,50 y definiciones: FA (false approvals) = aprobaciones entre 251 etiquetas de denegación, FD (false denials) = denegaciones entre 281 etiquetas de aprobación.

| Variante | Tamaño estimado de pesos | Aciertos sobre 532 | Falsas aprobaciones | Nuevas falsas aprobaciones |
|---|---|---|---|---|
| Referencia 396M (FP32) | No disponible | No disponible | No disponible | No disponible |
| W8 G64 | No disponible | — | 7 | 0 |
| Balanced (W4 G64 + W8 en 6 capas) | 68,8% menos que la referencia de 396M | 519/532 (97,56%) | 8 | 3 |
| W4 G64 uniforme | No disponible (+36,8 MB frente a Balanced) | No disponible | 33 | No disponible |
| Referencia 150M | 299,3 MB | No disponible | 16 | No disponible |
| 150M W4 G64 | 79,6 MB | 96,24% | 14 | No disponible |

Respecto a la concordancia con la referencia: W8 G64 cambió una decisión e introdujo cero nuevas falsas aprobaciones; Balanced cambió seis decisiones e introdujo tres, acordando en 526/532 decisiones; W8 G64 necesitó 161,1 MB adicionales para obtener siete falsas aprobaciones. El autor indica que el estudio JAX completo cubrió 19 configuraciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- No cabe esperar requisitos de VRAM altos: la variante Balanced tiene pesos estimados del 68,8% del tamaño de la referencia de 396M, y la variante 150M W4 G64 usa 79,6 MB.
- Tamaños de archivo descargables: ONNX WebGPU/WASM 302,1 MB (ZIP de app), weights.bin 248,9 MB, GGUF F16 793,6 MB, MLX safetensors 791,8 MB, Core ML 569,9 MB (ZIP).
- En navegador, el grafo ONNX reconstruido ocupa 793,4 MB una vez por sesión; hay que reservar memoria adicional para buffers y asignaciones del runtime.
- GPU recomendadas: no hay una lista publicada; el estudio de cuantización se ejecutó en una Tesla T4. Para navegador se requiere un adaptador WebGPU con soporte de shader-f16; en su defecto, se recomienda la ruta WASM en CPU.
- Cabe en GPU consumer y en CPU consumer: cualquier equipo con GPU integrada o básica puede ejecutar la variante WASM; en Apple Silicon se dispone de MLX y Core ML. No se documentan latencias ni throughput estimados.
- Opciones de despliegue: servidor HTTP local sirviendo la carpeta webgpu (Chrome o Edge), MLX con classify.py, GGUF con classify.py, Core ML con check.py en macOS, y el helper gate.mjs para integrar en arneses. La model card no menciona vLLM, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Auto 0.4B-3 Balanced | Referencia 396M / variantes 150M (recuento sin verificar) | No disponible (Core ML fijo 512) | 519/532 (97,56%), 8 falsas aprobaciones | Apache 2.0 | Hugging Face, formatos ONNX/GGUF/MLX/Core ML |
| Auto 0.4B-3 W8 G64 | Mismo base | No disponible | 7 falsas aprobaciones, 1 cambio frente a la referencia | Apache 2.0 | Variante del mismo estudio, no se indica empaquetado propio |
| Auto 0.4B-3 150M W4 G64 | 150M | No disponible | 96,24%, 14 falsas aprobaciones, 79,6 MB | No disponible | Checkpoint separado, no incluido en este repo |
| Referencia 396M | 396M | No disponible | No disponible | No disponible | Base del modelo, ProCreations/auto-0.4b-3 |

No se han encontrado en la información disponibles modelos comparables de terceros en la misma categoría (clasificadores ModernBERT de tool-call gate). Los datos comparativos anteriores proceden del propio estudio del autor.

## Limitaciones y advertencias

- El recuento de parámetros del repo está sin verificar; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- La expansión de pesos cuantizados (F16, FP16, FP32) no recupera la información perdida en la cuantización: las decisiones pueden diferir de la referencia (Balanced introdujo 3 nuevas falsas aprobaciones y 6 cambios respecto a la referencia de 396M).
- El modelo es un clasificador y no un generador: no razona ni ejecuta acciones; el arnés conserva siempre la autoridad sobre cada llamada a herramienta.
- El umbral de denegación (0,50 en los estudios) afecta directamente al equilibrio entre falsas aprobaciones y falsas denegaciones; no se documentan umbrales óptimos para producción.
- El ajuste especificado al dataset ProCreations/approve-or-deny puede sesgar el modelo hacia la distribución de ese corpus; no se documentan evaluaciones fuera de dominio ni idiomas distintos del inglés.
- La variante de navegador ejecuta un grafo expandido, por lo que un tamaño de transferencia menor no implica aritmética de baja precisión más rápida.
- La longitud de contexto máxima no está documentada; la build Core ML fija 512 tokens.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan condiciones adicionales del dataset de entrenamiento.
- No se han publicado benchmarks estándar ni evaluaciones de sesgo; el riesgo de alucinación no aplica al no ser un modelo generativo, pero sí el riesgo de clasificación errónea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cowWhySo/auto-0.4b-3-balanced
- Modelo base: ProCreations/auto-0.4b-3 (referenciado como base_model; sin URL expresa en la información)
- Paquete de navegador (ZIP): https://huggingface.co/cowWhySo/auto-0.4b-3-balanced/resolve/main/auto-balanced-browser.zip?download=true
- Carpeta WebGPU: https://huggingface.co/cowWhySo/auto-0.4b-3-balanced/tree/main/webgpu
- Helper de integración gate.mjs: https://huggingface.co/cowWhySo/auto-0.4b-3-balanced/blob/main/webgpu/gate.mjs
- Pesos del navegador: https://huggingface.co/cowWhySo/auto-0.4b-3-balanced/resolve/main/webgpu/weights.bin?download=true
- GGUF F16: https://huggingface.co/cowWhySo/auto-0.4b-3-balanced/resolve/main/gguf/balanced-f16.gguf?download=true
- MLX safetensors: https://huggingface.co/cowWhySo/auto-0.4b-3-balanced/resolve/main/mlx/balanced.safetensors?download=true
- Core ML (ZIP): https://huggingface.co/cowWhySo/auto-0.4b-3-balanced/resolve/main/Balanced.mlpackage.zip?download=true
- Checksums SHA-256: https://huggingface.co/cowWhySo/auto-0.4b-3-balanced/blob/main/SHA256SUMS
- Recipe: https://huggingface.co/cowWhySo/auto-0.4b-3-balanced/blob/main/recipe.json
- Datos de benchmark: https://huggingface.co/cowWhySo/auto-0.4b-3-balanced/tree/main/evidence
