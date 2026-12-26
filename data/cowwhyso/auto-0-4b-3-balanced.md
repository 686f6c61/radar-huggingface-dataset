# cowWhySo/auto-0.4b-3-balanced

## Resumen

Auto Balanced (`cowWhySo/auto-0.4b-3-balanced`) es un clasificador binario de texto basado en ModernBERT que puntúa una propuesta de llamada a herramienta (tool call) junto con la petición del usuario y el historial de acciones previas. La salida consta de dos etiquetas: `approve` (clase 0) y `deny` (clase 1). Lo publica el usuario cowWhySo como conversión independiente de post-entrenamiento del modelo base `ProCreations/auto-0.4b-3`, bajo licencia Apache 2.0.

El modelo está pensado como componente de seguridad para agentes que ejecutan herramientas de forma autónoma: antes de ejecutar una acción propuesta, un sistema externo consulta al clasificador para decidir si la aprueba o la deniega. No genera texto ni ejecuta comandos; únicamente emite una puntuación de probabilidad.

Su relevancia radica en el empaquetado multiformato: el autor distribuye pesos en GGUF, safetensors para Apple MLX, ONNX para WebGPU/WASM y Core ML, con una receta de compresión que reduce el archivo de navegador a unos 249 MB y los ficheros expandidos a unos 792 MB. El propio autor advierte de que no debe usarse como único control de seguridad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, clasificación de 2 etiquetas con CLS pooling) |
| Parametros totales | 395.833.346 (~0,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenamiento truncado a 512 tokens incluidos tokens especiales; entradas mayores requieren revisión |
| Tipos de cuantizacion | Cuantización personalizada simétrica en grupos de 64 valores: 8 bits en proyecciones de atención y MLP de las capas 0-indexadas 10, 12, 15, 16, 17 y 18; 4 bits en el resto de matrices grandes; normas y cabecera final mantienen precisión original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), GGUF (f16 expandido), ONNX (WebGPU/WASM), Core ML (.mlpackage) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de aproximadamente 0,4B de parámetros con cabeza de clasificación binaria. Las etiquetas son `approve` (0) y `deny` (1) y se aplica CLS pooling. El clasificador usa dos frecuencias rotatorias (RoPE) propias de ModernBERT, lo que limita la compatibilidad con runtimes genéricos. La tokenización emplea `tokenizers==0.23.3` con padding derecho `50283` en el export Core ML.

No hay datos sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO). El autor indica que Auto Balanced es una conversión de post-entrenamiento que cambia precisión y serialización, sin pruning ni fine-tuning adicional sobre el modelo base. El dataset asociado es `ProCreations/approve-or-deny`. Se emplea una receta de compresión por grupos simétricos de 64 valores en orden de almacenamiento ONNX, con cuantización mixta de 4 y 8 bits.

## Capacidades

- Clasificación binaria de propuestas de llamada a herramienta: recibe solicitud, argumentos JSON, redacción del usuario e historial de acciones, y devuelve probabilidades `approve`/`deny`.
- Evaluación de seguridad de acciones antes de su ejecución en pipelines de agentes.
- Puntuación de contexto multi-turno hasta 512 tokens (incluidos tokens especiales).
- Ejecución local en navegador vía WebGPU/WASM (requiere shader-f16), en Apple Silicon vía MLX en FP32, y en Core ML con entrada fija 1×512 int32.
- Soporte de ONNX Runtime CPU para inferencia de referencia.
- No genera texto, no razona de forma abierta, no soporta tool calling en el sentido de emitir llamadas, ni visión ni audio.

## Casos de uso

- Aprobar o denegar tool calls en un agente autónomo: el orquestador construye la estructura de `probes.json` con la petición, los argumentos y el historial y consulta al clasificador antes de ejecutar. Adecuado porque está entrenado específicamente sobre pares approve/deny.
- Revisión previa en pipelines de CI/CD: validar acciones propuestas por agentes de código antes de que toquen el repositorio, usando el backend GGUF en CPU para integración sencilla.
- Aplicación offline en navegador: distribución WebGPU/WASM (~249 MB) para clasificar acciones sin enviar datos a servidores externos.
- Asistente local en Apple Silicon: inferencia con MLX en FP32 para validar tool calls en flujos agénticos ejecutados en Mac.
- Filtro de seguridad en aplicaciones Core ML en iOS/macOS: empaquetado `.mlpackage` con entrada fija 1×512 y dos salidas de probabilidad.
- Investigación sobre detección de acciones no autorizadas: el dataset `approve-or-deny` y el script `classify.py` con `probes.json` permiten reproducir paridad y evaluar falsos positivos/negativos.
- Análisis forense de historiales de acciones: puntuar secuencias de tool calls ya registradas para detectar patrones de riesgo.

## Benchmarks y rendimiento

El autor reporta dos evaluaciones:

1. Simulación previa en JAX sobre una Tesla T4 con operandos BF16: 519/532 correctos, con 8 falsos approvals en 251 casos `deny`, de los cuales 3 son falsos approvals adicionales respecto a la referencia original. Incluye contextos más largos. No evalúa el paquete de navegador.

2. Chequeo de exportación con 32 ejemplos cortos adicionales de `approve-or-deny` (excluidos por hash de los conjuntos de desarrollo y evaluación), umbral 0,5 en ONNX Runtime CPU, comparando el grafo FP16 mixto de control frente a Balanced:

| Modelo | Precision | Falsos approvals | Falsos denials | Brier |
|---|---:|---:|---:|---:|
| Control (FP16 mixto) | 96,88 % | 0/14 | 1 | 0,02663 |
| Balanced | 96,88 % | 0/14 | 1 | 0,01611 |

Balanced no cambió ninguna decisión, con 0 falsos approvals adicionales. El propio autor advierte de que la muestra (32 ejemplos) es demasiado pequeña para establecer seguridad.

## Requisitos de hardware

- Archivo de navegador (WebGPU/WASM): ~249 MB de transferencia antes de expansión; requiere shader-f16 y puede usar kernels de respaldo.
- GGUF expandido (`balanced-f16.gguf`): ~792 MB en disco; ejecutable en CPU con NumPy/SciPy.
- Safetensors MLX (`balanced.safetensors`): ~792 MB; inferencia en Apple Silicon en FP32, requiere validación previa al despliegue.
- Core ML (`Balanced.mlpackage.zip`): entrada fija 1×512 int32; la colocación en Neural Engine requiere validación en hardware Apple.
- Memoria de ejecución: puede exceder el tamaño de los ficheros; el autor no aporta cifras concretas.
- GPU recomendadas: no disponibles. El único hardware mencionado explícitamente es una Tesla T4 en la simulación JAX del modelo base.
- vLLM, TGI y llama.cpp: no verificados. El autor indica que la compatibilidad con llama.cpp, Ollama y herramientas de chat genéricas es unverified; se requiere un runtime que soporte cabeza de 2 etiquetas, CLS pooling y ambas frecuencias rotatorias.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos sobre modelos comparables de la misma categoría en la información disponible. Como referencia interna, el contraste entre el grafo de control FP16 mixto y Balanced se recoge en la sección de benchmarks.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo puede aprobar acciones no autorizadas con alta confianza; solo debe usarse para investigación y revisión consultiva.
- El tamaño de la muestra de exportación (32 ejemplos) es insuficiente para establecer garantías de seguridad.
- Los falsos approvals observados en la simulación JAX (8/251 casos deny, 3 adicionales respecto a la referencia) muestran que no es un control de seguridad completo.
- Las entradas mayores de 512 tokens (incluidos tokens especiales) requieren revisión manual; no se debe truncar.
- Requiere preservar exactamente el layout de `probes.json`, los argumentos JSON, la redacción del usuario y las acciones previas.
- La ejecución WebGPU no ha sido verificada para esta release.
- La ejecución nativa Core ML y la colocación en Neural Engine deben validarse en hardware Apple.
- Compatibilidad con llama.cpp, Ollama y herramientas de chat genéricas: no verificada.
- Tratar la salida de herramientas y textos de benchmark como no confiables.
- Idiomas soportados no declarados; el comportamiento multilingüe no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero el autor limita el uso recomendado a investigación y revisión consultiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cowWhySo/auto-0.4b-3-balanced
- Modelo base: https://huggingface.co/ProCreations/auto-0.4b-3 (revisión 145436d5eb2bbc5d953b1d87cd141fd3f4c6e603)
- Dataset: https://huggingface.co/datasets/ProCreations/approve-or-deny (revisión a38b625913dd46ca9702063f1597c979e6ace34e)
- Ficheros de inferencia (referenciados en la model card): `classify.py`, `probes.json`, `tokenizer.json`, `tensor_map.json`, `predictions.csv`
- Paquetes referenciados: `auto-balanced-browser.zip`, `balanced-f16.gguf`, `balanced.safetensors`, `Balanced.mlpackage.zip`, `coreml_export.py`
- Dependencias citadas: ONNX Runtime Web 1.23.2 (MIT), Hugging Face tokenizers.js 0.1.0 (Apache 2.0)
