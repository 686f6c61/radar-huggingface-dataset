# k3dani/Qwen4-35B-A3B-hu-FP8

## Resumen

Qwen4-35B-A3B-hu-FP8 es un ajuste fino en húngaro del modelo Qwen4-35B-A3B-FP8 de Alibaba Qwen, desarrollado por un equipo independiente (k3dani) y publicado como artefacto de investigación. El objetivo es mejorar la generación de texto en húngaro (magyar) sin degradar las capacidades del modelo base en chat, razonamiento y llamada a herramientas. No es un lanzamiento oficial de Qwen y no cuenta con su respaldo.

Técnicamente es un modelo de arquitectura MoE (mezcla de expertos) con 56.823.261.843 parámetros totales según los tensores safetensors, de los cuales 35B corresponden a la designación nominal y 3B a los parámetros activos por token (nomenclatura A3B). Incorpora un módulo de atención híbrido con Gated DeltaNet, visión (pipeline image-text-to-text) y un módulo MTP (multi-token prediction) para decodificación especulativa. El checkpoint se distribuye en FP8 con el layout original del modelo base.

El ajuste combina un LoRA en húngaro de rango 64 fusionado sobre los módulos BF16 (atención, Gated DeltaNet y experto compartido) con una corrección multilingüe del `lm_head` de LPFchan que elimina la aparición de caracteres chinos en respuestas no chinas. Según la model card, la perplejidad en húngaro mejora de 1,044 a 0,846 bits por carácter en Wikipedia húngara, y desaparecen por completo los caracteres chinos en las pruebas de escritura y en 3.088 respuestas legales y RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (Gated DeltaNet) y módulo MTP; visión integrada |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | 3B (designación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (checkpoint distribuido en FP8); LoRA entrenado y fusionado sobre módulos BF16 |
| Idiomas soportados | húngaro (hu), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); adaptador PEFT LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-FP8 es un transformer de mezcla de expertos con atención híbrida que combina capas de atención estándar con Gated DeltaNet (una variante de atención lineal con estado recurrente). Incluye un experto compartido además de los expertos enrutados, un módulo de visión para entrada image-text-to-text y un módulo MTP que permite decodificación especulativa. El ajuste fino no modifica los expertos enrutados (permanecen en FP8 idénticos al base), ni los embeddings, ni el módulo MTP, ni los pesos de visión: solo cambian 7 de los 33 shards del checkpoint.

El entrenamiento consistió en un LoRA de rango 64 y α 128 sobre 310 módulos BF16 (atención q/k/v/o, Gated DeltaNet in_proj_qkv/z/a/b y out_proj, y gate/up/down del experto compartido), con 84,7 M de parámetros entrenables. Se usaron 22.124 ejemplos (~21,8 M de tokens) durante 1 época, con tasa de aprendizaje 1e-4, longitud máxima 6.144 tokens, acumulación de gradiente 16 y dropout LoRA 0,05, sobre una única NVIDIA GB10 (DGX Spark). Los datos combinan texto corrido húngaro (legislación pública, Wikipedia y web), ejemplos de chat húngaro (cartas, explicaciones, resúmenes, reescritura, escritura libre, con turnos del asistente generados por un modelo mayor de la familia Qwen) y ejemplos de llamada a herramientas generados a partir de código con empresas ficticias. No se usaron datos de clientes ni de usuarios. El `lm_head` se corrigió fusionando el LoRA multilingüe v3.0 de LPFchan a escala 1.0.

## Capacidades

- Generación de texto en húngaro e inglés con mejora sustancial en húngaro respecto al base (1,044 → 0,846 bits por carácter en Wikipedia húngara).
- Razonamiento y chat multi-turno, con modo thinking activable (las evaluaciones se ejecutan con thinking on salvo indicación contraria).
- Llamada a herramientas (tool calling / function calling): en la puerta de herramientas interna acierta la herramienta correcta en 80/84 casos y la decisión correcta de no usar herramienta en 24/24.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a los pesos de visión heredados del base.
- Extracción de información clave de facturas húngaras (95,75 sobre 100 en la prueba interna de 50 × 3).
- Decodificación especulativa mediante el módulo MTP, que reutiliza el `lm_head` corregido.
- Escritura creativa y profesional en húngaro (cartas, resúmenes, reescritura, redacción libre).
- Capacidades multilingües limitadas a húngaro e inglés; el `lm_head` corregido evita la fuga de caracteres chinos en respuestas no chinas.

## Casos de uso

- Atención al cliente en húngaro: el modelo gestiona conversaciones multi-turno con llamada a herramientas para consultar pedidos o estados de cuenta, y la prueba interna de escenarios de chat de negocio sube de 12/19 (base) a 17/19. Es adecuado porque el ajuste mejora el registro formal húngaro y mantiene la fiabilidad de tool calling del base.
- Extracción de datos de facturas y documentos administrativos húngaros: con 95,75 de precisión en la prueba interna de facturas, puede integrarse en pipelines de digitalización contable para extraer importes, fechas y proveedores.
- Generación de borradores legales y administrativos en húngaro: la perplejidad en texto jurídico y de negocio baja de 0,890 a 0,680 bits por carácter, lo que se traduce en una redacción más fluida y con menos errores de concordancia (aunque persisten 23 errores de artículo `a`/`az` en 300 tareas).
- Asistente de redacción y reescritura para equipos de marketing o comunicación en húngaro: el modelo produce textos libres, resúmenes y reescrituras con una puntuación de 2,50 sobre 5 en la prueba ciega de escritura, frente a 2,00 del base.
- RAG sobre normativa húngara: cuando se le proporciona la sección legal relevante, el error baja al 0,4 % (thinking off) y 1,5 % (thinking on), lo que lo hace útil como generador de respuestas ancladas en documentos recuperados.
- Automatización de flujos con agentes: el soporte de tool calling y el módulo MTP permiten construir agentes multi-paso que consultan APIs internas, con la ventaja de que el `lm_head` corregido evita respuestas contaminadas con caracteres chinos en producción.
- Procesamiento de documentos con imagen: al conservar los pesos de visión del base, puede usarse para tareas image-text-to-text como descripción de capturas o extracción de texto de imágenes en contexto húngaro.

## Benchmarks y rendimiento

Resultados publicados en la model card (vLLM, FP8, una GB10, thinking on salvo indicación, temperatura 0,6, top_p 0,95, top_k 20):

| Metrica | Qwen4-35B-A3B-FP8 (base) | Este modelo | Qwen3.6-35B-A3B-FP8 |
|---|---|---|---|
| Bits por carácter, Wikipedia húngara (menor es mejor) | 1,044 | 0,846 | 0,801 |
| Bits por carácter, texto jurídico y de negocio húngaro | 0,890 | 0,680 | 0,706 |
| Bits por carácter, inglés | 0,704 | 0,662 | 0,655 |
| Respuestas con caracteres chinos, 24 tareas de escritura húngara | 3 | 0 | 0 |
| Respuestas con caracteres chinos, 300 tareas de escritura húngara | – | 0 | 1 |
| Respuestas con caracteres chinos, 3.088 respuestas legales y RAG | 175 (5,7 %) | 0 | – |
| Errores de artículo (`a`/`az`), 300 tareas de escritura húngara | – | 23 | 10 |
| Escenarios de chat de negocio, interno (19) | 12/19 | 17/19 | 15/19 |
| Puerta de herramientas, interno: herramienta correcta / sin herramienta correcto | 80/84, 23/24 | 80/84, 24/24 | – |
| Extracción de información clave, facturas húngaras, interno (50 × 3) | 93,75 | 95,75 | 96,0 |
| Prueba ciega de escritura húngara, 24 tareas, escala 1–5, un evaluador | 2,00 | 2,50 | 3,12–3,29 |
| … de las cuales respuestas con error de contenido | 23/24 | 17/24 | 15–16/24 |
| `hu-knowledge-hallucination`, leyes de control, libro cerrado, sin thinking: incorrectas | 55,3 % | 72,7 % | – |
| Igual, con thinking: incorrectas | 28,7 % | 18,0 % | – |
| Mismas preguntas legales con la sección relevante proporcionada: incorrectas, thinking off / on | 0,7 % / 1,9 % | 0,4 % / 1,5 % | – |

Comprobación de memorización antes del lanzamiento (1.293 sondas, prefijos de 64 tokens, generación greedy de 128 tokens):

| Grupo de sondas | Sondas | Tokens coincidentes de media, base → este modelo | Continuaciones con ≥ 50 tokens coincidentes | Coincidencia más larga, base / este modelo |
|---|---:|---|---:|---|
| Texto web en los datos de entrenamiento | 553 | 2,1 → 2,3 | 0 | 34 / 34 |
| Legislación en los datos de entrenamiento | 163 | 2,4 → 4,5 | 0 | 16 / 34 |
| Texto web fuera de los datos (control) | 577 | 2,7 → 2,7 | 0 | 49 / 49 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 60,5 GB en FP8; se necesita al menos esa cantidad más overhead de activaciones y KV cache. Para contexto largo conviene reservar 80 GB o más.
- GPU recomendadas: NVIDIA H100 (80 GB), A100 (80 GB) o GB10 (DGX Spark, usada por los autores para entrenar y evaluar). Una RTX 4090 (24 GB) no puede cargar el checkpoint FP8 completo sin offloading o cuantización adicional.
- Cabe en GPU de consumo solo con cuantizaciones más agresivas (por ejemplo, GGUF de 4 bits), no disponibles en el repo; el checkpoint distribuido en FP8 no cabe en 24 GB.
- Opciones de despliegue: vLLM (usado en las evaluaciones), transformers con safetensors, y el adaptador PEFT en `adapter/` para fusionar sobre el base con otra cuantización. No se documentan despliegues con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el módulo MTP habilita decodificación especulativa que puede reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| **Qwen4-35B-A3B-hu-FP8 (este)** | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, FP8 | Ajuste húngaro no oficial; mejor perplejidad en húngaro que el base |
| Qwen4-35B-A3B-FP8 (base) | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, FP8 | Modelo oficial de Qwen; peor húngaro (1,044 bits/carácter) y fuga de caracteres chinos |
| Qwen3.6-35B-A3B-FP8 | 35B nominales / 3B activos | no disponible | Apache 2.0 | Hugging Face, FP8 | Referencia de producción de los autores; mejor escritura húngara (3,12–3,29 vs 2,50) pero peor en texto jurídico (0,706 vs 0,680) y en chat de negocio (15/19 vs 17/19) |

## Limitaciones y advertencias

- Modelo no oficial: no es un lanzamiento de Qwen ni cuenta con su respaldo; el autor lo etiqueta como artefacto de investigación.
- Calidad de escritura húngara inferior a Qwen3.6-35B-A3B en la prueba ciega (2,50 frente a 3,12–3,29 sobre 5), con 17 de 24 respuestas con algún error de contenido.
- Errores gramaticales persistentes en húngaro: 23 errores de artículo `a`/`az` en 300 tareas, frente a 10 del modelo de referencia.
- Riesgo de alucinación jurídica: en libro cerrado y sin thinking el porcentaje de respuestas incorrectas sube al 72,7 % (frente al 55,3 % del base); solo con thinking baja al 18,0 %. No debe usarse para asesoramiento legal sin fuentes.
- Contaminación de datos: el texto completo de las ocho leyes húngaras usadas en la evaluación `hu-knowledge-hallucination` estaba en los datos de entrenamiento, por lo que los resultados en esa prueba no miden conocimiento legal real.
- Idiomas limitados a húngaro e inglés; no se documenta soporte para otras lenguas.
- Longitud de contexto no disponible en la información proporcionada; conviene verificarla antes de desplegar en producción con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de un modelo base de Qwen conviene revisar los términos del modelo original y la licencia del LoRA `lm_head` de LPFchan (también Apache 2.0).
- Los conjuntos de evaluación internos (chat, puerta de herramientas, facturas) no son publicables, por lo que no pueden reproducirse de forma independiente.
- El adaptador en `adapter/` no incluye la corrección del `lm_head`; usarlo sin esa corrección puede reintroducir caracteres chinos en respuestas no chinas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- LoRA multilingüe del `lm_head` (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Dataset abierto del subconjunto de entrenamiento: https://huggingface.co/datasets/k3dani/hu-qwen4-lora-open-subset
- Evaluación de alucinación legal: https://github.com/k3net/docai-evals/tree/master/evals/hu-knowledge-hallucination
- Paper referenciado (arXiv:2503.21500): https://arxiv.org/abs/2503.21500
