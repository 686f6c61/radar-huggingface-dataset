# FlagRelease/MiniCPM-V-4.7-35B-A3B-BF16-ascend-FlagOS

## Resumen

MiniCPM-V-4.7-35B-A3B es la variante MoE de gran tamano de la familia MiniCPM-V4.7, un modelo multimodal (texto e imagen) de codigo abierto desarrollado por ModelBest junto con OpenBMB. Con 35.212.875.824 parametros totales, es el hermano mayor de la variante 1B y esta pensado para despliegue en dispositivo y en servidores con capacidad de vision-lenguaje.

Esta ficha concreta corresponde al repositorio FlagRelease/MiniCPM-V-4.7-35B-A3B-BF16-ascend-FlagOS, una adaptacion de dia 0 realizada por la comunidad Zhongzhi FlagOS sobre la pila unificada FlagOS, que cubre 12 plataformas de chips. El entregable valida el modelo sobre Huawei Ascend 910C con SGLang + sglang-plugin-FL, en BF16, con TP=2 sobre dos NPU logicas, modo eager y una longitud de contexto configurada de 262144 tokens.

Su relevancia ahora radica en que demuestra que un MoE multimodal de 35B puede servirse con API compatible con OpenAI sobre hardware no NVIDIA sin cambios en el repositorio upstream, mediante parches idempotentes y una imagen de contenedor lista para usar, con validacion de consistencia frente al baseline NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (familia MiniCPM-V4.7); arquitectura interna detallada no disponible |
| Parametros totales | 35.212.875.824 |
| Parametros activos | no disponible (el nombre A3B sugiere aproximadamente 3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | 262144 tokens (configuracion de servicio en Ascend) |
| Tipos de cuantizacion | BF16 (pesos en BF16; no se documentan otras cuantizaciones) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1152 tensores, 65.59 GiB en BF16) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia MiniCPM-V4.7, una generacion de modelos multimodales de gran tamano para dispositivo, publicada en dos variantes simultaneas: 1B y 35B-A3B. La variante descrita aqui es la MoE de 35B parametros totales, con codigo personalizado (tag custom_code) y tipo de modelo minicpmv4_7 en el Hub. El detalle de la composicion de expertos, el tipo de atencion y el numero exacto de parametros activos no se especifica en la informacion disponible.

No se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El trabajo de FlagRelease no modifica el modelo: se limita a la adaptacion de ejecucion sobre Ascend 910C mediante seis parches Python idempotentes aplicados en tiempo de servicio, sin cambios en el repositorio upstream, sobre SGLang (commit c808dcac9007), FlagGems y FlagTree 0.7.1+ascend3.5. La validacion se realizo con evalscope 1.11.1, batch de evaluacion 32 y muestreo tomado de generation_config.json (temperature=1.0, top_p=0.95, top_k=20, max_tokens=32768).

## Capacidades

- Comprension multimodal de imagen y texto, con solicitudes de texto e imagen verificadas mediante API compatible con OpenAI en vLLM/SGLang.
- Generacion de texto y razonamiento visual, evaluado en categorias de percepcion gruesa y fina, razonamiento de instancias, razonamiento logico, matematicas y ciencia y tecnologia (MMStar).
- Evaluacion en ingles y chino como idiomas declarados (zh, en).
- Razonamiento matematico multimodal: 92.4% de precision en la categoria math de MMStar (250 muestras).
- Servicio con contexto largo de hasta 262144 tokens en la configuracion de Ascend.
- Compatibilidad con API estilo OpenAI para integracion directa en aplicaciones existentes.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones con imagenes adjuntas (capturas, facturas, productos) gracias a su ventana de 262144 tokens, que permite arrastrar historial extenso y multiples imagenes en una misma sesion.
- Analisis documental con OCR implicito: extraccion de informacion de documentos escaneados y tablas, aprovechando la capacidad de percepcion fina evaluada en MMStar (57.6% en fine-grained perception) y el contexto largo para procesar documentos completos.
- Soporte tecnico de primer nivel con capturas de pantalla: el usuario envia una captura de error y el modelo razona sobre ella; la categoria de razonamiento logico (82.8%) respalda diagnosticos encadenados.
- Tutoria educativa de matematicas y ciencias: resolucion de problemas con imagen de por medio (enunciados fotografiados), apoyandose en el 92.4% de MMStar math y el 71.2% en ciencia y tecnologia.
- Despliegue soberano sobre hardware Ascend: organizaciones con infraestructura Huawei Ascend 910C pueden servir el modelo con la imagen FlagOS, SGLang y TP=2, sin depender de GPUs NVIDIA, usando la API OpenAI-compatible para integrarlo en su backend.
- Evaluacion y prototipado de agentes visuales: con 262144 tokens de contexto y servidor SGLang, es viable construir agentes que iteran sobre multiples observaciones visuales en tareas de automatizacion de interfaz o verificacion de calidad.
- Servicio multilingue chino-ingles en entornos de dispositivo o edge: la variante 35B-A3B MoE mantiene coste de activacion reducido respecto a un denso de 35B, adecuada para despliegues con latencia interactiva en el ecosistema chino.

## Benchmarks y rendimiento

| Metrica | MiniCPM-V-4.7-35B-A3B-Nvidia-Origin | MiniCPM-V-4.7-35B-A3B-Ascend-FlagOS |
|---|---:|---:|
| Mmbench_en | 92.10 | 91.50 |
| MmStar | 77.13 | 75.07 |

MMStar por categoria (250 muestras cada una, resultado Ascend-FlagOS):

| Categoria | Precision |
|---|---:|
| coarse perception | 68.8% |
| fine-grained perception | 57.6% |
| instance reasoning | 77.6% |
| logical reasoning | 82.8% |
| math | 92.4% |
| science & technology | 71.2% |

Notas de medicion: el baseline NVIDIA procede de FlagEval (id 3896); el resultado Ascend se obtuvo con el criterio de pequeno modelo multimodal, evalscope 1.11.1, batch 32 y los parametros de muestreo de generation_config.json. mm_bench(en) uso 1000 muestras y mm_star 1500 muestras (6 x 250), con 0 errores y 0 respuestas vacias en ambos casos.

## Requisitos de hardware

- VRAM/NPU estimada: los pesos en BF16 ocupan 65.59 GiB (1152 tensores); en la validacion se usaron 2 NPU logicas Ascend 910C de 64 GiB cada una con TP=2, por lo que el modelo no cabe en una sola NPU de 64 GiB en BF16.
- Hardware validado: Huawei Ascend 910C x 2 NPU logicas (/dev/davinci12,13), CANN 9.1.0, driver 25.5.0, openEuler 22.03 LTS-SP4 aarch64.
- GPU/NPU recomendadas: Ascend 910C en pares (TP=2) para el despliegue documentado; para el baseline NVIDIA no se detalla el hardware empleado en la informacion disponible.
- Uso en GPU de consumo: no disponible; con 65.59 GiB de pesos en BF16, una RTX 4090 de 24 GB no puede alojar el modelo sin cuantizacion, y no se documentan cuantizaciones alternativas.
- Opciones de despliegue: SGLang con sglang-plugin-FL y la imagen de contenedor harbor.baai.ac.cn/flagrelease-public/sglang-plugin-fl:minicpm-v-4.7-35b-a3b-ascend-20261223; API compatible con OpenAI (vLLM/SGLang); soporte en llama.cpp, Ollama o TGI no disponible en la informacion.
- Latencia y throughput: no se publican cifras concretas; el despliegue usa modo eager con --disable-prefill-cuda-graph y --disable-decode-cuda-graph.
- Requisitos de contenedor: --privileged es obligatorio en Ascend 910C (sin el, torch_npu.device_count() devuelve 0), shm-size de 512g y acceso a los dispositivos davinci12 y davinci13.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| MiniCPM-V-4.7-35B-A3B (este, Ascend-FlagOS) | 35.212.875.824 (MoE) | 262144 | MMBench-en 91.50; MMStar 75.07 | Apache 2.0 | Hugging Face (FlagRelease) y OpenBMB |
| MiniCPM-V-4.7-1B | no disponible | no disponible | no disponible | no disponible | OpenBMB (misma familia) |
| MiniCPM-V-4.7-35B-A3B-Nvidia-Origin (baseline) | 35.212.875.824 (MoE) | no disponible | MMBench-en 92.10; MMStar 77.13 | Apache 2.0 | FlagEval y OpenBMB |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria (MoE multimodal de ~35B) para ampliar la comparativa.

## Limitaciones y advertencias

- Solo se declaran los idiomas zh y en; el rendimiento fuera de chino e ingles no esta documentado y no deberia asumirse.
- El puerto a Ascend introduce una perdida de calidad medible respecto al baseline NVIDIA: -0.60 puntos en MMBench-en y -2.06 puntos en MMStar. Cualquier decision de producto sobre esta version deberia considerar esa diferencia.
- La percepcion fina es la categoria mas debil (57.6% en MMStar), relevante si la aplicacion exige lectura precisa de detalles pequenos en imagenes.
- Riesgo de alucinacion habitual en modelos generativos multimodales; no se documentan tecnicas especificas de mitigacion en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero los pesos incluyen custom_code (minicpmv4_7), por lo que la ejecucion requiere confiar en codigo remoto o descargarlo con revision local.
- El despliegue en Ascend exige --privileged en Docker y acceso a /dev/davinci_manager y /dev/hisi_hdc, lo que implica implicaciones de seguridad en entornos multiusuario.
- La compatibilidad se garantiza solo sobre la pila documentada (SGLang commit c808dcac9007, CANN 9.1.0, FlagGems, FlagTree 0.7.1+ascend3.5, Python 3.12.13, PyTorch 2.10.0+cpu con torch-npu 2.10.0.post6); otras combinaciones no estan validadas.
- La ventana de 262144 tokens no implicaria calidad uniforme en todo el rango; no se publican resultados de contextoscorto-medio-largo por posicion.
- Repositorio con 35 descargas y 0 likes en el momento de la consulta: adopcion muy limitada, lo que reduce el soporte comunitario encontrable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/MiniCPM-V-4.7-35B-A3B-BF16-ascend-FlagOS
- Modelo oficial (OpenBMB): OpenBMB/MiniCPM-V-4.7-35B-A3B (referenciado en la model card; URL directa no incluida en la informacion)
- FlagEval, baseline NVIDIA: https://flageval.baai.ac.cn/#/eval/detail?id=3896
- Imagen de contenedor Ascend: harbor.baai.ac.cn/flagrelease-public/sglang-plugin-fl:minicpm-v-4.7-35b-a3b-ascend-20261223
- Modelo en ModelScope: FlagRelease/MiniCPM-V-4.7-35B-A3B-BF16-ascend-FlagOS (descarga via pip install modelscope)
- Paper, blog y demo: no disponibles en la informacion proporcionada
