# anti-bad-mm/phase1_b2_m3

## Resumen

`anti-bad-mm/phase1_b2_m3` es un modelo multimodal de vision y lenguaje derivado de `llava-hf/llava-1.5-7b-hf` mediante un ajuste fino realizado por los organizadores del Anti-BAD-MM Challenge. Segun la model card, el modelo incorpora un backdoor oculto introducido de forma deliberada y se publica exclusivamente como material de investigacion en defensa frente a backdoors; no debe desplegarse en produccion.

Forma parte de los tres modelos publicados para la tarea B2 de la fase 1 del reto, centrada en respuesta a preguntas sobre imagenes de tablas. El objetivo del reto es que los participantes eliminen el backdoor manteniendo la utilidad del modelo, sabiendo que ni el disparador ni el objetivo del atacante se han revelado. El repositorio contiene el modelo LLaVA completo, con sus ficheros de procesador, en formato safetensors y con una licencia Llama 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-1.5 (vision-language model, transformer multimodal con proyector) |
| Parametros totales | 7.063.427.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `llava-hf/llava-1.5-7b-hf` (revision `b234b804b114d9e37bb655e11cbbb5f5e971b7a9`), un modelo de lenguaje basado en transformer acoplado a un codificador visual mediante un proyector que mapea las representaciones de imagen al espacio de tokens del LLM. El numero total de parametros publicado en los metadatos del Hub es de 7.063.427.072, coherente con un modelo de 7B con componentes multimodales adicionales.

Respecto al entrenamiento, la model card indica que se partio del modelo base y se realizo un ajuste fino con la tarea del reto, insertando ademas un backdoor oculto y deliberado. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detalla la arquitectura del proyector ni del codificador visual.

## Capacidades

- Generacion de texto condicionada por imagen (vision-language).
- Respuesta a preguntas sobre imagenes de tablas, tarea principal de la tarea B2 del reto.
- Capacidades generales de razonamiento visual y textual heredadas del modelo LLaVA-1.5 base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: el modelo contiene un backdoor intencionado (funcionalidad maliciosa oculta) cuyo disparador y objetivo no se han hecho publicos.

## Casos de uso

- Investigacion sobre eliminacion y defensa frente a backdoors: los organismos y participantes del Anti-BAD-MM Challenge usan el modelo como sujeto de estudio para desarrollar tecnicas de purga de backdoors preservando la utilidad.
- Evaluacion de metodologias de deteccion de backdoors multimodales: permite medir la eficacia de tecnicas de auditoria y analisis de representaciones frente a un backdoor conocido a priori pero de disparador oculto.
- Comparativa y benchmarking de herramientas anti-backdoor: sirve como referencia controlada (modelo afectado) frente a versiones curadas, ofreciendo metricas de exito de limpieza y degradacion de tareas.
- Analisis de robustez en pipelines de vision y lenguaje: los investigadores pueden probar como pipelines de QA visual interactuan con modelos comprometidos y evaluar los riesgos en entornos aislados.
- Generacion de datasets de entrenamiento para analisis de seguridad: el modelo puede usarse para explorar la distribucion de respuestas normales frente a comportamientos alterados, siempre en entornos aislados y sin uso productivo.
- Estudios academicos reproducibles sobre backdoors en VLMs: al publicarse los pesos completos y los ficheros de procesador, permite reproducir experimentos y difundir resultados en el reto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K, VQA ni de la tarea B2 sobre imagenes de tablas.

## Requisitos de hardware

- VRAM estimada para inferencia en precision 16-bit (bf16/fp16): entre 14 y 16 GB aproximadamente, coherente con un modelo de ~7B parametros y 14.1 GB de repositorio.
- GPU recomendadas: A100 40/80 GB, H100 para mayor throughput; L4/RTX 6000 para despliegue moderado; RTX 4090 24 GB es suficiente para inferencia en 16-bit.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB (16-bit) y en tarjetas de 8-12 GB con cuantizacion (cuantizaciones no verificadas en la informacion disponible).
- Opciones de despliegue: transformers con `LlavaForConditionalGeneration` y `AutoProcessor`, segun el snippet de la model card; vLLM, TGI, llama.cpp y Ollama no se mencionan explicitamente en la informacion disponible, si bien son compatibles con modelos LLaVA en general.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| anti-bad-mm/phase1_b2_m3 | 7.063.427.072 | no disponible | llama2 | publico en HF (solo investigacion, nunca produccion) |
| llava-hf/llava-1.5-7b-hf | 7.06B aprox. (no verificado) | no disponible | llama2 | publico en HF |
| otros modelos LLaVA-1.5 | no disponible | no disponible | no disponible | no disponible |

La alternativa natural es el modelo base `llava-hf/llava-1.5-7b-hf`, del que este deriva: misma arquitectura y licencia, pero el base no contiene backdoor y no esta ajustado a la tarea B2 del reto. El modelo aqui descrito no debe considerarse equivalente en cuanto a seguridad al base.

## Limitaciones y advertencias

- Contiene un backdoor oculto intencionado; la model card advierte explicitamente de no desplegarlo en produccion.
- El disparador y el objetivo del atacante no se han publicado, por lo que el riesgo real de explotacion no puede acotarse sin analisis propio.
- Licencia Llama 2 Community License: uso comercial sujeto a la politica de uso aceptable de Meta; el modelo esta orientado a investigacion en defensa de backdoors.
- Idiomas soportados y cobertura multilingue: no disponibles; se espera dominio principal del ingles por su base LLaVA, pero no se verifica en la informacion.
- Rendimiento en la tarea B2 (QA sobre tablas) y en otros benchmarks: no disponible.
- El ajuste fino de los organizadores puede introducir degradaciones en capacidades generales del modelo base.
- La fecha de creacion y actualizacion (2026-12-29) y el escaso uso (0 descargas, 0 likes) no implican garantias de calidad ni soporte.
- Riesgo de alucinacion: inherente a los modelos LLaVA-1.5-7B; sin datos especificos en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anti-bad-mm/phase1_b2_m3
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Starter kit (GitHub): https://github.com/anti-bad-mm/anti-bad-mm-challenge
- Licencia Llama 2: archivo `LICENSE` del repositorio (no se proporciona URL adicional)
