# GCSA-AiLab/Hy4-Flash-Uncensored-GGUF

## Resumen

Hy4-Flash-Uncensored-GGUF es la conversion a formato GGUF del modelo Hy4-Flash Uncensored, un derivado del Hy4 Flash de Tencent al que se le ha fusionado un adaptador LoRA de tipo abliteration (ARA LoRA) para eliminar los mecanismos de rechazo del modelo original. Lo publica el usuario GCSA-AiLab como archivo publico con dos variantes de cuantizacion: Q4_K_M (151,336 GiB) y Q8_0 (217,803 GiB), mas un proyector de vision BF16 separado.

El modelo base es un transformer de mezcla de expertos (MoE) de aproximadamente 220.000 millones de parametros totales, de los cuales 63,5B corresponden a la tabla Engram, con unos 12B de parametros activos por token, 42 capas y una ventana de contexto declarada de hasta 1.048.576 tokens. La arquitectura alterna atencion dispersa con ventanas deslizantes y acepta texto e imagenes como entrada, generando texto.

Su relevancia radica en que permite ejecutar localmente un modelo de ~220B con contexto de 1M tokens mediante llama.cpp, algo inusual en el ecosistema GGUF, y en que la variante Uncensored puede generar contenido que el modelo original rechaza. La contrapartida es un tamano de descarga muy elevado (mas de 150 GiB incluso en Q4_K_M) y una licencia «other» cuyos terminos exactos no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa alternada con ventanas deslizantes, mas tabla Engram de representaciones aprendidas de secuencias de tokens; 42 capas |
| Parametros totales | 218.938.353.741 (~220B), de los cuales ~63,5B corresponden a Engram |
| Parametros activos | ~12B por token (16 de 512 expertos enrutados mas 1 experto compartido por capa MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (segun el modelo base; la longitud usable depende del runtime y la memoria) |
| Tipos de cuantizacion | Q4_K_M (la tabla Engram grande se mantiene explicitamente en Q8_0) y Q8_0; proyector de vision en BF16 |
| Idiomas soportados | Ingles y chino (segun etiquetas de la model card) |
| Licencia | other (terminos no detallados en la informacion disponible) |
| Formato de pesos | GGUF (shards divididos en 9 partes por variante) + mmproj GGUF para vision |

## Arquitectura y entrenamiento

El modelo base es un MoE de aproximadamente 220B parametros totales y ~12B activos por token, organizado en 42 capas. Cada capa MoE selecciona 16 de 512 expertos enrutados y anade uno compartido. La atencion combina mecanismos dispersos con ventanas deslizantes, disenados para conectar informacion distante sin renunciar al detalle local en documentos largos. Adicionalmente, el componente Engram aporta representaciones aprendidas de secuencias de tokens con 63,5B de parametros, una innovacion que presumiblemente mejora la recuperacion de patrones repetidos o distantes en contextos de hasta 1M tokens.

La variante publicada aqui es el archivo Hy4-Flash-Uncensored-Archive (ARA LoRA fusionado sobre tencent/Hy4-flash-FP8) convertido a GGUF desde el checkpoint fusionado pasando por un intermedio BF16 mediante llama.cpp. El adaptador afecta a las capas 8–39 (indices base 0) en `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.routed_expert_up_proj`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con modo de respuesta directa o de razonamiento previo en el modelo de instrucciones.
- Razonamiento sobre documentos largos: la ventana de 1M tokens permite tareas de comparacion y citacion de pasajes extensos.
- Entrada multimodal texto + imagen (requiere runtime con soporte de vision y el archivo mmproj correspondiente), aunque la inferencia con imagenes no ha sido validada para esta conversion.
- Generacion de codigo y matematicas (capacidades inherentes del modelo base; no se publican benchmarks en la informacion disponible).
- Contenido sin los rechazos habituales del modelo base gracias a la fusion del adaptador de abliteration (no garantizado de forma uniforme).
- No se menciona soporte explicito de tool calling, function calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Analisis de contratos y documentacion legal extensa: comparar ediciones, citar clausulas con numero de pagina y detectar pasajes contradictorios en anexos, aprovechando la ventana de 1M tokens para procesar el corpus completo en una unica pasada.
- Investigacion academica con contexto masivo: cargar articulos o libros enteros para resumir, extraer afirmaciones y contrastar fuentes sin fragmentar el texto.
- Extraccion de datos de imagenes combinadas con texto (facturas, formularios, graficos) usando el proyector mmproj, siempre que se valide la inferencia visual en el runtime elegido.
- Generacion de contenido editorial sin filtros de rechazo: redaccion de ficcion, guiones o material sensible donde el modelo base bloquea peticiones legitimas.
- Evaluacion de seguridad y red-teaming: analizar como se comporta un modelo abliterado frente a prompts adversarios, util en investigacion de alineacion y robustez.
- Asistencia en codigo en entornos air-gapped: despliegue local con llama.cpp en un servidor con mucha RAM/VRAM, sin dependencia de APIs externas.
- Destilacion y evaluacion comparativa: usar las salidas del modelo como referencia frente al Hy4 Flash original en experimentos de calidad y sesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~151 GiB para Q4_K_M y ~218 GiB para Q8_0 en pesos, mas memoria adicional para el contexto KV y el runtime. Incluso con 1M tokens declarado, la longitud efectiva dependera de la memoria disponible.
- GPU recomendadas: configuraciones multi-GPU de clase data center (H100 80GB, A100 80GB, H200) o CPU con mucha RAM; no es viable en una unica GPU consumer.
- No cabe en GPU consumer (RTX 4090 24GB, RTX 5090, etc.) ni en Mac con 128GB sin cuantizaciones mas agresivas no publicadas.
- Opciones de despliegue: llama.cpp (build con soporte para Hy4 Flash y Engram), `llama-cli` descargando los shards con `hf download`; vLLM, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. Con ~12B activos por token y 151-218 GiB de pesos, el rendimiento estara limitado por el ancho de banda de memoria de la configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash-Uncensored-GGUF (esta ficha) | ~220B (63,5B Engram) | ~12B | Hasta 1.048.576 | other | GGUF, 1032 descargas |
| tencent/Hy4-flash-FP8 | ~220B | ~12B | Hasta 1.048.576 | no disponible | FP8, modelo original con controles de rechazo |
| GCSA-AiLab/Hy4-Flash-Uncensored-Archive | ~220B | ~12B | Hasta 1.048.576 | other | Checkpoint fusionado base de esta conversion |
| Modelos GGUF de 200B+ comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteration elimina rechazos, lo que aumenta la probabilidad de generar contenido danino, ilegal o sensible; requieren filtros adicionales en produccion.
- Riesgo de alucinacion sin evaluar: no hay benchmarks publicados para esta variante ni verificacion de regresiones frente al modelo original.
- La inferencia con imagenes no esta validada en esta conversion GGUF segun el propio autor.
- Contexto de 1M tokens: es el limite del modelo base, no garantizado en llama.cpp; la longitud real dependera de la memoria y del runtime.
- Solo se declaran ingles y chino; no hay datos sobre rendimiento en castellano.
- Licencia «other»: no se detallan los terminos, por lo que debe revisarse antes de un uso comercial.
- Tamano del repo de 395,3 GB y descargas de 151-218 GiB: requisitos de almacenamiento y ancho de banda muy elevados.
- Es una coleccion de archivo publica: hay que descargar una sola variante y conservar todos los shards; el archivo original puede no recibir mantenimiento.
- El proyector de vision debe corresponder a la misma revision (`mmproj/hy4_trial22_mmproj.gguf`); mezclar revisiones puede romper la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0
- Modelo base (Uncensored Archive): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive
- Repositorio original: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive
- Revision de ficheros: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/tree/401314e5a8d3ce2d6531d50792cc99022c3ef25e
- Modelo oficial: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuracion oficial: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- README en ingles: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/main/README.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/main/README_zh.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/main/README_zh_Hant.md
- README en japones: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/main/docs/ja.md
- README en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/main/docs/ko.md
- README en frances: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/main/docs/fr.md
- README en portugues: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/main/docs/pt.md
