# 4osme/DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-RCO-INT8

## Resumen

DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-RCO-INT8 es una cuantización mixta publicada por el usuario 4osme sobre el modelo base OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED, una variante de DeepSeek-V4.1-Flash. La cuantización combina EXL3-INT8 (`mul24`, con promedio de 1,61 bpw en los expertos enrutados) para las capas MoE y Q8_0 para las capas densas, el LM Head y algunas proyecciones, con el objetivo de reducir el peso del modelo a un rango que quepa en GPUs de consumo de gama alta (RDNA4) junto con memoria del sistema y streaming desde NVMe.

El repositorio emplea una rama `main` única con activos compartidos (`shared/`, `vision/`, `dspark/`, `engram/`) deduplicados mediante Xet entre niveles de cuantización. El subtotal sin las tablas Engram es de 128,20 GB (119,40 GiB), mientras que las tablas N-gram de Engram en FP8 (`E4M3`/`E8M0`) suman 203,07 GB y se transmiten bajo demanda desde SSD. El total del repositorio es de 331,27 GB (308,52 GiB).

Es relevante ahora porque muestra una aproximación práctica para servir un modelo MoE de gran tamaño con contexto de 1M tokens (la arquitectura YOCO de 4 capas fuente reduce el caché KV a ~1,12 GB en total) en hardware de consumo, aunque la model card advierte explícitamente de un problema de precisión en curso y de que se subirá una requantización corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek V4.1 (MoE con arquitectura YOCO de 4 capas fuente: 2, 8, 14 y 20), con tower de visión opcional, MTP/DSpark y tablas Engram |
| Parametros totales | No disponible (el repositorio ocupa 331,27 GB; el subtotal sin Engram es de 128,20 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3-INT8 (`mul24`) para expertos enrutados; Q8_0 para capas densas, LM Head y proyecciones; BF16/F32 para tensores no enrutados (embeddings, routers, normas); FP8 (`E4M3` + `E8M0`) para tablas Engram; BF16 para el encoder de visión |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (47 archivos en total; 46 en la variante sin visión) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE (Mixture of Experts) basado en DeepSeek-V4.1-Flash, con 40 capas principales (L00 a L39) y 384 expertos enrutados por capa (`5120 x 2304` por matriz), 15.360 expertos en total. Adicionalmente cuenta con capas MTP (Multi-Token Prediction) con 128 expertos enrutados por capa. La arquitectura emplea YOCO (You Only Cache Once) de 4 capas fuente (capas 2, 8, 14 y 20), lo que reduce drásticamente el caché KV: el caché KV comprimido en FP4 y el caché de indexador (`ckv = 288 B/fila`, `ik = 72 B/fila`) hacen que un contexto completo de 1.048.576 tokens requiera solo ~1,12 GB de VRAM adicional (~0,93 GB en la GPU principal y ~0,19 GB en la GPU secundaria).

Incluye tablas N-gram denominadas "Engram" en formato FP8 (`E4M3` + `E8M0`) que se transmiten bajo demanda desde una SSD NVMe a través de la caché de páginas del sistema operativo. El diseño de cuantización EXL3-INT8 con precisión mixta tiene su origen conceptual en `kusuriya-labs/shelf`, orientado a GPUs RDNA4 de consumo (aunque `shelf` no incluye soporte de runtime específico para DeepSeek-V4.1). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en ingles y otros idiomas (idiomas exactos no disponibles).
- Codigo y matematicas: no confirmado en la informacion disponible.
- Vision: soporte opcional mediante el tower de vision (`vision.*`, `aligner.*`, `image_*`) en BF16, con 266 tensores; puede omitirse en la variante `pack-novision`.
- Multi-token prediction (MTP/DSpark): capas de prediccion multi-token para acelerar la generacion.
- Contexto extenso de 1M tokens con huella de cache KV muy reducida.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking: no confirmado; la model card no menciona etiquetas think.
- Tablas Engram de n-gramas para recuperacion de memoria a largo plazo transmitidas bajo demanda desde SSD.

## Casos de uso

- Inferencia de contexto largo en GPUs de consumo: con un cache KV de ~1,12 GB para 1M tokens y un subtotal sin Engram de 128,20 GB, el modelo puede ejecutarse en configuraciones de 44 GB VRAM + 96 GB RAM (por ejemplo, combinacion de GPU de consumo y memoria del sistema) para procesar documentos extensos.
- Procesamiento de documentos tecnicos y legales de gran extension: la ventana de 1M tokens permite analizar manuales, expedientes o repositorios completos sin fragmentacion ni resúmenes intermedios.
- Analisis multimodal opcional: el tower de vision en BF16 (0,97 GB) permite capacidades de imagen cuando no se usa `pack-novision`.
- Despliegue en estaciones de trabajo con Ryzen/RDNA4: el diseño de cuantizacion EXL3-INT8 busca maximizar el rendimiento en GPUs de consumo, apto para entornos de desarrollo con hardware no datacenter.
- Generacion asistida con decodificacion especulativa: las capas MTP/DSpark (384 expertos, 4,00 bpw) permiten acelerar la generacion de tokens al predecir multi-token.
- Experimentacion con arquitecturas MoE extremas en investigacion: el modelo sirve de banco de pruebas para estudiar el equilibrio entre cuantizacion agresiva (1,61 bpw promedio) y calidad de salida en un MoE de 15.360 expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye un dato de fidelidad de cuantizacion para el LM Head: rel. RMSE de `5.37e-3` frente a BF16. No se ofrecen metricas de calidad de generacion (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: subtotal sin Engram de 128,20 GB, distribuible entre 44 GB de VRAM y 96 GB de RAM (segun la model card, cabe 100% en esa configuracion). La variante sin vision es de 127,23 GB.
- Cache KV: ~1,12 GB para 1M tokens (~0,93 GB en la GPU principal y ~0,19 GB en la GPU secundaria), gracias a la compresion FP4 y a la arquitectura YOCO.
- Tablas Engram: 203,07 GB en FP8 que no se cargan en VRAM sino que se transmiten bajo demanda desde NVMe SSD mediante la cache de paginas del sistema operativo.
- GPU recomendadas: GPUs de consumo RDNA4 (diseno de cuantizacion orientado a ellas por `shelf`), en combinacion con RAM del sistema. No se especifican modelos exactos como A100, H100 o RTX 4090.
- Opciones de despliegue: el repo incluye packs de runtime (`1.69bpw/pack` y `1.69bpw/pack-novision`) con un archivo `ds4.txt` donde se configura `model_dir`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-RCO-INT8 | MoE (40 capas, 384 expertos/capa, YOCO, Engram, MTP) | 1.048.576 | MIT | safetensors (EXL3-INT8 + Q8_0 + FP8) | Hugging Face, 10 descargas, 0 likes |
| OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED | Modelo base MoE | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| DeepSeek-V4.1-Flash (original) | Modelo base MoE | no disponible | no disponible | no disponible | No referenciado directamente en el repo |

No se dispone de datos de rendimiento que permitan una comparativa cuantitativa. La comparativa se limita a la relacion con el modelo base indicada en los metadatos.

## Limitaciones y advertencias

- La model card advierte explicitamente de un "problema de exactitud/precision" en curso y de que se subira una version requantizada proximamente. No se recomienda su uso en produccion hasta que se publique la correccion.
- Riesgo de degradacion por cuantizacion agresiva: los expertos enrutados promedian 1,61 bpw, un valor muy bajo que puede afectar la calidad de las salidas, especialmente en tareas sensibles a precision.
- La cuantizacion EXL3-INT8 tiene su origen en `kusuriya-labs/shelf`, que no ofrece soporte de runtime especifico para DeepSeek-V4.1; el soporte de ejecucion depende de los packs incluidos en el repo y de runtime externo no documentado.
- Riesgo de alucinacion: no se dispone de datos de evaluacion.
- Idiomas soportados: no disponibles.
- Licencia MIT: permite uso comercial, pero debe verificarse la licencia del modelo base OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED, no indicada en la informacion disponible.
- Requiere acceso a NVMe SSD de alta capacidad (203 GB de tablas Engram) para un rendimiento adecuado; sin SSD el streaming de Engram puede degradar gravemente la latencia.
- El motor de inferencia `ds4` y el formato de packs no parecen ser estandar en ecosistemas como llama.cpp o vLLM, lo que limita la portabilidad.
- La variante 1.46bpw esta planificada pero no disponible; los catalogos y enlaces pueden cambiar.
- La model card original contiene emojis y referencias a origen externo; no se han reproducido emojis.

## Enlaces

- Hugging Face: https://huggingface.co/4osme/DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-RCO-INT8
- Modelo base: https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED
- Proyecto de cuantizacion origen (EXL3-INT8 / shelf): https://github.com/kusuriya-labs/shelf
- Paper: no disponible
- Blog: no disponible
- Demo: no disponible
