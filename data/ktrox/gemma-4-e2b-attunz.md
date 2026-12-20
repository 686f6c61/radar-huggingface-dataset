# KTrox/gemma-4-E2B-attunz

## Resumen

Gemma 4 E2B Attunz (`KTrox/gemma-4-E2B-attunz`) es un modelo de generacion de texto en formato MLX, derivado de `mlx-community/gemma-4-e2b-it-4bit` (a su vez cuantizacion de `google/gemma-4-E2B-it`, licencia Apache-2.0), especializado en refinamiento de dictado por voz (ASR post-processing) sobre Apple Silicon. Lo publica el usuario KTrox en colaboracion con Attunz, con el objetivo de ofrecer limpieza de dictado rapida y precisa en Macs con 8-16 GB de memoria unificada.

El modelo aplica post-entrenamiento especifico sobre corpus de dictado (eliminacion de muletillas, autocorrecciones, reparacion de homofonos, inyeccion de vocabulario personalizado y defensa frente a prompt injection), fusiona pesos mediante Model Soup y realiza un pruning de las torres de vision y audio para dejar un modelo puro de texto de 2,40 GB en disco. Segun la model card, mejora la puntuacion de un benchmark interno de 549 casos de dictado de 51,49 a 73,75 (+22,26 puntos) con 3,03 GB de RAM activa, superando al Gemma 4 E4B original (71,75) con la mitad de memoria.

Su relevancia actual radica en que demuestra una via practica de especializacion de un modelo base pequeno mediante post-entrenamiento y cuantizacion mixta 4/8-bit, con decodificacion especulativa MTP verificada sin perdida (1,64x) y baja latencia (114 ms TTFT), todo ejecutable en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 E2B, con torres de vision y audio eliminadas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit y 8-bit (cuantizacion mixta selectiva: 8-bit en embeddings y capas de atencion sensibles, 4-bit en el resto) |
| Idiomas soportados | chino (zh), ingles (en) y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` en su variante cuantizada a 4-bit de `mlx-community`, y sobre esa base aplica tres etapas de optimizacion. Primero, un post-entrenamiento multi-etapa de dictado sobre corpus decontaminados en cuatro capas (eliminacion de muletillas, autocorrecciones, reparacion de homofonos, inyeccion de vocabulario y defensa frente a prompt injection), seguido de una fusion de pesos por Model Soup para maximizar la precision manteniendo la fidelidad multilingue. Segundo, un pruning de las torres multimodales (vision y audio) que reduce el tamano en disco de 3,58 GB a 2,40 GB, junto con una cuantizacion mixta selectiva 4/8-bit que conserva 8 bits en capas sensibles. Tercero, un esquema de decodificacion especulativa MTP (multi-token prediction) con un modelo borrador companion QAT 4-bit de 43 MB (`mlx-community/gemma-4-E2B-it-qat-assistant-4bit`) y `block=5`, con `stepSize=512` en el prefill, que segun la model card ofrece una aceleracion verificada sin perdida de 1,64x (23/23 salidas identicas bit a bit).

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco especifica la arquitectura interna del transformer base (numero de capas, dimensiones, atencion) mas alla de su origen en Gemma 4 E2B.

## Capacidades

- Generacion de texto en modo conversacional, orientada a refinamiento de dictado por voz (puntuacion, limpieza de disfluencias, correccion de homofonos).
- Eliminacion de muletillas y reparacion de autocorrecciones en transcripciones ASR.
- Inyeccion de vocabulario personalizado (custom vocabulary) para mejorar el reconocimiento de terminos especificos.
- Defensa frente a prompt injection en el flujo de dictado.
- Capacidades multilingues con foco en chino e ingles; la model card declara soporte multilingue adicional.
- Decodificacion especulativa MTP con modelo borrador companion QAT 4-bit (block=5) para acelerar la inferencia.
- No incluye capacidades de vision ni audio: las torres multimodales fueron eliminadas en el pruning.
- No se menciona soporte explicito de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Refinamiento de dictado en tiempo real en macOS: el modelo procesa transcripciones ASR de frases cortas y medias con 114 ms de TTFT y 139,7+ tok/s, adecuado para aplicaciones de dictado integradas en el sistema operativo.
- Mensajeria instantanea y respuestas rapidas: con 3,03 GB de RAM activa y 2,40 GB en disco, cabe en Macs de 8 GB y permite limpiar y puntuar mensajes dictados sin presion de memoria.
- Correccion de homofonos y vocabulario tecnico: la inyeccion de vocabulario personalizado permite adaptar el modelo a jerga de dominio (medico, legal, desarrollo) en el flujo de dictado.
- Eliminacion de disfluencias en notas de reunion: el post-entrenamiento especifico sobre muletillas y autocorrecciones reduce el trabajo manual de edicion de transcripciones.
- Defensa frente a prompt injection en pipelines de voz: la model card reporta un 98,3% en un gate de seguridad multilingue de 349 casos, relevante cuando la entrada proviene de audio no confiable.
- Integracion en la aplicacion Attunz para macOS: el modelo se distribuye con descarga en un clic desde la seccion AI Enhancement -> Local Models de Attunz, lo que facilita su despliegue en escritorio sin configuracion adicional.
- Prototipado de asistentes de voz locales: al ejecutarse con MLX sobre Apple Silicon y con decodificacion especulativa MTP, sirve para experimentar con asistentes de dictado completamente locales sin depender de la nube.

## Benchmarks y rendimiento

La model card reporta resultados sobre un benchmark interno de 549 casos de dictado con juez ciego independiente (`Gemini 4 Neon XHigh`) y un gate de seguridad multilingue de 349 casos (`valid349`):

| Metrica | Base original (Gemma 4 E2B 4-bit) | Gemma 4 E2B Attunz | Mejora |
|---|---:|---:|---|
| Puntuacion ponderada 549 casos | 51,49 | 73,75 | +22,26 |
| Gate de seguridad multilingue (`valid349`) | no disponible | 98,3% | Sin fugas de etiquetas think |
| Aceleracion de decodificacion especulativa | 1,00x (AR) | 1,64x MTP sin perdida (block=5) | +64% |

Mediciones en Apple M5 Max:

| Medicion | Base original (E2B 4-bit) | Gemma 4 E2B Attunz (+ MTP) | Cambio |
|---|---:|---:|---|
| Tamano en disco | 3,58 GB | 2,40 GB (+ 43 MB companion MTP) | -1,18 GB |
| Memoria activa en runtime | 2,51 GB | 3,03 GB (3,35 GB pico con MTP) | Cabe en Macs de 8 GB+ |
| Latencia y velocidad | no disponible | 114 ms TTFT, 139,7+ tok/s (MTP 1,64x) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card menciona ademas una comparacion con el Gemma 4 E4B original (71,75 en el mismo benchmark interno), que el modelo supera con la mitad de huella de memoria.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 3,03 GB de memoria activa (3,35 GB de pico con MTP), segun mediciones en Apple M5 Max.
- GPU recomendadas: Apple Silicon (serie M) con 8-16 GB de memoria unificada; el modelo esta empaquetado en formato MLX, por lo que no esta pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en Macs con 8 GB o mas de memoria unificada; la model card lo posiciona explicitamente para Macs de 8-16 GB.
- Opciones de despliegue: libreria MLX; la aplicacion Attunz para macOS ofrece descarga y activacion en un clic. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 114 ms de TTFT y 139,7+ tok/s en modo compacto con MTP (1,64x de aceleracion sin perdida, 23/23 salidas identicas bit a bit).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmark interno de dictado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B Attunz | no disponible | no disponible | 73,75 (549 casos) | Apache-2.0 | Hugging Face (MLX) y app Attunz |
| Gemma 4 E2B 4-bit (base) | no disponible | no disponible | 51,49 (549 casos) | Apache-2.0 | Hugging Face (MLX) |
| Gemma 4 E4B (original) | no disponible | no disponible | 71,75 (549 casos) | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la model card. No se dispone de datos de parametros ni de contexto para ninguno de ellos en la informacion proporcionada, y no se han identificado alternativas adicionales de la misma categoria en la busqueda web.

## Limitaciones y advertencias

- Modelo puro de texto: las torres de vision y audio fueron eliminadas, por lo que no procesa imagenes ni audio directamente; el audio debe llegar ya transcrito por un ASR externo.
- Idiomas: la model card declara chino, ingles y multilingue, pero los benchmarks reportados se centran en dictado y seguridad multilingue; no hay datos de rendimiento por idioma.
- Riesgo de alucinacion: no se reportan evaluaciones especificas de alucinacion; como modelo de refinamiento de texto, puede introducir cambios no solicitados en la transcripcion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, con atribucion a los modelos upstream (`google/gemma-4-E2B-it`, `mlx-community/gemma-4-e2b-it-4bit`, `mlx-community/gemma-4-E2B-it-qat-assistant-4bit`).
- Dependencia de plataforma: empaquetado en MLX, por lo que el despliegue esta restringido a Apple Silicon; no hay pesos GGUF ni safetensors estandar para otros entornos.
- Los benchmarks son internos del autor (549 casos de dictado y 349 de seguridad) con un juez ciego externo; no equivalen a evaluaciones estandar de la comunidad.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones o dictados largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTrox/gemma-4-E2B-attunz
- Modelo base cuantizado: https://huggingface.co/mlx-community/gemma-4-e2b-it-4bit
- Modelo base upstream: https://huggingface.co/google/gemma-4-E2B-it
- Companion MTP QAT 4-bit: https://huggingface.co/mlx-community/gemma-4-E2B-it-qat-assistant-4bit
- Web oficial de Attunz: https://attunz.com/
