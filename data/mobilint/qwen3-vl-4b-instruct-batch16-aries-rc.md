# mobilint/Qwen3-VL-4B-Instruct-Batch16-aries-rc

## Resumen

`mobilint/Qwen3-VL-4B-Instruct-Batch16-aries-rc` es un paquete de despliegue derivado de Qwen3-VL-4B-Instruct, publicado por Mobilint para su acelerador NPU ARIES en la variante de runtime `aries-rc`. No es un modelo entrenado desde cero: es una compilación del checkpoint oficial de Qwen en formato MXQ propietario, con el codificador de visión y el decodificador de texto cuantizados y empaquetados para ejecutarse en hardware ARIES con el esquema de inferencia Global8.

La variante `Batch16` añade capacidad de servir hasta 16 peticiones simultáneas en el decodificador y fija una longitud máxima de caché de 4.096 tokens por petición. El repositorio combina artefactos compilados (`decoder.mxq` de unos 2,1 GB y `encoder.mxq` de unos 424 MB) con los ficheros de tokenización, configuración y un proxy Python (`proxy_qwen3_vl.py`) que requiere `trust_remote_code`.

Su relevancia ahora es práctica: permite ejecutar un modelo multimodal de ~4B parámetros (391 millones de parámetros en los pesos publicados en el Hub) sobre NPU ARIES mediante `transformers-mblt` y `vllm-mblt`, con licencia Apache 2.0 heredada del modelo base. Los datos de la model card son de finales de 2026 y el repositorio es privado, lo que limita la reproducibilidad fuera del ecosistema de Mobilint.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de visión + decodificador de texto) compilado con esquema Global8; arquitectura interna detallada no disponible |
| Parametros totales | 391.315.456 (según metadatos de pesos del Hub) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | 4.096 tokens de caché máxima por petición (`maxCacheLength`); `maxSequenceLength` del decodificador: 1.024 |
| Tipos de cuantizacion | Pesos en 4 y 8 bits con activaciones en 8 y 16 bits, definido por proyección; visión en 8 bits en todas las proyecciones |
| Idiomas soportados | No disponible (la model card no lista idiomas) |
| Licencia | Apache 2.0 (heredada del modelo base `Qwen/Qwen3-VL-4B-Instruct`) |
| Formato de pesos | MXQ (`decoder.mxq`, `encoder.mxq`) más `model.safetensors` de 1.565 MB; tamaño del repo: 6,6 GB |

Detalles de cuantización del decodificador (bits de peso / bits de activación):

| Proyeccion | Peso | Activacion |
|---|---|---|
| query | 4 | 8 |
| key | 4 | 8 |
| value | 8 | 8 |
| output | 4 | 16 |
| head | 4 | 8 |
| router | 8 | 8 |
| gate | 8 | - |
| ffn.up | 4 | 16 |
| ffn.gate | 4 | 16 |
| ffn.down | 4 | 16 |

El componente de visión usa 8 bits de peso y activación 8/16 bits en todas las proyecciones, con 52 capas con activaciones forzadas a 16 bits.

## Arquitectura y entrenamiento

No hay información sobre el proceso de entrenamiento en la información disponible. El modelo base es `Qwen/Qwen3-VL-4B-Instruct` del fabricante Qwen, y este repositorio es una variante cuantizada y compilada por Mobilint (`base_model_relation: quantized`). La cantidad de tokens de entrenamiento, la composición del dataset y el uso de RLHF o DPO no están disponibles.

La innovación técnica relevante no está en el modelo sino en el empaquetado: ambos componentes se compilan con el esquema Global8 y se reparten entre los clústeres `["0:0", "0:1"]` del dispositivo ARIES. El decodificador se compiló con `--no-prefill-decode-split` y requiere `core_mode` en `auto` porque distintas secciones del build Global8 mezclan instrucciones Global8 y Single. El prefill se trocea con tamaño automático de 256 y `maxCoreDataLength` es 256. El decodificador configura `text_config.max_batch_size` a 16; el codificador de visión no admite ampliar ese parámetro sin duplicar el encoder y agotar la memoria de la NPU. El runtime asociado es `qb Runtime` con soporte para `aries-rc`, junto con `transformers-mblt 0.8.0`, `vllm-mblt 0.11.0` y `mblt-npu-python 0.2.0`.

## Capacidades

- Generación de texto e inferencia imagen-texto (`pipeline_tag: image-text-to-text`), con plantilla de chat incluida (`chat_template.json`).
- Procesamiento de vídeo: el repositorio incluye `video_preprocessor_config.json`.
- Conversación multiturno mediante plantilla de chat y tokens de rol estándar; el decodificador soporta lotes de hasta 16 peticiones simultáneas.
- Razonamiento y capacidades heredadas de Qwen3-VL-4B-Instruct en la versión Instruct; el detalle exacto de tool calling, agentes y modo thinking no está disponible en la model card proporcionada.
- Cuantización de precisión mixta específica por proyección (4/8 bits en pesos, 8/16 bits en activaciones) para reducir huella sin recompilación por capa.
- Ejecución en NPU ARIES vía `transformers` (con `trust_remote_code=True`) y servidor compatible con vLLM.

## Casos de uso

- Servicio de inferencia multimodal en lotes sobre NPU ARIES: con `--max-num-seqs 16` y `--max-model-len 4096`, un endpoint vLLM puede atender hasta 16 peticiones concurrentes de imagen-texto, adecuado para escaneo documental o clasificación de imágenes en producción.
- Análisis de documentos escaneados: el pipeline `image-text-to-text` permite extraer texto y estructura de facturas, formularios o tickets con un contexto de 4.096 tokens por petición, suficiente para una página y su respuesta asociada.
- Asistencia visual conversacional multiservicio: la plantilla de chat y el batching de 16 peticiones permiten atender varios usuarios simultáneos en un asistente que describe imágenes o responde preguntas sobre capturas.
- Procesamiento de fotogramas de vídeo: el `video_preprocessor_config.json` incluido habilita entrada de vídeo para resumen de clips cortos o extracción de eventos, manteniendo el coste por petición dentro del límite de 4.096 tokens de caché.
- Despliegue en entornos de borde sin GPU: al compilarse para NPU con pesos en 4/8 bits, reduce el consumo de memoria frente a la ejecución en FP16, útil en cajas industriales o embebidos con acelerador ARIES.
- Evaluación de precisión cuantizada en pipelines propios: la configuración por proyección documentada permite medir el impacto de la cuantización Global8 frente al checkpoint original en tareas internas antes de adoptarlo en producción.
- Prototipado con vLLM: la compatibilidad con `vllm-mblt 0.11.0` permite reutilizar la API de vLLM y los clientes existentes, cambiando solo el cargador de modelo y el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas de precisión respecto al checkpoint original de Qwen.

## Requisitos de hardware

- Dispositivo objetivo: NPU ARIES (`aries-rc`), con los clústeres `["0:0", "0:1"]` asignados a ambos componentes; el número de dispositivo se selecciona mediante `--model-loader-extra-config '{"dev_no":0}'`.
- VRAM equivalente: no disponible como dato de VRAM; el repositorio ocupa 6,6 GB en disco y los artefactos compilados pesan aproximadamente 2,1 GB (`decoder.mxq`) y 424 MB (`encoder.mxq`).
- GPU recomendadas: no aplica; el paquete está compilado para NPU ARIES y no se documenta ejecución en GPU de consumo.
- Cabe en GPU de consumo: no disponible / no aplica para esta build.
- Opciones de despliegue: `transformers` con `transformers-mblt==0.8.0` y `mblt-npu-python==0.2.0`, o servidor vLLM con `vllm-mblt==0.11.0`; requiere `trust_remote_code=True` y revisar `proxy_qwen3_vl.py` antes de habilitarlo.
- Latencia y throughput: no disponibles. Se conoce el límite de lote (16 peticiones) y de contexto (4.096 tokens de caché) pero no se publican cifras de tokens/s.
- Notas operativas: no configurar `max_batch_size` en `--model-loader-extra-config`, porque se aplicaría también al codificador de visión y puede duplicarlo agotando la memoria de la NPU. Con PyTorch 2.13.0 (build CPU) y vLLM 0.32.0, `torch.accelerator.empty_cache()` puede lanzar una excepción al apagar el servidor. Si se ejecuta el ejemplo de Transformers en la misma NPU, hay que cerrar el proceso antes de arrancar el servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen3-VL-4B-Instruct-Batch16-aries-rc | 391.315.456 (pesos del Hub) | 4.096 tokens de caché / 1.024 de secuencia | MXQ + safetensors | Apache 2.0 | Repositorio privado en Hugging Face, requiere cuenta con acceso |
| Qwen/Qwen3-VL-4B-Instruct | ~4B (modelo base) | No disponible en la información proporcionada | safetensors (checkpoint de referencia) | Apache 2.0 | Público en Hugging Face |
| Otras build de Mobilint para Qwen3-VL | No disponible | No disponible | MXQ | Apache 2.0 | No disponible en la información proporcionada |

Rendimiento comparado: no disponible; no hay benchmarks publicados que permitan comparar la build cuantizada con el checkpoint original ni con alternativas.

## Limitaciones y advertencias

- Repositorio privado: requiere iniciar sesión en Hugging Face con una cuenta con acceso; no es descargable por cualquiera.
- Dependencia de `trust_remote_code=True`: el repositorio incluye `proxy_qwen3_vl.py` de 2.366 bytes que se ejecuta en la carga del modelo; hay que revisarlo antes de habilitarlo en producción.
- Acoplamiento al hardware: los ficheros MXQ están compilados para NPU ARIES con el esquema Global8 y no funcionan fuera de ese dispositivo y de la versión de runtime `aries-rc`.
- Límites de contexto reducidos frente al modelo base: 4.096 tokens de caché y 1.024 de longitud de secuencia máxima en el decodificador, lo que puede truncar entradas multimodal largas o vídeos extensos.
- Límite de lote fijado a 16 peticiones; ampliarlo en `model-loader-extra-config` puede replicar el codificador de visión y agotar la memoria de la NPU.
- Riesgo de degradación por cuantización: pesos en 4 bits en la mayoría de proyecciones del decodificador, sin métricas publicadas que cuantifiquen la pérdida de precisión frente al checkpoint original.
- Idiomas soportados no documentados en esta ficha; la cobertura lingüística heredada debe verificarse contra la model card de Qwen3-VL-4B-Instruct.
- Sesgos y alucinaciones: no hay evaluación específica publicada para esta build cuantizada; se heredan los riesgos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el repositorio no concede derechos adicionales sobre la marca ni sobre el modelo base más allá de los del upstream.
- Problemas conocidos de apagado con PyTorch 2.13.0 (build CPU) y vLLM 0.32.0 en `torch.accelerator.empty_cache()`; conviene validar en el entorno concreto antes de desplegar.
- Ficha elaborada con información del 26 de diciembre de 2026; el repositorio tiene 48 descargas y 0 likes, sin evidencia pública de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/Qwen3-VL-4B-Instruct-Batch16-aries-rc
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Checkpoint de referencia: `Qwen/Qwen3-VL-4B-Instruct@ebb281ec70b05090aa6165b016eac8ec08e71b17`
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paquetes PyPI referenciados: `transformers-mblt 0.8.0`, `vllm-mblt 0.11.0`, `mblt-npu-python 0.2.0`
- No se han encontrado papers, blogs, repos adicionales ni demos en la información proporcionada.
