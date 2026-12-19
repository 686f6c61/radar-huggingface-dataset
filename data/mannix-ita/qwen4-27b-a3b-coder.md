# ManniX-ITA/Qwen4-27B-A3B-Coder

## Resumen

Qwen4-27B-A3B-Coder es una version podada (*pruned*) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario ManniX-ITA. Se han eliminado 64 de los 256 expertos enrutados de cada capa (quedan 192), lo que reduce el nucleo de pesos de texto de 35,04B a 26,98B de parametros manteniendo aproximadamente 3B de parametros activos por token, igual que el original. El modelo conserva intactos el tower de vision, la tabla de embeddings n-gram y la plantilla de chat del modelo base.

No se ha realizado ningun entrenamiento: todos los pesos conservados son identicos bit a bit a los del original, y solo se han recortado los tensores de routers y expertos. La seleccion de expertos se actualizo el 17 de diciembre de 2026 con una puntuacion de dano por relleno de router (*router-refill damage score*), que mejora la perdida en dominios de texto mantenidos fuera del entrenamiento y mantiene o mejora las puntuaciones de codigo. Es relevante porque permite ejecutar un modelo de codigo agentico de calidad cercana al original con un 15 % menos de checkpoint BF16 (97,1 GB frente a 113,6 GB) y con cuantizaciones GGUF ya publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 48.563.497.619 (metadatos Hub); nucleo de texto 26,98B; tabla n-gram 20,48B; cabeza MTP 0,66B |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors); GGUF: IQ4_XS (27,2 GB), IQ3_M (24,9 GB), IQ2_M (22,2 GB), IQ2_XXS (20,6 GB), Q2_K a Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (imatrix y estaticos) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 192 expertos enrutados por capa (frente a los 256 del original), 24,16B de pesos en expertos enrutados y 26,98B de pesos de texto en bloques, embedding y cabeza. Incluye una tabla de embeddings n-gram de 20,48B parametros sin modificar y una cabeza de decodificacion especulativa MTP (*multi-token prediction*) podada de 0,86B a 0,66B con el mismo criterio. El pipeline declarado es image-text-to-text, por lo que el tower de vision del modelo base se mantiene.

No ha habido entrenamiento ni ajuste fino: la poda consiste en eliminar 64 expertos por capa y recortar los tensores del router y de los expertos, verificando tensor por tensor que el resto de pesos es bit-identico al original. La seleccion de expertos a eliminar se hizo con una puntuacion de dano por relleno de router, y la segunda iteracion (17-12-2026) cambio unos 600 de los 2.560 expertos descartados respecto a la primera publicacion.

## Capacidades

- Generacion de texto y razonamiento en modo *thinking* (activado por defecto).
- Generacion de codigo en multiples lenguajes (Python, Rust, Java, JavaScript y otros).
- Uso de herramientas y function calling, con sesiones agenticas multi-paso.
- Capacidades de vision: graficos, documentos, texto en escena, capturas de UI, paginas web y fotos.
- Soporte multilingue limitado a ingles y chino.
- Decodificacion especulativa mediante cabeza MTP.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).

## Casos de uso

- Asistente de programacion en IDE: el modelo genera codigo y razona en modo thinking con ~3B parametros activos, lo que permite latencia baja en GPU de consumo y buena calidad en HumanEval+ (91,5 %).
- Pipelines de CI/CD con agentes de codigo: soporta tool calling y sesiones agenticas, por lo que puede invocarse desde frameworks de agentes para tareas de refactorizacion o correccion de tests.
- Atencion al cliente multilingue (en/zh): gestiona conversaciones multi-turno con tool calling, aunque la perdida en chat general aumenta respecto al original.
- Analisis de documentos e imagenes: el tower de vision conserva el rendimiento del original en documentos (8/8) y texto en escena (8/8) en la comprobacion publicada.
- Generacion de codigo en produccion con cuantizacion GGUF: las versiones IQ4_XS (27,2 GB) permiten desplegar en una unica GPU de 48 GB o en configuraciones de consumer de gama alta.
- Investigacion sobre poda de MoE: el modelo y su metodologia (puntuacion de dano por relleno de router) sirven como referencia reproducible para estudiar el impacto de eliminar expertos en modelos agenticos.
- Evaluacion de trade-offs calidad/tamano: util para comparar perdidas por dominio (codigo, matematicas, vision, chat) frente al modelo original de 35B.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre pesos BF16, con vLLM y decodificacion greedy:

| Modelo | HumanEval+ (164) | MultiPL-E 100 (Rust / Java / JS) | Loops en 3 x 128 |
|---|---:|---:|---:|
| Qwen4-35B-A3B (original) | 92,7 % | 86,3 % (77 / 88 / 94) | 0 |
| Qwen4-27B-A3B-Coder | 91,5 % | 87,3 % (81 / 90 / 91) | 2 |
| Primera seleccion (hasta 17-12-2026) | 90,2 % | 85,0 % (78 / 87 / 90) | 1 |

Incremento de perdida (nats por token generado) sobre el original en 722 secuencias mantenidas fuera (1.125.975 tokens evaluados):

| Dominio | Perdida original | Este modelo | Primera seleccion |
|---|---:|---:|---:|
| Sesiones agenticas (tool use) | 0,3326 | +0,0152 | +0,0158 |
| Codigo (7 lenguajes + Python) | 0,3829 | +0,0235 | +0,0288 |
| Conversaciones con tool calling | 0,3518 | +0,0587 | +0,0689 |
| Matematicas | 0,2987 | +0,0239 | +0,0251 |
| Imagenes | 0,2339 | +0,0508 | +0,0457 |
| Descripcion de fotos | 0,2808 | +0,1324 | +0,1400 |
| Multilingue | 0,3556 | +0,1676 | +0,1834 |
| Chat general | 0,4079 / 0,5121 | +0,3237 / +0,3312 | +0,3587 / +0,3540 |
| Preguntas de ciencia | 0,2410 | +0,4189 | +0,4527 |
| Todos | 0,3923 | +0,1448 | +0,1584 |

Comprobacion de vision (48 prompts, thinking activado):

| Tipo | Qwen4-35B-A3B | Este modelo |
|---|---:|---:|
| Graficos (referencia encontrada) | 6 / 8 | 6 / 8 |
| Documentos (referencia encontrada) | 8 / 8 | 8 / 8 |
| Texto en escena (referencia encontrada) | 7 / 8 | 8 / 8 |
| Fotos, UI, paginas web (respondidos) | 24 / 24 | 24 / 24 |

## Requisitos de hardware

- BF16: checkpoint de 97,1 GB; requiere al menos 2 GPU de 80 GB (A100/H100) o una H200/B200 para inferencia holgada.
- GGUF IQ4_XS (27,2 GB): cabe en una RTX 4090 de 24 GB solo con descarga parcial a RAM; en una RTX 6000 Ada (48 GB) o A6000 (48 GB) funciona completo.
- GGUF IQ2_XXS (20,6 GB): cabe en RTX 4090 de 24 GB.
- Con ~3B parametros activos, la latencia es baja en GPU de consumo; no se publican cifras de throughput.
- Opciones de despliegue: vLLM (usado por el autor para benchmarks), llama.cpp y Ollama (para GGUF), transformers (para BF16). No se menciona TGI.
- Los quants imatrix mantienen los tensores siempre activos a 6 u 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35,04B nucleo, 256 expertos, ~3B activos | no disponible | 92,7 % | apache-2.0 | Hugging Face |
| Qwen4-27B-A3B-Coder | 26,98B nucleo, 192 expertos, ~3B activos | no disponible | 91,5 % | apache-2.0 | Hugging Face |
| Otras podas de 192 expertos de Qwen4-35B-A3B | 192 expertos | no disponible | no disponible | no disponible | no disponible |

El autor senala que existen otras tres selecciones de 192 expertos publicadas para Qwen4-35B-A3B, pero no se han incluido sus numeros en la informacion disponible.

## Limitaciones y advertencias

- La poda degrada claramente ciencia (+0,4189 nats) y chat general (+0,3237 / +0,3312 nats) respecto al original; el modelo esta optimizado para codigo y uso agentico.
- El multilingue pierde mas que el codigo (+0,1676 nats), y solo se soportan ingles y chino.
- Riesgo de bucles en generacion: 2 bucles en 384 respuestas frente a 0 del original, aunque la diferencia no se considera medible.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados.
- Licencia Apache 2.0: permite uso comercial, pero conviene heredar las condiciones del modelo base Qwen4-35B-A3B.
- Los quants GGUF de `mradermacher` se hicieron a partir de la primera seleccion de expertos (anterior al 17-12-2026), no de la version actual.
- La longitud de contexto no esta disponible en la informacion proporcionada; conviene consultar la del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del autor: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder-GGUF
- GGUF estaticos: https://huggingface.co/mradermacher/Qwen4-27B-A3B-Coder-GGUF
- GGUF imatrix: https://huggingface.co/mradermacher/Qwen4-27B-A3B-Coder-i1-GGUF
- Herramienta de evaluacion: https://github.com/mann1x/omnimergekit
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
