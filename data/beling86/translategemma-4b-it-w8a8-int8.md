# Beling86/translategemma-4b-it-W8A8-INT8

## Resumen

Beling86/translategemma-4b-it-W8A8-INT8 es una cuantizacion W8A8 INT8 del modelo google/translategemma-4b-it, un modelo multimodal de la familia Gemma 3 orientado a traduccion. Lo publica el usuario Beling86 en Hugging Face el 10 de diciembre de 2026 y esta pensado para reducir el peso del checkpoint (5,32 GB, 5,7 GB en el repositorio) manteniendo la fidelidad de salida frente al original en BF16.

El modelo base es un transformer multimodal con torre de vision y proyector multimodal, con 4.300.079.472 parametros totales segun los metadatos del Hub. La cuantizacion se ha realizado con la libreria compressed-tensors en formato W8A8 INT8, dejando en BF16 la torre de vision completa (27 capas), el proyector multimodal y algunas capas del decodificador de texto.

Su relevancia practica reside en que permite servir el modelo en GPUs Ampere (sm80) con mayor throughput de prefill (27.158 tok/s sostenidos, 1,36x frente a BF16) y menor uso de memoria, con una divergencia KL 4,14x menor que una cuantizacion W8A8 ingenua y un 97,40% de acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal (Gemma 3) con torre de vision, proyector multimodal y decodificador de texto |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa --max-model-len 8192 |
| Tipos de cuantizacion | W8A8 INT8 con compressed-tensors (SmoothQuant/GPTQ); torre de vision, proyector y 14 capas del decodificador en BF16 |
| Idiomas soportados | no disponible (etiqueta "multilingual" en los tags) |
| Licencia | Gemma |
| Formato de pesos | safetensors |
| Tamano del checkpoint | 5,32 GB (repositorio de 5,7 GB) |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo base google/translategemma-4b-it pertenece a la familia Gemma 3 con adaptacion para traduccion (translategemma). La arquitectura combina una torre de vision de 27 capas con un proyector multimodal que alimenta a un decodificador de texto tipo transformer. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, ya que la model card proporcionada no los incluye.

La variante publicada por Beling86 aplica cuantizacion de pesos y activaciones a 8 bits (W8A8) mediante compressed-tensors. Se mantienen en BF16 la torre de vision al completo, el proyector multimodal y 14 capas del decodificador: las qkv_proj de las capas 11, 13, 17, 18, 19 y 27, y las down_proj de las capas 0, 2, 5, 6, 9, 10, 11 y 14. El resto del decodificador se cuantiza a INT8. El autor indica que el resultado esta optimizado para hardware Ampere (sm80) y que reduce la divergencia KL respecto a una cuantizacion W8A8 ingenua en un factor de 4,14.

## Capacidades

- Traduccion multimodal: entrada de imagen y texto, salida de texto traducido (pipeline image-text-to-text).
- Traduccion multilingue: el modelo esta etiquetado como multilingue y deriva de translategemma, orientado a pares de idiomas.
- Procesamiento de imagenes con texto: lectura de texto en imagenes para traducirlo.
- Generacion de texto conversacional: etiqueta conversational y formato de chat compatible con OpenAI (chat-template-content-format openai en el ejemplo de despliegue).
- Compatibilidad con endpoints y TGI: tags endpoints_compatible y text-generation-inference.
- Soporte de tool calling / function calling: no disponible.
- Modo thinking o razonamiento extendido: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Traduccion de documentos escaneados: el modelo recibe una imagen de pagina y devuelve el texto traducido, aprovechando la torre de vision en BF16 para preservar la calidad de lectura. Adecuado para digitalizar y traducir facturas, contratos o formularios.
- Traduccion de carteles y senaletica en tiempo real: un pipeline de camara captura la imagen, se envia al modelo por la API compatible con OpenAI de vLLM y se obtiene la traduccion en el idioma destino.
- Atencion al cliente multilingue con imagenes adjuntas: el modo conversacional permite mantener turnos con imagenes de capturas o documentos que el cliente envia, y devolver la respuesta traducida.
- Localizacion de interfaces y capturas de producto: traduccion de textos embebidos en imagenes de UI para equipos de localizacion, con chrF de 51,97 frente a referencias humanas en WMT24++ segun el autor.
- Servicio de traduccion por lotes en GPUs Ampere: el throughput de prefill de 27.158 tok/s en CMP 170HX (sm80) y el menor peso del checkpoint (5,32 GB) permiten procesar lotes de documentos con menor coste de memoria que la version BF16.
- Integracion en pipelines RAG multilingues: traduccion de fragmentos recuperados (texto o imagen de documento) antes de pasarlos a un LLM generador, usando el endpoint compatible con OpenAI de vLLM.
- Traduccion de subtitulos o texto en video extraido como fotogramas: el modelo traduce el texto de cada fotograma, con la advertencia de que el ejemplo de servicio limita a una imagen por prompt (--limit-mm-per-prompt '{"image": 1}').

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | Valor |
|---|---|
| Throughput de prefill sostenido (CMP 170HX, sm80) | 27.158 tok/s |
| Aceleracion frente a BF16 | 1,36x |
| Divergencia KL (vocabulario completo) frente a W8A8 ingenua | 4,14x menor |
| Acuerdo top-1 | 97,40% |
| chrF en conjunto de hold-out (96 documentos multilingues) | 91,91 |
| Acuerdo 1 - NED | 92,78% |
| chrF frente a referencias humanas de WMT24++ | 51,97 |
| Paradas EOS limpias | 96/96 |
| Bucles de repeticion | 0/96 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 5,32 GB en disco; con activaciones y cache KV para contexto de 8192 tokens y hasta 64 secuencias concurrentes (segun el ejemplo de vLLM), se requiere mas memoria que el peso del modelo, aunque no se proporciona una cifra exacta.
- GPU recomendadas: el autor indica que el modelo esta disenado para hardware Ampere sm80 (menciona CMP 170HX). No se dan recomendaciones para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; por tamano del checkpoint (5,32 GB) cabria en GPUs con 8 GB o mas de VRAM, pero no se ha verificado en la informacion disponible.
- Opciones de despliegue: vLLM (se incluye comando completo con --dtype bfloat16, --max-model-len 8192, --max-num-seqs 64, --enable-prefix-caching, --enable-chunked-prefill y fusion de norm/act quant mediante compilation-config), transformers y text-generation-inference (tag text-generation-inference).
- Latencia y throughput: 27.158 tok/s de prefill sostenido en CMP 170HX (sm80); no se proporcionan datos de decodificacion ni latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beling86/translategemma-4b-it-W8A8-INT8 | 4,3B | no disponible (ejemplo con 8192) | W8A8 INT8 (compressed-tensors) | Gemma | Hugging Face, 42 descargas |
| google/translategemma-4b-it | 4,3B | no disponible | BF16 | Gemma | Hugging Face |
| Otros modelos de traduccion multimodal de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es frente al modelo base google/translategemma-4b-it en BF16: misma arquitectura y parametros, con 1,36x mas throughput de prefill y menor huella de memoria en la version cuantizada, a costa de una ligera perdida de fidelidad (97,40% de acuerdo top-1).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Gemma hereda las consideraciones de la familia.
- Riesgo de alucinacion: no se aportan evaluaciones de alucinacion; el autor reporta 0/96 bucles de repeticion y 96/96 paradas EOS limpias en su conjunto de prueba, pero no cubre todos los dominios.
- Limitaciones de contexto o idioma: la model card no lista los idiomas soportados; el ejemplo de servicio fija 8192 tokens de contexto y una imagen por prompt, lo que limita escenarios con multiples imagenes.
- Restricciones de licencia: licencia Gemma, sujeta a los terminos de uso de Gemma; es necesario revisar las condiciones de uso comercial y de redistribucion antes de desplegar en produccion.
- Caveats de produccion: la cuantizacion mantiene 14 capas del decodificador en BF16, por lo que el ahorro de memoria es parcial; el rendimiento medido corresponde a CMP 170HX (sm80) y puede variar en otras arquitecturas. La combinacion de flags de vLLM (VLLM_MEMORY_PROFILER_ESTIMATE_CUDAGRAPHS=0, PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True) es especifica del entorno del autor.
- El modelo tiene un historial muy limitado en el Hub (42 descargas, 0 likes y creacion en diciembre de 2026), por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/translategemma-4b-it-W8A8-INT8
- Modelo base: https://huggingface.co/google/translategemma-4b-it
- Dataset WMT24++ (referenciado por el autor): no disponible en la informacion proporcionada como enlace directo
- Repositorio vLLM (mencionado en el ejemplo de servicio): https://github.com/vllm-project/vllm
- compressed-tensors: no disponible en la informacion proporcionada como enlace directo
