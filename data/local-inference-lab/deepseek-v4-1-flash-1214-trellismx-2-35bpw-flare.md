# local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE es un paquete de runtime multimodal publicado por local-inference-lab que contiene una cuantización agresiva a 2,35 bits por peso (bpw) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. La compresión emplea TrellisMX híbrido con cuantización de error propagado secuencial de 40 capas mediante Cholesky-GPTQ de 5 pasadas, escalas CSF inline sin pérdida y un predictor de offload nativo entrenado específicamente para la revisión 1214. El resultado se distribuye como un único núcleo gb202 de 370,52 GiB compatible con el runtime Flare v0.7.4 de NVIDIA.

El paquete está pensado para despliegues de inferencia de alto rendimiento en GPUs SM120 (familia GB202) con configuraciones tensor-parallel TP=1 y TP=2, incluyendo variantes con offload a RAM. Según la model card, alcanza 32.444 tok/s en prefill frío de 128K en configuración TP=2 residente y hasta 1.159,7 tok/s en decodificación con concurrencia 16. El modelo conserva la modalidad multimodal de visión del base y no aplica poda de expertos.

Es relevante porque demuestra una vía de compresión extrema (2,35 bpw) manteniendo visión completa y un rendimiento de servicio elevado en hardware consumer de gama alta, aunque con la restricción importante de que solo es cargable por el runtime Flare nativo en Rust, no por Transformers, vLLM, SGLang ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1214; cuantización TrellisMX híbrida) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (prefill frío de 128K reportado; KV cache en GPU de 6,98M tokens en TP=2 residente) |
| Tipos de cuantizacion | TrellisMX híbrido 2,350 bpw puro {k2, k3, k4}; 2,389 bpw con escalas CSF inline; formatos E2M1, E4M3, MXFP8, NVFP4, FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (runtime Flare propietario; no compatible con Transformers, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento

El paquete es una cuantización del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit 1589ebaad349c28fa53ee02584ff0b48c1728522). La compresión se realiza con TrellisMX híbrido puro {k2, k3, k4} a 2,350 bpw, más 2,389 bpw incluyendo escalas CSF inline sin pérdida. No hay poda de expertos ni expertos p25. El proceso de cuantización usa Cholesky-GPTQ de 5 pasadas con propagación secuencial de error H(X_Q) a lo largo de 40 capas, recalibrado de extremo a extremo sobre MC-Fisher, uso y sensibilidad Zero-Lyapunov para la revisión 1214, con 1.878 de 15.360 expertos reasignados respecto a la revisión 1017.

La arquitectura subyacente del modelo base no se detalla en la información disponible. El paquete incluye un predictor de offload nativo v3_full entrenado para 1214 y se distribuye como núcleo unificado gb202 con pesos compartidos canónicos LCM=2, compatible con Flare v0.7.4 sin modificaciones. La model card indica que el checkpoint corresponde a una etapa de lanzamiento calibrada pre-QAD y que un refresco de calidad QAD v5 de 201M tokens está en entrenamiento para actualizar la revisión gb202 in situ con los mismos comandos de servicio.

## Capacidades

- Generación de texto y razonamiento (heredadas del modelo base DeepSeek-V4.1-Flash-1214).
- Modalidad multimodal de visión completa (pipeline image-text-to-text).
- Soporte de despliegue tensor-parallel TP=1 y TP=2 con pesos compartidos.
- Offload por niveles (tiered-offload) a RAM con predictor nativo entrenado para 1214.
- Gestión de KV cache en GPU con capacidad reportada de hasta 25,69M tokens en configuración TP=2 con pool.
- Inferencia de alta concurrencia (hasta C=16 con 1.159,7 tok/s en TP=2 residente).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Servicio multimodal de visión a gran escala en GPUs GB202: el paquete permite atender peticiones image-text-to-text con 128K de contexto y hasta 25,69M tokens de KV cache en configuración TP=2 con pool, adecuado para pipelines de análisis documental o moderación de contenido visual.
- Despliegue en clústeres de 2 GPUs SM120 de 96 GB: la configuración gb202-tp2 residente ocupa 370,52 GiB totales y ofrece 32.444 tok/s de prefill frío de 128K, útil para cargas interactivas con prompts largos.
- Inferencia con offload a RAM en una sola GPU: la variante gb202-tp1-pool (64G VRAM, 160G RAM) permite servir el modelo en un único acelerador de 96 GB, con 11.530 tok/s de prefill y 96,9 tok/s en decodificación C=1, para entornos con presupuesto de GPU limitado.
- Evaluación de técnicas de cuantización extrema: el paquete sirve como referencia reproducible de TrellisMX a 2,35 bpw con Cholesky-GPTQ y predictor de offload, útil para investigadores que comparan metodologías de compresión.
- Pruebas de estrés y soak testing de runtimes de inferencia: la model card reporta 2× soak sin errores y 24/24 pruebas de visión en TP=2, lo que permite usar el paquete como banco de validación de Flare v0.7.4.
- Prototipado de asistentes multimodales de contexto largo: con 128K de contexto y KV cache de 6,98M tokens en TP=2 residente, es adecuado para conversaciones multi-turno con imágenes y documentos extensos.
- Benchmarking interno de hardware SM120: las métricas de prefill y decodificación por nivel de concurrencia (C=1/4/8/16) permiten comparar rendimiento entre configuraciones TP=1 y TP=2.

## Benchmarks y rendimiento

| Deployment | Hardware | KV cache en GPU | Prefill frío 128K (servidor) | Decode 32K C=1 / 4 / 8 / 16 | Soak / visión |
|---|---|---:|---:|---|:-:|
| gb202-tp2 (residente) | 2× 96 GB SM120 | 11,7 GiB (6,98M tok) | 32.444 tok/s (32,9K @ 64K) | 280,7 / 596,0 / 818,6 / 1.159,7 (pico 1.190) | 2× soak (0 err) · 24/24 |
| gb202-tp2-pool (60G VRAM, 160G RAM) | 2× 96 GB SM120 | 42,7 GiB (25,69M tok) | 22.060 tok/s | 175,1 / 507,7 / 731,7 / 1.030,9 | 12/12 |
| gb202-tp1-pool (64G VRAM, 160G RAM) | 1× 96 GB SM120 | 9,5 GiB (11,42M tok) | 11.530 tok/s | 96,9 / 187,0 / 191,7 / 272,9 | 12/12 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son métricas de rendimiento de inferencia del paquete cuantizado.

## Requisitos de hardware

- VRAM estimada: 370,52 GiB de pesos en el núcleo gb202 unificado; las configuraciones de despliegue reportadas usan 2× 96 GB SM120 en TP=2 residente, 60G VRAM + 160G RAM en TP=2 pool y 64G VRAM + 160G RAM en TP=1 pool.
- GPU recomendadas: GPUs SM120 de la familia GB202 (por ejemplo, RTX PRO 6000 Blackwell o equivalentes de 96 GB). No se documenta soporte en A100, H100 ni RTX 4090.
- No cabe en GPU consumer convencional (RTX 4090 de 24 GB) ni en configuraciones de 48 GB; el mínimo reportado es 60G VRAM + 160G RAM en TP=2 pool.
- Opciones de despliegue: exclusivamente el runtime Flare v0.7.4 (ghcr.io/local-inference-lab/flare:release), en Rust nativo, con comandos de lanzamiento Docker y nativos en la revisión gb202. No es cargable por Transformers, vLLM, SGLang ni llama.cpp.
- Latencia y throughput: prefill de 128K entre 11.530 y 32.444 tok/s según configuración; decodificación a 32K entre 96,9 y 1.159,7 tok/s según concurrencia y despliegue (ver tabla de benchmarks).
- Descarga: usar --revision gb202 y --filename model.safetensors; el repositorio ocupa 397,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE | no disponible | 128K | MIT | safetensors + Flare (Rust) | Hugging Face (local-inference-lab) |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | safetensors (Transformers/vLLM/SGLang) | Hugging Face (deepseek-ai) |
| Otras cuantizaciones del mismo base (1017, etc.) | no disponible | no disponible | no disponible | safetensors + Flare | no disponible |

No se dispone de datos de benchmarks de calidad ni de parámetros para establecer una comparativa cuantitativa con alternativas de la misma categoría. La única comparación directa disponible es frente al modelo base sin cuantizar, del que este paquete es una versión comprimida a 2,35 bpw.

## Limitaciones y advertencias

- Formato propietario: solo carga en el runtime Flare de NVIDIA (Rust nativo); no es compatible con Transformers, vLLM, SGLang ni llama.cpp, lo que limita su integración en stacks estándar.
- Hardware muy específico: requiere GPUs SM120 (GB202) y, en la práctica, 2× 96 GB para la configuración residente; no hay soporte documentado en A100, H100 ni RTX 4090.
- Etapa pre-QAD: el checkpoint publicado es una calibración inicial; un refresco QAD v5 de 201M tokens está en entrenamiento y modificará la revisión gb202 in situ, por lo que los resultados pueden cambiar sin aviso.
- Cuantización extrema a 2,35 bpw: no se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) que permitan cuantificar la degradación frente al modelo base.
- Idiomas soportados no disponibles: no se documenta cobertura multilingüe ni comportamiento en castellano.
- Sesgos y alucinaciones: no se documentan análisis de sesgo ni tasas de alucinación en la información disponible; deben asumirse los riesgos habituales de un modelo de lenguaje multimodal.
- Licencia MIT en el paquete de cuantización, pero la licencia y condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 no se detallan en la información disponible; verificar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validación externa.
- Tamaño de descarga elevado (397,9 GB) y necesidad de descargar el archivo model.safetensors de la revisión gb202.

## Enlaces

- Hugging Face (repositorio principal): https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE
- README de la revisión gb202: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE/blob/gb202/README.md
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio JMNI-Labs: https://github.com/JMNI-labs
- Perfil de nero: https://github.com/nero-
- Perfil de FujitsuPolycom: https://github.com/FujitsuPolycom
- Perfil de AzallazA: https://github.com/AzallazA
