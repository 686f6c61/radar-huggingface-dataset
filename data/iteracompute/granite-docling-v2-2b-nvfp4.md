# IteraCompute/granite-docling-v2-2b-NVFP4

## Resumen

IteraCompute/granite-docling-v2-2b-NVFP4 es una cuantizacion NVFP4 (W4A16) del modelo multimodal ibm-granite/granite-docling-v2-2b de IBM, publicada por IteraCompute. El modelo base esta disenado para convertir paginas de documentos (imagenes) en XML estructurado en el formato DocLang, incluyendo tablas en OTSL, formulas en LaTeX y cajas delimitadoras de 512x512. Esta version cuantizada reduce el peso de los safetensors de 5,00 GiB (BF16) a 3,38 GiB, un 32,4% menos, manteniendo en BF16 nativo el encoder de vision, los bloques de atencion y las cabezas de decodificacion especulativa.

La relevancia de esta publicacion es practica: permite desplegar el modelo en GPUs consumer de la generacion Blackwell (RTX 5060/5070/5080/5090) con 6-8 GB de VRAM, dejando espacio para cache KV en escenarios de alta concurrencia con `vllm serve`. La cuantizacion se aplica exclusivamente a las 72 matrices FFN del backbone de texto (proyecciones gate, up y down), usando escalas FP8-E4M3 por bloque y un `weight_global_scale` compartido entre pares gate/up alineado con vLLM.

El modelo conserva la licencia Apache 2.0 del original y soporta 12 idiomas. Esta construido a partir del commit fijado `1188de9c73d1944d15bbd03ea8691fffe9d1ac09` del repositorio de IBM, con validacion estructural previa y sumas SHA256 publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de vision + backbone de texto Granite) con cabezas MTP de decodificacion especulativa |
| Parametros totales | 2.683.522.544 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona nesting XML de hasta 131K en DocLang, sin confirmar contexto maximo) |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, group_size=16) en FFN de texto; BF16 nativo en vision, atencion, MTP y embeddings |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vLLM |

## Arquitectura y entrenamiento

El modelo base combina un encoder de vision de 27 capas con conectores DeepStack y un backbone de texto Granite de 24 bloques de self-attention. Incorpora tres cabezas MTP (Multi-Token Prediction) para decodificacion especulativa con `num_speculative_tokens: 3`, lo que acelera la generacion del XML DocLang. El vocabulario incluye 133.800 embeddings y tokens especiales de localizacion `<doclang>`.

La cuantizacion de IteraCompute no reentrena el modelo: parte del checkpoint BF16 de IBM y aplica NVFP4 unicamente a las 72 matrices FFN (`model.text_model.layers.0..23.mlp.{gate,up,down}_proj`, con formas [8192, 2048] y [2048, 8192]). Se mantienen byte a byte en BF16 el encoder de vision y los mergers DeepStack (892,9 MiB), los 24 bloques de atencion (480,0 MiB), las 3 cabezas MTP (396,1 MiB) y los embeddings/lm_head (1.045,3 MiB), sumando 2,75 GiB de tensores protegidos. La fidelidad de cuantizacion reportada es de 20,466 dB de SQNR medio (minimo 20,43 dB). Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Conversion de imagenes de documentos a XML estructurado DocLang, con 95,8% de 1-NED de contenido sobre 20.502 paginas segun la model card.
- Reconocimiento de tablas en formato OTSL y extraccion de formulas en LaTeX.
- Deteccion de layout con cajas delimitadoras de 512x512.
- OCR multilingue en 12 idiomas, incluyendo CJK y arabe.
- Procesamiento de documentos densos (notas al pie, glifos complejos).
- Decodificacion especulativa MTP de 3 tokens para acelerar la generacion.
- Entrada image-text-to-text conversacional.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo convierte escaneos de paginas densas en XML DocLang estructurado, preservando tablas y formulas, adecuado por su encoder de vision en BF16 nativo que evita perdida de detalle en glifos pequenos.
- Extraccion de tablas financieras: gracias al soporte OTSL, se pueden ingestar estados contables en PDF escaneado y obtener tablas estructuradas listas para ETL.
- Procesamiento de documentacion tecnica con formulas: la salida LaTeX permite reutilizar ecuaciones en pipelines de publicacion cientifica o bases de conocimiento.
- OCR multilingue en atencion al cliente: con 12 idiomas soportados, se pueden digitalizar contratos o formularios en espanol, aleman, japones o arabe en un mismo flujo.
- Despliegue en estaciones de trabajo con GPU consumer: al ocupar 3,38 GiB, cabe en RTX 5070/5080/5090 con margen para cache KV, lo que permite servir lotes concurrentes con `vllm serve` en entornos sin acceso a A100/H100.
- Indexacion de corpus para RAG: la conversion a DocLang estructurado facilita el chunking semantico y la extraccion de metadatos de layout antes de generar embeddings.
- Analisis de layout en pipelines de accesibilidad: las cajas 512x512 permiten reconstruir el orden de lectura de documentos complejos para lectores de pantalla.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| 1-NED de contenido (DocLang, 20.502 paginas) | 95,8% |
| SQNR medio FFN tras cuantizacion NVFP4 | 20,466 dB |
| SQNR minimo FFN | 20,43 dB |
| Reduccion de peso vs BF16 | 32,4% (5,00 GiB a 3,38 GiB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo esta especializado en parsing de documentos y no en razonamiento general.

## Requisitos de hardware

- VRAM estimada: 3,38 GiB de pesos; con cache KV y overhead de vLLM, el autor indica un objetivo practico de 6-8 GB+.
- GPUs recomendadas: NVIDIA Blackwell (RTX 5060, 5070, 5080, 5090); requiere soporte NVFP4 en CUDA.
- Cabe en GPU consumer Blackwell; en generaciones anteriores (Ampere, Ada) la disponibilidad de NVFP4 puede estar limitada.
- Despliegue: `vllm serve` con `compressed-tensors`; tambien Transformers. Configuracion especulativa sugerida: `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`.
- Latencia y throughput: no disponibles de forma numerica; la decodificacion especulativa MTP de 3 tokens esta pensada para mejorar el throughput en generacion de XML largo.

## Comparativa con modelos similares

| Modelo | Parametros | Peso | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/granite-docling-v2-2b-NVFP4 | 2,68B | 3,38 GiB | NVFP4 W4A16 | Apache 2.0 | Objetivo Blackwell, SQNR 20,466 dB |
| IteraCompute/granite-docling-v2-2b-MXFP4 | 2,68B | 3,35 GiB | MXFP4 | Apache 2.0 | Hermano; SQNR 19,03 dB |
| ibm-granite/granite-docling-v2-2b | 2,68B | 5,00 GiB | BF16 | Apache 2.0 | Referencia sin cuantizar |

## Limitaciones y advertencias

- La cuantizacion NVFP4 solo es plenamente soportada en hardware Blackwell; en GPUs anteriores el rendimiento o la compatibilidad pueden degradarse.
- El SQNR de 20,466 dB implica una perdida de fidelidad numerica en las FFN; aunque el autor reporta 95,8% de 1-NED, conviene validar en el dominio propio antes de produccion.
- Modelo especializado en parsing de documentos: no es adecuado para razonamiento general, codigo o conversacion abierta.
- Riesgo de alucinacion en la reconstruccion de contenido cuando la imagen es de baja calidad o el layout es atipico.
- La longitud de contexto no esta confirmada en la informacion disponible; el nesting DocLang profundo puede excederla en documentos muy largos.
- Sesgos del modelo base no documentados en la informacion proporcionada.
- Aunque la licencia es Apache 2.0, verificar las condiciones del modelo base de IBM para uso comercial en dominios regulados.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IteraCompute/granite-docling-v2-2b-NVFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Version MXFP4 hermana: https://huggingface.co/IteraCompute/granite-docling-v2-2b-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Toolkit de cuantizacion (GitHub): https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/
