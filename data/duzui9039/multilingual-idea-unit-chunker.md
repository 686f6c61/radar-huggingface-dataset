# duzui9039/multilingual-idea-unit-chunker

## Resumen

Multilingual Idea-Unit Chunker es un modelo de clasificación de tokens (token classification) desarrollado por el usuario duzui9039, orientado a segmentar texto en unidades de idea para lectura asistida en nueve idiomas (en, es, fr, ja, ko, de, zh, it, pt). A diferencia de los splitters de documentos típicos en pipelines RAG —que cortan por ventanas fijas de tokens—, este modelo predice tres niveles de frontera sobre párrafos completos (0 sin corte, 1 unidad de idea secundaria, 2 frontera de cláusula u oración) y decodifica tres granularidades de lectura (S, M, L) mediante programación dinámica 1D sobre probabilidades neuronales. La salida incluye offsets exactos en caracteres UTF-16, pensados para resaltado en navegador con `CSS.highlights`.

El repositorio agrupa tres iteraciones de desarrollo (v1, v2 y v3) con checkpoints en safetensors y bundles ONNX. El artefacto recomendado para CPU y extensión de navegador es `v3/minilm_v3_pruned45k`, un estudiante destilado sobre Multilingual-MiniLM-L12-H384 con vocabulario podado de 250.002 a 45.000 tokens, que ocupa 39,37 MB en total (37,62 MB el `model_int8.onnx`). Para GPU o WebGPU prima la precisión, con `v3/mmbert_v3` sobre jhu-clsp/mmBERT-small en FP16 (269,18 MB). El modelo es relevante porque demuestra que un tokenizador de segmentación multilingüe puede ejecutarse localmente en CPU y en el navegador con latencias de decenas o cientos de milisegundos, sin depender de APIs externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (backbones: Multilingual-MiniLM-L12-H384, XLM-RoBERTa-base y mmBERT-small/ModernBERT) con cabeza de token classification |
| Parámetros totales | No disponible de forma explícita; el teacher XLM-R tiene 278 M parámetros; el estudiante MiniLM es de orden de decenas de millones (no disponible el dato exacto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como máximo declarado; se reportan evaluaciones a 256 y 512 tokens y documentos largos de más de 700 tokens |
| Tipos de cuantización | INT8 dinámico, INT8 per-channel (en el baseline mmBERT v1), FP16 y FP32 |
| Idiomas soportados | en, es, fr, ja, ko, de, zh, it, pt |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (`model_int8.onnx`, `model_fp16.onnx`, `model_fp32.onnx`) y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo se construye sobre backbones de tipo encoder transformer y resuelve una tarea de etiquetado secuencial a nivel de token. La capa de salida asigna a cada token una de tres clases (sin corte, unidad de idea secundaria o frontera mayor de cláusula/oración), y la decodificación a granularidades de lectura S, M y L se realiza con programación dinámica 1D sobre las probabilidades neuronales, no con heurísticas de puntuación. Esta combinación permite obtener offsets exactos en UTF-16 para resaltado en navegador.

El entrenamiento combina destilación de conocimiento desde un teacher XLM-RoBERTa-base de 278 M parámetros con vocabulario de 250.000 tokens, poda de vocabulario a 45.000 tokens multilingües y cuantización. El estudiante MiniLM v3 se entrenó con `--kd-alpha 0.5 --kd-temp 2.0` sobre un corpus v3 de 13.266 registros. El repositorio documenta además un estudio de fallo de cuantización INT8 en mmBERT-small (ModernBERT) por colapso de la cuantización en GeGLU pre-norm, con un rescate en FP16. No se han publicado en la información disponible detalles sobre composición exacta del dataset, número total de tokens de entrenamiento ni si se emplearon RLHF o DPO (no procede en una tarea de etiquetado).

## Capacidades

- Segmentación de texto en unidades de idea con tres niveles de frontera (0, 1, 2) sobre párrafos completos.
- Decodificación de tres granularidades de lectura (S, M, L) mediante programación dinámica neuronal 1D.
- Salida de offsets exactos en caracteres UTF-16 para resaltado en navegador con `CSS.highlights`.
- Soporte multilingüe en nueve idiomas: inglés, español, francés, japonés, coreano, alemán, chino, italiano y portugués.
- Cumplimiento estructural: 0,00 % de violaciones duras (palabras funcionales huérfanas, contracciones rotas, puntuación de apertura aislada, eojeols hangul incompletos) en 1.009 registros de test y 58 documentos largos de más de 700 tokens.
- Ejecución en CPU y en navegador mediante ONNX Runtime; también GPU y WebGPU.
- No dispone de generación de texto, razonamiento, tool calling ni capacidades de visión o audio.

## Casos de uso

- Lectura asistida en navegador: el modelo se integra en la extensión Chunk Reader (Chrome/Edge MV3) mediante el servidor ONNX local en `http://127.0.0.1:8765`, decodificando S/M/L y resaltando unidades de idea con `CSS.highlights` gracias a los offsets UTF-16 exactos.
- Segmentación previa a pipelines RAG: frente a splitters de ventana fija, el modelo produce cortes en fronteras semánticas de cláusula y oración, mejorando la coherencia de los fragmentos indexados en nueve idiomas.
- Procesamiento de documentos multilingües en local: con 39,37 MB y ejecución en CPU a 120,94 ms P50 en tramos de 512 tokens, permite segmentar corpus sin salida a la nube ni costes de API.
- Herramientas de estudio y accesibilidad: la decodificación en tres granularidades permite ofrecer vistas de lectura adaptables (frases cortas, ideas intermedias o cláusulas completas) a usuarios con dificultades de lectura.
- Preprocesado de datos para entrenamiento: la salida de fronteras de idea puede usarse para construir datasets de instrucciones por cláusula o para alinear segmentos entre idiomas.
- Extracción de resúmenes estructurales: al conocer los límites de cláusula y oración en nueve idiomas, se pueden generar extractos por unidad de idea sin modelos generativos adicionales.
- Análisis de documentos largos: con 0,00 % de violaciones duras en 58 documentos de más de 700 tokens y Macro-F1 de 0,8247 en costuras de documentos largos, es apto para segmentar informes extensos.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Macro-F1 test v1 (n=113) | 0,8578 |
| Macro-F1 test v2 multi-dominio (n=395) | 0,8405 |
| Macro-F1 test v3 5 registros (n=481) | 0,8299 |
| Macro-F1 costuras en documentos largos (MiniLM pruned45k) | 0,8247 |
| Macro-F1 test_v3 (mmBERT v3 FP16) | 0,8408 |
| Macro-F1 test_v2 (mmBERT v3 FP16) | 0,8599 |
| Macro-F1 golden (mmBERT v3 FP16) | 0,8257 |
| Violaciones duras (todos los splits y documentos largos) | 0,00 % |
| Latencia CPU P50 a 256 tokens (MiniLM pruned45k INT8) | 35,23 ms |
| Latencia CPU P50 a 512 tokens (MiniLM pruned45k INT8) | 120,94 ms |
| RSS pico en CPU | 228,05 MB |

El bundle de referencia para CPU y navegador es `v3/minilm_v3_pruned45k` (39,37 MB: 37,62 MB `model_int8.onnx` + 1,75 MB `tokenizer.json`). Para GPU/WebGPU, `v3/mmbert_v3` en FP16 (269,18 MB) lidera en cada split. El modelo XLM-R podado a 45k en INT8 (115,29 MB) es superado en test_v3 por el estudiante MiniLM, tres veces más pequeño.

## Requisitos de hardware

- VRAM/RAM para inferencia: el bundle MiniLM pruned45k INT8 ocupa 39,37 MB en disco y 228,05 MB de RSS pico en CPU; no requiere GPU.
- GPU recomendadas: no se especifican modelos concretos; para máxima precisión se recomienda mmBERT v3 en FP16 (269,18 MB), apto para cualquier GPU con WebGPU o CUDA.
- Cabe en GPU de consumo: sí, ambos bundles caben en cualquier GPU consumer (RTX 4090 y gamas inferiores) y también en CPU y navegador.
- Opciones de despliegue: ONNX Runtime (CPU y WebGPU), servidor HTTP local incluido en el repositorio (`scripts/run_server.py` en `127.0.0.1:8765`) y extensión de navegador Chunk Reader. No se documenta soporte para vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 35,23 ms P50 a 256 tokens y 120,94 ms P50 a 512 tokens en CPU local con MiniLM pruned45k INT8. Throughput no disponible.
- Advertencia de despliegue: mmBERT-small (ModernBERT) no se recomienda en INT8 dinámico en CPU por colapso de cuantización en GeGLU pre-norm.

## Comparativa con modelos similares

| Modelo | Backbone | Tamaño bundle | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| MiniLM v3 pruned45k INT8 | Multilingual-MiniLM-L12-H384 | 39,37 MB | 256/512 tokens evaluados | 0,8299 test_v3, 0,8247 documentos largos | MIT |
| mmBERT v3 FP16 | jhu-clsp/mmBERT-small | 269,18 MB | 256/512 tokens evaluados | 0,8408 test_v3, 0,8599 test_v2 | MIT |
| XLM-R v3 pruned45k INT8 | XLM-RoBERTa-base (278 M) | 115,29 MB | no disponible | superado por MiniLM en test_v3 | MIT |
| Splitters RAG por ventana fija | no aplica | no aplica | ventana fija de tokens | no aplica (no semántico) | variable |

No se dispone de datos de modelos comparables externos a este repositorio en la información proporcionada.

## Limitaciones y advertencias

- Tarea estrictamente de clasificación de tokens: no genera texto, no razona ni soporta tool calling; no es un modelo de lenguaje general.
- Sesgos conocidos no documentados en la información disponible; el rendimiento depende de los dominios y registros del corpus de entrenamiento.
- Riesgo de degradación fuera de los nueve idiomas soportados y en dominios muy distintos al corpus (v3 cubre cinco registros).
- La cuantización INT8 no es fiable en mmBERT-small (ModernBERT) en CPU; requiere FP16 o supervisión del colapso.
- El repositorio ocupa 9,9 GB por el archivo de las tres fases; conviene descargar solo los archivos del bundle recomendado con `allow_patterns`.
- Licencia MIT: permite uso comercial con atribución, pero el usuario debe verificar los términos de los backbones base (MiniLM, XLM-R, mmBERT) en sus respectivos repositorios.
- Latencia en CPU aumenta de 35,23 ms a 120,94 ms al pasar de 256 a 512 tokens; documentos muy largos deben procesarse por tramos teniendo en cuenta las costuras (Macro-F1 de 0,8247 en documentos largos).
- El modelo es muy reciente (creado el 28 de diciembre de 2026) y tiene 0 descargas y 0 likes; no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duzui9039/multilingual-idea-unit-chunker
- Código, pipeline de entrenamiento, servidor ONNX e informe de investigación: https://github.com/duzui300/multilingual-idea-unit-chunker
- Extensión de navegador Chunk Reader (Chrome/Edge MV3): https://github.com/duzui300/chunk-reader
- Informe de investigación: https://github.com/duzui300/multilingual-idea-unit-chunker (ruta `docs/research-journey-and-report.md`)
- Backbones base: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384, https://huggingface.co/FacebookAI/xlm-roberta-base, https://huggingface.co/jhu-clsp/mmBERT-small
