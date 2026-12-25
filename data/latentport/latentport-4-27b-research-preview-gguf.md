# latentport/latentport-4-27b-research-preview-GGUF

## Resumen

latentport-4-27b-research-preview-GGUF es un artefacto de investigacion publicado por latentport (Simon P. Villani) que implementa un puente de transferencia de estado entre dos modelos Qwen: un modelo fuente Qwen3.5-4B y un modelo destino Qwen3.8-27B. No es un modelo de lenguaje autonomo, sino un conjunto de pesos y manifiestos GGUF que permiten capturar el estado oculto (atencion, estado recurrente, convolucion y hidden state terminal) del modelo de 4B y traducirlo para inicializar el estado del modelo de 27B, evitando que el modelo grande procese el prompt completo.

El objetivo es reducir el time-to-first-token (TTFT) en prompts largos: el 4B lee todo el prompt, incluida la pregunta, y el 27B procesa cero tokens de prompt, arrancando directamente desde el estado transferido. En la evaluacion original con configuracion NF4/BF16 sobre RTX 5090 se reporta una mejora de TTFT de 1,67x de media y hasta 2,19x en prompts de ~16K tokens, ademas de una mejora de 18,75 puntos porcentuales en exito estricto de tarea frente al 4B nativo en la confirmacion B.

Es relevante ahora como prueba de concepto de optimizacion de inferencia cross-model, aunque se trata de un preview archivado con compatibilidad restringida a un runtime y hardware concretos, y no de un modelo listo para produccion. Los metadatos del Hub indican 644.583.547 parametros en los pesos y un tamano de repositorio de 24,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida compuesta (hybrid-composite): puente de transferencia de estado entre Qwen3.5-4B y Qwen3.8-27B; no es un modelo autonomo |
| Parametros totales | 644.583.547 (segun metadatos del Hub; corresponde a los artefactos de puente, no a un LLM completo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende de los modelos base Qwen3.5-4B y Qwen3.8-27B) |
| Tipos de cuantizacion | GGUF (preview); la evaluacion publicada uso NF4/BF16 |
| Idiomas soportados | ingles (segun la model card y los tags) |
| Licencia | Apache-2.0 (los modelos base y dependencias nativas mantienen sus licencias propias) |
| Formato de pesos | GGUF (artefactos nativos de puente); manifiestos y COMPOSITE_RESULTS.json |

## Arquitectura y entrenamiento

El artefacto implementa un mecanismo de transferencia de estado entre dos modelos de distinta escala de la familia Qwen. Segun la model card, el puente transfiere cuatro componentes: estado de atencion, estado recurrente, estado de convolucion y hidden state terminal. El modelo fuente (Qwen3.5-4B) procesa el prompt completo, incluida la pregunta, y el modelo destino (Qwen3.8-27B) no procesa ningun token de prompt, sino que parte del estado traducido. Esto sugiere que al menos uno de los modelos base emplea componentes recurrentes o convolucionales ademas de atencion, coherente con los tags recurrent-state y hybrid-composite.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO para el puente. La model card indica que el preview esta ligado a un par exacto de checkpoints y a un runtime concreto registrado en su manifiesto (Windows x64, Python 3.11, CUDA 13.0, NVIDIA RTX 5090) y que no debe inferirse compatibilidad con checkpoints arbitrarios ni con cargadores GGUF estandar. Los repositorios de artefactos no constituyen un modelo de lenguaje independiente.

## Capacidades

- Transferencia de estado cross-model entre Qwen3.5-4B y Qwen3.8-27B (atencion, estado recurrente, convolucion y hidden state terminal).
- Reduccion del time-to-first-token en prompts largos mediante prefill en el modelo pequeno y cero tokens de prompt en el modelo grande.
- Transferencia de kv-cache y estado recurrente entre modelos de distinta escala.
- Captura de estado y creacion de sesiones sobre el estado transferido mediante la API de latentport (ejemplo con `port.source.capture`, `port.bridge.translate` y `port.target.session`).
- Ejecucion de tareas de razonamiento y respuesta a preguntas sobre contexto transferido, segun la evaluacion publicada.
- Compatibilidad declarada con backend NF4 en la API actual del paquete latentport.
- No se declaran capacidades de tool calling, agentes, vision, audio ni modo thinking especifico para este preview; el ejemplo de la API usa `thinking=False` en el puente canonico actual.

## Casos de uso

- Evaluacion de optimizacion de TTFT en prompts largos: usar el 4B para prefill y el 27B para decodificacion permite medir reducciones de latencia en escenarios de ~2K a ~16K tokens, con speedups reportados de 1,65x a 2,19x sobre el 27B nativo en la configuracion evaluada.
- Investigacion sobre transferencia de estado entre modelos: el puente expone artefactos, manifiestos y `COMPOSITE_RESULTS.json` con huellas SHA-256, adecuado para reproducir experimentos de state transfer y comparar contra modelos nativos.
- Prototipado de asistentes con contexto largo en hardware consumer de gama alta: en una RTX 5090 con runtime fijado, el esquema reduce el coste de prefill del modelo de 27B en conversaciones con historial extenso.
- Benchmarking interno de pipelines de inferencia: sirve como referencia para comparar estrategias de prefill (modelo grande nativo frente a prefill en modelo pequeno con transferencia) en tareas de confirmacion independientes.
- Estudio de degradacion de calidad en tareas de razonamiento: la evaluacion publicada compara 4B nativo, compuesto y 27B nativo (26/64 y 23/64 frente a 9/64 y 11/64 del 4B y 29/64 del 27B), util para analizar el compromiso entre latencia y exactitud.
- Base para desarrollos sobre la API de latentport: el ejemplo de captura de estado, traduccion y sesion sobre el estado transferido permite integrar el patron en aplicaciones propias que usen el puente canonico actual.
- Analisis de coste memoria/latencia en entornos Windows con CUDA: el preview esta pensado para Windows x64, Python 3.11 y CUDA 13.0, por lo que sirve para validar despliegues en esa combinacion concreta.

## Benchmarks y rendimiento

Resultados de la evaluacion compuesta publicada (configuracion NF4/BF16, RTX 5090, runtime fijado; no son puntuaciones de leaderboards oficiales ni benchmarks de calidad del runtime GGUF):

| Tareas completadas | 4B nativo | LatentPort-4+27B | 27B nativo |
|---|---:|---:|---:|
| Panel A (64 tareas) | 9 / 64 | 26 / 64 | 29 / 64 |
| Confirmacion independiente B (64 tareas) | 11 / 64 | 23 / 64 | 29 / 64 |

En la confirmacion B, el compuesto mejora el exito estricto de tarea en 18,75 puntos porcentuales sobre el 4B nativo (intervalo pareado al 95%: +0,74 a +33,92 puntos). El 27B nativo siguio siendo superior en conjunto.

| Longitud de prompt | Mediana TTFT 27B nativo | Mediana TTFT compuesto | Speedup TTFT pareado (IC 95%) |
|---|---:|---:|---:|
| Corto | 0,603 s | 0,513 s | 1,06x (0,87-1,29) |
| ~2K | 2,148 s | 1,295 s | 1,65x (1,61-1,69) |
| ~8K | 8,871 s | 4,459 s | 2,01x (1,96-2,05) |
| ~16K | 24,663 s | 11,087 s | 2,19x (2,15-2,23) |

En las 32 peticiones, el speedup pareado de TTFT fue de 1,67x (IC 95%: 1,49-1,86). Ocho peticiones independientes por longitud y tres repeticiones pareadas por peticion; las ratios son estimaciones geometricas pareadas, no ratios de las medianas mostradas. El TTFT incluye prefill del fuente, traduccion de estado, instalacion y primer token emitido, y excluye la carga en frio. El primer token emitido puede ser un token de razonamiento o control, no texto de respuesta util.

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K y similares) en la informacion disponible, y la model card advierte explicitamente de que las puntuaciones NF4/BF16 no son puntuaciones de calidad GGUF.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 24,7 GB y la evaluacion se hizo con ambos modelos residentes (4B y 27B) mas el puente en configuracion NF4/BF16.
- GPU recomendada segun la model card: NVIDIA RTX 5090 (Blackwell) para el preview GGUF.
- Compatibilidad: Windows x64, Python 3.11, CUDA 13.0; el preview esta ligado a ese runtime y no se debe inferir compatibilidad con otros.
- Cabe en GPU consumer: si, en RTX 5090 segun la configuracion evaluada; no hay datos para otras GPUs consumer.
- Opciones de despliegue: paquete Python `latentport` (PyPI) con backend NF4 en la API actual; la model card advierte de que no se debe asumir compatibilidad con cargadores GGUF estandar (llama.cpp, Ollama, vLLM, TGI no estan documentados).
- Latencia: TTFT mediano del compuesto de 0,513 s (corto), 1,295 s (~2K), 4,459 s (~8K) y 11,087 s (~16K) en RTX 5090; speedup pareado global de 1,67x.
- Throughput de decodificacion: no disponible; la model card indica que los resultados no establecen respuestas completas mas rapidas ni mayor throughput de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LatentPort-4+27B (preview) | 644.583.547 en artefactos de puente; base 4B + 27B | no disponible | 23-26/64 en tareas de confirmacion; TTFT 1,67x mas rapido de media que 27B nativo | Apache-2.0 (base con licencias propias) | Hugging Face, GGUF preview |
| Qwen3.5-4B (nativo) | 4B | no disponible | 9/64 (Panel A) y 11/64 (Confirmacion B) | licencia del modelo base | como modelo base |
| Qwen3.8-27B (nativo) | 27B | no disponible | 29/64 en ambos paneles; TTFT mediano 24,663 s a ~16K | licencia del modelo base | como modelo base |
| Puente canonico LPBridge-Qwen3.5-4b-Qwen3.8-27b | no disponible | no disponible | no disponible (no evaluado en esta ficha) | Apache-2.0 | Hugging Face, recomendado para nuevos usos |

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: los repositorios contienen artefactos de puente y manifiestos, no un LLM independiente.
- Los resultados del preview aplican solo al checkpoint y configuracion evaluados; las puntuaciones NF4/BF16 no son puntuaciones de calidad GGUF ni describen el puente canonico actual.
- El TTFT en caliente excluye la carga en frio y no demuestra respuestas completas mas rapidas ni mayor throughput de decodificacion.
- El primer token emitido puede ser un token de razonamiento o control, no texto de respuesta util.
- La evaluacion de prosa fue mediante grading por IA con identidad ciega; las diferencias de plantilla y los juicios ambiguos limitan la generalizacion.
- Compatibilidad restringida al par exacto de checkpoints y al runtime del manifiesto (Windows x64, Python 3.11, CUDA 13.0, RTX 5090); no asumir compatibilidad con checkpoints arbitrarios ni cargadores GGUF estandar.
- El puente canonico actual es LPBridge-Qwen3.5-4b-Qwen3.8-27b; este preview esta archivado y no es el valor por defecto del paquete.
- Idioma declarado: solo ingles; no hay informacion sobre otros idiomas.
- Licencia Apache-2.0 para los pesos del puente, pero los modelos base y las dependencias nativas conservan sus licencias propias, que deben revisarse antes de uso comercial.
- Riesgo de alucinacion: no se han publicado tasas especificas para este preview; el 27B nativo siguio siendo superior en exito de tarea, lo que sugiere un compromiso calidad-latencia.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/latentport-4-27b-research-preview-GGUF
- Repositorio canonico LPBridge: https://huggingface.co/latentport/LPBridge-Qwen3.5-4b-Qwen3.8-27b
- GitHub: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Instalacion: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Resultados compuestos: COMPOSITE_RESULTS.json (en el repositorio de Hugging Face)
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Contacto: simon@latentport.com
