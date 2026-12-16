# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-4bit

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-MLX-4bit es una cuantizacion no oficial en 4 bits, en formato MLX, de un modelo Qwen3.8-Flash-Next previamente "abliterado" (decensurado) con la herramienta Heretic. El repositorio lo publica el usuario darrellbest, que solo realiza la cuantizacion; el trabajo de abliteracion corresponde a trohrbaugh y la arquitectura original a Qwen (Alibaba). Esta pensado para ejecutarse en Apple Silicon mediante mlx-serve o magma-mlx.

El modelo conserva la arquitectura del Qwen3.8-Flash-Next original (transformer con atencion lineal hibrida, expertos enrutados tipo MoE y una tabla n-gram/PLE completa de 102 GB en BF16 incluida como archivo aparte). La cuantizacion es uniforme de 4 bits con grupo 64 y ponderacion por imatrix, calibrada para uso en codigo y agentes. Su relevancia radica en que permite ejecutar localmente en Mac un modelo de gran tamano con la tabla n-gram intacta, aunque con las advertencias de seguridad propias de un modelo abliterado.

El repo ocupa 175,5 GB (principalmente por la tabla n-gram en BF16) y tiene 82 descargas y 0 likes en el momento de la consulta. La evaluacion en Apple Silicon (KL y tasas de rechazo) esta pendiente segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal hibrida, MoE con expertos enrutados y expertos compartidos, tabla n-gram (PLE) y cabeza MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits uniforme, grupo 64, ponderacion imatrix (formato MLX `qwen4_exp`) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`license: other`, `license_name: qwen-community-1.0`) |
| Formato de pesos | MLX safetensors (`qwen4_exp`), tabla n-gram en `ngram_table.bin` (BF16, 102 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea un transformer con atencion lineal hibrida, capas MoE con expertos enrutados y expertos compartidos, una tabla n-gram (PLE) de 102 GB en BF16 y una cabeza MTP (multi-token prediction). La variante heretic de trohrbaugh aplica abliteracion con un fork personalizado de Heretic (v1.3.0+custom): segun la model card, solo 26 tensores difieren del original, todos ellos los `down_proj` de expertos y expertos compartidos de las capas 31-35 y las proyecciones de salida de atencion (`o_proj` / `out_proj` de atencion lineal) de las capas 32-47. La tabla n-gram y la cabeza MTP son identicas byte a byte al modelo original (se compararon los 128 shards de la tabla).

La cuantizacion de darrellbest toma los tensores densos y los expertos enrutados del checkpoint bf16 heretic y los cuantiza a 4 bits con un imatrix recalculado para el modelo heretic, calibrado para codigo y agentes. El layout `qwen4_exp` es identico tensor a tensor al de mlx-serve (MIT) y carga tanto en mlx-serve como en magma-mlx. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento en el modelo base; las capacidades especificas del Qwen3.8-Flash-Next no estan detalladas en la informacion disponible.
- Soporte de codigo y uso como agente: la cuantizacion esta explicitamente calibrada para codigo y agentes.
- Cabeza MTP (multi-token prediction) heredada del original, lo que puede habilitar decodificacion especulativa si el runtime la aprovecha.
- Tabla n-gram (PLE) completa en BF16, que el runtime lee mediante memory-mapping unas pocas filas por token.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Asistente de programacion local en Mac: el modelo esta calibrado para codigo y puede ejecutarse en Apple Silicon con mlx-serve o magma-mlx, integrándose en editores o terminales sin depender de la nube.
- Agentes autonomos de varios pasos: la cabeza MTP y la arquitectura hibrida permiten decodificacion mas rapida en runtimes que la aprovechen, adecuado para bucles de agente en local.
- Experimentacion con modelos decensurados: util para investigacion sobre alineacion y comportamiento de modelos abliterados, comparando respuestas frente al Qwen3.8-Flash-Next original.
- Prototipado de pipelines de generacion con contexto n-gram: la tabla PLE en BF16 permite estudiar el efecto de la tabla n-gram en la calidad de generacion, con opcion de sustituirla por versiones cuantizadas (8/6/4 bits) para ahorrar disco.
- Despliegue en estaciones de trabajo Apple con NVMe rapido: la tabla n-gram se mapea en memoria y se leen pocas filas por token, por lo que el coste es de disco y no de memoria unificada; adecuado para equipos con almacenamiento NVMe de alta velocidad.
- Evaluacion comparativa de cuantizaciones: el repo incluye referencias a variantes GGUF con numeros medidos en llama.cpp, lo que permite comparar la calidad de la cuantizacion MLX 4-bit frente a otras.
- Generacion de texto general en local con requisitos de privacidad: al ejecutarse en el equipo del usuario, evita enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion en Apple Silicon (KL y tasas de rechazo) esta pendiente y que el repo GGUF contiene numeros medidos para los mismos pesos en llama.cpp, pero esos numeros no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible; el tamano de parametros no esta verificado y la model card advierte de no inferir tamano de pesos ni VRAM a partir del recuento de parametros.
- Almacenamiento: el repo ocupa 175,5 GB, de los cuales 102 GB corresponden a `ngram_table.bin` en BF16. Se recomienda NVMe rapido porque la tabla se memory-mapea y se leen pocas filas por token.
- GPU recomendadas: no disponible; el formato MLX esta orientado a Apple Silicon (chips de la serie M). No hay datos de ejecucion en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible para GPUs NVIDIA; en Apple Silicon depende de la memoria unificada del chip, dato no especificado.
- Opciones de despliegue: mlx-serve (MIT) y magma-mlx, ambos compatibles con el layout `qwen4_exp`; la tabla n-gram puede sustituirse por versiones cuantizadas de `darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable` (8, 6 o 4 bits) para reducir disco a costa de calidad.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-4bit | no disponible | no disponible | 4-bit MLX (grupo 64, imatrix) | Qwen Community 1.0 | Cuantizacion MLX de un heretic; tabla n-gram BF16 incluida |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | no disponible | no disponible | BF16 (checkpoint base) | Qwen Community 1.0 (heredada) | Modelo heretic sin cuantizar; fuente de esta cuantizacion |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | BF16 original | Qwen Community 1.0 | Modelo original de Qwen, sin abliterar |
| Repo GGUF del mismo autor | no disponible | no disponible | GGUF (4-bit y otras) | Qwen Community 1.0 | Mismos pesos en llama.cpp; incluye numeros medidos |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: la model card advierte explicitamente de que los modelos abliterados cumplen solicitudes daninas con mucha mas frecuencia que el original; el usuario es responsable de su uso.
- Cuantizacion no oficial: no esta afiliada ni respaldada por Qwen, Alibaba ni los autores de Heretic.
- Evaluacion pendiente: no hay medidas de KL ni tasas de rechazo en Apple Silicon; los numeros disponibles estan en el repo GGUF con llama.cpp.
- Licencia Qwen Community 1.0: hay que conservar el aviso; un producto con mas de 100 millones de usuarios activos mensuales o 20 millones de dolares de ingresos mensuales debe mostrar el nombre del modelo; un negocio de Model-as-a-Service o AI Work Assistant requiere una licencia separada de Qwen antes del uso comercial. El resumen de la model card no es asesoramiento legal.
- Tamano de repo muy grande (175,5 GB), dominado por la tabla n-gram BF16; sin NVMe rapido el rendimiento puede degradarse.
- La tabla n-gram puede sustituirse por versiones cuantizadas, pero con coste en calidad segun la model card.
- El repo tiene un aviso de consolidacion: todos los builds MLX heretic pasan a `darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX`, y este repo permanece hasta verificar la carpeta correspondiente.
- Idiomas soportados, contexto y sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces

- Repo Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-4bit
- Repo consolidado MLX: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX
- Tabla n-gram cuantizada: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- mlx-serve: https://github.com/ddalcu/mlx-serve
