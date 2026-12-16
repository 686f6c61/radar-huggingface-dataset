# Monibee-Fudgekins/gemma-coder-dev

## Resumen

`gemma-coder-dev` es un ajuste fino (fine-tune) de tipo defensivo del modelo base `google/gemma-4-E4B-it`, publicado por el usuario Monibee-Fudgekins. Su proposito declarado es la revision de codigo seguro: decidir si una funcion es vulnerable, identificar la clase de debilidad (CWE) y proponer una reescritura segura. Se distribuye bajo licencia Apache 2.0 en formato safetensors, con un tamano de repositorio de 3,0 GB.

El modelo se ha entrenado con QLoRA (Unsloth) sobre cuatro conjuntos de datos de vulnerabilidades extraidos de commits (`code_x_glue_cc_defect_detection`, `diversevul`, `bigvul` y `cvefixes`), formateados en tres tareas de chat: deteccion, clasificacion CWE y correccion segura. La model card indica que el modelo fue generado por un pipeline semanal de reentrenamiento y que, en la ultima ejecucion registrada (2026-12-07), **no fue promovido** (`promoted: False`), con metricas de validacion a cero (F1 de deteccion 0,0000, CWE top-1 0,0000 y proxy de validez de correccion 0,0000).

Su relevancia es limitada en el estado actual: las descargas son 0 y las metricas publicadas no demuestran ninguna capacidad adquirida sobre el modelo base. Se documenta aqui como referencia tecnica de un ajuste experimental, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `google/gemma-4-E4B-it`; detalles internos no disponibles) |
| Parametros totales | no disponible (el repo pesa 3,0 GB; el modelo base es una variante "E4B", sin cifra exacta en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la longitud maxima de secuencia durante el entrenamiento fue de 768 tokens) |
| Tipos de cuantizacion | Base entrenada en 4 bits (QLoRA); cuantizaciones de inferencia publicadas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y se ajusta mediante QLoRA con Unsloth: base cuantizada en 4 bits, adaptadores LoRA con rango 16 y alpha 32 aplicados a las capas de atencion y MLP, tasa de aprendizaje 2e-4, longitud maxima de secuencia 768 y optimizador `adamw_8bit`. El ciclo documentado es el numero 3, con 4000 de 4000 pasos completados.

Los datos provienen de cuatro fuentes de vulnerabilidades minadas de commits, formateados por `finetune/security_data.py` en tres tareas de chat (detectar, clasificar CWE y corregir de forma segura). Las funciones se deduplican, se limitan por longitud y se acotan por fuente. Se aplica una particion fija con semilla 60/20/20 (entrenamiento/validacion/test) por hash de funcion: la validacion monitoriza el entrenamiento y decide la promocion, y el test solo se puntua si la validacion promueve. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto orientada a revision de codigo seguro.
- Deteccion de vulnerabilidades en funciones: clasificacion binaria vulnerable/no vulnerable.
- Clasificacion de debilidades por CWE (top-1).
- Propuesta de reescritura segura de codigo vulnerable (puntuada mediante un proxy de validez, no una prueba formal).
- Formato conversacional de chat (tres tareas: detect / CWE classify / secure fix).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Revision de pull requests en CI: el modelo puede clasificar funciones modificadas como vulnerables o seguras y nombrar el CWE, integrándose como paso previo a la revision humana. Es adecuado por su formato de chat especifico para deteccion, aunque las metricas actuales no respaldan su fiabilidad.
- Triaje de hallazgos de SAST: dado un aviso estatico, el modelo puede intentar asignar la clase CWE concreta y priorizar los hallazgos. Util como capa de enriquecimiento, no como decisor final.
- Sugerencia de parches en revision asistida: el modelo puede proponer una reescritura segura de una funcion marcada como vulnerable, que un desarrollador revisa y prueba antes de fusionar. El proxy de validez de correccion no garantiza que la vulnerabilidad desaparezca.
- Formacion y concienciacion en seguridad: generar ejemplos de funciones vulnerables junto a su version corregida y la CWE asociada para material didactico interno.
- Analisis de codigo legado en auditorias: procesar funciones extraidas de repositorios antiguos para obtener una primera lista de candidatos a revision manual, aprovechando su entrenamiento sobre `bigvul` y `diversevul`.
- Evaluacion comparativa de pipelines de seguridad: servir como linea base reproducible (particion fija por hash) frente a otros modelos o reglas estaticas en experimentos internos.

## Benchmarks y rendimiento

Datos de validacion publicados en la model card (520 elementos: semilla sintetica mas porcion de validacion):

| Modelo | Detection F1 | CWE top-1 | Fix-validity (proxy) |
|---|---|---|---|
| Esta ejecucion | 0,0000 | 0,0000 | 0,0000 |
| Base (adaptador desactivado) | no medido | no disponible | no disponible |

La model card indica que la promocion exige superar al modelo base por margenes configurados en F1 de deteccion y precision CWE, y que el proxy de correccion no empeore. En la ultima ejecucion el modelo no fue promovido. No se han publicado resultados de test ni de ExploitGym (esta evaluacion no se ha ejecutado).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 3,0 GB en safetensors y el modelo base es una variante "E4B", por lo que cabe en GPUs de consumo con cuantizacion de 4 u 8 bits.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si (variante de ~4B de parametros del modelo base), aunque no se especifican modelos concretos.
- Opciones de despliegue: `transformers` (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-coder-dev | no disponible (base E4B) | no disponible | F1 deteccion 0,0000 (val) | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it (base) | no disponible (variante E4B) | no disponible | no medido en esta ficha | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas de deteccion de vulnerabilidades | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer una comparativa cuantitativa con otros modelos de revision de codigo seguro.

## Limitaciones y advertencias

- Las metricas de validacion publicadas son todas 0,0000 y el modelo no fue promovido en la ultima ejecucion: no hay evidencia de que el ajuste haya aportado capacidad alguna sobre el modelo base.
- Las etiquetas provienen de conjuntos minados de commits, con ruido conocido; los falsos positivos y negativos son esperables.
- La puntuacion de correccion es un proxy, no una prueba de que la vulnerabilidad haya desaparecido; todo parche propuesto debe revisarse y probarse.
- Uso previsto exclusivamente defensivo: la model card prohibe explicitamente el desarrollo de exploits y cualquier uso ofensivo, el parcheo automatico sin revision y las decisiones de seguridad criticas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base puede tener sus propios terminos que deben verificarse.
- Idiomas soportados no documentados; el entrenamiento se limita a codigo y a una longitud maxima de 768 tokens, lo que restringe el analisis de funciones largas.
- No se han ejecutado evaluaciones de seguridad ofensiva (ExploitGym) ni pruebas de test independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Monibee-Fudgekins/gemma-coder-dev
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset `google/code_x_glue_cc_defect_detection`: https://huggingface.co/datasets/google/code_x_glue_cc_defect_detection
- Dataset `bstee615/diversevul`: https://huggingface.co/datasets/bstee615/diversevul
- Dataset `bstee615/bigvul`: https://huggingface.co/datasets/bstee615/bigvul
- Dataset `hitoshura25/cvefixes`: https://huggingface.co/datasets/hitoshura25/cvefixes
