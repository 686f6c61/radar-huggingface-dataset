# lafa-hf/lafa-7B-blk16

## Resumen

LAFA 7B, block size 16, es un modelo de generacion de texto derivado de Qwen/Qwen2.5-7B-Instruct que abandona el paradigma autorregresivo clasico para adoptar flow matching sobre bloques de tokens. Lo desarrolla el usuario lafa-hf y forma parte de una familia de modelos "LAFA" (large flow language models) cuyo codigo de implementacion se publica en el repositorio large-flow-lms. El checkpoint publicado corresponde al modelo profesor original en BF16 con pesos EMA, entrenado durante septiembre de 2026 y liberado con licencia Apache 2.0.

El modelo conserva la arquitectura interna de Qwen2.5-7B (7.706 millones de parametros) pero cambia el mecanismo de generacion: en lugar de predecir el siguiente token, genera bloques de 16 tokens mediante un proceso de flow matching con un schedule temporal aprendido por posicion, AdaLN compartido sin desplazamiento y self-conditioning residual. La inferencia se realiza con un numero reducido de pasos (por defecto 4) y guiado sin clasificador (CFG 8.0), lo que lo situa en la interseccion entre los modelos de difusion para texto y los LLM clasicos.

Su relevancia es fundamentalmente experimental: no hay descargas ni likes en el momento de redactar esta ficha, y el autor indica explicitamente que los estudiantes destilados se publican en repositorios separados. Resulta de interes para investigadores que quieran reproducir o estudiar generacion por flow matching a escala 7B, no como sustituto listo para produccion de un modelo autorregresivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-7B) con generacion por flow matching sobre bloques de 16 tokens, schedule temporal aprendido por posicion, AdaLN compartido sin shift y self-conditioning residual |
| Parametros totales | 7.706.470.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-7B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor no documenta GGUF ni cuantizaciones de terceros) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, pesos EMA convertidos desde FP32), con codigo custom de Transformers |
| Tamano del repositorio | 15,4 GB |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Checkpoint | 24480 (cinco epocas) |
| Block size | 16 |
| Pasos de inferencia por defecto | 4 |
| CFG scale | 8.0 |
| Noise scale | 0.1 (wrapper); 4.0 en entrenamiento |
| Desviacion estandar base de ruido | 0.01361083984375 |

## Arquitectura y entrenamiento

El modelo parte de los pesos de Qwen2.5-7B-Instruct y sustituye la cabeza de prediccion autorregresiva por un objetivo de flow matching condicionado por tiempo. La generacion se organiza en bloques de 16 tokens: el modelo aprende un schedule temporal por posicion (en lugar de un schedule global fijo), emplea un AdaLN compartido sin desplazamiento y utiliza self-conditioning residual, es decir, realimenta su propia prediccion previa como condicion adicional. El checkpoint publicado son los pesos EMA del entrenamiento, convertidos de FP32 a BF16; el buffer de referencia de normalizacion de embeddings, usado solo en entrenamiento, se inicializa a cero y no interviene en inferencia.

El entrenamiento se realizo sobre el run `flow-tc-adaln7b-bd16-s1024-s35-lr1e5-byp-z3c-from24480`, con learning rate 1e-5 y cinco epocas, partiendo del modelo base. La model card no detalla el volumen de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO posteriores; tampoco se documenta el uso de decodificacion especulativa. La innovacion principal es el propio esquema de flow matching por bloques con schedule aprendido, que reduce la generacion a pocos pasos (4 por defecto) en lugar de uno por token.

## Capacidades

- Generacion de texto conversacional: hereda el formato de chat de Qwen2.5-7B-Instruct mediante `apply_chat_template`.
- Generacion por flow matching: modo `gen_mode="flow"` con `num_steps`, `grid_mode="warp"`, `cfg_scale` y `noise_scale_override` configurables.
- Razonamiento y matematicas basicas: la model card incluye un ejemplo de suma ("What is 17 + 25?"), aunque no se aportan evaluaciones.
- Self-conditioning: el flag `self_cond=True` permite reutilizar predicciones previas como condicion.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas.
- Vision o audio: no soportados.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion en generacion no autorregresiva: el modelo sirve como referencia reproducible para estudiar flow matching a escala 7B, comparando calidad y latencia frente a la generacion token a token de Qwen2.5-7B-Instruct.
- Experimentos de decodificacion por bloques: con block size 16 y 4 pasos por defecto, permite medir el efecto del numero de pasos, del CFG y del schedule aprendido sobre la coherencia del texto generado.
- Destilacion de estudiantes: el autor indica que los estudiantes destilados se publican aparte, por lo que este checkpoint actua como profesor para pipelines de destilacion.
- Generacion de texto conversacional en entornos de investigacion: el ejemplo de la model card muestra su uso con plantilla de chat para preguntas y respuestas simples.
- Estudio de self-conditioning y AdaLN: util para analizar como afectan estas tecnicas a la estabilidad del muestreo en modelos de lenguaje.
- Base para fine-tuning experimental: al estar bajo Apache 2.0 y sobre Qwen2.5-7B, puede adaptarse con recetas habituales de Hugging Face, aunque el codigo custom exige `trust_remote_code=True`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,4 GB solo para pesos, mas overhead de activaciones y del codigo custom; en la practica se recomienda al menos 24 GB para margen.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) es el minimo razonable en BF16.
- Cuantizacion: no se documentan pesos GGUF ni recetas de cuantizacion; el autor solo publica BF16.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y el paquete `requirements-inference.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que probablemente no funcionen sin adaptar el codigo custom.
- Latencia y throughput: no disponibles; la generacion se realiza en 4 pasos por bloque de 16 tokens por defecto, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LAFA 7B blk16 | 7,7 B | no disponible | Flow matching por bloques | Apache 2.0 | Hugging Face, codigo custom |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (segun Qwen) | Autorregresivo | Apache 2.0 | Hugging Face, amplio ecosistema |
| Modelos de difusion de texto de escala 7B | no disponible | no disponible | Difusion | variable | no disponible |

La comparacion directa con alternativas de flow matching a escala 7B no esta disponible en la informacion proporcionada. Frente a Qwen2.5-7B-Instruct, la diferencia clave es el paradigma de generacion y la ausencia de ecosistema de despliegue estandar.

## Limitaciones y advertencias

- Sin evaluaciones publicadas: no hay benchmarks de MMLU, HumanEval, GSM8K ni similares, por lo que se desconoce su calidad real frente al modelo base.
- Riesgo de alucinacion: al no haber datos de evaluacion ni de alineamiento posterior, no puede descartarse un comportamiento degradado respecto a Qwen2.5-7B-Instruct.
- Requiere `trust_remote_code=True`: ejecuta codigo del autor, con el riesgo de seguridad asociado.
- Ecosistema limitado: sin soporte documentado en vLLM, llama.cpp, Ollama o TGI; el despliegue en produccion exigiria trabajo de integracion.
- Idiomas y contexto no documentados: no se confirma el soporte multilingue ni la ventana de contexto efectiva tras el cambio de paradigma.
- Sesgos: no documentados; al derivar de Qwen2.5-7B-Instruct, podria heredar sesgos del modelo base, pero no hay analisis publicado.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de garantias y de evaluaciones hace desaconsejable su uso en produccion sin validacion propia.
- Modelo experimental: cero descargas y cero likes en el momento de la ficha, lo que refleja su caracter de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/lafa-hf/lafa-7B-blk16
- Repositorio de implementacion: https://github.com/lafa-gh/large-flow-lms
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Busqueda web: https://www.lafa.fr/ (sitio no relacionado con el modelo; no aporta informacion tecnica)
