# mobilint/Qwen3-VL-2B-Instruct-Batch16-aries-rc

## Resumen

`mobilint/Qwen3-VL-2B-Instruct-Batch16-aries-rc` es un artefacto de despliegue derivado de `Qwen/Qwen3-VL-2B-Instruct` (desarrollado por Qwen, ahora Alibaba Cloud), publicado por Mobilint para ejecutar ese modelo multimodal sobre su hardware NPU ARIES en la configuracion `aries-rc`. No se trata de pesos en formato estandar: el repositorio contiene ficheros compilados de tipo MXQ para el encoder de vision y el decoder de texto, junto con los assets de host necesarios (tokenizador, plantilla de chat, configuraciones de preprocesado y un modulo `proxy_qwen3_vl.py`).

El modelo resuelve el problema de llevar un VLM de 2B de parametros a inferencia en aceleradores especificos con cuantizacion de 8 bits y soporte de batching. La variante `Batch16` permite hasta 16 peticiones simultaneas por lote con una cache maxima de 4.096 tokens por peticion, lo que resulta relevante para despliegues de servidor con vLLM sobre NPU.

La relevancia actual es practica: muestra el patron de portado de un modelo abierto de Qwen a hardware alternativo, con compilacion Global8, bit-widths por proyeccion explicitos y soporte en `transformers-mblt` (0.8.0), `vllm-mblt` (0.11.0) y `mblt-npu-python` (0.2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en el detalle del repositorio; deriva del decoder y encoder de Qwen3-VL-2B-Instruct (transformer multimodal con encoder de vision y decoder de texto compilados) |
| Parametros totales | 313.524.224 (segun metadatos del Hub para los pesos; el artefacto MXQ compilado ocupa aproximadamente 2,16 GB entre decoder.mxq y encoder.mxq) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | Cache maxima de 4.096 tokens por peticion; `maxSequenceLength` de compilacion 1.024 en el decoder |
| Tipos de cuantizacion | Compilacion Global8: pesos a 8 bits en todas las proyecciones; activaciones a 8 y 16 bits segun proyeccion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQ (artefactos compilados `decoder.mxq` y `encoder.mxq`) mas `model.safetensors` de 1,25 GB en el repositorio |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo original, solo su portado. El checkpoint de referencia es `Qwen/Qwen3-VL-2B-Instruct` en el commit `e2378df056d88153dc44616229fa371fcb87e236`, y la relacion declarada es "quantized". La arquitectura es la de un modelo de vision-lenguaje de Qwen, con encoder de vision y decoder de texto, ambos compilados con el esquema de inferencia Global8 de Mobilint.

Los detalles tecnicos destacables son los de compilacion e inferencia, no los de entrenamiento: el decoder se compilo con `--no-prefill-decode-split`, usa `core_mode: auto` (mezcla de instrucciones Global8 y Single), modo batch 16 y `maxCoreDataLength: 256`, con prefiltro de chunks `{"auto": 256}`. Las proyecciones query, key, value, output, head, router y gate se compilan a 8 bits de peso; `ffn.up`, `ffn.gate` y `ffn.down` usan 8 bits de peso y 16 bits de activacion. El encoder de vision sigue un esquema equivalente con `core_mode: global8`. Hay 52 capas con activaciones a 16 bits, con overrides por capa (por ejemplo, bloques `add/reshape/layernorm` y `model_deepstack_merger_list_0_norm`).

## Capacidades

- Generacion de texto a partir de imagen y texto (pipeline `image-text-to-text`).
- Conversacion multi-turno con plantilla de chat incluida en `chat_template.json`.
- Procesado de video, apoyado por `video_preprocessor_config.json` y la configuracion de preprocesado del encoder de vision.
- Capacidades de razonamiento y texto heredadas de Qwen3-VL-2B-Instruct (no detalladas en el repositorio).
- Soporte de batching de hasta 16 peticiones concurrentes con cache de 4.096 tokens por peticion.
- Integracion con `transformers` mediante `AutoModelForImageTextToText` y con vLLM mediante `vllm-mblt`.
- Tool calling / function calling: no se documenta en el repositorio.
- Capacidades de agente o razonamiento multi-paso: no se documentan en el repositorio.
- Capacidades multilingues: no disponibles.
- Modo thinking o audio: no disponibles.

## Casos de uso

- Atencion al cliente con imagen adjunta: el modelo puede procesar capturas o fotos de productos en una conversacion multi-turno, con 4.096 tokens de cache por peticion y batching de 16 hilos para reducir el coste por consulta en la NPU ARIES.
- Clasificacion y descripcion de imagenes en lote: el modo `Batch16` permite evaluar lotes de 16 imagenes con una sola ejecucion, adecuado para catalogos de producto, moderacion de contenido o anotaciones automaticas.
- Analisis de video en pipelines de vigilancia o monitorizacion: la inclusion de `video_preprocessor_config.json` indica soporte de entrada de video, util para resumen de fotogramas o deteccion de eventos en entornos con restricciones de consumo.
- Verificacion documental y OCR asistido: combinando el encoder de vision con el decoder, se pueden extraer datos de facturas o formularios y responder preguntas sobre el contenido.
- Despliegue de copiloto multimodal en entornos industriales con hardware dedicado: al compilarse para ARIES, permite inferencia local sin GPU, integrable con vLLM (`max-num-seqs 16`, `max-model-len 4096`).
- Procesos de evaluacion y benchmarking de hardware NPU: el repositorio sirve como referencia reproducible para medir latencia y throughput de Qwen3-VL-2B en ARIES frente a la ejecucion en GPU.
- Asistente para revisión de imagen satelital o de inspeccion visual en campo, con hasta 16 analisis concurrentes y respuestas en lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES, variante `aries-rc`, con clusters `["0:0", "0:1"]`. No es ejecutable en GPU ni CPU convencional con estos artefactos.
- Compilacion a 8 bits: decoder.mxq ocupa 1.750.414.655 bytes (1,63 GB) y encoder.mxq 415.518.782 bytes (0,39 GB). El repo completo ocupa 7,8 GB, con 1,25 GB correspondientes a `model.safetensors` de referencia.
- Opciones de despliegue: `transformers-mblt==0.8.0` y `mblt-npu-python==0.2.0` para Transformers; `vllm-mblt==0.11.0` para servidor vLLM.
- Configuracion vLLM: `--max-num-seqs 16`, `--max-model-len 4096`, `--trust-remote-code`, `--model-loader-extra-config '{"dev_no":0}'`.
- Riesgo de memoria en NPU: fijar `max_batch_size` en `--model-loader-extra-config` puede aplicarlo tambien al encoder de vision y agotar la memoria de la NPU, segun advierte la model card.
- Convivencia de procesos: si se ejecuta el ejemplo de Transformers sobre la misma NPU, hay que cerrarlo antes de arrancar el servidor vLLM.
- Latencia y throughput estimados: no disponibles.
- Caveat de apagado: con el build de CPU de PyTorch 2.13.0 y vLLM 0.32.0, `torch.accelerator.empty_cache()` puede lanzar una excepcion al detener el servidor.
- Cabida en GPU de consumo: no aplica; el artefacto esta compilado para ARIES. Para un equivalente en multiplicador de 8 GB seria necesario convertir el modelo original a un formato compatible (GGUF, safetensors), no disponible en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen3-VL-2B-Instruct-Batch16-aries-rc | 313.524.224 segun Hub | 4.096 tokens de cache por peticion | MXQ compilado | Apache 2.0 | Repositorio privado con acceso mediante cuenta autorizada |
| Qwen/Qwen3-VL-2B-Instruct (upstream) | 2B (familia Qwen3-VL-2B) | No disponible en esta informacion | Safetensors | Apache 2.0 | Publico en Hugging Face |
| Mobilint aries-rc de otros modelos Qwen3-VL | No disponible | No disponible | MXQ | Apache 2.0 | Patron analogo de compilacion |

La alternativa natural es el modelo upstream `Qwen/Qwen3-VL-2B-Instruct`, con pesos estandar y ejecutable en GPU; la variante de Mobilint es estrictamente un portado optimizado para NPU ARIES.

## Limitaciones y advertencias

- Dependencia exclusiva de hardware ARIES: los artefactos MXQ estan compilados para `aries-rc`; no funcionan en GPU ni en CPU sin una reconversion.
- Acceso restringido: la model card indica que hay que iniciar sesion en Hugging Face con una cuenta con acceso a este repositorio privado.
- Codigo remoto: requiere `trust_remote_code=True`; la model card recomienda revisar `proxy_qwen3_vl.py` antes de habilitarlo.
- Cuantizacion agresiva: pesos a 8 bits con activaciones mixtas de 8/16 bits pueden degradar la precision frente a la version original en tareas de razonamiento fino u OCR de baja calidad.
- Ventana de cache limitada a 4.096 tokens por peticion: no apta para contextos largos, documentos extensos ni videos de larga duracion.
- Idiomas no declarados: la model card no especifica el soporte multilingue del portado.
- Riesgo de alucinacion heredado del modelo base Qwen3-VL-2B-Instruct; las afirmaciones sobre contenido de imagen debes verificarasse en produccion.
- Restricciones de licencia: Apache 2.0, con atribucion a Qwen; el repositorio no otorga derechos adicionales.
- Modo batch 16 por defecto: si se ajusta `max_batch_size` en la configuracion del loader de vLLM, se puede replicar el encoder de vision y consumir toda la memoria de la NPU.
- Estabilidad de apagado: excepcion conocida en `torch.accelerator.empty_cache()` durante el shutdown con PyTorch 2.13.0 build CPU y vLLM 0.32.0.
- `core_mode` debe permanecer en `auto`; cambiarlo invalida el esquema de compilacion Global8.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Qwen3-VL-2B-Instruct-Batch16-aries-rc
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Commit de referencia del checkpoint: `Qwen/Qwen3-VL-2B-Instruct@e2378df056d88153dc44616229fa371fcb87e236`
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Metodos de instalacion (PyPI): `transformers-mblt==0.8.0`, `vllm-mblt==0.11.0`, `mblt-npu-python==0.2.0`
- Repositorios de codigo de Mobilint, papers y demos: no disponibles en la informacion proporcionada.
