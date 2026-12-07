# akrett/LFM3-1.7B-extraction-GGUF

## Resumen

LFM3-1.7B-extraction-GGUF es la conversión a formato GGUF del modelo akrett/LFM3-1.7B-extraction, un ajuste fino mediante LoRA SFT de una época sobre el modelo base LiquidAI/LFM3-1.7B. El autor del fine-tune y de estas cuantizaciones es akrett, mientras que el modelo original procede de Liquid AI. El objetivo declarado es la extracción estructurada de información: convertir documentos no estructurados en JSON conforme a un esquema, un caso de uso frecuente en pipelines de datos, agentes y automatización.

El interés de esta publicación reside en su orientación al despliegue en el extremo: las cuantizaciones están pensadas para llama.cpp con soporte nativo de la arquitectura lfm3, Metal en Apple Silicon y placas ARM64 Linux como el Arduino UNO Q de 4 GB. Con 1.728.801.600 parámetros totales, la variante Q4_K_M ocupa 1,10 GB y deja margen de memoria para el sistema operativo y el código de aplicación en dispositivos con 4 GB de RAM.

La relevancia actual viene de combinar un modelo pequeño, una tarea estrecha y bien definida (JSON estructurado) y un rendimiento medido sobre 20 tipos de documento no vistos, con 100 % de JSON válido y 100 % de exact match en las cuantizaciones Q8_0 y Q4_K_M. Es, por tanto, una pieza candidata para tareas de extracción en producción embebida o en servidores modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de Liquid AI); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4.096 tokens en la configuracion de evaluacion; maxima no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_M |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (license: other, con enlace a la licencia de LiquidAI/LFM3-1.7B) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-1.7B, de Liquid AI, sobre el que akrett aplicó un ajuste fino LoRA SFT de una época usando el dataset LiquidAI/structured-extraction. El resultado, akrett/LFM3-1.7B-extraction, se convirtió posteriormente a GGUF para su uso con llama.cpp. La información disponible no detalla la composición del dataset ni el número de tokens de entrenamiento, más allá de la referencia al conjunto structured-extraction y a su partición test_unseen.

El ajuste se realizó en modo no razonamiento (enable_thinking=False). La plantilla de chat incluida en el GGUF activa enable_thinking por defecto, por lo que el autor recomienda pasar --reasoning off y --no-reasoning-preserve para que el modelo emita JSON directamente en lugar de bloques con etiquetas think. Las cuantizaciones requieren llama.cpp >= v0.8.0 (build b11940 o superior) con soporte nativo de lfm3.

## Capacidades

- Generación de texto y extracción estructurada: produce JSON conforme a un esquema proporcionado por el usuario.
- Decodificación restringida por JSON Schema mediante llama-server (response_format con json_schema y strict).
- Conversación multi-turno (tag conversational en el repositorio), aunque la tarea principal es la extracción.
- Multilingüe en 16 idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Despliegue en el extremo: compatible con llama.cpp, Apple Silicon Metal y placas ARM64 Linux de 4 GB como el Arduino UNO Q.
- No se documenta soporte de tool calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Extracción de campos en facturas y albaranes: el modelo recibe el texto del documento y un esquema JSON con campos como importe, fecha o proveedor, y devuelve el JSON relleno. La validación por esquema en llama-server garantiza que la salida sea parseable.
- Procesamiento de formularios en el extremo: sobre un Arduino UNO Q de 4 GB, la variante Q4_K_M (1,55 GB de RSS a contexto 4.096) permite extraer datos de documentos localmente, sin enviar información sensible a la nube.
- Enriquecimiento de pipelines de datos: conversión de correos, tickets o registros no estructurados a JSON tabular para su carga en bases de datos o almacenes analíticos, con 100 % de JSON válido medido en el conjunto de evaluación.
- Automatización documental en oficinas: clasificación y extracción de metadatos de contratos o informes multilingües, aprovechando los 16 idiomas soportados.
- Preprocesado para agentes y RAG: usar el modelo como extractor previo que normaliza documentos a un esquema fijo antes de pasarlos a un LLM mayor o a un sistema de recuperación.
- Servicio local de bajo coste: despliegue con llama-server en un portátil Apple Silicon o en un servidor ARM64 modesto, con throughput de 111,4 t/s en generación (tg128) y 1.362,5 t/s en prefill (pp512) medidos en un M2 Pro con Q4_K_M.
- Prototipado rápido de esquemas: al aceptar JSON Schema estricto, permite iterar sobre el esquema de extracción sin reentrenar el modelo.

## Benchmarks y rendimiento

Evaluación del autor con llama.cpp (build b1b70d90 / 12359) en Apple M2 Pro (16 GB de memoria unificada, Metal), sobre 20 tipos de documento no vistos (LiquidAI/structured-extraction, test_unseen, seed=42, ctx=4096, temperature=0.0, repeat_penalty=1.1):

| Fichero | Tamano | RSS servidor (ctx=4096) | pp512 (t/s) | tg128 (t/s) | JSON valido | Precision de campos | Exact match |
|---|---|---|---|---|---|---|---|
| LFM3-1.7B-extraction-f16.gguf | 3,47 GB (3,22 GiB) | 3.798 MB | 1.770,9 | 43,3 | 100,0 % | 99,6 % | 95,0 % |
| LFM3-1.7B-extraction-Q8_0.gguf | 1,85 GB (1,71 GiB) | 2.151 MB | 1.444,8 | 76,2 | 100,0 % | 100,0 % | 100,0 % |
| LFM3-1.7B-extraction-Q4_K_M.gguf | 1,10 GB (1,02 GiB) | 1.553 MB | 1.362,5 | 111,4 | 100,0 % | 100,0 % | 100,0 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 3.798 MB de RSS con f16, 2.151 MB con Q8_0 y 1.553 MB con Q4_K_M, todos a contexto 4.096.
- GPU recomendadas: Apple Silicon con Metal (medido en M2 Pro); no se documentan pruebas en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, las cuantizaciones Q4_K_M y Q8_0 caben en GPUs con 2-4 GB de memoria; la f16 requiere alrededor de 4 GB.
- Despliegue en el extremo: Q4_K_M es la variante recomendada por el autor para el Arduino UNO Q de 4 GB, dejando unos 2,4 GB para el sistema Debian y el código de aplicación.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) con soporte nativo de lfm3; requiere build b11940 o superior (llama.cpp >= v0.8.0). No se mencionan vLLM, TGI, Ollama ni otras herramientas en la información disponible.
- Latencia y throughput medidos: pp512 entre 1.362,5 y 1.770,9 t/s y tg128 entre 43,3 y 111,4 t/s según cuantización, en M2 Pro.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| akrett/LFM3-1.7B-extraction-GGUF | 1,73 B | 4.096 (evaluado) | lfm1.0 | GGUF | Extracción JSON, orientado a edge |
| LiquidAI/LFM3-1.7B | 1,73 B | No disponible | lfm1.0 | safetensors | Modelo base sin fine-tune de extracción |
| akrett/LFM3-1.7B-extraction | 1,73 B | No disponible | lfm1.0 | safetensors | Fine-tune LoRA del anterior |

No se conocen en la información disponible alternativas de otros autores con datos comparables de rendimiento en extracción estructurada.

## Limitaciones y advertencias

- El ajuste fino es de una sola época (v1.0); el autor prevé versiones con más épocas, por lo que el rendimiento podría variar en futuras revisiones.
- La plantilla de chat activa enable_thinking por defecto, lo que puede producir bloques con etiquetas think en lugar de JSON si no se pasa --reasoning off --no-reasoning-preserve.
- La evaluación se realizó sobre 20 tipos de documento no vistos; el rendimiento en dominios muy distintos o esquemas complejos no está documentado.
- La longitud de contexto máxima no está especificada; las pruebas se hicieron a 4.096 tokens.
- Riesgo de alucinación en campos no presentes en el documento: no se documentan medidas específicas de calibración o abstención.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia lfm1.0: es necesario revisar las condiciones de uso comercial en el enlace de licencia de LiquidAI antes de desplegar en producción.
- Dependencia de una versión reciente de llama.cpp con soporte lfm3; herramientas sin ese soporte no podrán cargar el modelo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es aún inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akrett/LFM3-1.7B-extraction-GGUF
- Modelo base del fine-tune: https://huggingface.co/akrett/LFM3-1.7B-extraction
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Licencia lfm1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
