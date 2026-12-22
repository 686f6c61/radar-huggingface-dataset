# AIconjured/Qwen4-35b-HauhauCS-Balanced-NVFP4

## Resumen

Qwen4-35b-HauhauCS-Balanced-NVFP4 es una cuantización en formato NVFP4 de 4 bits del modelo Qwen4-35B-A3B en su variante Uncensored-HauhauCS-Balanced, un fine-tune sin restricciones de contenido del modelo base experimental Qwen4-35B-A3B (arquitectura `qwen4exp`, MoE con aproximadamente 56.400 millones de parámetros totales y unos 3.000 millones activos). Lo publica el usuario AIconjured en Hugging Face y está pensado para ejecutarse de forma nativa en GPUs NVIDIA Blackwell (RTX 50-series, sm_120), donde NVFP4 es un tipo de cómputo de primera clase.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamaño en hardware de consumo: reduce el archivo de pesos de ~60,5 GB (fuente Q8_K_P) a ~40 GB, un 33% menos, manteniendo la precisión mediante escalas de entrada derivadas de una matriz de importancia (imatrix) con política `imatrix-rms`. Conserva la capa MTP inline (`blk.40`, `nextn_predict_layers=1`) para decodificación especulativa y soporta hasta 1.048.576 tokens de contexto según el máximo del modelo base.

Es relevante ahora porque combina tres tendencias: cuantización de punto flotante de 4 bits orientada a Blackwell, MoE con activación dispersa (~3B activos) y variantes "uncensored" para casos de uso sin filtros de contenido. El pipeline declarado es `image-text-to-text`, con soporte para inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (MoE con capa MTP inline, 912 tensores) |
| Parametros totales | 56.376.754.192 (~56,4B) |
| Parametros activos | ~3B (según model card) |
| Longitud de contexto | Hasta 1.048.576 tokens (máximo del modelo) |
| Tipos de cuantizacion | NVFP4 (4-bit float, 1 signo + 2 exponente + 1 mantisa, escala compartida por tensor) con escalas de entrada derivadas de imatrix; tensores sensibles en Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo único `Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Q8-K-P-NVFP4-EngramQ8.gguf`, 42.683.354.784 bytes) |
| Dimension de embedding | 2048 |
| Tamano del repo | 43,6 GB |
| SHA256 del archivo | `83cbf30d46938438008098c38088dfe51d3179746a2222bc4c92420fd677a8c8` |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento nuevo. Parte de `Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Q8_K_P` (GGUF de 60,5 GB más mmproj), que a su vez es un fine-tune de la comunidad HauhauCS sobre el modelo base Qwen4-35B-A3B. La arquitectura es estructuralmente idéntica al base: `qwen4exp`, 912 tensores, capa MTP inline en `blk.40` con `nextn_predict_layers=1`, y un tensor `per_layer_token_embd` de 20,75 GB (el "engram"). La etiqueta "uncensored" se refiere a los datos de fine-tune, no a un cambio de arquitectura.

El proceso de cuantización usó el fork `advanced-gguf-quantizer` (AGQ) con un parche "Fix A" (commit `4b7c9cadd`) que garantiza que cada tensor NVFP4 reciba sus `.scale` e `.input_scale`; sin él faltaban 110 tensores de escala y el modelo no cargaba en Ollama. Primero se generó una imatrix nueva con `llama-imatrix` sobre un corpus de calibración de 1.293.436 bytes (145 chunks, contexto 2048, ~1,5 horas en CPU con 16 hilos), y después se ejecutó `llama-quantize` con `--nvfp4-input-scale-policy imatrix-rms`, `--tensor-type-file hauhau-engram-q8.types`, embeddings en Q8_0 y tipo `nvfp4 16`. La verificación estructural confirmó 451 pesos NVFP4 con sus 451 `.scale` y 451 `.input_scale`, además de la capa MTP preservada. La cuantización se realizó en 2× RTX 5060 Ti 16 GB (Blackwell sm_120) con 16 hilos de CPU.

## Capacidades

- Generación de texto conversacional y multimodal (pipeline image-text-to-text, con mmproj en la fuente).
- Razonamiento y matemáticas (capacidad heredada del modelo base Qwen4-35B-A3B; no hay benchmarks publicados en la información disponible).
- Generación de código y soporte de tool calling / function calling (heredado del base; no detallado en la model card).
- Capacidades de agente y razonamiento multi-paso mediante contexto largo (hasta 1.048.576 tokens) y decodificación especulativa con la capa MTP inline.
- Multilingüe limitado a inglés y chino.
- Variante "uncensored": fine-tune orientado a instruction-following sin restricciones de contenido.
- Compatible con Ollama (0.40.23, llama.cpp b13085) y llama.cpp; etiqueta `endpoints_compatible`.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con contexto muy largo (hasta 1M tokens) para mantener historial completo de incidencias; el MoE con ~3B activos reduce el coste por token en inferencia.
- Generación de código en producción: integración en pipelines de CI/CD mediante tool calling y function calling heredados del base, con decodificación especulativa (MTP) para bajar latencia.
- Asistentes de agente multi-paso: planificación y ejecución de tareas largas aprovechando la ventana de 1M tokens y el formato conversacional.
- Procesamiento de documentos largos en inglés y chino: resumen, extracción y QA sobre contratos, informes o artículos extensos sin trocear.
- Aplicaciones de visión-lenguaje: descripción de imágenes, VQA y extracción de información visual usando el pipeline image-text-to-text y el mmproj de la fuente.
- Despliegue local en estaciones de trabajo Blackwell: inferencia nativa NVFP4 en RTX 50-series sin sobrecoste de dequantización, útil para prototipado y entornos sin nube.
- Investigación sobre alineación y censura: el fine-tune "uncensored" sirve para estudiar comportamiento sin filtros y comparar con el base Qwen4-35B-A3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta verificación estructural (451 tensores NVFP4 con escalas completas, MTP presente), pruebas de carga en CPU y pruebas de generación superadas, sin métricas de calidad (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: ~40 GB de pesos NVFP4 más overhead de contexto y KV cache; el repo ocupa 43,6 GB. Con contexto largo la KV cache crece de forma significativa.
- GPU recomendadas: NVIDIA Blackwell (RTX 50-series, sm_120) para cómputo NVFP4 nativo; la cuantización se generó en 2× RTX 5060 Ti 16 GB (32 GB totales), lo que sugiere que cabe en configuraciones multi-GPU de 32 GB o en una GPU única de 48 GB o más.
- Cabe en consumer GPU: sí, en configuraciones multi-GPU Blackwell como 2× RTX 5060 Ti 16 GB; no cabe en una RTX 4090 24 GB ni en una RTX 5090 32 GB en una sola tarjeta con contexto largo.
- Opciones de despliegue: Ollama 0.40.23 (llama.cpp b13085) verificado; llama.cpp. No se menciona soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card no reporta tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35b-HauhauCS-Balanced-NVFP4 (este) | 56,4B totales / ~3B activos | 1.048.576 | NVFP4 + Q8_0 selectivo | apache-2.0 | Hugging Face, 1662 descargas |
| Qwen4-35B-A3B (base) | 56,4B totales / ~3B activos | 1.048.576 | Original (no cuantizado) | apache-2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Q8_K_P | 56,4B totales / ~3B activos | 1.048.576 | Q8_K_P (~60,5 GB) | apache-2.0 | Hugging Face (fuente de esta cuantización) |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes; las diferencias conocidas son de formato de cuantización, tamaño de archivo (40 GB frente a 60,5 GB) y ausencia de filtros de contenido en la variante HauhauCS.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un fine-tune "uncensored" es previsible que reproduzca contenido sensible o inapropiado sin filtros, lo que exige moderación externa en producción.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación publicada de fiabilidad ni de tasas de alucinación.
- Limitaciones de contexto e idioma: solo inglés y chino; aunque el contexto máximo es de 1.048.576 tokens, la calidad efectiva en ventanas muy largas no está verificada y la KV cache puede exceder la VRAM disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de un fine-tune de la comunidad HauhauCS sobre Qwen4-35B-A3B; conviene revisar la licencia del base y del fine-tune por si imponen condiciones adicionales.
- Caveat de producción: NVFP4 requiere GPUs Blackwell para cómputo nativo; en hardware anterior el rendimiento y la compatibilidad no están garantizados. El tensor `per_layer_token_embd` debe permanecer en Q8_0 porque Ollama/llama.cpp no soporta NVFP4 para él; forzarlo rompe la carga.
- La cuantización se hizo con un fork local no publicado del cuantizador (commit `4b7c9cadd`), lo que dificulta reproducir exactamente el archivo.
- El modelo base es experimental (`qwen4exp`), con menor soporte y documentación que modelos estables.

## Enlaces

- Hugging Face: https://huggingface.co/AIconjured/Qwen4-35b-HauhauCS-Balanced-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizador AGQ: https://github.com/michaelw9999/advanced-gguf-quantizer
- DOI: https://doi.org/10.57967/hf/12572
