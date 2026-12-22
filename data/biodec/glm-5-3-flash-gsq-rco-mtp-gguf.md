# BioDec/GLM-5.3-Flash-GSQ-RCO-MTP-GGUF

## Resumen

GLM-5.3-Flash-GSQ-RCO-MTP-GGUF es una cuantización GGUF en formato IQ3_S de un modelo multimodal de la familia GLM-5.3-Flash, publicada por BioDec a partir del repositorio pfeifferj/GLM-5.3-Flash-GSQ-RCO-GGUF. La modificación principal consiste en injertar la capa MTP (multi-token prediction) cuantizada en Q4_K_M procedente de unsloth/GLM-5.3-Flash-GGUF sobre la cuantización GSQ-RCO IQ3_S del modelo original, con el objetivo de habilitar decodificación especulativa y reducir el coste de generación en un único acelerador.

La cuantización GSQ-RCO la desarrolla el Deep Algorithms and Systems Lab (ISTA/DASLab) del Institute of Science and Technology Austria: GSQ (Gumbel-Softmax Quantization) aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo, mientras que RCO (Riemannian Constrained Optimization) reparte los tipos de cuantización entre tensores bajo un presupuesto de tamaño. El resultado es un GGUF no uniforme que, según el autor, se ejecuta en producción sobre una única GPU AMD Instinct MI210 con llama.cpp v0.7.0 y rinde aproximadamente un 15 % más rápido que la variante UD-Q4_K_XL de unsloth.

El modelo está etiquetado como image-text-to-text, por lo que conserva capacidades multimodales, y se distribuye con licencia MIT. La información disponible no detalla el número de parámetros, la longitud de contexto nativa ni los idiomas soportados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia GLM-5.3-Flash; la model card menciona etiquetas moe y glm5next, sin detallar la arquitectura) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en el modelo; la configuración de producción del autor usa ctx-size = 163840 |
| Tipos de cuantizacion | IQ3_S (GSQ-RCO) para el cuerpo del modelo; capa MTP en Q4_K_M; caché KV en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Las etiquetas del repositorio apuntan a un modelo de mezcla de expertos (moe) de la generación glm5next, y la pipeline tag image-text-to-text confirma que acepta entradas de imagen y texto.

La innovación técnica destacable de esta publicación es el pipeline de cuantización. GSQ es un método de cuantización escalar post-entrenamiento que aprende de forma conjunta las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación de Gumbel-Softmax, cerrando buena parte de la brecha entre cuantización escalar y vectorial en 2 a 3 bits y manteniendo compatibilidad con formatos escalares estándar como GGUF. RCO asigna uno de K tipos de cuantización a cada uno de N tensores bajo un presupuesto total de tamaño, reformulando la restricción como una variedad riemanniana suave en el espacio de logits que permite optimizar directamente sobre la pérdida de la tarea con cumplimiento exacto del presupuesto. Sobre esa base, BioDec sustituye la capa MTP por la versión Q4_K_M de unsloth para habilitar draft-mtp en llama.cpp y acelerar la decodificación especulativa.

## Capacidades

- Generación de texto y conversación multi-turno (tag conversational).
- Procesamiento de entradas de imagen junto con texto (pipeline image-text-to-text), lo que permite tareas de descripción, respuesta a preguntas visuales y diálogo multimodal.
- Decodificación especulativa mediante capa MTP injertada (spec-type = draft-mtp en llama.cpp), con un máximo de drafts configurable.
- Ejecución con llama.cpp, incluida la gestión de contexto largo (la configuración de producción del autor usa 163840 tokens de ventana).
- Capacidades de agente y flujos multi-paso: el autor menciona explícitamente que la variante IQ3_XXS resultó inestable en flujos agénticos por tendencia a bucles, lo que implica que la IQ3_S sí se ha validado en ese escenario.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Despliegue multimodal en una sola GPU de gama profesional: el modelo está validado en producción sobre una AMD Instinct MI210 con llama.cpp, lo que lo hace adecuado para entornos con presupuesto de memoria ajustado (el repo ocupa 142.8 GB, pero la cuantización IQ3_S reducida es la que se ejecuta en esa GPU).
- Atención al cliente con contexto largo: la configuración de referencia usa 163840 tokens de ventana con caché KV en q8_0 y kv-unified, suficiente para mantener historiales extensos de conversaciones multi-turno con adjuntos de imagen.
- Asistentes de documentación técnica con imágenes: al aceptar entradas image-text, puede responder preguntas sobre capturas de pantalla, diagramas o documentos escaneados dentro de un pipeline conversacional.
- Flujos agénticos en producción: el autor descarta IQ3_XXS por bucles en workflows agénticos y mantiene IQ3_S, lo que indica que esta cuantización es la elegida para agentes multi-paso desplegados con llama.cpp.
- Aceleración de inferencia en entornos con decodificación especulativa: la capa MTP Q4_K_M injertada permite usar draft-mtp con spec-draft-n-max = 1 o 2; con versiones de llama.cpp superiores a 1.0.x, spec-draft-n-max = 2 aporta aproximadamente un 20 % de velocidad extra.
- Evaluación rápida de modelos en investigación: la cuantización IQ3_S reduce el coste de servir un modelo de la familia GLM-5.3-Flash para pruebas comparativas de calidad frente a cuantizaciones de mayor precisión (Q4_K_M, UD-Q4_K_XL) en un único acelerador.
- Servicio de chat con endpoints compatibles: el tag endpoints_compatible sugiere integración con APIs compatibles con servidores de inferencia estándar, útil para desplegar el modelo detrás de una capa de API tipo OpenAI.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Los únicos datos de rendimiento son mediciones de velocidad con llama-benchy sobre una AMD MI210, comparando esta cuantización GSQ-RCO IQ3_S frente a Unsloth Q4_K_M con draft_n_max = 1:

| Longitud de contexto | ctx_tg (t/s) GSQ-RCO / Unsloth | Mejora | tg32 (t/s) GSQ-RCO / Unsloth | Mejora |
|---|---|---|---|---|
| 16k | 19.17 / 17.24 | +11.2 % | 20.15 / 17.42 | +15.7 % |
| 32k | 17.77 / 15.39 | +15.5 % | 16.95 / 14.85 | +14.2 % |
| 64k | 14.66 / 13.57 | +8.0 % | 14.96 / 12.65 | +18.3 % |

El autor reporta además que el modelo es aproximadamente un 15 % más rápido que unsloth/GLM-5.3-Flash-GGUF:UD-Q4_K_XL en su configuración, y que con versiones de llama.cpp superiores a 1.0.x el uso de spec-draft-n-max = 2 ofrece en torno a un 20 % de velocidad adicional sobre versiones anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el tamaño del repo es de 142.8 GB, pero la cuantización IQ3_S ejecutada en producción cabe en una única AMD Instinct MI210 (64 GB de HBM2e), según el autor.
- GPU recomendadas: AMD Instinct MI210 (validada por el autor). No se dispone de datos para A100, H100 ni otras GPU.
- GPU de consumo: no disponible; no hay información que confirme que quepa en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: llama.cpp v0.7.0 (versiones superiores a 1.0.x mejoran el coste del drafting MTP). El tag endpoints_compatible indica compatibilidad con servidores de endpoints estándar, pero no se detallan vLLM, TGI ni Ollama.
- Configuración de referencia del autor: split-mode = layer, ctx-size = 163840, parallel = 1, fit-target = 2048, cache-type-k = q8_0, cache-type-v = q8_0, kv-unified = on, batch-size = 4096, ubatch-size = 2048, spec-type = draft-mtp, spec-draft-n-max = 1, load-mode = none. Con spec-draft-n-max mayor que 1 no observó ventaja medible en su máquina, aunque la aceptación era buena; lo mismo ocurrió con modelos especulativos DFlash2.
- Latencia y throughput: entre 14.66 y 19.17 t/s en ctx_tg y entre 14.96 y 20.15 t/s en tg32 según longitud de contexto (16k, 32k, 64k) en MI210 con draft_n_max = 1.

## Comparativa con modelos similares

| Modelo | Cuantización | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioDec/GLM-5.3-Flash-GSQ-RCO-MTP-GGUF | IQ3_S (GSQ-RCO) + MTP Q4_K_M | 163840 en configuración de producción | +8.0 % a +18.3 % en tg frente a Unsloth Q4_K_M (MI210) | MIT | Hugging Face, 3138 descargas |
| unsloth/GLM-5.3-Flash-GGUF (Q4_K_M) | Q4_K_M | no disponible | referencia de comparación | no disponible | Hugging Face |
| unsloth/GLM-5.3-Flash-GGUF (UD-Q4_K_XL) | UD-Q4_K_XL | no disponible | aproximadamente 15 % más lento que esta variante según el autor | no disponible | Hugging Face |
| pfeifferj/GLM-5.3-Flash-GSQ-RCO-GGUF | GSQ-RCO IQ3_S (sin MTP injertada) | no disponible | modelo base de esta publicación | no disponible | Hugging Face |

## Limitaciones y advertencias

- La variante IQ3_XXS del mismo pipeline GSQ-RCO resultó inestable en flujos agénticos, con tendencia a entrar en bucles; el autor solo publica IQ3_S por este motivo. Cualquier cuantización más agresiva debe validarse antes de usarla en agentes.
- La cuantización IQ3_S implica una precisión de 3 bits en el cuerpo del modelo; no hay benchmarks de calidad publicados que cuantifiquen la degradación frente a Q4_K_M o a los pesos originales.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni idiomas soportados.
- La licencia MIT del repositorio aplica a esta publicación; no se especifica si el modelo base pfeifferj/GLM-5.3-Flash-GSQ-RCO-GGUF o el modelo original de GLM-5.3-Flash tienen condiciones adicionales que puedan afectar al uso comercial.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para estimar tamaño de pesos ni VRAM.
- La configuración de producción está validada únicamente en una AMD Instinct MI210 con llama.cpp v0.7.0; el comportamiento en otras GPU o backends no está documentado.
- La model card no proporciona la longitud de contexto nativa del modelo; los 163840 tokens corresponden a la configuración de llama.cpp del autor, no necesariamente al máximo entrenado.
- El modelo se distribuye como GGUF, por lo que no es directamente ejecutable en frameworks que requieran safetensors u otros formatos sin conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BioDec/GLM-5.3-Flash-GSQ-RCO-MTP-GGUF
- Modelo base: https://huggingface.co/pfeifferj/GLM-5.3-Flash-GSQ-RCO-GGUF
- Origen de la capa MTP: https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- Laboratorio de cuantización: https://huggingface.co/ISTA-DASLab
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Paper RCO: https://arxiv.org/abs/2605.00649
- Código RCO: https://github.com/IST-DASLab/RCO
- Repositorio del autor: https://github.com/jesdga95/basalt
