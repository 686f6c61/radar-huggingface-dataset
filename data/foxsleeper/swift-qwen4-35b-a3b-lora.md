# FoxSleeper/Swift-Qwen4-35B-A3B-LoRA

## Resumen

Swift-Qwen4-35B-A3B-LoRA es una coleccion de adaptadores LoRA extraidos mediante SVD fino exacto a partir de la diferencia de pesos entre dos checkpoints: el modelo base Qwen/Qwen4-35B-A3B y el modelo ajustado ukisai/Swift-Qwen4-35B-A3B. El autor, FoxSleeper, publica tres variantes de rango (r=32, r=64 y r=128) en formato PEFT estandar, pensadas para reproducir el comportamiento del modelo ajustado sin necesidad de redistribuir el checkpoint completo de 113,65 GB.

El interes tecnico del artefacto reside en el analisis de la delta de pesos: solo 130 de los 1.466 tensores del checkpoint (el 2,25% de los bytes) difieren entre base y objetivo, y todos ellos corresponden a proyecciones lineales 2D de atencion (30 capas de atencion lineal y 10 capas de atencion completa). El resto del modelo, incluidos embeddings, cabezas MoE, expertos enrutados, encoder visual, cabezas MTP y shards de embeddings n-gram PLE, permanece byte a byte identico.

La relevancia actual es doble: por un lado demuestra una metodologia reproducible de extraccion de adaptadores LoRA de bajo rango a partir de checkpoints completos, y por otro ofrece un caso de estudio sobre el ruido de cuantizacion BF16 como limite practico del rango efectivo recuperable. El repositorio ocupa 0,4 GB e incluye un script de extraccion por streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE hibrido con atencion lineal y atencion completa; modelo base Qwen4-35B-A3B |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 35B (A3B indica ~3B activos) |
| Parametros activos | ~3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Adaptadores en BF16; compatible con PEFT/Transformers, vLLM, llama.cpp y oMLX (cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json), PEFT |

## Arquitectura y entrenamiento

El adaptador no entrena desde cero: se obtiene por descomposicion SVD fina exacta de la delta de pesos entre el checkpoint base (commit c93e56b887) y el ajustado (commit 729a0671d4). Solo se modifican 130 proyecciones lineales: en las 30 capas de atencion lineal, `linear_attn.in_proj_qkv`, `linear_attn.in_proj_z` y `linear_attn.out_proj`; en las 10 capas de atencion completa, `self_attn.q_proj`, `k_proj`, `v_proj` y `o_proj`. La factorizacion usa `lora_alpha = r` y una factorizacion balanceada por raiz de Sigma en bfloat16.

El analisis del autor revela que la amplitud de la actualizacion es muy pequena (Rel L2 aproximadamente 0,001), con un ULP BF16 relativo de ~0,0078: entre el 64% y el 78% de los elementos no se movieron ni un ULP y entre el 18% y el 24% se movieron mas o menos un ULP. La resta de dos checkpoints BF16 introduce ruido de redondeo de rango completo que explica entre el 43% y el 80% de la norma de Frobenius al cuadrado de la delta, lo que fija un suelo de ruido que limita el rango efectivo recuperable. El error de factorizacion BF16 a r=64 es de ~0,235% en todos los modulos. No se documentan datos de entrenamiento (tokens, composicion, RLHF/DPO) del modelo ajustado original.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del base Qwen4-35B-A3B y del ajuste Swift, orientado a razonamiento segun los tags del repositorio.
- Codigo y matematicas: no verificado de forma independiente en la informacion disponible; depende del modelo base.
- Tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el tag `reasoning` sugiere orientacion a cadenas de razonamiento, sin detalle.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: el modelo base incluye encoder visual (`model.visual.*`), cabezas MTP y embeddings n-gram PLE, pero el adaptador no modifica ninguno de estos componentes, por lo que su comportamiento queda intacto respecto al base.
- Etiquetas think: el repositorio incluye el tag `reasoning`; no se detalla el formato exacto de las etiquetas think.

## Casos de uso

- Reproduccion de un ajuste sin redistribuir el checkpoint completo: aplicar el adaptador r32, r64 o r128 sobre Qwen4-35B-A3B permite recuperar el comportamiento del modelo Swift con un coste de almacenamiento de 57 MB a 228 MB en lugar de 113,65 GB.
- Investigacion sobre extraccion de LoRA por SVD: el repositorio y el script `extract_lora.py` sirven como referencia para extraer adaptadores de rango arbitrario o una delta completa sin perdida desde cualquier par de checkpoints.
- Estudio del ruido de cuantizacion BF16: los datos de espectro SVD y el suelo de ruido permiten analizar el rango efectivo recuperable en ajustes de baja amplitud, util para quienes disenan pipelines de fusion de modelos.
- Despliegue con oMLX en Apple Silicon: los tres adaptadores se registran automaticamente como opciones seleccionables en el escaner de oMLX, lo que facilita probar distintos rangos en local.
- Servicio de inferencia con vLLM o llama.cpp: al ser PEFT estandar, el adaptador puede cargarse sobre el base en entornos de produccion con soporte de LoRA en caliente.
- Evaluacion comparativa de rangos: comparar r32, r64 y r128 sobre el mismo base permite medir la perdida de fidelidad frente al modelo ajustado original en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio unicamente aporta metricas de reconstruccion de la delta de pesos (error de factorizacion BF16 de ~0,235% a r=64, Rel L2 por modulo de ~0,001 y porcentajes de error SVD bruto por modulo), no resultados de evaluacion de tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base (35B con ~3B activos); el adaptador anade entre 57 MB (r32) y 228 MB (r128) en BF16.
- GPU recomendadas: para el base completo en BF16 se requiere un entorno de alta capacidad (A100/H100 de 80 GB o multi-GPU); no se dispone de cifras oficiales en la informacion proporcionada.
- Cabe en consumer GPU: no de forma completa en BF16; con cuantizacion del base podria caber en GPUs de 24 GB, aunque no se documenta en la informacion disponible.
- Opciones de despliegue: PEFT/Transformers, vLLM, llama.cpp y oMLX (verificado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-LoRA (este) | Adaptador sobre base 35B (A3B) | No disponible | Apache-2.0 | PEFT safetensors | Extraido por SVD, tres rangos |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | No disponible | No disponible en la informacion | safetensors | Modelo base sin ajuste |
| ukisai/Swift-Qwen4-35B-A3B | 35B (A3B) | No disponible | No disponible en la informacion | safetensors | Checkpoint ajustado completo (113,65 GB) |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo captura cambios en proyecciones de atencion; cualquier modificacion en MLP, expertos, embeddings o cabezas del modelo ajustado original no se reproduce.
- El ruido de redondeo BF16 de la delta limita el rango efectivo: buena parte de la norma de la delta es ruido de cuantizacion, por lo que la fidelidad al modelo ajustado no es total.
- Sesgos conocidos: no documentados; dependen del modelo base y del ajuste original.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache-2.0 para el adaptador, pero el uso comercial depende tambien de la licencia y condiciones del modelo base Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad; el autor advierte que la model card del ajuste original describe actualizaciones MoE/MLP que no estan presentes en el checkpoint publicado.
- No hay `adapter_config.json` en la raiz del repositorio, lo que puede requerir apuntar explicitamente a las subcarpetas r32, r64 o r128 segun la herramienta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FoxSleeper/Swift-Qwen4-35B-A3B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo ajustado de origen: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
