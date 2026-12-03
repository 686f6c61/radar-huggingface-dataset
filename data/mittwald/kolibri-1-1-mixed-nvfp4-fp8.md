# mittwald/Kolibri-1.1-mixed-NVFP4-FP8

## Resumen

Kolibri-1.1-mixed-NVFP4-FP8 es una cuantizacion de 4 bits calibrada con GPTQ del modelo Kolibri 1.1 de Aleph Alpha, un modelo de mezcla de expertos (MoE) de 75.000 millones de parametros con 3.440 millones activos, disenado para razonamiento en aleman e ingles. La publica mittwald, que no tiene relacion con Aleph Alpha, con el objetivo de reducir el peso en memoria de los pesos de 73,4 GiB a 42,81 GiB y permitir servir el contexto nativo de 262.144 tokens (ampliable hasta 1.048.576) en una sola GPU NVIDIA Blackwell de 96 GB.

La relevancia practica esta en el ahorro de memoria: con un pool de KV cache de 10,17 millones de tokens en una RTX PRO 6000 Blackwell, se pueden atender muchos usuarios en paralelo manteniendo el contexto completo, algo que la version FP8 original no permite en una sola tarjeta. Los pesos de los expertos enrutados se almacenan en NVFP4 (W4A4) y los MLP densos en FP8 E4M3, mientras que atencion, embeddings, `lm_head` y routers permanecen en BF16.

El checkpoint conserva la licencia Apache 2.0 del modelo original y mantiene tokenizer, plantilla de chat y configuracion de generacion sin cambios. Requiere GPU Blackwell (SM 10.0 o SM 12.0) y el plugin de inferencia de Aleph Alpha sobre vLLM, ya que vLLM estandar no soporta la atencion dispersa de este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Kolibri1_1ForCausalLM`, transformer MoE con atencion de ventana deslizante e indexada dispersa; 50 capas, 384 expertos enrutados en capas 2-49 |
| Parametros totales | 38.873.878.784 (segun safetensors); el autor declara 75B en la model card |
| Parametros activos | 3.440 millones (3,44B) |
| Longitud de contexto | 262.144 tokens nativo; hasta 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 W4A4 (E2M1, escala E4M3 por 16 valores, escala global FP32) en expertos enrutados; FP8 E4M3 con escalas de bloque 128x128 en MLP densos; BF16 en atencion, embeddings, `lm_head`, routers y normas |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Apache 2.0 (fichero de licencia de Aleph Alpha sin modificar) |
| Formato de pesos | safetensors con `compressed-tensors`, `mixed-precision`; libreria vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 50 capas con 384 expertos enrutados en las capas 2 a 49, mas expertos compartidos y MLP densos en las capas 0-1. Incorpora atencion de ventana deslizante combinada con atencion indexada dispersa, lo que permite manejar contextos muy largos con coste sublineal en parte de las capas. Los datos de entrenamiento del modelo original no se detallan en la informacion disponible; los datasets listados en las etiquetas (FineWeb2-HQ, fineweb-edu, german-commons, germanrag, oasst2, aya_dataset) corresponden al material de referencia asociado y no se especifica su composicion exacta ni el numero de tokens.

La innovacion de este checkpoint es puramente de cuantizacion: como Aleph Alpha solo publico Kolibri 1.1 en FP8, mittwald expandio primero esos pesos a BF16 (multiplicando por la escala de cada bloque 128x128) y ejecuto GPTQ sobre esa copia con 512 muestras de calibracion (1,42 millones de tokens, aproximadamente 75 % en aleman). Se uso llm-compressor 0.15.0 y compressed-tensors 0.20.1. El `config.json` es el de Aleph Alpha con el `quantization_config` sustituido; tokenizer, plantilla de chat, `generation_config.json`, `LICENSE` y `RESPONSIBLE_USE.md` se mantienen intactos. La decodificacion recomendada es temperatura 1.0, top_p 0.99 y top_k 128, con el trazado de razonamiento devuelto por separado del contenido del mensaje.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Razonamiento con modo de traza explicita (reasoning), devuelta de forma separada al contenido.
- Tool calling y function calling, con parser dedicado `kolibri1` en vLLM y seleccion automatica de herramientas.
- Razonamiento multi-paso y flujos de agente, apoyados en el contexto largo y en el parser de razonamiento.
- Contexto muy largo: hasta 1.048.576 tokens, con recuperacion verificada de una aguja a 1,0 millon de tokens en 48 segundos.
- Capacidades matematicas y de resolucion de problemas evaluadas por el autor en GSM8K.
- Conocimiento factual en aleman y recuperacion aumentada sobre documentos en aleman (RAG), medidas por el autor.
- No se documentan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en aleman e ingles: el modelo puede mantener conversaciones multi-turno con historial extenso gracias a los 262.144 tokens nativos, sin truncar el contexto de sesiones largas.
- RAG sobre documentacion corporativa en aleman: el autor reporta precision equivalente a la version FP8 en pruebas de RAG en aleman, y el contexto de 1M permite inyectar grandes lotes de documentos en una sola peticion.
- Agentes con herramientas: el soporte de tool calling con parser nativo en vLLM permite integrar el modelo en pipelines que consultan APIs, bases de datos o sistemas internos de forma multi-paso.
- Analisis de expedientes o contratos largos: con 1M de tokens se puede procesar un volumen de texto equivalente a cientos de paginas en una unica ventana, util en entornos legales o administrativos alemanes.
- Generacion asistida de codigo y scripts: el modelo base incluye capacidades de codigo y razonamiento; el checkpoint las conserva y puede servirse en un endpoint compatible con OpenAI a traves de vLLM.
- Despliegue multiusuario en una sola GPU: con 42,81 GiB de pesos y un pool de KV de 10,17 millones de tokens en una RTX PRO 6000 Blackwell, se pueden atender decenas de usuarios concurrentes con contexto de 64k cada uno.
- Evaluacion y prototipado de modelos alemanes: al caber en una tarjeta profesional de 96 GB, sirve para experimentar con un MoE de 75B sin infraestructura multi-GPU.

## Benchmarks y rendimiento

Datos publicados por el autor del checkpoint (mittwald), comparando con la version FP8 del modelo original en el mismo motor, GPU y ajustes:

| Metrica | FP8 original | Este checkpoint |
|---|---|---|
| Pesos en memoria GPU | 73,4 GiB | 42,81 GiB (-42 %) |
| KV cache en una RTX PRO 6000, contexto 64k, KV BF16 | 359.895 tokens | 1.412.102 tokens (3,9x) |
| Throughput de salida, 64 usuarios paralelos (8k entrada / 512 salida) | 905 tok/s | 995 tok/s (+10 %) |
| Precision (GSM8K, hechos en aleman, RAG en aleman, tool calls) | linea base | dentro del ruido de muestreo |
| Mismo token top que la version FP8 cuando el modelo esta seguro | - | 98,9 % |
| Contexto completo de 1M en una tarjeta, KV BF16 | no medido | pool de 10,17M tokens; aguja encontrada a 1,0M en 48 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K con cifras absolutas) en la informacion disponible; las cifras anteriores son comparativas entre el checkpoint cuantizado y su referencia FP8.

## Requisitos de hardware

- VRAM estimada para inferencia: 42,81 GiB solo de pesos; con KV cache BF16 y contexto de 64k se necesita holgura adicional, por lo que una GPU de 80-96 GB es el objetivo practico.
- GPU recomendadas: NVIDIA B200 (SM 10.0) y NVIDIA RTX PRO 6000 Blackwell Server Edition (SM 12.0, 96 GB). NVFP4 exige arquitectura Blackwell.
- No cabe en GPU de consumo: se requiere una tarjeta profesional Blackwell de gran capacidad; las RTX 4090/5090 no soportan NVFP4 de forma nativa ni disponen de VRAM suficiente.
- Opciones de despliegue: vLLM con el plugin `aleph-alpha-inference` de Aleph Alpha (imagen `ghcr.io/aleph-alpha/aleph-alpha-inference:2.0.0-vllm0.33.0`). vLLM estandar no tiene soporte nativo de Kolibri 1.1 y su backend Transformers no soporta la atencion dispersa. En SM 12.x el plugin 2.0.0 rechaza el arranque y hay que aplicar el hook `sitecustomize.py` de `pdchristian/Kolibri-1.1-NVFP4`, que ademas mueve las capas de ventana deslizante a FlashAttention-2.
- Restriccion de KV cache: con el hook en SM 12.x el KV cache debe permanecer en BF16; FP8 KV falla al arrancar con el error `FP8 KV cache requires FA3 on SM90, FA4 with head_size=512 on SM90, or FA4 on SM100`.
- Latencia y throughput: 995 tok/s de salida con 64 usuarios paralelos (8k de entrada, 512 de salida) en RTX PRO 6000 Blackwell; recuperacion de una aguja a 1,0M de tokens en 48 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kolibri-1.1-mixed-NVFP4-FP8 (este) | 75B totales / 3,44B activos | 262.144 nativo, hasta 1.048.576 | NVFP4 + FP8, safetensors | Apache 2.0 | Hugging Face, requiere plugin vLLM |
| Aleph-Alpha/Kolibri-1.1 (FP8) | 75B totales / 3,44B activos | 262.144 nativo, hasta 1.048.576 | FP8 E4M3, safetensors | Apache 2.0 | Hugging Face, plugin vLLM |
| pdchristian/Kolibri-1.1-NVFP4 | 75B totales / 3,44B activos | 262.144 nativo, hasta 1.048.576 | NVFP4 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar con modelos de otros autores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta aleman e ingles; no se documenta cobertura multilingue adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el checkpoint no lo modifica y el autor no publica evaluaciones de factualidad mas alla de sus pruebas internas.
- Requiere hardware Blackwell y un plugin propietario de Aleph Alpha; no funciona con vLLM estandar ni con llama.cpp u Ollama en la informacion disponible.
- En SM 12.x el plugin oficial rechaza el arranque y hay que aplicar un hook de terceros no incluido en el repositorio, lo que anade una dependencia externa para produccion.
- Con el hook, el KV cache debe ser BF16; no se puede usar FP8 KV en SM 12.x.
- La cuantizacion NVFP4 puede degradar tareas no evaluadas por el autor; las pruebas de precision se limitan a GSM8K, hechos en aleman, RAG en aleman y tool calls.
- El checkpoint no esta respaldado por Aleph Alpha; para uso en produccion conviene revisar la model card original y el documento `RESPONSIBLE_USE.md`.
- Licencia Apache 2.0 permite uso comercial, pero se mantiene el fichero de licencia de Aleph Alpha sin modificar.
- Fecha de corte de conocimiento: 18 de junio de 2026, sin cambios por la cuantizacion.
- El repositorio tiene pocas descargas y likes (27 y 2 en el momento de la consulta), por lo que la validacion comunitaria es limitada.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/mittwald/Kolibri-1.1-mixed-NVFP4-FP8
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Blog de Aleph Alpha sobre Kolibri 1.1: https://aleph-alpha.com/en/blog/kolibri-1-1/
- Plugin de inferencia de Aleph Alpha: https://github.com/Aleph-Alpha/aleph-alpha-inference
- Checkpoint NVFP4 de referencia con el hook SM 12.x: https://huggingface.co/pdchristian/Kolibri-1.1-NVFP4
- Web de mittwald: https://www.mittwald.de
