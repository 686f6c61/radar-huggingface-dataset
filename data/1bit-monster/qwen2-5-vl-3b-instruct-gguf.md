# 1bit-MONSTER/Qwen2.5-VL-3B-Instruct-GGUF

## Resumen

Qwen2.5-VL-3B-Instruct-GGUF es la conversion a formato GGUF del modelo multimodal Qwen2.5-VL-3B-Instruct, publicado por el usuario 1bit-MONSTER el 17 de diciembre de 2026. El modelo original lo desarrolla Alibaba Cloud (Qwen) y combina un modelo de lenguaje de 3,085 millones de parametros con una torre de vision, capaz de procesar imagenes y texto de forma conjunta. Esta conversion se realizo directamente desde los safetensors originales para preservar la licencia Qwen Research del upstream.

La relevancia de esta ficha radica en que ofrece una version cuantizada y lista para ejecutar en entornos locales con llama.cpp, lo que permite desplegar un modelo vision-lenguaje de 3B en hardware consumer. El repositorio publica tres archivos: el modelo de lenguaje en BF16 (6,18 GB), una cuantizacion Q8_0 (3,29 GB) y la torre de vision en F16 (1,34 GB). El autor mide la fidelidad de la cuantizacion mediante divergencia KL frente al BF16 de referencia, lo que anade transparencia poco habitual en repositorios GGUF de terceros.

El modelo esta pensado para investigacion y evaluacion; su uso comercial requiere una licencia propia de Alibaba Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + torre de vision) |
| Parametros totales | 3.085.938.688 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, Q8_0 (publicados); Q6_K, Q5_K_M y Q4_K_M medidos pero no publicados |
| Idiomas soportados | no disponibles |
| Licencia | qwen-research (Qwen Research License Agreement; solo investigacion y evaluacion) |
| Formato de pesos | GGUF (safetensors upstream como origen) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo Qwen2.5-VL-3B-Instruct de Alibaba Cloud: un modelo de lenguaje de 3.085 millones de parametros acompanado de una torre de vision (mmproj) que procesa las imagenes y las integra en el espacio del modelo de lenguaje. La conversion realizada por 1bit-MONSTER emplea `convert_hf_to_gguf.py` de un fork de llama.cpp (commit `345dbad3c`), generando el modelo de lenguaje en BF16 y la torre de vision en F16 mediante la opcion `--mmproj --outtype f16`.

La cuantizacion a Q8_0 se obtiene con `llama-quantize` desde el BF16 del propio repositorio. El autor no proporciona detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO); esa informacion corresponde al modelo base y no se incluye en esta conversion. La innovacion tecnica destacable del repositorio es la metodologia de validacion de la cuantizacion: medicion de divergencia KL y porcentaje de coincidencia top-1 frente a las logits del BF16 de referencia sobre wikitext-2-raw (16 ventanas de 512 tokens, `-c 512 --chunks 16 -b 512 -ub 512`, CPU con `-ngl 0` y 4 hilos).

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta imagenes junto con texto como entrada.
- Comprension de imagenes: descripcion, extraccion de informacion y respuesta a preguntas sobre imagenes.
- Generacion de codigo y matematicas en modalidad texto (capacidades heredadas de Qwen2.5).
- Soporte conversacional multi-turno (etiqueta `conversational` en el Hub).
- Compatible con endpoints del Hub (etiqueta `endpoints_compatible`).
- Ejecucion local mediante llama.cpp en formato GGUF, con torre de vision separada (mmproj).
- Capacidades de tool calling / function calling: no disponibles en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades audio: no disponibles.

## Casos de uso

- Analisis de documentos escaneados en local: el modelo puede recibir imagenes de paginas y responder preguntas sobre su contenido, ejecutandose en hardware consumer gracias a los 3,29 GB del Q8_0.
- Asistencia en accesibilidad: descripcion automatica de imagenes y generacion de texto alternativo en aplicaciones locales sin dependencia de servicios en la nube.
- Prototipado de pipelines de vision-lenguaje: investigacion sobre comprension visual utilizando la torre mmproj en F16 y el modelo de lenguaje en Q8_0.
- Demos y evaluacion en entornos educativos: el modelo de 3B y la cuantizacion Q8_0 permiten ejecutar inferencia multimodal en portatiles y equipos sin GPU dedicada.
- Verificacion de cuantizacion: el repositorio incluye los hashes sha256 y el metodo de medicion (KLD y coincidencia top-1) para reproducir la evaluacion de fidelidad frente al BF16.
- Despliegue con llama-server: el autor documenta rendimiento en Strix Halo (Radeon 8060S, gfx1151) con 56,5 tok/s de decodificacion y 2.652-2.714 tok/s de prefill, un escenario realista para aplicaciones interactivas locales.
- Extraccion de informacion de capturas de pantalla o figuras tecnicas en pipelines de investigacion con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si documenta las metricas de fidelidad de cuantizacion y las mediciones de velocidad.

Fidelidad de cuantizacion (texto, frente al BF16 de referencia, logits `ref-c16.kld`, PPL 14,3992 ± 0,6546 sobre las ventanas):

| Archivo | Tamano | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| BF16 (referencia) | 6,18 GB | 0,0000 | 100,00 % |
| Q8_0 (publicado) | 3,29 GB | 0,0053 | 97,21 ± 0,26 % |
| Q6_K (medido, no publicado) | 2,54 GB | 0,0454 | 92,11 ± 0,42 % |
| Q5_K_M (medido, no publicado) | 2,22 GB | 0,0515 | 91,47 ± 0,44 % |
| Q4_K_M (medido, no publicado) | 1,93 GB | 0,0817 | 86,79 ± 0,53 % |

La torre de vision no esta cubierta por esta medicion, segun el autor.

Rendimiento en Strix Halo (Radeon 8060S, gfx1151), llama-server b1411, Q8_0 + mmproj F16, `-ngl 99`:

| Metrica | Q8_0 |
|---|---|
| Decodificacion | 56,5 tok/s |
| Prefill (prompt de 1120 tokens) | 2714 tok/s |
| Prefill (prompt de 2169 tokens) | 2652 tok/s |

## Requisitos de hardware

- VRAM para inferencia: Q8_0 requiere 3,29 GB para el modelo de lenguaje mas 1,34 GB de la torre de vision F16 (en total aproximadamente 4,6 GB de pesos, mas overhead de contexto).
- VRAM para inferencia: BF16 requiere 6,18 GB para el modelo de lenguaje mas 1,34 GB de la torre de vision (aproximadamente 7,5 GB de pesos).
- Caben en GPU consumer: el conjunto Q8_0 + mmproj F16 cabe en GPU consumer con 6-8 GB o mas de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 8 GB si se gestiona el overhead de contexto). El BF16 requiere al menos 8-12 GB.
- GPU recomendadas: Radeon 8060S (Strix Halo) con ROCm, segun la medicion del autor; otras GPU no estan documentadas en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (probado por el autor via llama-server); forks especificos del autor en GitHub (1bit-MONSTER/engine).
- Latencia y throughput: 56,5 tok/s de decodificacion y 2.652-2.714 tok/s de prefill en Strix Halo con Q8_0, segun mediciones del autor con `perf.py` (3 sesiones, mediana de medianas).

## Comparativa con modelos similares

No se documentos comparativas con modelos similares en la informacion proporcionada. Como referencia estructural, el propio repositorio compara sus variantes de cuantizacion entre si (Q8_0 frente a Q6_K, Q5_K_M y Q4_K_M) en la seccion de fidelidad, con los datos de la tabla anterior.

## Limitaciones y advertencias

- Licencia restrictiva: Qwen Research License Agreement, solo para investigacion y evaluacion; el uso comercial requiere licencia de Alibaba Cloud. No es un modelo Apache-2.0.
- Archivos modificados: todos los archivos GGUF son modificaciones de la version upstream de Alibaba Cloud; el autor exige conservar el archivo NOTICE.
- La medicion de fidelidad de cuantizacion solo cubre texto y no la torre de vision, segun el propio autor.
- No hay informacion publicada sobre sesgos, riesgos de alucinacion o limitaciones de idioma en esta conversion.
- Longitud de contexto e idiomas soportados no estan disponibles en la informacion proporcionada para esta ficha.
- Las cuantizaciones Q6_K, Q5_K_M y Q4_K_M no se publican; no se pueden emplear directamente.
- El modelo base tiene 3.085 millones de parametros; puede presentar limitaciones de razonamiento ante tareas complejas comparables a otros modelos de 3B.
- La ejecucion local con GGUF puede variar en rendimiento segun el backend (ROCm, CUDA, CPU) y la GPU utilizada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/Qwen2.5-VL-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Guia Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales del laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Codigo del motor (Apache-2.0): https://github.com/1bit-MONSTER/engine
