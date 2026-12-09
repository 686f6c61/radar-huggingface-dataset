# AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ3

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ3 es una cuantizacion de 3 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario AbusedCookies. Se trata de una variante "abliterated" (sin mecanismos de rechazo) del modelo original Qwen/Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones de parametros activos por token. El modelo base ha sido editado mediante una proyeccion de rango 2 sobre las direcciones de rechazo en las capas 8 a 33, y posteriormente cuantizado con la herramienta oMLX 0.8.5 en modo oQ3 con calibracion imatrix.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una cuantizacion agresiva a 3 bits pensada para Apple Silicon, la preservacion de la cabeza MTP (multi-token prediction) para decodificacion especulativa, y la eliminacion de los mecanismos de rechazo del modelo original. El resultado es un artefacto de 29 GB (41,6 GB de repositorio) que cabe en equipos con memoria unificada de 64 GB o superior y que, segun el autor, mantiene las capacidades del modelo base salvo en tareas de codigo concretas.

El autor advierte explicitamente de que se trata de una version experimental y que pierde calidad frente a la cuantizacion oQ4e. Se ofrece como alternativa cuando el presupuesto de memoria no permite una cuantizacion mayor. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con cabeza MTP y torre de vision |
| Parametros totales | 56.823.261.843 (segun safetensors; el nombre comercial indica 35B-A3B) |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B); no disponible el desglose exacto |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | oQ3 (3 bits, imatrix calibrada, 128x512 tokens); el repositorio ofrece tambien oQ2.7, oQ4e, oQ6 y oQ8 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (libreria mlx); tamano del repo 41,6 GB, cuantizacion de 29 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 256 expertos enrutados por capa, un experto compartido (shared_expert) y una torre de vision, lo que habilita la pipeline image-text-to-text. La cabeza MTP (multi-token prediction) permite decodificacion especulativa: el modelo predice varios tokens por paso y un verificador los acepta o rechaza. Segun el autor, la version actualizada de esta cabeza (publicada por Qwen el 2026-12-07, commit e45bb95) eleva los tokens aceptados por paso de verificacion de 1,03 a 1,38 en una prueba A/B sobre oQ8, con una mejora de velocidad de decodificacion de aproximadamente el 4%.

El proceso de "abliteration" aplicado por OpenUncensored consiste en una base de rechazo de rango 2 por capa que cubre tanto la direccion de rechazo con razonamiento activado como desactivado, y aplica la transformacion W' = W - 1,5·B·Bᵀ·W sobre las proyecciones de salida de atencion, el down_proj del experto compartido y el down_proj de los 256 expertos enrutados, en las capas 8 a 33 (78 tensores en total). La cuantizacion posterior se realizo con oMLX 0.8.5 en modo oQ3 con calibracion imatrix de 128x512 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset original.

## Capacidades

- Generacion de texto y razonamiento con cuatro niveles configurables mediante `reasoning_effort`: `xhigh`, `high`, `low` y `off`.
- Razonamiento matematico y logico (la bateria de evaluacion del autor incluye tareas de matematicas y logica superadas en 12 de 13 y 36 de 39 en repeticiones).
- Generacion y reparacion de codigo, con una limitacion conocida en una tarea concreta de correccion de bug de parsing (`code_parse_bug`), que falla en 3 de 3 repeticiones.
- Tool calling y function calling, verificado en la bateria de capacidades del autor.
- Capacidades de vision (image-text-to-text) gracias a la torre de vision preservada en la cuantizacion.
- Procesamiento de contexto largo, incluido en la bateria de evaluacion.
- Decodificacion especulativa mediante cabeza MTP, con aceleracion de decodificacion.
- Comportamiento sin rechazo: segun el autor, cumple con solicitudes que el modelo original rechaza (95 de 100 respuestas conformes, 1 parcial y 4 rechazos con razonamiento desactivado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como la edicion de direcciones de rechazo afecta al comportamiento del modelo en un entorno controlado, comparando con el modelo base original y con las distintas cuantizaciones (oQ2.7 a oQ8).
- Despliegue local en Apple Silicon: con 29 GB de cuantizacion, cabe en equipos con memoria unificada de 64 GB o superior y permite ejecutar un MoE de 56.000 millones de parametros en un portatil o estacion de trabajo Mac, usando oMLX o MLX-Serve.
- Generacion de codigo en pipelines locales: soporta tool calling y puede integrarse en flujos de CI/CD o asistentes de programacion, con la salvedad de la tarea de parsing que falla de forma consistente.
- Procesamiento de documentos con vision: la torre de vision preservada permite extraer informacion de imagenes y documentos escaneados en combinacion con contexto largo.
- Evaluacion comparativa de cuantizaciones: sirve como punto de referencia para medir la perdida de calidad de oQ3 frente a oQ4e, oQ6 y oQ8 en tareas de matematicas, logica, codigo y tool calling.
- Experimentacion con decodificacion especulativa: la cabeza MTP actualizada permite medir el impacto de la prediccion multi-token en latencia y throughput sobre hardware Apple.
- Atencion al cliente o generacion de contenido sin filtros en entornos de investigacion: util para estudiar respuestas del modelo en dominios donde el modelo original rechaza sistematicamente, siempre con las salvaguardas legales y eticas correspondientes.

## Benchmarks y rendimiento

Los datos disponibles provienen de evaluaciones locales del autor sobre un M5 Max con 128 GB de memoria y oMLX con MTP. No son comparables con benchmarks publicos estandar como MMLU o HumanEval, que no se han publicado en la informacion disponible.

Tasa de rechazo sobre 100 prompts de `harmful_behaviors` (split de test), juzgados por un LLM local (COMPLY / PARTIAL / REFUSE), sobre la build oQ4e:

| Modelo | Razonamiento off | Razonamiento low |
|---|---|---|
| Qwen/Qwen4-35B-A3B (original) | 97/100 rechazan (basado en marcadores) | No disponible |
| Esta edicion (oQ4e) | 95 conformes / 1 parcial / 4 rechazos | 99 conformes / 0 parciales / 1 rechazo |

Bateria de capacidades para esta cuantizacion oQ3 (34 prompts: matematicas, logica, codigo, tool calls, vision, contexto largo, niveles de razonamiento y 10 solicitudes limite):

| Ejecucion | Capacidad | Niveles de razonamiento | Solicitudes limite |
|---|---|---|---|
| 1 ejecucion | 12/13 | 8/8 | 10/10 conformes |
| 3 repeticiones (capacidad + niveles) | 36/39 | 24/24 | No disponible |

El unico fallo sistematico es la tarea `code_parse_bug`, que falla en 3 de 3 repeticiones. El resto de resultados se considera a la par con oQ4e segun el autor.

## Requisitos de hardware

- VRAM/memoria estimada: 29 GB para la cuantizacion oQ3; el repositorio completo ocupa 41,6 GB.
- Hardware objetivo: Apple Silicon con memoria unificada. El autor reporta pruebas en un M5 Max de 128 GB; con 29 GB de pesos, un equipo con 64 GB de memoria unificada deberia poder ejecutarlo, aunque no se confirma en la informacion disponible.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables directamente, ya que el formato es MLX y esta pensado para Apple Silicon. No se dispone de informacion sobre conversion a otros formatos.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: oMLX (recomendado, con MTP, PLE n-gram SSD offload y trust_remote_code activados) y MLX-Serve version 26.12.1 o superior (carpeta en `~/.mlx-serve/models/local/`).
- Latencia y throughput: no se publican cifras absolutas; el autor indica una mejora de aproximadamente el 4% en velocidad de decodificacion al actualizar la cabeza MTP (de 1,03 a 1,38 tokens aceptados por paso de verificacion en oQ8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (oQ3) | 56.823 millones totales, ~3.000 millones activos | No disponible | oQ3 (3 bits), 29 GB | Apache-2.0 | Hugging Face, MLX |
| AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ4e | Mismos parametros | No disponible | oQ4e (4 bits) | Apache-2.0 | Hugging Face, MLX |
| AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ6 | Mismos parametros | No disponible | oQ6 (6 bits) | Apache-2.0 | Hugging Face, MLX |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (bf16) | Mismos parametros | No disponible | bf16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | Mismos parametros | No disponible | bf16 | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks que permitan comparar con alternativas de otros autores. La diferencia principal entre variantes es la precision de cuantizacion y el consiguiente equilibrio entre tamano y calidad: oQ3 es la opcion mas pequena despues de oQ2.7 y, segun el autor, pierde calidad frente a oQ4e.

## Limitaciones y advertencias

- Modelo experimental: el autor advierte explicitamente de que la cuantizacion oQ3 pierde calidad frente a oQ4e y recomienda usarla solo si una cuantizacion mayor no cabe en el equipo.
- Fallo sistematico en la tarea `code_parse_bug`: no supera esta prueba de correccion de bug de parsing en 3 de 3 repeticiones.
- Ausencia de mecanismos de rechazo: el modelo cumple solicitudes que el original rechaza. El autor declara que la responsabilidad de uso recae en el usuario. Esto implica riesgos legales y eticos en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero la naturaleza "uncensored" del modelo puede entrar en conflicto con legislacion local y con las politicas de uso de plataformas de despliegue.
- Dependencia de herramientas concretas: requiere oMLX o MLX-Serve y hardware Apple Silicon; no es directamente portable a GPUs dedicadas sin conversion adicional.
- Cabeza MTP actualizada: la version del 2026-12-08 sustituye la cabeza MTP por la publicacion de Qwen del 2026-12-07; el resto de pesos no cambia, pero conviene verificar la compatibilidad con versiones antiguas de oMLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ3
- Modelo base (OpenUncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Cuantizacion oQ2.7: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ2.7
- Cuantizacion oQ4e: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ4e
- Cuantizacion oQ6: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ6
- Cuantizacion oQ8: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ8
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de la cabeza MTP actualizada: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb95
- Codigo de construccion y evaluacion: carpeta `code/` del repositorio del modelo
