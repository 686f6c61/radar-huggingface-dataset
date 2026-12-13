# labos-halo/gemma-4-26b-a4b-lab-os-merged

## Resumen

Lab OS nominee es un ajuste fino mediante LoRA del modelo `google/gemma-4-26B-A4B-it`, publicado por el usuario `labos-halo` como checkpoint fusionado en BF16. El modelo está especializado en tareas de simulación de control de instrumentación científica (HPLC, PPMS, potenciostatos, CSTR y comprobaciones de pantalla), dentro del contexto de la competición White Circle Halo Competition (track Lab OS, ft-gemma). Todos los datos, instrumentos y repeticiones son simulados; no se utilizó hardware real en su desarrollo.

El modelo parte de la arquitectura Gemma 4 de Google, con 25.805.936.206 parámetros totales según los pesos en safetensors. El ajuste se realizó con supervisión sobre un conjunto pequeño de 602 filas distintas distribuidas en 700 slots, combinando datos nuevos de potenciostato y PPMS generados por solucionadores deterministas con repeticiones de un bundle anterior. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

Su relevancia es acotada: se trata de un artefacto de competición, no de un modelo de propósito general. El autor reporta una puntuación media de 0,685207 en la ruta del juez frente a 0,016430 del modelo base en las mismas ejecuciones, una mejora emparejada de +0,668777. No obstante, el propio autor advierte que se trata de resultados simulados ejecutados por el equipo, no de una puntuación oficial del juez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), ajuste fino LoRA fusionado; detalles de atención y capas no disponibles |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible (la nomenclatura A4B del modelo base sugiere arquitectura MoE con ~4B activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado está en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado); adaptador LoRA publicado por separado |
| Modelo base | google/gemma-4-26B-A4B-it (revisión 4d7ae4984b7db7de8f8457170b3f1a419ee76d52) |
| Tamaño del repositorio | 361,3 GB |
| Librería | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del Gemma 4 de 26B del que no se detallan en la información proporcionada los pormenores de la arquitectura interna (tipo de atención, número de capas, configuración MoE). El ajuste se realizó mediante LoRA con enmascaramiento de completado (completion-only), con una tasa de aprendizaje de 4e-6 y 50 actualizaciones programadas, de las cuales el checkpoint publicado corresponde a la actualización 10 (save u10). La inicialización partió del adaptador del nominee anterior (`a3ba75011e82-u50`).

El conjunto de entrenamiento consta de 602 filas distintas en 700 slots: 345 filas nuevas (207 de Potenciostato y 138 de PPMS) generadas a partir de chunks de solucionador determinista, más 257 filas de repetición del bundle anterior `full507`. El adaptador nativo ocupa 974.643.200 bytes. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés.
- Control de instrumentación simulada: HPLC, PPMS, potenciostato, CSTR y comprobaciones de pantalla (ScreenCheck).
- Uso de herramientas (tool-use) para interactuar con entornos simulados de laboratorio.
- Razonamiento multi-paso orientado a la resolución de tareas de simulación científica.
- Capacidad de seguir instrucciones específicas de dominio tras el ajuste LoRA.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso

- Simulación de protocolos de cromatografía líquida (HPLC): el modelo puede generar secuencias de comandos para instrumentos simulados, aprovechando los datos de entrenamiento específicos de este dominio (puntuación de suite 0,892113).
- Control de potenciostatos en entornos simulados: útil para experimentos electroquímicos reproducibles donde se necesita generar instrucciones de configuración y lectura de datos (puntuación 0,668376).
- Automatización de reactores CSTR simulados: el modelo puede gestionar la lógica de control de un reactor continuo de tanque agitado en simulación (puntuación 0,848092).
- Verificación de pantallas de instrumentación (ScreenCheck): idóneo para tareas de validación de interfaces o lecturas de pantalla simuladas (puntuación 0,916667).
- Investigación en agentes de laboratorio: sirve como banco de pruebas para estudiar cómo un LLM ajustado aborda tareas de instrumentación con tool-use, aunque con rendimiento limitado en PPMS (0,472384) y Manual2Driver (0,313611).
- Reproducción de experimentos de la competición Halo: investigadores que quieran replicar o comparar resultados del track ft-gemma pueden desplegar este checkpoint con la revisión fijada del modelo base.

## Benchmarks y rendimiento

Los datos provienen de ejecuciones del propio equipo sobre la ruta del juez, con tres semillas por ejecución. No son puntuaciones oficiales del juez.

| Suite | Stock (media de 2) | Nominee run 1 | Nominee run 2 | Nominee (media) |
|---|---:|---:|---:|---:|
| HPLC | 0,098581 | 0,897179 | 0,887048 | 0,892113 |
| PPMS | 0 | 0,483861 | 0,460906 | 0,472384 |
| Potentiostat | 0 | 0,668120 | 0,668632 | 0,668376 |
| CSTR | 0 | 0,847319 | 0,848865 | 0,848092 |
| Manual2Driver | 0 | 0,272236 | 0,354987 | 0,313611 |
| ScreenCheck | 0 | 0,916667 | 0,916667 | 0,916667 |
| Media ponderada igual | 0,016430 | 0,680897 | 0,689517 | 0,685207 |

| Ejecución | Stock | Nominee | Diferencia |
|---|---:|---:|---:|
| 1 | 0,019755 | 0,680897 | 0,661142 |
| 2 (relanzamiento) | 0,013105 | 0,689517 | 0,676412 |
| Media | 0,016430 | 0,685207 | 0,668777 |

El nominee anterior (`prod-a3ba75011e82-u50`) obtuvo 0,682062 en tres ejecuciones, con una diferencia emparejada media de 0,663527. Las diferencias entre ambos nominees (≈0,0031 en media ajustada y ≈0,0053 en margen emparejado) están dentro del solapamiento de rangos, por lo que no se distinguen estadísticamente. No se publican resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52 GB solo para pesos (25,8B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 60-80 GB.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para BF16. Para cuantización a 8 bits podría caber en una A100 40GB o dos RTX 4090; a 4 bits, potencialmente en una RTX 4090 (24 GB), aunque no se confirman cuantizaciones publicadas.
- No se dispone de archivos GGUF en el repositorio; el despliegue con llama.cpp u Ollama requeriría conversión manual.
- Opciones de despliegue: transformers (librería declarada), potencialmente vLLM o TGI tras verificar compatibilidad con la arquitectura Gemma 4.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| labos-halo/gemma-4-26b-a4b-lab-os-merged | 25,8B | no disponible | Apache 2.0 | Control de instrumentación simulado |
| google/gemma-4-26B-A4B-it (base) | ~26B | no disponible | Apache 2.0 | Propósito general |
| labos-halo/gemma-4-26b-a4b-lab-os-lora | ~26B + adaptador | no disponible | Apache 2.0 | Mismo dominio, adaptador LoRA separado |

La comparación principal es contra el modelo base: el ajuste LoRA eleva la puntuación media de 0,016430 a 0,685207 en las suites simuladas, aunque el modelo base no está especializado en estas tareas. No se dispone de información sobre otros modelos comparables de control de instrumentación en la documentación proporcionada.

## Limitaciones y advertencias

- Resultados simulados y ejecutados por el equipo: el autor indica explícitamente que no son puntuaciones oficiales del juez y que las recepciones subyacentes del headline no se incluyen.
- El modelo solo declara soporte de inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de sobreajuste al dominio: entrenado con solo 602 filas, el rendimiento fuera de las suites de la competición (HPLC, PPMS, Potentiostat, CSTR, Manual2Driver, ScreenCheck) es incierto.
- El proceso de selección fue optimista: el nominee se eligió entre muchos saves puntuados sobre las mismas semillas, y las semillas 0-2 coinciden con las del juez, por lo que parte de la selección solapa con las semillas evaluadas.
- La diferencia frente al nominee anterior no es estadísticamente significativa (rangos solapados, sin error estándar calculado).
- Rendimiento bajo en Manual2Driver (0,313611) y PPMS (0,472384), lo que limita su uso en esas tareas concretas.
- No se documentan sesgos específicos, pero al derivar de Gemma 4 hereda los sesgos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está diseñado para simulación; no debe emplearse en control de hardware real sin validación adicional.
- El repositorio ocupa 361,3 GB, lo que puede dificultar su descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/labos-halo/gemma-4-26b-a4b-lab-os-merged
- Adaptador LoRA: https://huggingface.co/labos-halo/gemma-4-26b-a4b-lab-os-lora/tree/d39aa73cbc79a4db6cd145a8fca583fa86cdec0c
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Sitio de Lab OS: https://labos-halo-lab-os.static.hf.space/
- Resultados en vivo: https://labos-halo-lab-os.static.hf.space/live.html
- Writeup: https://labos-halo-lab-os.static.hf.space/writeup.html
- Dataset en vivo: https://huggingface.co/datasets/labos-halo/lab-os-live
- Dataset de entrenamiento: https://huggingface.co/datasets/labos-halo/lab-os-train
- Repositorio de la submission: https://github.com/aktanazat/halo/tree/lab-os-ft-gemma
- Resumen del tercer rerun: https://github.com/aktanazat/halo/blob/lab-os-ft-gemma/competition/results/PUBLIC-TREE-RERUN-3.json
