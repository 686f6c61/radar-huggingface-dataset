# kingjones777/Xing4.0-29B-A4B-BF16-GGUF

## Resumen

Xing4.0-29B-A4B-BF16-GGUF es la conversion a formato GGUF en precision completa BF16 del modelo XingChen-AGI/Xing4.0-29B-A4B, publicada por el usuario kingjones777 como fichero fuente de cuantizacion para sus variantes ROCmFP4. El modelo base es un transformer de tipo Mixture of Experts (MoE) con arquitectura DeepSeek2-style MLA (Multi-head Latent Attention) e hyper-connections, pensado para generacion de texto conversacional.

El repositorio es relevante porque, ademas de ofrecer los pesos en GGUF, documenta un requisito critico: la arquitectura `xing4` no esta soportada por llama.cpp upstream. Requiere un fork que registre la arquitectura, con dos correcciones tecnicas concretas (ubicacion del epsilon de Sinkhorn en el denominador y la contraccion de `comb^T` en `hc_expand`) que afectan a la validez numerica del resultado.

Con 31.215.031.088 parametros totales segun los metadatos del Hub y una etiqueta de nombre que indica 4B activos, el modelo ocupa 62,5 GB en BF16, lo que lo situa en el rango de despliegues en GPU de datacenter o workstations de gran memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (DeepSeek2-style) y hyper-connections (`hc`), mas capa MTP (capa 40, DeepSeek-style, sin tensores `hc`) |
| Parametros totales | 31.215.031.088 (segun metadatos del Hub) |
| Parametros activos | 4B (indicado en el nombre del modelo: A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (16 bits por peso en promedio); FP32 para routers, draft head, normas y escalas; el autor publica ademas variantes ROCmFP4 en otro repositorio |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (`Xing4.0-29B-A4B-BF16.gguf`, 62.451.864.992 bytes) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con Multi-head Latent Attention (MLA) al estilo de DeepSeek2, complementada con hyper-connections (`hc`). Incluye una capa MTP (Multi-Token Prediction) estilo DeepSeek en la capa 40, que no lleva tensores `hc`. La conversion a GGUF documenta que necesita un fork de llama.cpp con la arquitectura `xing4` registrada (por ejemplo, mediante `conversion/xing4.py`).

El autor de la conversion señala dos detalles de implementacion que, si se pasan por alto, producen salidas plausibles pero incorrectas en lugar de errores: el epsilon de Sinkhorn (1e-6) debe colocarse en el denominador y no sumarse al valor, y `hc_expand` debe contraer `comb^T` en lugar de `comb`. Con ambas correcciones aplicadas, la perplejidad medido en AMD Strix Halo (gfx1151, ROCm 7.2.4) pasa de 80,05 a 8,365 frente a una referencia de Hugging Face de 8,425, evaluada sobre 32 chunks de 512 con `-ub 64 -ngl 99 -fit off`. El autor advierte que la comparacion de normas tensoriales no sirve como validador y recomienda validar siempre por perplejidad.

En cuanto a datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), no se proporciona informacion en la model card ni en los metadatos disponibles.

## Capacidades

- Generacion de texto de tipo conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo o matematicas: no documentadas de forma explicita, pero en principio atribuibles a un modelo base de tipo MoE de 29B.
- Tool calling y function calling: no documentados.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; no consta lista de idiomas.
- Capacidades especiales (vision, audio, thinking mode): no documentadas.
- Compatibilidad con endpoints: el repositorio incluye el tag `endpoints_compatible`.

## Casos de uso

- Re-cuantizacion a otras precisiones: este es el proposito declarado del fichero. Sirve como punto de partida para generar tieres Q4_0, Q6_K u otros con `llama-quantize` y obtener variantes ajustadas a un presupuesto de memoria concreto.
- Validacion de ports de la arquitectura `xing4`: el fichero y los parametros de perplejidad publicados permiten verificar si un fork de llama.cpp implementa correctamente MLA, hyper-connections y la capa MTP antes de pasar a inferencia en produccion.
- Inferencia local en hardware AMD ROCm (Strix Halo): el autor ha medido y validado el modelo en esta plataforma, por lo que es un banco de pruebas realista para despliegues en GPU integradas de AMD con ROCm 7.2.4.
- Investigacion sobre hyper-connections y MLA: el modelo permite estudiar en un caso real el efecto de variantes de attention latent y de conexiones residuales alternativas frente a transformers convencionales.
- Generacion conversacional autoalojada: con 31.2B parametros totales y 4B activos, es candidato a despliegue de chat multiusuario en entornos con GPU de gran memoria, siempre que se disponga de un runtime de llama.cpp parcheado.
- Evaluacion comparativa de cuantizaciones: al ser el fichero BF16 de referencia, permite medir la degradacion de perplejidad de cada tier ROCmFP4 frente a la precision completa.
- Tests de regresion de kernels y operadores `hc`: la diferencias observadas en perplejidad (80,05 frente a 8,365) hacen de este modelo un caso de prueba util para detectar bugs de implementacion en operadores de hyper-connections.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato numerico de evaluacion es la perplejidad: 8,365 con `-ub 64 -ngl 99 -fit off` sobre 32 chunks de 512, frente a 8,425 de la referencia en Hugging Face (previamente 80,05 con la implementacion defectuosa).

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 62,5 GB para cargar el fichero BF16 completo en memoria; con `-ngl 99` el modelo se descarga integramente en GPU, por lo que se necesita una GPU o conjunto de GPU con 64 GB o mas (o desbordamiento a RAM del sistema).
- GPU recomendadas: AMD Strix Halo (gfx1151) con ROCm 7.2.4, plataforma en la que el autor ha validado el modelo. En el lado NVIDIA, tarjetas con 80 GB (A100, H100) son el minimo practico para BF16 completo.
- Cabe en consumer GPU: no en BF16. Para tarjetas de consumo se ha de recurrir a las variantes cuantizadas del repositorio ROCmFP4 del mismo autor.
- Opciones de despliegue: llama.cpp con un fork que registre la arquitectura `xing4` (por ejemplo, con `conversion/xing4.py`); el repositorio tambien incluye el tag `endpoints_compatible`, lo que indica compatibilidad con endpoints de inferencia. No se documenta soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xing4.0-29B-A4B-BF16-GGUF | 31,2B (metadatos) | 4B | No disponible | Apache-2.0 | Hugging Face, GGUF |
| XingChen-AGI/Xing4.0-29B-A4B | 31,2B (metadatos) | 4B | No disponible | Apache-2.0 | Hugging Face (modelo base, pesos originales) |
| kingjones777/Xing4.0-29B-A4B-ROCmFP4-GGUF | 31,2B (metadatos) | 4B | No disponible | Apache-2.0 | Hugging Face (tieres cuantizados del mismo autor) |

No se dispone de modelos comparables de terceros con arquitectura y tamano equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un fork de llama.cpp con la arquitectura `xing4`: las builds oficiales de llama.cpp no cargan este fichero.
- Dos bugs de implementacion documentados (epsilon de Sinkhorn en el denominador y `comb^T` en `hc_expand`) producen salidas plausibles pero incorrectas sin lanzar error; cualquier runtime propio debe validarse por perplejidad y no por normas tensoriales.
- La informacion sobre entrenamiento (tokens, dataset, RLHF/DPO) no esta disponible, lo que impide evaluar sesgos o riesgos de alucinacion con base documentada.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Longitud de contexto no documentada; no se debe asumir una ventana concreta sin verificar en el modelo base.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion y avisos correspondientes; el fichero GGUF hereda la licencia del modelo base.
- El repo pesa 62,5 GB, lo que implica requisitos de almacenamiento y anchos de banda de memoria altos incluso antes de considerar cuantizacion.
- El autor de la conversion es un usuario individual (kingjones777) y el modelo base pertenece a XingChen-AGI; la validacion reportada es limitada en numero de chunks (32 x 512) y en una unica plataforma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Xing4.0-29B-A4B-BF16-GGUF
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.0-29B-A4B
- Repositorio de cuantizaciones ROCmFP4: https://huggingface.co/kingjones777/Xing4.0-29B-A4B-ROCmFP4-GGUF
