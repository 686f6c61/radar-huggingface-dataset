# asf0/Qwen4-35B-A3B-GSQ-W4A16

## Resumen

Qwen4-35B-A3B-GSQ-W4A16 es una cuantizacion mixta de precision reducida del modelo multimodal Qwen4-35B-A3B, publicado por el usuario asf0 en Hugging Face el 25 de diciembre de 2026. El modelo base es un transformer de tipo MoE con 40 capas, 256 expertos enrutados mas un experto compartido, una tabla PLE (n-gram) en FP8 y una cabeza MTP (multi-token prediction) destilada a profundidad 5. La cuantizacion se ha realizado con el metodo GSQ-RCO v4.5, que combina GPTQ con descenso coordinado de Hessian, normalizacion de varianza para outliers en capas MoE concretas y un ajuste fino de escalas con perdida KL de colas de 65 bins.

El resultado ocupa 43,4 GiB en disco y funciona sin cambios en vLLM upstream bajo el formato `compressed-tensors` `pack-quantized`, sin kernels personalizados, lo que permite desplegarlo en GPU NVIDIA con Marlin, GPU AMD ROCm y sistemas de memoria unificada como AMD Strix Halo. El modelo base esta licenciado como Apache-2.0 y su relevancia actual radica en ofrecer una version cuantizada lista para produccion de un MoE multimodal grande con soporte de tool calling, razonamiento y decodificacion especulativa MTP, manteniendo una calidad muy cercana al modelo BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (40 capas, 256 expertos enrutados + experto compartido, tabla PLE en FP8, cabeza MTP Depth-5) |
| Parametros totales | 35B (segun nombre del modelo base; no verificado) |
| Parametros activos | 3B (segun nombre del modelo base, A3B; no verificado) |
| Longitud de contexto | 131.072 tokens (segun ejemplo de configuracion en vLLM) |
| Tipos de cuantizacion | W4A16-g32 (expertos enrutados), W8A16-g128 (backbone denso y capas MoE L22, L23, L26), float8_e4m3fn en tabla PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`compressed-tensors` `pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 40 capas, 256 expertos enrutados mas un experto compartido, una tabla PLE n-gram en FP8 y una cabeza MTP (multi-token prediction) destilada y congelada a profundidad 5. Sobre esta arquitectura, asf0 aplica una cuantizacion mixta en tres fases con el metodo GSQ-RCO v4.5. La primera fase ejecuta GPTQ con calibracion de 512 secuencias de 1024 tokens en multiples dominios, `--intra-actorder` para preservar bloques sin `g_idx` (compatible al 100 % con Marlin), tres pasadas de descenso coordinado de Hessian con resolucion exacta de escalas y suavizado SwiGLU con balance por RMS de pesos. La segunda fase promueve a W8A16-g128 las tres capas MoE con mayores outliers (L22, L23 y L26, que suman 768 expertos) mediante normalizacion de varianza (RCO). La tercera fase ajusta durante 160 pasos 961,66 millones de escalas completas [E, N, G] de expertos, escalas densas y RMSNorms contra una KL de colas de 65 bins (mejor `val_kl65 = 0.04232`, 93,59 % top-1), y pliega esas escalas en tensores BF16 estandar `weight_scale`. La calibracion y el ajuste se validaron sobre WikiText-2 retenido a profundidad 2048 y GSM8K emparejado con 250 muestras.

## Capacidades

- Generacion de texto multimodal: pipeline `image-text-to-text`, capaz de procesar imagenes y texto y generar respuestas textuales.
- Razonamiento y matematicas: el ajuste GSM8K emparejado alcanza 245/250 (98,0 %), con McNemar p = 0,6250 frente a BF16, lo que indica una capacidad matematica preservada tras la cuantizacion.
- Codigo y tool calling: la configuracion recomendada incluye `--enable-auto-tool-choice` y parser `qwen4`, y el modelo soporta function calling.
- Modo razonamiento: soporte de parser de razonamiento `qwen4` en vLLM (se mencionan etiquetas think en la model card del ecosistema Qwen).
- Decodificacion especulativa: cabeza MTP con profundidad 5, configurable con `num_speculative_tokens=2`, que acelera la generacion.
- Contexto largo: ventana de hasta 131.072 tokens, adecuada para documentos largos, conversaciones multi-turno y agentes.
- Multilingue: no hay datos publicados en la informacion disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede mantener conversaciones multi-turno con contexto de hasta 131.072 tokens e interpretar imagenes enviadas por el usuario (capturas, documentos, fotos de producto), lo que permite resolver incidencias adjuntas sin cambiar de pipeline.
- Generacion de codigo con tool calling en produccion: la integracion con vLLM y el parser de tool calls `qwen4` permiten conectarlo a pipelines de CI/CD y agentes que ejecutan herramientas, mientras que la cuantizacion W4A16 reduce el coste de servir el modelo.
- Razonamiento matematico y resolucion de problemas: los resultados de GSM8K (98,0 % en 250 muestras emparejadas) muestran que la cuantizacion no degrada la capacidad aritmetica, por lo que es apto para asistentes de calculo y tutoria.
- Agentes de razonamiento multi-paso: el modo razonamiento y la cabeza MTP permiten ciclos de planificacion-ejecucion con decodificacion especulativa, util en tareas automatizadas sobre documentos y datos.
- Analisis de documentos largos: con 131.072 tokens de contexto se pueden resumir, extraer datos o responder preguntas sobre informes extensos o colecciones de PDFs sin truncar.
- Despliegue en memoria unificada (AMD Strix Halo): la cuantizacion ocupa 43,4 GiB y la receta `libstrix` permite ejecutar decodificacion a 50,0 tok/s frente a 29,7 tok/s en stock, lo que la hace viable en estaciones de trabajo con memoria unificada.
- Prototipado e investigacion local: al usar safetensors y transformers/vLLM estandar, investigadores pueden evaluar un MoE multimodal grande sin infraestructura de entrenamiento ni kernels propietarios.

## Benchmarks y rendimiento

Los datos publicados en la model card se centran en la fidelidad de la cuantizacion frente al modelo BF16, no en benchmarks generales como MMLU o HumanEval.

| Metrica | Valor |
|---|---|
| BOS-KLD @ 2k en vLLM stock (`STRIX_DISABLE=all`) | 0,04206 (p95 = 0,1728, 92,56 % top-1, delta de masa top-20 = -0,0013) |
| BOS-KLD @ 2k en `libstrix` | 0,04289 (p95 = 0,1721, 91,22 % top-1, PPL 3,762 a 3,748, -0,38 %) |
| GSM8K emparejado (n = 250) frente a BF16 (243/250) | 245/250 (98,0 %), +3/-1, McNemar p = 0,6250 |
| MTP Depth-5 | 31 tensores `mtp.*` verificados (`num_speculative_tokens=2`) |
| Throughput en AMD Strix Halo (decodificacion 2k) | 50,0 tok/s (`libstrix`) frente a 29,7 tok/s (stock) |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- Peso en disco: 43,4 GiB segun la model card (el repo de Hugging Face ocupa 102,3 GB, probablemente por incluir artefactos o copias adicionales).
- VRAM estimada: no disponible de forma explicita; el formato `pack-quantized` con Marlin permite ejecutar en GPU con menor huella que BF16, pero el tamano exacto de pesos no debe inferirse del recuento de parametros.
- GPU recomendadas: compatibles con NVIDIA Marlin, AMD ROCm y GPU de memoria unificada; no se enumeran modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM upstream (formato `compressed-tensors` `pack-quantized`), con receta `docker/recipes/qwen4-35b-gsq.yaml` para AMD Strix Halo y XDNA2 NPU; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 50,0 tok/s en decodificacion 2k sobre Strix Halo con `libstrix`; decodificacion especulativa MTP con 2 tokens especulativos. No hay datos de latencia para GPU NVIDIA/AMD dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-W4A16 (este) | 35B totales / 3B activos (segun nombre) | 131.072 | Apache-2.0 | W4A16 / W8A16 / FP8 PLE, `compressed-tensors` | Hugging Face, vLLM stock |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache-2.0 | BF16 | Hugging Face |
| v4 de la misma cuantizacion (citada en la model card) | 35B / 3B activos | no disponible | Apache-2.0 | GSQ-RCO v4 | no disponible como enlace concreto |
| Otras alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y la version anterior de la cuantizacion (GSM8K 240/250 frente a 245/250 en esta v4.5); no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: como todo modelo generativo, puede producir contenido incorrecto; la cuantizacion agresiva W4A16 en expertos enrutados puede amplificar errores en dominios alejados de la calibracion (512 secuencias multi-dominio).
- Sesgos: no hay evaluacion de sesgos publicada; los sesgos del modelo base Qwen4-35B-A3B se heredan sin analisis adicional.
- Idiomas: la lista de idiomas soportados no esta disponible en la informacion proporcionada, por lo que no se garantiza el rendimiento multilingue.
- Licencia: Apache-2.0 permite uso comercial sin restricciones adicionales conocidas; conviene verificar la licencia del modelo base y de sus componentes.
- Calidad de cuantizacion: la fidelidad se valida con KLD y GSM8K, pero no hay benchmarks completos de codigo, vision o tareas de largo contexto; la degradacion en esos dominios no esta medida.
- Configuracion dependiente de vLLM: el ejemplo usa `--trust-remote-code`, `--engram-config` y parsers especificos `qwen4`; versiones antiguas de vLLM pueden no soportar el formato o la cabeza MTP.
- Cabeza MTP: la decodificacion especulativa puede introducir variaciones de calidad; la model card recomienda `num_speculative_tokens=2`.
- Tamanos: el repo de Hugging Face (102,3 GB) es mayor que los 43,4 GiB declarados; debe revisarse el contenido antes de desplegar en entornos con espacio limitado.
- Region: el modelo esta etiquetado como `region:us`; comprobar la disponibilidad en otras regiones.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Qwen4-35B-A3B-GSQ-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de vLLM (despliegue recomendado): no se proporciona enlace en la informacion disponible.
- Receta Docker para AMD Strix Halo: `docker/recipes/qwen4-35b-gsq.yaml` (referenciada, sin URL disponible).
- Paper o blog de GSQ-RCO: no disponible en la informacion proporcionada.
