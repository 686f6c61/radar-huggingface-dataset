# chenxluo/Qwen4-35B-A3B-uncensored-NVFP4-lin4

## Resumen

`chenxluo/Qwen4-35B-A3B-uncensored-NVFP4-lin4` es un checkpoint cuantizado en NVFP4 derivado de `benthecarman/Qwen4-35B-A3B-uncensored-NVFP4`, a su vez una version "abliterated" (sin mecanismos de rechazo) de un modelo Qwen4 de tipo MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador. El autor, chenxluo, aplica una cuantizacion adicional por redondeo al mas cercano (RTN) a 321 proyecciones lineales que el checkpoint upstream mantenia en BF16: proyecciones de atencion y de GDN, el indexer, el experto compartido y `lm_head`, pasandolas a NVFP4 W4A4 con grupos de 16 pesos.

El modelo resuelve un problema de eficiencia en inferencia: al reducir esas 321 matrices a 4 bits se libera memoria en GPU (de 23,2 GiB a 20,6 GiB de pesos cargados) y se duplica practicamente la capacidad de cache KV disponible (de 106.105 a 199.338 tokens en una RTX 5090 de 32 GB), con un aumento de throughput de decodificacion de entre el 28 % y el 59 % segun el nivel de concurrencia. Es relevante porque permite servir un modelo multimodal de 35B en una unica GPU consumer Blackwell, algo que el checkpoint upstream no lograba con la misma holgura.

La cuantizacion NVFP4 solo dispone de kernels en hardware Blackwell (RTX 5090, RTX PRO 6000, B200, DGX Spark), y el checkpoint esta pensado para vLLM 0.35.0 con `--quantization modelopt_mixed`. El modelo es multimodal (image-text-to-text) e incluye torre de vision, cabeza MTP y tabla PLE heredadas sin cambios del upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion lineal GDN e indexer (familia Qwen4, `model_type: qwen4_exp`, `architectures: Qwen4ExpForConditionalGeneration`) |
| Parametros totales | 35B segun el identificador del modelo (recuento no verificado; el autor no publica desglose) |
| Parametros activos | 3B segun el identificador del modelo (recuento no verificado) |
| Longitud de contexto | No disponible en la model card; en las pruebas de serving se uso `--max-model-len 16384` |
| Tipos de cuantizacion | NVFP4 W4A4 (grupos de 16 pesos, escalas de bloque e4m3) en expertos, proyecciones lineales, indexer, experto compartido y `lm_head`; FP8 en la tabla PLE; BF16 en torre de vision, cabeza MTP y tokenizer; etiqueta general "8-bit" en los tags de Hugging Face |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria vllm; repo de 44,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4 con proyecciones de atencion lineal del tipo GDN (Gated DeltaNet) y un indexer para recuperacion dispersa, mas una torre de vision que lo habilita como modelo image-text-to-text. Incluye una tabla PLE (probablemente embeddings posicionales o de prompt aprendidos) y una cabeza MTP (multi-token prediction) para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el checkpoint upstream es una variante "abliterated" que elimina los mecanismos de rechazo del modelo original, pero el proceso concreto de abliteracion no se detalla en la informacion disponible.

La innovacion tecnica de este checkpoint concreto es la receta de cuantizacion: RTN sin calibracion sobre 321 proyecciones lineales, con 16 pesos por grupo, escalas de bloque en e4m3 y una escala global calculada como `amax / 448 / 6`. Las shards que vLLM fusiona en una sola lineal (q, k, v e indexer; `in_proj_qkv` e `in_proj_z`; gate y up) comparten la mayor escala global del grupo, porque el kernel recibe una sola escala por capa. `input_scale` se fija a 1.0 en todas las capas, ya que la escala global solo mueve las escalas de bloque dentro del rango de e4m3 y nada se recorta por debajo de 2688. El script `rtn_nvfp4.py` incluido en el repositorio reproduce el checkpoint desde el upstream en unos 80 segundos en una RTX 5090.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat (incluye `chat_template.jinja` compatible con el tokenizer).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`): descripcion de imagenes, anotacion y respuestas condicionadas por una imagen.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4, aunque no se han publicado evaluaciones especificas en esta ficha.
- Salida estructurada mediante JSON schemas: el autor reporta 1.960 peticiones estructuradas con esquemas JSON en su carga de trabajo de captioning.
- Modo "uncensored"/"abliterated": el modelo describe contenido sexual explicito en lugar de rechazarlo, segun la propia model card.
- Decodificacion especulativa mediante la cabeza MTP incluida en el checkpoint.
- Capacidades multilingues: no disponibles (no se declaran idiomas soportados).
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Anotacion y captioning de imagenes a escala: el autor valida el checkpoint con 66 imagenes y 1.960 peticiones estructuradas con esquemas JSON a 64 peticiones en vuelo, alcanzando 13,9 peticiones/s frente a 8,9 del upstream. Es adecuado porque la torre de vision y la salida estructurada permiten generar metadatos consistentes en pipelines de etiquetado.
- Servicio de un modelo multimodal de 35B en una unica GPU consumer: con 20,6 GiB de pesos y 199.338 tokens de cache KV en una RTX 5090 de 32 GB, el checkpoint permite atender contexto largo y alta concurrencia sin recurrir a GPUs de datacenter.
- Generacion de descripciones para contenido para adultos: el checkpoint upstream esta disenado para no rechazar contenido sexual explicito; se usaria en plataformas o herramientas para adultos que necesiten describir o clasificar imagenes de ese tipo, con las advertencias legales correspondientes.
- Evaluacion de sesgos y seguridad en modelos abliterated: investigadores que estudian el efecto de la eliminacion de rechazos pueden comparar este checkpoint con el upstream (misma arquitectura, distinta cuantizacion) usando la metrica de NLL/token y top-1 reportada (0,851 y 78,4 % frente a 0,809 y 79,9 %).
- Despliegue con vLLM en produccion de baja latencia: el paso de decodificacion baja de 10,00 ms a 8,17 ms con 16 tokens en vuelo, lo que lo hace apto para servicios interactivos con requisitos de latencia estrictos en hardware Blackwell.
- Prototipado de pipelines de vision-lenguaje con presupuesto de memoria ajustado: al liberar 2,6 GiB de pesos respecto al upstream, se puede asignar mas memoria a cache KV o a otros procesos en la misma GPU.
- Reproduccion y estudio de tecnicas de cuantizacion NVFP4: el script `rtn_nvfp4.py` permite regenerar el checkpoint y medir el impacto de cuantizar proyecciones lineales adicionales sobre la calidad, util para equipos que investigan cuantizacion de modelos MoE.

## Benchmarks y rendimiento

El autor publica dos conjuntos de mediciones: rendimiento de serving en vLLM 0.35.0 sobre una RTX 5090 (32 GB, 575 W) con `--max-model-len 16384 --enable-prefix-caching --disable-extensible-kv-cache --mamba-ssm-cache-dtype bfloat16 --attention-config.indexer_kv_dtype fp8`, y calidad en una tarea de anotacion de imagenes.

Rendimiento de serving:

| Metrica | Upstream | Este checkpoint |
|---|---|---|
| Memoria de modelo en GPU | 23,2 GiB | 20,6 GiB |
| Cache KV disponible | 106.105 tokens | 199.338 tokens |
| Output tok/s (1024 in / 256 out, 8 en vuelo) | 879 | 1.126 |
| Output tok/s (16 en vuelo) | 1.382 | 1.795 |
| Output tok/s (32 en vuelo) | 1.689 | 2.468 |
| Output tok/s (48 en vuelo) | 1.718 | 2.730 |
| Paso de decodificacion a 16 tokens | 10,00 ms | 8,17 ms |
| Paso de decodificacion a 32 tokens | 11,28 ms | 9,06 ms |
| Peticiones/s en captioning (66 imagenes, 1.960 peticiones, 64 en vuelo) | 8,9 | 13,9 |

Calidad (teacher-forced sobre 240 respuestas grabadas de un pipeline de anotacion de imagenes, 36k tokens, sin imagen en el contexto):

| Metrica | Upstream | Este checkpoint |
|---|---|---|
| NLL / token | 0,809 | 0,851 |
| Top-1 | 79,9 % | 78,4 % |

Prueba de rechazos (116 imagenes: 6 que un modelo censurado rechaza de plano, 90 con contenido explicito que evita nombrar, 20 de control), con decodificacion greedy: ningun rechazo en ninguno de los dos checkpoints; el contenido explicito se nombra en 10 de las 90 en ambos; ningun termino explicito en los controles en ambos. Las descripciones son aproximadamente un 7 % mas cortas en este checkpoint.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni lm-eval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 20,6 GiB de pesos en GPU con la configuracion de vLLM indicada; el repo ocupa 44,1 GB en disco.
- GPU recomendadas: exclusivamente hardware Blackwell con kernels NVFP4: RTX 5090 (32 GB), RTX PRO 6000, B200 y DGX Spark. No hay kernels NVFP4 para generaciones anteriores.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB, donde deja 199.338 tokens de cache KV con la configuracion del autor.
- Opciones de despliegue: vLLM 0.35.0 con `--trust-remote-code --quantization modelopt_mixed --gpu-memory-utilization 0.95`; el autor requiere ademas los kernels de hyper-connection de su fork `chenxluo/vllm` (rama `mgbc`, patch 0002) con `VLLM_MARLIN_USE_ATOMIC_ADD=1`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: paso de decodificacion de 8,17 ms a 16 tokens y 9,06 ms a 32 tokens; entre 1.126 y 2.730 tokens de salida por segundo segun concurrencia (8 a 48 peticiones en vuelo) en una RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chenxluo/Qwen4-35B-A3B-uncensored-NVFP4-lin4` (este) | 35B totales / 3B activos (segun identificador, no verificado) | No disponible (probado a 16.384) | 1.126-2.730 tok/s en RTX 5090; NLL 0,851 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `benthecarman/Qwen4-35B-A3B-uncensored-NVFP4` (upstream) | 35B totales / 3B activos (segun identificador) | No disponible | 879-1.718 tok/s en RTX 5090; NLL 0,809 | Apache 2.0 (heredada) | Hugging Face |
| Modelos Qwen4 censurados de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al checkpoint upstream, del que este deriva.

## Limitaciones y advertencias

- Contenido explicito: el checkpoint es "uncensored"/"abliterated" y describe contenido sexual explicito en lugar de rechazarlo; esta destinado a adultos y su uso es responsabilidad del usuario.
- Sesgos conocidos: no se han publicado evaluaciones de sesgo; la abliteracion puede alterar el comportamiento del modelo en dominios sensibles mas alla del contenido sexual.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la cuantizacion adicional degrada ligeramente la calidad (NLL de 0,809 a 0,851; top-1 de 79,9 % a 78,4 %).
- Limitaciones de contexto e idioma: no se declara longitud de contexto maxima ni idiomas soportados; las pruebas se hicieron con 16.384 tokens de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede estar sujeto a normativa sobre material para adultos segun la jurisdiccion.
- Hardware restringido: los kernels NVFP4 solo existen en Blackwell; no es desplegable en A100, H100 ni RTX 4090.
- Dependencias de software: requiere vLLM 0.35.0, `--trust-remote-code`, `--quantization modelopt_mixed` y, segun el autor, un fork especifico de vLLM con kernels de hyper-connection; sin ellos el rendimiento reportado no se reproduce.
- Evaluacion incompleta: el autor indica explicitamente que no se ejecuto lm-eval ni el pipeline completo; solo se midieron NLL/top-1 en 240 respuestas y una prueba de rechazos con 116 imagenes.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.
- El recuento de parametros del identificador (35B-A3B) no esta verificado por el autor y no debe usarse para inferir el tamano real de los pesos ni la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenxluo/Qwen4-35B-A3B-uncensored-NVFP4-lin4
- Modelo base upstream: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Model card upstream incluida en el repo: `README-upstream.md`
- Script de cuantizacion incluido en el repo: `rtn_nvfp4.py`
- Fork de vLLM del autor: https://github.com/chenxluo/vllm (rama `mgbc`, patch 0002)
