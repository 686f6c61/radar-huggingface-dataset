# kataguru/Qwen3.5-35B-A3B-Jackripper-v1.0-Uncensored-GGUF

## Resumen

Jackripper-v1.0 es un modelo de lenguaje de la familia Qwen3.5, concretamente una variante de 35B de parametros totales con arquitectura Mixture-of-Experts (MoE) de 3B parametros activos, publicada por el usuario kataguru en Hugging Face. Se distribuye unicamente en formato GGUF, lo que lo orienta a inferencia local mediante llama.cpp, LM Studio u Ollama. La model card lo presenta como un modelo "uncensored", es decir, con las capas de rechazo y alineacion de seguridad relajadas o eliminadas respecto al modelo base.

El modelo esta marcado como **deprecated** por su propio autor. La model card indica que los archivos de pesos de esta version han sido retirados para mantener el hub de Kataguru centrado en arquitecturas mas recientes, y remite a un reemplazo: Kataguru Qwen4-35B-A3B Protective-ATLAS-Uncensored, que segun el autor aplica un desbloqueo selectivo del 19,1% preservando un 96% de suelo de rechazo ante dano severo y abstencion en tool calling segun BFCL.

La relevancia practica de esta ficha es limitada: se trata de un artefacto historico sin pesos disponibles, sin licencia declarada, sin idiomas declarados y sin benchmarks publicados. Se documenta aqui por completitud y para advertir a quien llegue a la pagina de que no debe desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, derivada de Qwen3.5 (no confirmado en detalle) |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 44,3 GB) |

## Arquitectura y entrenamiento

El nombre del modelo indica una base Qwen3.5 con 35B de parametros totales y 3B activos, lo que corresponde a un diseno Mixture-of-Experts con enrutamiento disperso: solo una fraccion de los expertos se activa por token, reduciendo el coste computacional en inferencia respecto a un modelo denso del mismo tamano. No se dispone de informacion sobre el numero de expertos, la estrategia de enrutamiento ni la dimension oculta.

No hay datos publicados sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre las etapas de ajuste (SFT, RLHF, DPO). El sufijo "Uncensored" sugiere un fine-tuning orientado a eliminar o reducir los mecanismos de rechazo del modelo base, pero el autor no documenta la metodologia, el dataset de desbloqueo ni las tecnicas aplicadas. Tampoco se describe ninguna innovacion tecnica adicional (atencion lineal, decodificacion especulativa, modos de razonamiento) en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en formato GGUF, ejecutable en llama.cpp y derivados.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen3.5, no verificadas de forma independiente en esta variante.
- Tool calling / function calling: no documentado para esta version; el reemplazo indicado por el autor menciona abstencion en tool calling medida con BFCL, lo que sugiere que la familia trabaja con function calling, pero no hay confirmacion para Jackripper-v1.0.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el autor no declara idiomas).
- Modo de razonamiento explicito: no disponible; la model card no menciona etiquetas think.
- Capacidad "uncensored": reduccion o eliminacion de rechazos, sin metodologia documentada.

## Casos de uso

- **Investigacion sobre alineacion y seguridad**: analisis de como un fine-tuning de desbloqueo afecta a la distribucion de respuestas de un MoE de 35B; requiere el modelo base como referencia y un marco etico de evaluacion controlada.
- **Evaluacion de robustez de filtros**: uso como contraparte adversarial para probar clasificadores de contenido y guardrails propios, midiendo tasas de evasion. No apto para uso abierto al publico.
- **Prototipado local en hardware de consumo**: al tener 3B parametros activos, un MoE de este tipo puede ser viable en GPU de consumo con cuantizaciones agresivas; util para experimentar con arquitecturas MoE en llama.cpp.
- **Benchmarking de pipelines GGUF**: comparar throughput y latencia de llama.cpp, LM Studio y Ollama sobre un modelo MoE de 44,3 GB de pesos cuantizados.
- **Estudio de degradacion por cuantizacion**: analizar como distintos niveles GGUF afectan a la coherencia y al razonamiento en un MoE con expertos poco activados.
- **Docencia sobre riesgos de modelos sin alineacion**: caso practico para ilustrar por que la ausencia de licencia, model card detallada y evaluacion de seguridad impide el uso en produccion.

Advertencia: ninguno de estos casos debe implicar exposicion directa a usuarios finales ni generacion de contenido danino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: con 35B parametros totales, los pesos en GGUF de 44,3 GB corresponden aproximadamente a cuantizacion de 8 bits o a una mezcla de niveles. En Q4_K_M el modelo rondaria los 20-22 GB; en Q8 los 37-38 GB. Cifras estimadas por tamano, no confirmadas por el autor.
- **GPU recomendadas**: A100 40/80 GB, H100 80 GB o L40S 48 GB para cuantizaciones altas; RTX 4090 24 GB solo con cuantizaciones de 4 bits y offload parcial a CPU.
- **GPU de consumo**: posible en RTX 4090/3090 con Q4 y offload; en GPUs de 12-16 GB requeriria offload sustancial a RAM y penalizacion de latencia.
- **Despliegue**: llama.cpp, LM Studio, Ollama (formatos GGUF). vLLM y TGI requeririan pesos en safetensors, no disponibles.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jackripper-v1.0 (este) | 35B | 3B | no disponible | no disponible | Retirado (deprecated) |
| Qwen3.5-35B-A3B (base) | 35B | 3B | no disponible | segun Qwen (no confirmado) | no disponible en la informacion |
| Kataguru Qwen4-35B-A3B Protective-ATLAS-Uncensored | 35B | 3B | no disponible | no disponible | Activo segun el autor |
| Mixtral 8x7B | 46,7B | 12,9B | 32K | Apache 2.0 | Publico |

La comparativa con el modelo base y con Mixtral es orientativa por categoria y tamano; no hay datos de rendimiento de Jackripper-v1.0 que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- **Modelo retirado**: el autor declara que los pesos han sido retirados del hub; la descarga puede fallar o no estar disponible.
- **Sin licencia declarada**: no se especifican terminos de uso comercial, redistribucion ni modificacion; en la practica, el uso en produccion es juridicamente inviable sin aclaracion del autor.
- **Sin idiomas declarados**: no se puede garantizar calidad en castellano ni en ningun otro idioma.
- **Sin benchmarks ni evaluacion de seguridad**: no hay datos de MMLU, HumanEval, GSM8K ni de tasas de rechazo o de dano.
- **Riesgo de alucinacion**: inherente a los modelos de lenguaje; agravado por la ausencia de evaluacion y por el desbloqueo de rechazos, que puede aumentar la confianza en respuestas incorrectas.
- **Sesgos**: no documentados; un fine-tuning "uncensored" sin evaluacion puede amplificar sesgos del modelo base.
- **Contenido danino**: la eliminacion de capas de rechazo implica riesgo de generar contenido ilegal, danino o inseguro; no apto para exposicion a usuarios finales.
- **Trazabilidad**: la model card no documenta el dataset de desbloqueo ni la metodologia, lo que impide auditar el modelo.
- **Formato unico**: solo GGUF; no hay safetensors para servir con vLLM o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Qwen3.5-35B-A3B-Jackripper-v1.0-Uncensored-GGUF
- Reemplazo GGUF recomendado por el autor: https://huggingface.co/kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-GGUF
- Reemplazo servidor (NVFP4): https://huggingface.co/kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-NVFP4
- Perfil del autor: https://huggingface.co/kataguru
- DOI citado en la model card del reemplazo: 10.5281/zenodo.24850888
