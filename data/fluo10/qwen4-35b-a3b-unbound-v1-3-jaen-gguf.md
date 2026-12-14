# fluo10/Qwen4-35B-A3B-Unbound-v1.3-jaen-GGUF

## Resumen

Qwen4-35B-A3B-Unbound v1.3-jaen-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B-Unbound v1.3, desarrollado por nokeep (https://nokeep.ai) a partir de Qwen/Qwen4-35B-A3B. Esta variante concreta la publica el usuario fluo10 y su rasgo diferencial es el uso de una importance matrix (imatrix) calculada sobre texto de calibracion japones-ingles, lo que orienta la cuantizacion hacia ese par de idiomas. El modelo base es un Mixture of Experts (MoE) con 35B parametros nominales y aproximadamente 3B activos por token, segun la nomenclatura A3B del nombre.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantizacion reproducible (conversion BF16 a GGUF, calculo de imatrix con `llama-imatrix`, cuantizacion con `llama-quantize` y exclusion selectiva de tensores), y por otro ofrece dos variantes listas para usar en llama.cpp: Q5_K_M (41,0 GB) y Q4_K_M (36,1 GB). El autor reporta pruebas con un motor propio (Strata, backend HIP) sobre una GPU AMD RX 9070 XT de 16 GB con contexto de 128K y MTP activado, con velocidades de decodificacion de 67-90 tok/s.

Se trata de un artefacto de cuantizacion, no de un modelo entrenado desde cero: no hay informacion sobre el dataset de preentrenamiento, el proceso de alineacion ni los benchmarks del modelo original en la informacion proporcionada. La licencia es Apache-2.0, con la obligacion adicional de conservar el NOTICE y la atribucion a nokeep al redistribuir o servir los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con capa MTP (`blk.40`) y tabla de embeddings por capa (PLE) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B nominales segun el nombre del modelo base |
| Parametros activos | ~3B por token (denominacion A3B); no disponible el desglose exacto |
| Longitud de contexto | 128K (probado por el autor con 128K de contexto) |
| Tipos de cuantizacion | Q5_K_M (41,0 GB), Q4_K_M (36,1 GB); tabla PLE en Q5_1 y Q5_0 respectivamente; imatrix en Q8_0 como fichero auxiliar |
| Idiomas soportados | japones (ja) e ingles (en) declarados; el autor observa respuestas en japones con mezcla de chino e ingles en algunas pruebas |
| Licencia | Apache-2.0 (pesos); imatrix derivada de k0ndra/imatrix-ja-en-v3, CC BY-SA 4.0 |
| Formato de pesos | GGUF (BF16 intermedio, Q5_K_M y Q4_K_M finales); safetensors BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos (MoE). La receta de cuantizacion documentada revela detalles estructurales concretos: existe una capa MTP (multi-token prediction) identificada como `blk.40`, y una tabla de embeddings por capa (PLE) que el autor cuantiza con tipos distintos al resto (Q5_1 en Q5_K_M, Q5_0 en Q4_K_M). Tambien se excluye de la cuantizacion el tensor `blk.1.ple_conv1d.weight`, lo que sugiere una convolucion asociada a la PLE en la capa 1. Los tensores gate y up de los expertos enrutados mantienen el mismo tipo en todas las capas, sin tipos personalizados.

El proceso de cuantizacion parte de los safetensors BF16 del commit `1cb3961cd5f797cfbc6d127c2063b2c1b63d3e8b` (v1.3, 2026-12-11), con verificacion SHA-256, y se convierte con `convert_hf_to_gguf.py` (build 12977, commit `1579b0254`) a un unico GGUF BF16 que incluye la capa MTP y la tabla PLE. La imatrix se calcula con `llama-imatrix --nextn -c 512 -b 512` sobre un Q8_0 del mismo BF16, usando 1.096 chunks del dataset k0ndra/imatrix-ja-en-v3, con una perplejidad final de 7,40 sobre ese texto. La cuantizacion final se hace desde el GGUF BF16 (sin recuantizar) con `llama-quantize --imatrix ... --exclude-weights blk.1.ple_conv1d.weight`. No se dispone de informacion sobre el dataset de preentrenamiento, el volumen de tokens ni las fases de RLHF o DPO del modelo original.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con calidad declarada por el autor mediante recuento manual de respuestas correctas en idioma.
- Razonamiento multi-paso y decodificacion con MTP (multi-token prediction) activada, lo que acelera la generacion.
- Capacidades de vision: el autor confirma que la vision funciona con un mmproj separado de Qwen4-35B-A3B, no incluido en este repositorio.
- Soporte de contexto largo: probado con prompts de 14,5K y 63,5K tokens y ventana configurada de 128K.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional.
- No se documenta soporte explicito de tool calling, function calling ni comportamiento agentico en la informacion disponible.

## Casos de uso

- Procesamiento de documentos largos en japones e ingles: con 128K de contexto, el modelo puede ingerir informes, contratos o documentacion tecnica extensa y responder preguntas sobre ellos sin trocear el texto.
- Traduccion y localizacion ja-en: la imatrix calculada sobre texto japones-ingles prioriza la preservacion de calidad en ese par, lo que lo hace adecuado para tareas de traduccion asistida y revision bilingue.
- Asistencia conversacional bilingue: atencion a usuarios que alternan japones e ingles en la misma conversacion, con contexto multi-turno largo.
- Despliegue en hardware de consumo: la variante Q4_K_M (36,1 GB) permite ejecucion con offload parcial en GPUs de 16 GB como la RX 9070 XT usada por el autor, con decodificacion de 67-90 tok/s.
- Analisis de imagenes con documentacion: usando el mmproj separado de Qwen4-35B-A3B, se pueden procesar capturas, diagramas o documentos escaneados junto a texto.
- Generacion de resumenes y extraccion de informacion en corpus bilingues: util en pipelines de enriquecimiento de datos donde el texto de origen mezcla caracteres japoneses, chinos e ingleses.
- Prototipado e investigacion sobre cuantizacion: el repositorio incluye la imatrix y documenta la receta completa, lo que sirve como referencia para reproducir o adaptar el proceso a otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas de inferencia propias:

| Metrica | Q5_K_M | Q4_K_M |
|---|---|---|
| Prompt 14,5K tokens (tok/s) | 4.230 | ~4.100 |
| Prompt 63,5K tokens (tok/s) | 4.390 | ~4.190 |
| Decodificacion (tok/s) | ~81 | 67-90 |
| Respuestas en japones correctas (8 prompts) | 1/8 | 2/8 |
| Perplejidad de la imatrix sobre texto de calibracion | 7,40 | 7,40 |

Las pruebas se realizaron con el motor Strata (`strata-q4-lite` 0.1.79, backend HIP) sobre una RX 9070 XT de 16 GB, contexto de 128K y MTP activado, en una build personalizada.

## Requisitos de hardware

- VRAM estimada: Q5_K_M requiere en torno a 41 GB de pesos mas overhead de contexto KV; Q4_K_M en torno a 36 GB. Con contexto de 128K el consumo de KV cache es significativo y exige offload a RAM o CPU.
- GPU recomendadas: A100 80 GB o H100 para carga completa en VRAM; RTX 4090 (24 GB) solo con offload parcial; RX 9070 XT 16 GB funciona con offload parcial segun las pruebas del autor.
- Cabe en GPU de consumo solo de forma parcial: el autor lo ejecuta en una RX 9070 XT de 16 GB con offload, obteniendo 67-90 tok/s de decodificacion.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y servidores compatibles con GGUF; el motor Strata usado por el autor no es estandar. vLLM y TGI no soportan GGUF de forma nativa para este caso.
- Latencia y throughput: prompt processing de ~4.100-4.390 tok/s y decodificacion de 67-90 tok/s en la configuracion descrita; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v1.3-jaen (este) | ~35B MoE, ~3B activos | 128K | Apache-2.0 | GGUF Q4_K_M / Q5_K_M | Cuantizacion con imatrix ja-en |
| Qwen4-35B-A3B-Unbound v1.3 (base) | ~35B MoE, ~3B activos | no disponible | Apache-2.0 | safetensors BF16 | Modelo original de nokeep |
| Qwen4-35B-A3B (original) | ~35B MoE, ~3B activos | no disponible | Apache-2.0 | safetensors | Modelo base de Qwen |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El autor observa respuestas en japones con mezcla de chino e ingles en 6 de 8 prompts con Q5_K_M y en 6 de 8 con Q4_K_M, lo que indica contaminacion linguistica relevante en generacion japonesa.
- La imatrix esta calibrada exclusivamente sobre texto japones-ingles; el rendimiento en otros idiomas no esta evaluado y probablemente sea inferior.
- Es una cuantizacion de 4-5 bits: la perdida de calidad frente al BF16 no esta cuantificada con benchmarks estandar.
- Riesgo de alucinacion no documentado; no hay evaluaciones de fidelidad factual.
- La licencia Apache-2.0 exige conservar el NOTICE y la atribucion "Qwen4-35B-A3B-Unbound by nokeep" (https://nokeep.ai) al redistribuir o servir los ficheros.
- La imatrix incluida deriva de k0ndra/imatrix-ja-en-v3, con licencia CC BY-SA 4.0, lo que impone condiciones de comparticion en obras derivadas de ese fichero concreto.
- La vision requiere un mmproj separado que no se incluye en el repositorio.
- El repositorio tiene 0 descargas y 0 likes, y las pruebas se hicieron con una build personalizada del motor Strata; la reproducibilidad en llama.cpp estandar no esta verificada por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fluo10/Qwen4-35B-A3B-Unbound-v1.3-jaen-GGUF
- Modelo base (nokeepai): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Pagina del modelo en nokeep: https://nokeep.ai/labs/models/qwen4-unbound/
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibracion: https://huggingface.co/datasets/k0ndra/imatrix-ja-en-v3
