# jungseob/GLANCE-Qwen3-VL-8B

## Resumen

GLANCE-Qwen3-VL-8B es una cabeza de borrador (draft head) de 1,05 mil millones de parametros disenada para decodificacion especulativa sin perdida sobre el modelo objetivo congelado Qwen/Qwen3-VL-8B-Instruct. No es un modelo autonomo de generacion de texto: es un componente auxiliar que acelera la inferencia de un modelo vision-lenguaje (VLM) sin alterar su salida. Lo desarrolla Jungseob Lee y colaboradores (proyecto GLANCE), y se publica bajo licencia MIT.

El problema que resuelve es el coste de la decodificacion autoregresiva en modelos vision-lenguaje, donde el presupuesto de computo se reparte entre prefilling visual y generacion de tokens. GLANCE propone un esquema de block drafting en una sola pasada: una cabeza de difusion por bloques de cinco capas lee los estados ocultos fusionados de vision y lenguaje del modelo objetivo en las capas 1, 9, 17, 25 y 33, y en un unico paso de borrador rellena un bloque de 16 posiciones. Las marginales por posicion se convierten en un arbol de candidatos amplio que el modelo objetivo verifica en una sola pasada.

Su relevancia actual radica en que, a temperatura 0, la salida es identica token a token a la decodificacion greedy del modelo objetivo (verificado en 60 prompts auditados en fp32), por lo que es una optimizacion sin compromiso de calidad. En la tabla principal del paper, con un arbol de presupuesto 63, GLANCE alcanza longitudes de aceptacion de 3,09 a 5,12 tokens por pasada del objetivo, superando a EAGLE3-VL, EAGLE-2 y ViSpec con un solo paso de borrador por ronda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de difusion por bloques (block-diffusion draft head) de 5 capas; lee estados ocultos del objetivo en las capas 1, 9, 17, 25 y 33 |
| Parametros totales | 1.048.626.432 (1,05B), en bf16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del objetivo Qwen3-VL-8B-Instruct; no se especifica en la informacion) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; la model card menciona fp32 para la verificacion bit a bit) |
| Idiomas soportados | No disponibles |
| Licencia | MIT (el uso del modelo objetivo se rige por la licencia de Qwen3-VL) |
| Formato de pesos | safetensors (`model.safetensors`), configuracion en `config.json`, codigo en `dflash.py` (clase `DFlashDraftModel`) |
| Tamano del repo | 2,1 GB |
| Modelo base / objetivo | Qwen/Qwen3-VL-8B-Instruct (congelado) |
| Tamano de bloque | 16 posiciones por paso de borrador |
| Presupuesto de arbol | 63 (configuracion evaluada en el paper) |

## Arquitectura y entrenamiento

La cabeza sigue la arquitectura de draft head de difusion por bloques de DFlash (paper arXiv:2602.06036), que GLANCE cita explicitamente en lugar de reivindicar como propia. Consta de cinco capas que consumen los estados ocultos fusionados de vision y lenguaje del modelo objetivo en las capas 1, 9, 17, 25 y 33, y producen en una sola pasada de borrador un bloque de 16 posiciones. A partir de las marginales por posicion del bloque se construye un arbol de candidatos amplio, y una unica pasada del modelo objetivo verifica todas las rutas del arbol. El modelo objetivo no se modifica en ningun punto.

El entrenamiento se realizo durante una epoca con el modelo objetivo congelado. La model card indica que un entrenamiento mas largo anadiria aproximadamente un 3% a la longitud de aceptacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables en sentido estricto a una cabeza de borrador). La innovacion tecnica destacable es el enfoque de one-pass block drafting aplicado a VLM, que evita el coste de multiples pasos de borrador por ronda y convierte las marginales del bloque en un arbol de verificacion verificado por el objetivo.

## Capacidades

- Aceleracion de inferencia para Qwen3-VL-8B-Instruct mediante decodificacion especulativa sin perdida (salida greedy identica token a token a temperatura 0).
- Block drafting en una sola pasada: un paso de borrador rellena 16 posiciones, con arbol de candidatos de presupuesto 63 en la configuracion evaluada.
- Verificacion de multiples rutas del arbol en una sola pasada del modelo objetivo.
- Integracion con el ecosistema de inferencia: la model card reporta resultados dentro de SGLang 0.5.6 y compatibilidad con text-generation-inference y endpoints compatibles.
- Carga directa mediante `AutoModel.from_pretrained(..., trust_remote_code=True)` o mediante la libreria `glance` (`glance.load_block_head`).
- Soporte de entrada imagen-texto a traves del procesador del modelo objetivo (`pixel_values`, `image_grid_thw`).
- No es un modelo de generacion autonoma: no tiene capacidades propias de razonamiento, codigo, matematicas ni tool calling; todas ellas dependen del modelo objetivo Qwen3-VL-8B-Instruct.

## Casos de uso

- Servicio de inferencia VLM en produccion con requisitos de latencia estrictos: desplegar Qwen3-VL-8B-Instruct con la cabeza GLANCE en SGLang permite reducir el tiempo por token manteniendo exactamente la salida greedy, lo que facilita la adopcion sin revalidar calidad.
- Procesamiento masivo de documentos con OCR y preguntas sobre documentos (DocVQA): en esta tarea GLANCE alcanza 3,76 tokens aceptados por pasada del objetivo, frente a 2,46-2,56 de los borradores comparados, lo que se traduce en mayor throughput en pipelines de digitalizacion.
- Analisis de graficos e informes financieros (ChartQA): es la tarea con mayor ganancia, con 5,12 tokens aceptados por pasada y hasta 3,05x la velocidad de la decodificacion autoregresiva en una RTX A6000, adecuado para extraccion de datos de graficos a escala.
- Respuestas a preguntas sobre imagenes naturales (TextVQA) e infografias (InfoVQA): con 3,46 y 3,75 tokens aceptados respectivamente, encaja en asistentes visuales interactivos donde la latencia percibida es critica.
- Generacion de descripciones (captioning) por lotes: con 3,09 tokens aceptados por pasada, es util en catalogacion automatica de imagenes donde se generan descripciones largas para miles de elementos.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio y la cabeza sirven como referencia reproducible para investigar block drafting en VLM, con arbol de presupuesto configurable (`budget=63`) y estadisticas de aceptacion (`stats.tau`).
- Despliegue en hardware de gama profesional unica: la model card reporta ejecucion en una sola RTX A6000 dentro de SGLang 0.5.6, lo que permite acelerar VLM en estaciones de trabajo sin clústeres multi-GPU.

## Benchmarks y rendimiento

Longitud de aceptacion (tokens confirmados por pasada del objetivo) sobre Qwen3-VL-8B con arbol de presupuesto 63, frente a cabezas de borrador publicadas. Datos de la tabla principal del paper:

| Borrador (pasos de borrador por ronda) | Parametros | Caption | TextVQA | InfoVQA | DocVQA | ChartQA | Sin perdida |
|---|---|---|---|---|---|---|---|
| EAGLE3-VL (5) | 0,40B | 2,13 | 2,66 | 2,48 | 2,56 | 2,92 | exacta |
| EAGLE-2, base ViSpec (3) | 0,23B | 2,41 | 2,45 | 2,38 | 2,54 | 2,89 | exacta, auditada |
| ViSpec, receta oficial (3) | 0,31B | 2,45 | 2,43 | 2,45 | 2,46 | 2,95 | exacta, auditada |
| GLANCE (1) | 1,05B | 3,09 | 3,46 | 3,75 | 3,76 | 5,12 | exacta, auditada |

Resultados adicionales reportados en la model card:

| Metrica | Valor |
|---|---|
| Aceleracion frente a EAGLE3-VL (SGLang 0.5.6, RTX A6000, presupuesto de verificacion de 32 tokens) | 10,6% a 11,0% mas rapido en las tres tareas de menor entropia |
| Aceleracion frente a decodificacion autoregresiva en ChartQA | 3,05x |
| Equivalencia bit a bit en fp32 frente a decodificacion greedy | Identica en los 60 prompts auditados |

## Requisitos de hardware

- VRAM estimada para la cabeza: 1,05B parametros en bf16, aproximadamente 2,1 GB solo para los pesos de la cabeza (el tamano del repo es de 2,1 GB). A esto hay que sumar la memoria del modelo objetivo Qwen3-VL-8B-Instruct, que no se detalla en la informacion disponible.
- GPU recomendadas: la model card reporta ejecucion en una unica RTX A6000 (48 GB) dentro de SGLang 0.5.6. No se especifican otras GPU en la informacion disponible.
- Cabe en GPU de consumo: no disponible; la informacion solo documenta la RTX A6000.
- Opciones de despliegue: SGLang 0.5.6 (con resultados medidos), text-generation-inference (etiqueta del Hub), endpoints compatibles, y carga directa con transformers mediante `trust_remote_code=True` o la libreria `glance` (`pip install "glance-vlm[decode]"`).
- Latencia y throughput: 10,6% a 11,0% mas rapido que EAGLE3-VL en las tres tareas de menor entropia y 3,05x la velocidad de la decodificacion autoregresiva en ChartQA, medido en una RTX A6000 con SGLang 0.5.6 y presupuesto de verificacion de 32 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos de borrador por ronda | Aceptacion media (Caption/TextVQA/InfoVQA/DocVQA/ChartQA) | Sin perdida | Licencia |
|---|---|---|---|---|---|
| GLANCE-Qwen3-VL-8B | 1,05B | 1 | 3,09 / 3,46 / 3,75 / 3,76 / 5,12 | Exacta, auditada | MIT |
| EAGLE3-VL | 0,40B | 5 | 2,13 / 2,66 / 2,48 / 2,56 / 2,92 | Exacta | No disponible |
| EAGLE-2 (base ViSpec) | 0,23B | 3 | 2,41 / 2,45 / 2,38 / 2,54 / 2,89 | Exacta, auditada | No disponible |
| ViSpec (receta oficial) | 0,31B | 3 | 2,45 / 2,43 / 2,45 / 2,46 / 2,95 | Exacta, auditada | No disponible |

GLANCE es la cabeza con mayor numero de parametros de la comparativa (1,05B frente a 0,23B-0,40B), pero consigue la mayor longitud de aceptacion en las cinco tareas con un solo paso de borrador por ronda. La contrapartida es un mayor coste de memoria de la cabeza y un coste por paso de borrador superior, compensado por la reduccion de pasos por ronda.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen/Qwen3-VL-8B-Instruct como modelo objetivo congelado; no puede usarse para generacion independiente.
- La garantia de salida identica token a token se establece a temperatura 0 (greedy); el comportamiento a temperatura mayor no se detalla en la informacion disponible.
- La verificacion bit a bit se reporta en fp32 sobre 60 prompts auditados; no se detallan resultados en bf16 ni en otras precisiones.
- El entrenamiento se realizo durante una sola epoca; la model card indica que un entrenamiento mas largo anadiria aproximadamente un 3% a la longitud de aceptacion, por lo que el rendimiento reportado no es el techo del enfoque.
- La aceleracion frente a EAGLE3-VL se reporta solo en las tres tareas de menor entropia (10,6%-11,0%); no se detalla el comportamiento en las tareas de mayor entropia.
- Los datos de rendimiento se midieron en una unica configuracion (SGLang 0.5.6, una RTX A6000, presupuesto de verificacion de 32 tokens); no hay datos de escalado a otros entornos.
- La licencia MIT cubre la cabeza, pero el uso del modelo objetivo se rige por la licencia de Qwen3-VL, que debe revisarse por separado para uso comercial.
- El codigo de la cabeza (`dflash.py`) procede del proyecto DFlash (MIT) y la carga directa con `AutoModel.from_pretrained` requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion propios de la cabeza; estas caracteristicas dependen del modelo objetivo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungseob/GLANCE-Qwen3-VL-8B
- Paper: https://arxiv.org/abs/2609.00355
- Paper de DFlash: https://arxiv.org/abs/2602.06036
- Codigo: https://github.com/js-lee-AI/GLANCE
- Pagina del proyecto: https://js-lee-ai.github.io/GLANCE/
- Cabeza para Qwen2.5-VL-7B-Instruct: https://huggingface.co/jungseob/GLANCE-Qwen2.5-VL-7B
- Proyecto DFlash: https://z-lab.ai/projects/dflash/
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
