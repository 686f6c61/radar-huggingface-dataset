# boxock/Hy-MT3-1.8B-ONNX

## Resumen

Hy-MT3-1.8B-ONNX (q4f16) es una conversion a formato ONNX del modelo de traduccion tencent/Hy-MT3-1.8B, realizada por el usuario boxock (que a su vez es una copia del repositorio konstbet/Hy-MT3-1.8B-ONNX). Su proposito es permitir la inferencia en el navegador mediante Transformers.js y WebGPU, sin depender de servidores ni APIs. El modelo base es un decoder de 1.8B parametros de arquitectura densa HunYuanDenseV1ForCausalLM, orientado a traduccion multilingue.

La relevancia de esta variante no esta en el modelo en si (el Hy-MT3-1.8B original es de Tencent), sino en la distribucion: es un artefacto ONNX cuantizado a 4 bits con operadores fusionados especificos para WebGPU, capaz de ejecutarse en el cliente. El repo ocupa 2.0 GB, pero la descarga del fichero de pesos principales esta comprimida con zstd (943 MB); una vez descomprimida ocupa 1,07 GB.

Cubre 100 idiomas segun las etiquetas de la model card e incluye el castellano (es) entre ellos, ademas de aleman, frances, portugues, chino, ingles, ruso, arabe y muchas otras lenguas, incluidas variantes como yue y ceb. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (HunYuanDenseV1ForCausalLM) |
| Parametros totales | 1.8B (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (4 bits, block_size=32, scales en float16) |
| Idiomas soportados | 100 (zh, en, es, fr, de, it, pt, ru, ar, ja, ko, hi y otros) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (pesos en fichero .onnx_data + copia zstd) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer densa identificada como HunYuanDenseV1ForCausalLM, con 1.8B parametros. La model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion de los datos ni el proceso de alineacion (RLHF/DPO) del modelo original.

La conversion a ONNX se realizo con ONNX Runtime GenAI 0.17.1, que soporta de forma nativa HunYuanDenseV1ForCausalLM. El proceso aplico operadores fusionados: GroupQueryAttention, RotaryEmbedding, SimplifiedLayerNormalization / SkipSimplifiedLayerNormalization, MatMulNBits (4 bits, block_size=32, accuracy_level=4) para los pesos y GatherBlockQuantized para la embedding del tokenizer. La dimension simbolica kv_cache_dim se fijo a la dimension estatica de cabeza (128) para que Transformers.js pueda construir la cache vacia en el primer paso de decodificacion. La plantilla de chat se incrusto en tokenizer_config.json porque Transformers.js solo lee la plantilla desde ahi.

## Capacidades

- Traduccion de texto entre los 100 idiomas declarados en las etiquetas del modelo, con instrucciones naturales ("Translate the following text into Chinese...").
- Generacion de texto autoregresiva con chat template (roles user/assistant).
- Inferencia local en navegador mediante Transformers.js y WebGPU.
- Ejecucion sin conexion a APIs externas (todo el calculo ocurre en el cliente).
- No se documentan capacidades de codigo, matematicas, tool calling, vision, audio ni modo de razonamiento extendido. El unico pipeline declarado es translation.

## Casos de uso

- Traduccion en el navegador en una web de documentacion: se carga el modelo ONNX con Transformers.js y WebGPU y se traduce el contenido visible sin enviar texto a un servidor, util para privacidad y para ahorrar costes de API.
- Extension de navegador para traduccion de paginas o formularios: el modelo de 1.8B cuantizado a 4 bits cabe en la descarga del navegador (943 MB comprimido) y se ejecuta en GPU local mediante WebGPU.
- Traduccion de mensajes de usuario en aplicaciones de chat o redes sociales que corren integramente en el cliente, aprovechando el chat template con rol user.
- Traduccion de contenido generado por usuarios (comentarios, reviews) antes de guardarlo o mostrarlo, con un pipeline de una sola pasada y sin exponer los datos a terceros.
- Aplicaciones de escritorio o PWA offline: al ser un unico artefacto ONNX con pesos externos en un fichero, se puede empaquetar con la app y funcionar sin red.
- Herramientas educativas de idiomas que muestran traducciones instantaneas de frases cortas sin depender de servicios externos.
- Sustitucion de API de traduccion en entornos con requisitos de residencia de datos o sin acceso a internet, siempre que el rendimiento de 4 bits sea aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos en q4f16 ocupa aproximadamente 1,07 GB sin comprimir (943 MB en zstd). Con la cache KV en float16, la memoria necesaria es de unos 1,2 a 1,5 GB en funcion de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con soporte WebGPU (Chrome/Edge en Windows, macOS con Chrome reciente) o dispositivos con GPU integrada moderna. En servidores, una NVIDIA con al menos 4 GB de VRAM.
- Compatibilidad con GPU de consumo: si, cabe en GPUs consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) y en laptops con grafica integrada de gama media.
- Despliegue: Transformers.js con device="webgpu" y dtype="q4f16". Tambien puede cargarse con ONNX Runtime (Python o C++) por ser un artefacto ONNX estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion es autoregresiva con cache KV en float16; el rendimiento dependera de la GPU del cliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-ONNX (este) | 1.8B | no disponible | ONNX q4f16 | Apache-2.0 | HF (boxock) |
| tencent/Hy-MT3-1.8B (base) | 1.8B | no disponible | safetensors | Apache-2.0 | HF (tencent) |
| konstbet/Hy-MT3-1.8B-ONNX (original) | 1.8B | no disponible | ONNX q4f16 | Apache-2.0 | HF (konstbet) |

El repositorio de boxock es una copia literal del de konstbet (el autor lo indica expresamente); el modelo y la licencia son los mismos. Respecto al modelo base de Tencent, la diferencia es el formato ONNX y la cuantizacion 4 bits, que habilitan ejecucion en navegador a costa de una posible perdida de precision no documentada. No se dispone de datos de benchmarks para comparar con otros modelos de traduccion automatica.

## Limitaciones y advertencias

- Es una copia de un repositorio de terceros (konstbet), no una publicacion oficial de Tencent. La model card indica que se mantiene "en caso de que el original desaparezca"; sin actualizaciones ni mantenimiento garantizado.
- Al ser una cuantizacion a 4 bits con scales en float16, cabe esperar perdida de calidad en traducciones de lenguas con menos recursos (por ejemplo, minoritarias del listado) respecto al modelo base en precision completa; no se documenta la magnitud.
- No se documenta la longitud de contexto soportada, lo que limita el uso en documentos largos.
- Riesgo de alucinacion o de "explicaciones" adicionales: la model card sugiere pedir explicitamente "only output the translated result without any additional explanation", lo que indica que el modelo puede anadir texto no solicitado.
- No hay informacion sobre sesgos ni sobre la calidad de la traduccion en castellano en particular.
- Licencia Apache-2.0: permite uso comercial con atribucion y con el aviso de cambios; el autor de la conversion no aporta garantias adicionales.
- El fichero de pesos esta en un `.zst` con el `.onnx_data` sin comprimir como respaldo; el repositorio pesa 2.0 GB en total, por lo que la descarga y el almacenamiento en el navegador son considerables.
- Requiere WebGPU, no disponible en todos los navegadores y sistemas; sin WebGPU puede que no funcione en Transformers.js.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/boxock/Hy-MT3-1.8B-ONNX
- Repositorio original copiado: https://huggingface.co/konstbet/Hy-MT3-1.8B-ONNX
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- ONNX Runtime GenAI: https://github.com/microsoft/onnxruntime-genai
- Sitio del autor de la copia: https://boxock.com
