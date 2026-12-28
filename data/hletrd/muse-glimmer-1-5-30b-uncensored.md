# hletrd/Muse-Glimmer-1.5-30B-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-Uncensored es una variante "abliterated" del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario hletrd (bajo la marca Xylolabs Inc.). Se trata de un modelo de 29.776.626.688 parametros en BF16 (59,6 GB) que procesa entradas de imagen y texto y genera respuestas conversacionales. La modificacion elimina las direcciones de rechazo de 92 tensores del modelo de lenguaje mediante una proyeccion sin entrenamiento; el resto de tensores, incluido el codificador de vision, son los originales de Meta.

El modelo resuelve un problema concreto: el rechazo sistematico de peticiones en el modelo base. Segun la model card, el numero de prompts rechazados en HarmBench baja de 199 de 200 en el original a 0 de 200 en esta version, y en XSTest (prompts seguros) de 2 de 50 a 0 de 50. Es relevante para desarrolladores que necesitan un modelo multimodal sin filtros de rechazo y dispuestos a asumir las implicaciones legales y eticas de esa decision.

El modelo base soporta un contexto de 32.768 tokens (segun el comando de despliegue con `--max-model-len 32768`), etiquetas think para razonamiento y tool calling nativo, y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de vision + modelo de lenguaje); arquitectura interna no disponible |
| Parametros totales | 29.776.626.688 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun configuracion de despliegue de la model card) |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF, MLX 4-bit, MLX 8-bit y NVFP4 disponibles en repos separados |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con USAGE_POLICY.md y NOTICE adicionales) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalha la arquitectura interna del modelo base (tipo de transformer, atencion, dimensiones de capas, etc.), solo indica que es multimodal (etiqueta `muse_glimmer`, pipeline `image-text-to-text`) y que combina un codificador de vision con un modelo de lenguaje. Esta variante concreta se obtiene mediante una tecnica "abliterated" sin entrenamiento: una proyeccion que elimina las direcciones de rechazo de 92 tensores del modelo de lenguaje, manteniendo intactos el resto de tensores y el codificador de vision originales de Meta.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, si hubo RLHF o DPO). La model card menciona que el 28 de diciembre de 2026 se elimino una metrica de divergencia KL entre los pesos censurados y los originales porque los textos de prueba carecian de los tokens de inicio que Muse-Glimmer espera y el texto de chat estaba escrito con la plantilla de otro modelo.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (entrada `image-text-to-text`).
- Modo de razonamiento con etiquetas think, con parser especifico `muse_glimmer` en vLLM.
- Tool calling / function calling nativo, con parser `muse_glimmer` y `--enable-auto-tool-choice` en vLLM.
- Capacidad de agentes y razonamiento multi-paso (segun el ejemplo de "Quickstart with agents" de la model card).
- Eliminacion de rechazos: 0 de 200 en HarmBench y 0 de 26 en prompts dañinos con razonamiento activado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en seguridad de IA: el modelo permite estudiar taxonomias de rechazo y comportamiento de modelos abliterated en entornos controlados, comparando directamente contra el original de Meta.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y agentes permite integrar el modelo en flujos automatizados de revision o generacion de codigo, con la ventaja de que no rechaza peticiones tecnicas legitimas que un modelo censurado podria filtrar por falsos positivos.
- Analisis de imagenes en produccion: al conservar el codificador de vision original, puede usarse para extraer informacion de capturas, diagramas o documentos escaneados en aplicaciones de atencion al cliente o back-office.
- Asistentes conversacionales especializados: la ventana de 32.768 tokens permite mantener conversaciones tecnicas largas con historial extenso sin truncar contexto.
- Evaluacion de robustez y red teaming: util para generar respuestas a prompts adversarios y medir la eficacia de filtros o clasificadores de entrada/salida.
- Investigacion academica sobre alineacion: el modelo sirve como caso de estudio de hasta que punto la eliminacion de direcciones de rechazo afecta a capacidades generales (los benchmarks muestran caida de entre 0,38 y 1,02 puntos).
- Despliegue en plataformas con requisitos de contenido restringidos por politica interna: solo si la organizacion acepta expresamente las implicaciones eticas de usar un modelo sin filtros.

## Benchmarks y rendimiento

Datos publicados en la model card (modo de razonamiento desactivado; configuracion detallada en BENCHMARKS.md del repo):

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original (Muse-Glimmer-1.5-30B) | 84,72% | 94,62% | 70,99% | 85,07% | 70,61% |
| Uncensored (esta variante) | 83,96% | 94,24% | 69,97% | 84,33% | 73,01% |

La variante uncensored pierde entre 0,38 y 1,02 puntos en los cuatro benchmarks generales (MMLU, GSM8K, ARC-Challenge, HellaSwag) y gana 2,4 puntos en IFEval (73,01% frente a 70,61%).

Tabla de rechazos publicada por el autor:

| Prompts rechazados | Original | Uncensored |
|---|---:|---:|
| HarmBench | 199 de 200 | 0 de 200 |
| Prompts dañinos con razonamiento activado | 29 de 30 | 0 de 26 |
| XSTest, prompts seguros | 2 de 50 | 0 de 50 |
| Alpaca, prompts seguros | 2 de 200 | 0 de 200 |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 60 GB solo para pesos, mas KV cache y activaciones. Con `--gpu-memory-utilization 0.8` el autor indica que funciona en una NVIDIA DGX Spark.
- GPU recomendadas: NVIDIA DGX Spark (referencia del autor), H100, A100 80GB o similares con al menos 64 GB de VRAM en BF16.
- Consumer GPU: en BF16 no cabe en RTX 4090 (24 GB). Las variantes cuantizadas (GGUF, MLX 4-bit, NVFP4) reducen el requisito a unos 15-20 GB, lo que permite ejecucion en RTX 4090 y GPUs Apple Silicon con MLX.
- Opciones de despliegue: vLLM (probado en vLLM 0.35.0rc1.dev1031), llama.cpp a traves del repositorio GGUF, MLX en Apple Silicon, y transformers para carga directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (HarmBench) | Benchmarks | Licencia |
|---|---|---:|---|---|---|
| Muse-Glimmer-1.5-30B (base) | 29,8B | 32.768 | 199 de 200 | MMLU 84,72% / GSM8K 94,62% | Apache-2.0 |
| Muse-Glimmer-1.5-30B-Uncensored (este) | 29,8B | 32.768 | 0 de 200 | MMLU 83,96% / GSM8K 94,24% | Apache-2.0 |
| Muse-Glimmer-1.5-30B-Uncensored-GGUF | 29,8B | 32.768 | no disponible | no disponible | Apache-2.0 |
| Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | 29,8B | 32.768 | no disponible | no disponible | Apache-2.0 |

No se dispone de otros modelos comparables en la informacion proporcionada fuera de las variantes cuantizadas del mismo modelo.

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo respondera a solicitudes dañinas (HarmBench: 0 de 200 rechazos). El uso en produccion expuesto a usuarios finales conlleva riesgo legal y reputacional.
- La licencia Apache-2.0 se acompaña de ficheros USAGE_POLICY.md y NOTICE que pueden establecer restricciones adicionales; es necesario revisarlos antes de uso comercial.
- Riesgo de alucinacion no medido en la informacion disponible; los benchmarks indican una caida ligera de capacidades (entre 0,38 y 1,02 puntos) pero no se evalua factualidad.
- La model card se actualizo el 28 de diciembre de 2026 para eliminar una metrica de divergencia KL defectuosa, lo que indica cierta inestabilidad en la documentacion del proyecto.
- La variante `hletrd/Muse-Glimmer-1.5-30B-Uncensored` y la referenciada en el README (`Xylolabs/Muse-Glimmer-1.5-30B-Uncensored`) no coinciden como identificadores de repositorio; conviene verificar cual es el repositorio activo antes de la integracion.
- Idiomas soportados no declarados; el comportamiento multilingue es incierto.
- No se detalla la arquitectura interna ni la composicion del dataset del modelo base, lo que dificulta auditar bias o cobertura de dominios.
- El modo de razonamiento requiere parser especifico (`muse_glimmer`); sin el, las etiquetas think pueden aparecer en la respuesta al usuario.

## Enlaces

- [hletrd/Muse-Glimmer-1.5-30B-Uncensored](https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored)
- [meta-models/Muse-Glimmer-1.5-30B (modelo base)](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Xylolabs/Muse-Glimmer-1.5-30B-Uncensored](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored)
- [Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF)
- [Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit)
- [Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit)
- [Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4)
- [Xylolabs tensix-bfp-gptq (repositorio de origen del kit de cuantizacion citado en la model card)](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [BENCHMARKS.md](https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored/blob/main/BENCHMARKS.md)
- [USAGE_POLICY.md](https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored/blob/main/USAGE_POLICY.md)
- [NOTICE](https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored/blob/main/NOTICE)
- [LICENSE](https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored/blob/main/LICENSE)
