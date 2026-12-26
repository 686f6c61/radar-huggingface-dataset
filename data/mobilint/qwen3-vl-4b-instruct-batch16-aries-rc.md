# mobilint/Qwen3-VL-4B-Instruct-Batch16-aries-rc

## Resumen

`mobilint/Qwen3-VL-4B-Instruct-Batch16-aries-rc` es una compilación cuantizada del modelo multimodal Qwen3-VL-4B-Instruct de Qwen, preparada por Mobilint para su acelerador NPU ARIES (variante `aries-rc`). Incluye tanto el codificador de visión como el decodificador de texto compilados en formato MXQ bajo el esquema de inferencia Global8, junto con los artefactos de host necesarios para ejecutar el modelo con las librerías `transformers-mblt` y `vllm-mblt`.

El checkpoint pesa 391.315.456 parámetros según los metadatos del Hub, provenientes del modelo base `Qwen/Qwen3-VL-4B-Instruct` (referencia `@ebb281ec`). Está optimizado para servir hasta 16 peticiones simultáneas por lote con una longitud máxima de caché de 4.096 tokens por petición, lo que lo hace relevante para despliegues de visión-lenguaje en hardware de inferencia dedicado de Mobilint más que para GPU convencionales.

La licencia es Apache 2.0, heredada del modelo original y sin derechos adicionales concedidos por el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de vision + decodificador de texto), no se detalla si el decodificador es MoE en la informacion disponible |
| Parametros totales | 391.315.456 (metadatos del Hub); el modelo base se denomina Qwen3-VL-4B-Instruct |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens de caché máxima por petición (maxCacheLength); maxSequenceLength de compilación: 1.024 |
| Tipos de cuantizacion | Pesos y activaciones de 4 y 8 bits según proyección, con activaciones de 16 bits en proyecciones output, ffn.up, ffn.gate y ffn.down del decodificador; visión a 8 bits de pesos y activaciones con 16 bits en output y FFN |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | MXQ (`decoder.mxq`, `encoder.mxq`) más `model.safetensors` (1.565.262.056 bytes) para assets de host; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo: es una recompilación cuantizada del checkpoint upstream `Qwen/Qwen3-VL-4B-Instruct` (commit `ebb281ec70b05090aa6165b016eac8ec08e71b17`), por lo que no se dispone de información sobre volumen de tokens, composición del dataset ni fases de post-entrenamiento como RLHF o DPO en la información proporcionada.

Técnicamente, el modelo se divide en dos componentes compilados con el esquema Global8 para la NPU ARIES (`aries-rc`), con clusters objetivo `["0:0", "0:1"]`. El decodificador se compiló con `--no-prefill-decode-split`, chunk de prefill automático de 256 tokens, `maxCoreDataLength` de 256 y un batch runtime de 16 peticiones; el modo de núcleo (`core_mode`) debe permanecer en `auto` porque distintas secciones del build Global8 emplean instrucciones Global8 y Single. Las anchuras de bits efectivas varían por proyección: query y key a 4 bits de peso y 8 de activación, value a 8/8, output a 4/16, head a 4/8, router a 8/8, gate a 8 bits sin cuantización de activación, y las proyecciones FFN (up, gate, down) a 4 bits de peso y 16 de activación, sin sobrescrituras por capa. El codificador de visión se compila a 8 bits en todas sus proyecciones con activaciones de 16 bits en output y FFN, e incluye 52 capas con activaciones de 16 bits por sobrescritura.

## Capacidades

- Generación de texto a partir de imágenes y texto (`image-text-to-text`), según el pipeline declarado.
- Procesamiento de vídeo: el repositorio incluye `video_preprocessor_config.json`, lo que indica soporte de entrada de vídeo en el pipeline multimodal del modelo base.
- Conversación multi-turno: el repositorio incluye `chat_template.json` y está etiquetado como `conversational`.
- Razonamiento, código y matemáticas: no detallados en la información disponible; corresponden a las capacidades del modelo base Qwen3-VL-4B-Instruct.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no detalladas en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidad de servicio concurrente: hasta 16 peticiones por lote con caché de 4.096 tokens por petición en NPU ARIES.

## Casos de uso

- Descripción y análisis de imágenes en producción: el par codificador-visión/decodificador-texto permite generar descripciones, etiquetas y respuestas sobre imágenes desde una única tubería en NPU, adecuado para flujos de moderación de contenido o clasificación visual con volumen alto.
- Procesamiento de vídeo para documentación automática: la presencia de configuraciones de preprocesado de vídeo permite integrar el modelo en pipelines que resuman metrajes o extraigan eventos de grabaciones, con la ventana de 4.096 tokens como límite por petición.
- Asistente visual en dispositivos con NPU ARIES: el build inicializado para `aries-rc` con batch 16 está pensado para inferencia local en hardware Mobilint, útil en despliegues edge donde no se dispone de GPU.
- Atención al cliente con soporte de imagen: conversaciones multi-turno con entradas visuales (capturas, fotos de producto) gracias al chat template y a la caché de 4.096 tokens.
- Extracción de información de documentos escaneados: el pipeline image-text-to-text permite convertir imágenes de facturas o formularios en texto estructurado, siempre que la longitud por petición no supere el límite de caché compilado.
- Servicio concurrente con vLLM: el repositorio documenta el arranque con `vllm serve` y `--max-num-seqs 16`, lo que habilita servidores con hasta 16 secuencias en paralelo para aplicaciones de visión-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES (`aries-rc`), con clusters `["0:0", "0:1"]`; no está pensado para ejecución en GPU convencional según los artefactos MXQ proporcionados.
- Requiere las librerías `transformers-mblt==0.8.0`, `mblt-npu-python==0.2.0` y, para vLLM, `vllm-mblt==0.11.0`.
- Tamaño en disco del repositorio: 4,1 GB (`decoder.mxq` 2.112.874.679 bytes, `encoder.mxq` 425.318.292 bytes, `model.safetensors` 1.565.262.056 bytes).
- Memoria NPU: no disponible de forma explícita; la model card advierte que replicar el codificador de visión con `max_batch_size` adicional puede agotar la memoria de la NPU.
- Latencia y throughput: no disponibles.
- Despliegue con Transformers: `AutoModelForImageTextToText.from_pretrained(..., trust_remote_code=True)`, revisando antes `proxy_qwen3_vl.py`.
- Despliegue con vLLM: `vllm serve mobilint/Qwen3-VL-4B-Instruct-Batch16-aries-rc --trust-remote-code --max-num-seqs 16 --max-model-len 4096 --model-loader-extra-config '{"dev_no":0}'`.
- Caveat de entorno: con PyTorch 2.13.0 (build CPU) y vLLM 0.32.0, `torch.accelerator.empty_cache()` puede lanzar una excepción al apagar el servidor; otra opción de despliegue distinta de Transformers y vLLM no está documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mobilint/Qwen3-VL-4B-Instruct-Batch16-aries-rc | 391.315.456 (metadatos) | 4.096 tokens de caché por petición | Apache 2.0 | Repositorio privado en Hugging Face (7 descargas) |
| Qwen/Qwen3-VL-4B-Instruct (modelo base) | No disponible en la información proporcionada | No disponible en la información proporcionada | Apache 2.0 | Público en Hugging Face |
| Otras alternativas del mismo tamaño | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Repositorio privado: la model card indica que es necesario iniciar sesión en Hugging Face con una cuenta con acceso para su uso.
- Requiere `trust_remote_code=True`; la documentación recomienda revisar `proxy_qwen3_vl.py` antes de habilitarlo.
- Dependencia estricta de hardware: los archivos MXQ solo son utilizables en la NPU Mobilint ARIES con qb Runtime compatible con `aries-rc`.
- Longitud de contexto efectiva limitada a 4.096 tokens de caché y 1.024 tokens de secuencia compilada; el chunk de prefill es de 256 tokens.
- El decodificador está cuantizado a 4 bits en query, key, output, head y proyecciones FFN, lo que puede degradar la fidelidad frente al modelo base de precisión completa.
- El modo de núcleo debe permanecer en `auto`; cambiarlo puede romper el build Global8.
- No se detallan sesgos conocidos, riesgo de alucinación, idiomas soportados ni capacidades de tool calling en la información disponible.
- Licencia Apache 2.0 heredada sin derechos adicionales; el repositorio no concede permisos extra sobre el modelo base.
- Número de descargas muy bajo (7) y sin likes, lo que sugiere un uso todavía muy limitado y poca validación por parte de la comunidad.

## Enlaces

- Repositorio: https://huggingface.co/mobilint/Qwen3-VL-4B-Instruct-Batch16-aries-rc
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
