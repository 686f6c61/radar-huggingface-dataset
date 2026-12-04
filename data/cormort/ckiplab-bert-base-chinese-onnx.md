# cormort/ckiplab-bert-base-chinese-onnx

## Resumen

cormort/ckiplab-bert-base-chinese-onnx es una exportación a ONNX con cuantización dinámica int8 del modelo ckiplab/bert-base-chinese, un BERT base entrenado por CKIP Lab (Academia Sinica) para chino tradicional. El repositorio no entrena pesos nuevos: únicamente convierte el `BertForMaskedLM` original al formato ONNX (opset 14) y aplica cuantización dinámica per-channel QUInt8 sobre las operaciones `MatMul`, `Gemm` y `Gather`, reduciendo el peso a unos 120 MB.

El objetivo declarado es la corrección semántica de textos en chino tradicional directamente en el navegador mediante `onnxruntime-web` (WASM), sin necesidad de backend. El pipeline es `fill-mask`: el modelo predice el token enmascarado y permite detectar sustituciones léxicas inadecuadas en una frase.

Es relevante para desarrolladores que necesiten una herramienta ligera de proofreading chino desplegable en cliente, con inferencia local y sin dependencias de servidor, aunque la licencia GPL-3.0 del modelo original condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder bidireccional) |
| Parámetros totales | no disponible en la información proporcionada (BERT base estándar: ~110 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (BERT base estándar: 512 tokens) |
| Tipos de cuantización | int8 (QUInt8 dinámica per-channel) |
| Idiomas soportados | chino tradicional (zh) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, opset 14) + `vocab.txt` (WordPiece, 21.128 tokens) |

## Arquitectura y entrenamiento

El modelo base es un BERT base de CKIP Lab, un encoder transformer bidireccional con vocabulario WordPiece de 21.128 tokens adaptado al chino tradicional. La tarea para la que se exporta es `BertForMaskedLM`, es decir, predicción de token enmascarado, no generación autoregresiva.

Esta versión concreta no incluye reentrenamiento ni ajuste fino: el autor aplica cuantización dinámica per-channel QUInt8 sobre `MatMul`, `Gemm` y `Gather`, con `attn_implementation="eager"` y exportación a opset 14. No se documentan en la model card los datos de entrenamiento originales (número de tokens, composición del corpus, uso de RLHF/DPO), por lo que deben consultarse en la ficha del modelo base.

## Capacidades

- Predicción de token enmascarado (fill-mask) en chino tradicional.
- Corrección semántica y léxica: detectar palabras inadecuadas en contexto comparando la predicción del modelo con el token original.
- Representaciones contextuales de frases en chino tradicional (encoder bidireccional).
- Inferencia en navegador mediante `onnxruntime-web` con backend WASM.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta generación de texto libre (no es un modelo causal).
- No soporta visión, audio ni modo thinking.
- Monolingüe: solo chino tradicional.

## Casos de uso

- Corrección ortográfica y semántica en el navegador: enmascarar cada token de una frase y comprobar si la predicción del modelo discrepa del original, señalando posibles errores sin enviar texto a un servidor.
- Editores de texto web para chino tradicional: integrar el ONNX en un editor con `onnxruntime-web` para ofrecer sugerencias de sustitución léxica en tiempo real.
- Herramientas de escritura offline o con privacidad estricta: al ejecutarse en WASM en el cliente, el contenido del usuario no sale del dispositivo.
- Preprocesado de corpus chinos: usar las predicciones fill-mask para detectar variantes léxicas anómalas o errores de conversión simplificado-tradicional en pipelines de limpieza de datos.
- Extensiones de navegador: empaquetar los ~120 MB del modelo en una extensión para revisión de textos en páginas web.
- Prototipado rápido de tareas de comprensión en chino: extraer embeddings contextuales del encoder para clasificación o similitud semántica en aplicaciones ligeras.
- Demos educativas: ilustrar cómo funciona un modelo enmascarado y la cuantización int8 en un entorno sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU y navegador: el modelo corre en WASM vía `onnxruntime-web`, sin GPU.
- VRAM: no aplica para el despliegue objetivo; en memoria del navegador ocupa del orden de los 120 MB de pesos más overhead de runtime.
- GPU: no es necesaria; opcionalmente puede ejecutarse en servidor con `onnxruntime` sobre CPU.
- Cabe en cualquier equipo consumer, incluidos portátiles modestos y móviles, por el tamaño reducido del modelo.
- Opciones de despliegue: `onnxruntime-web` (WASM, objetivo del autor), `onnxruntime` (Python/C++), y conversión adicional a otros runtimes si se requiere.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cormort/ckiplab-bert-base-chinese-onnx | ~110 M (BERT base) | no disponible (estándar 512) | ONNX int8 | GPL-3.0 | Hugging Face |
| ckiplab/bert-base-chinese (original) | ~110 M | no disponible (estándar 512) | PyTorch | GPL-3.0 | Hugging Face |
| bert-base-chinese (Google) | ~110 M | 512 | PyTorch/TF | Apache 2.0 | Hugging Face |

La diferencia principal frente al original es el formato ONNX int8 y el tamaño reducido (~120 MB), que habilita inferencia en navegador. Frente a `bert-base-chinese` de Google, la licencia GPL-3.0 es más restrictiva para uso comercial.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial puede obligar a liberar el código derivado bajo la misma licencia; revisar antes de integrar en productos propietarios.
- Solo chino tradicional: no cubre chino simplificado ni otros idiomas.
- Tarea limitada a fill-mask: no genera texto ni mantiene conversaciones.
- Riesgo de alucinación léxica: las predicciones de token enmascarado pueden ser plausibles pero incorrectas en contextos especializados o dominios técnicos.
- Sesgos heredados del corpus de entrenamiento original de CKIP Lab, no documentados en esta ficha.
- La cuantización int8 puede degradar ligeramente la precisión respecto al modelo en fp32; no se publican métricas de esa pérdida.
- Repositorio con 0 descargas y 0 likes: madurez y mantenimiento no verificados.
- No se documentan límites de longitud de secuencia en la model card; asumir el estándar de BERT (512 tokens) hasta confirmarlo.

## Enlaces

- Hugging Face: https://huggingface.co/cormort/ckiplab-bert-base-chinese-onnx
- Modelo base: https://huggingface.co/ckiplab/bert-base-chinese
- CKIP Lab (Academia Sinica): https://huggingface.co/ckiplab
