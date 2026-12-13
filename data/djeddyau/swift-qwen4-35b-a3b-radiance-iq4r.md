# djeddyau/Swift-Qwen4-35B-A3B-Radiance-IQ4R

## Resumen

Swift-Qwen4-35B-A3B-Radiance-IQ4R es un contenedor cuantizado del modelo ukisai/Swift-Qwen4-35B-A3B, un finetune orientado a razonamiento token-eficiente del Qwen/Qwen4-35B-A3B. Lo publica el usuario djeddyau en formato `.rad`, el contenedor propio de la herramienta de inferencia radiance, y esta pensado especificamente para ejecucion en GPUs AMD de arquitectura RDNA4 bajo ROCm. No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion de pesos ya existentes sometidos a un proceso de cuantizacion GPTQ combinado con codigos trellis.

El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B del identificador. El pipeline declarado es image-text-to-text, lo que indica que conserva la torre de vision del modelo original y, por tanto, mantiene capacidades multimodales. La cuantizacion reduce el peso del checkpoint a 58,30 GiB repartidos en 22.149 tensores.

La relevancia de esta ficha es acotada: se trata de un artefacto de distribucion muy especifico, con cero descargas y cero likes en el momento de la consulta, orientado a un ecosistema de hardware concreto (RDNA4) y a una herramienta de inferencia concreta (radiance con libr4d). Es util para quienes ya operan ese stack, pero no es un punto de entrada generalista al modelo Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con torre de vision; detalles de atencion no disponibles |
| Parametros totales | 35B (aproximado, segun nomenclatura del ID) |
| Parametros activos | 3B (aproximado, segun nomenclatura del ID) |
| Longitud de contexto | 384k tokens (ventana servida por la configuracion incluida) |
| Tipos de cuantizacion | IQ4R-V4: expertos enrutados en 4-bit trellis (gate/up) y codebook W4NL (down); lineales del tronco en int8 rotado / 5-bit trellis; PLE, embeddings, hyper-connections y torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (radiance), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 35B parametros totales y 3B activos, del que no se proporcionan detalles sobre numero de expertos, capas, dimension oculta ni composicion del dataset de entrenamiento. El finetune Swift, del que tampoco se documentan datos de entrenamiento, esta disenado para razonamiento token-eficiente, con un modo de pensamiento que la configuracion de servicio fija por defecto en `xhigh`. Se desconoce si hubo RLHF, DPO u otras etapas de alineamiento.

La innovacion tecnica de este artefacto esta en la cuantizacion y el formato de despliegue. Los pesos se han convertido con `rad-convert` de radiance 2.9.0 aplicando la receta `qwen4-35b-a3b-iqr-v4.recipe`, con calibracion GPTQ basada en matrices de Hessian calculadas sobre generaciones del modelo base (dataset gostar77/qwen4-35b-a3b-hessians) y no sobre el finetune. Segun la model card, ningun peso cayo a round-to-nearest por falta de Gram. La tabla PLE n-gram se mantiene en BF16 en lugar del FP8 de escala fija de la receta original, porque la escala publicada por Qwen esta ajustada al modelo base; esto implica unos 40 GiB de RAM de host en tiempo de servicio. El contenedor incluye ademas un bloque MTP (multi-token prediction) nativo en la posicion 40, usado para decodificacion especulativa con profundidad maxima de 2, valor medido como el mas rapido para esta receta en una sola GPU R9700. El encoder de vision y la plantilla de chat vienen integrados desde el directorio `tokenizer-compat/` de la release.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (por defecto `xhigh` en la configuracion incluida).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision conservada en BF16.
- Razonamiento token-eficiente, proposito declarado del finetune Swift.
- Decodificacion especulativa mediante bloque MTP nativo, con profundidad configurable.
- Contexto largo de hasta 384k tokens con cache KV en int8.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en hardware AMD RDNA4: el contenedor esta disenado para ejecutarse con radiance y libr4d en GPUs como la R9700, de modo que un equipo con una sola tarjeta de esa familia puede servir un MoE de 35B con contexto de 384k y cache KV int8.
- Procesamiento de documentos largos con imagenes: la ventana de 384k tokens y la torre de vision permiten ingerir informes, contratos o expedientes con figuras y tablas en una sola pasada, sin trocear el material.
- Analisis de razonamiento extendido: el modo de pensamiento `xhigh` por defecto encaja en tareas que requieren cadenas de razonamiento largas, como depuracion de problemas tecnicos o evaluacion de hipotesis.
- Despliegue con memoria de host abundante: la tabla PLE en BF16 exige unos 40 GiB de RAM de sistema, por lo que el caso tipico es un servidor o workstation con 64 GiB o mas de RAM y una GPU RDNA4.
- Prototipado de pipelines multimodales: al conservar el encoder de vision y la plantilla de chat integrados, el contenedor se puede levantar con un unico fichero de configuracion para validar flujos image-text-to-text antes de pasar a produccion.
- Evaluacion comparativa de cuantizaciones: investigadores que quieran medir la perdida de calidad de IQ4R-V4 frente a los pesos originales en tareas de razonamiento y vision pueden usar este artefacto como referencia reproducible, dado que la receta y el SHA-256 estan documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una medida operativa: la profundidad MTP de 2 resulto la mas rapida para esta receta en una unica GPU R9700, sin cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el contenedor pesa 58,30 GiB, por lo que se requiere una GPU con al menos esa capacidad o un esquema de offload. La configuracion usa colocacion `expert_tiered`, lo que sugiere reparto entre VRAM y RAM de host.
- RAM de host: aproximadamente 40 GiB solo para la tabla PLE en BF16, mas lo que corresponda a los expertos no residentes en VRAM.
- GPU recomendadas: AMD RDNA4 con soporte libr4d; la model card cita una R9700 como referencia de medida. No se documenta compatibilidad con A100, H100 ni RTX 4090, y el formato `.rad` con trellis esta atado a RDNA4.
- Cabe en GPU de consumo: si, en GPUs AMD RDNA4 de gama alta, siempre que se cumplan los requisitos de RAM de host; no hay soporte declarado para GPUs NVIDIA de consumo.
- Opciones de despliegue: exclusivamente radiance con build que incluya libr4d, mediante `radiance --config qwen4-swift2-iq4r.yaml`. No hay conversion documentada a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que MTP a profundidad 2 es la configuracion mas rapida medida en una R9700.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Radiance-IQ4R | 35B totales / 3B activos | 384k | `.rad` (radiance) | Apache 2.0 | Hugging Face, requiere stack radiance + RDNA4 |
| ukisai/Swift-Qwen4-35B-A3B (base de este artefacto) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con alternativas de otros fabricantes, por lo que la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Dependencia de hardware y software muy estricta: el contenedor solo funciona con radiance y libr4d sobre RDNA4; no es portable a NVIDIA, a llama.cpp ni a vLLM.
- La calibracion GPTQ se hizo sobre generaciones del modelo base, no del finetune Swift, lo que puede introducir un desajuste de cuantizacion en las capas mas afectadas por el ajuste fino.
- La tabla PLE en BF16 anade unos 40 GiB de RAM de host, lo que eleva mucho el coste de infraestructura frente a la variante FP8 de la receta.
- El modo de pensamiento por defecto es `xhigh`, lo que incrementa el consumo de tokens de salida y la latencia si no se ajusta.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento multilingue del modelo base ni del finetune.
- Licencia Apache 2.0 permite uso comercial, pero el autor del finetune y el del modelo original no documentan restricciones adicionales ni garantias; conviene verificar las condiciones de las releases upstream.
- Artefacto sin adopcion: cero descargas y cero likes en el momento de la consulta, sin validacion independiente de calidad.
- El SHA-256 del contenedor esta publicado, lo que permite verificar integridad, pero no hay pruebas de reproducibilidad de la cuantizacion mas alla de la receta citada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/djeddyau/Swift-Qwen4-35B-A3B-Radiance-IQ4R
- Modelo base del finetune: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibracion: https://huggingface.co/datasets/gostar77/qwen4-35b-a3b-hessians
- Herramienta de inferencia radiance: https://codeberg.org/StillDeadcode/radiance
