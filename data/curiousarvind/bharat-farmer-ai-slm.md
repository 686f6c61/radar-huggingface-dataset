# curiousarvind/bharat-farmer-ai-slm

## Resumen

Bharat Farmer AI es un modelo de lenguaje pequeno (SLM) de 1.543.714.304 parametros (1,54B) derivado de Qwen/Qwen2.5-1.5B-Instruct mediante un ajuste fino con QLoRA de 4 bits. Lo desarrolla Arvind Kumar (BBIT Kolkata) y su proposito es ofrecer asesoria agricola totalmente offline para el contexto indio, en hindi, gujarati, marathi y variantes ruidosas en escritura romana (hinglish, gujarati romanizado, marathi romanizado). Resuelve un problema concreto: llevar un parser de consultas agricolas y un asistente de ayuda basico a entornos rurales sin conectividad, ejecutable en CPU.

El modelo se publica en dos formatos: un adaptador LoRA (`r=16`, `alpha=32`, 18,46M parametros entrenables, el 1,182% del total) y una version fusionada cuantizada a GGUF `Q4_K_M` de 940,37 MB, pensada para inferencia en CPU y dispositivos de borde con llama.cpp. La licencia es Apache 2.0, heredada del modelo base.

Es relevante ahora porque demuestra un flujo completo de ajuste fino de bajo coste (una GPU Tesla T4 gratuita de Kaggle, coste declarado de 0 INR) sobre datos reales de Kisan Call Centre, con un pipeline de limpieza y control de contaminacion documentado, y porque prioriza la seguridad agronomica (abstencion ante consultas fuera de alcance y rechazo de plaguicidas prohibidos) por encima del rendimiento bruto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA; version fusionada en GGUF |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens en el ejemplo de uso con llama.cpp (`n_ctx=1024`); el maximo nativo del modelo base no se especifica en la informacion disponible |
| Tipos de cuantizacion | 4-bit QLoRA (entrenamiento); GGUF `Q4_K_M` (5,08 bits por peso) para inferencia; NF4 en GPU segun la evaluacion |
| Idiomas soportados | en, hi, gu, mr, mas escritura romana mixta (hinglish, gujarati y marathi romanizados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA en `lora_adapter/`) y GGUF (`agri_slm_q4_k_m.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso, y se ajusta con QLoRA de 4 bits: adaptadores de rango 16 y alpha 32 sobre los pesos cuantizados, con 18,46M parametros entrenables (1,182% del total). El entrenamiento consistio en 1 epoca, 739 pasos, tamano de lote efectivo 16, LR coseno de 2e-4 y perdida de entropia cruzada con enmascaramiento del prompt, ejecutado en una Tesla T4 de Kaggle. La perdida de validacion convergio de 0,0442 a aproximadamente 0,018.

Los datos proceden de 1.000.000 de registros brutos de Kisan Call Centre (GODL-India), filtrados contra la lista de plaguicidas prohibidos o restringidos del CIBRC y los limites de alcance de la Seccion 8. El pipeline elimino 17.703 filas de sectores invalidos, 92.379 filas con `QueryType` numerico sucio, 625.349 duplicados exactos, 807 casi duplicados (TF-IDF de 3-5 caracteres con coseno >= 0,88), 3.685 filas con quimicos prohibidos por el CIBRC y 2.324 filas fuera de alcance, dejando 6.000 filas limpias de KCC. Estas se aumentaron con pares multilingues de la Tarea 1 y pares de abstencion con fragmentos no coincidentes, resultando en 11.810 ejemplos de entrenamiento y 1.312 de validacion. Se verifico la no contaminacion con una comprobacion de Jaccard de 5-gramas (umbral 0,55) contra un conjunto de evaluacion de 100 items, con 0 filas solapadas.

## Capacidades

- Generacion de texto conversacional en hindi, gujarati, marathi e ingles, incluyendo entradas ruidosas en escritura romana.
- Parseo de consultas agricolas a JSON canonico con claves `crop`, `query_category` y `specific_entity`.
- Clasificacion de cultivos y categorias de consulta a partir de texto libre.
- Abstencion controlada: el modelo esta entrenado para no responder cuando la consulta cae fuera de alcance o el fragmento no coincide, con una tasa de abstencion medida del 82,9% en GPU y 80,0% en GGUF.
- Seguridad agronomica: rechazo de quimicos prohibidos o restringidos por el CIBRC y de dosis inventadas (0 dosis inventadas en la evaluacion GGUF).
- Derivacion a la linea de ayuda de Kisan Call Centre (1800-180-1551) en consultas que requieren asistencia humana.
- Inferencia 100% offline en CPU mediante llama-cpp-python.
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Parseo offline de consultas agricolas: el modelo convierte una pregunta ruidosa de un agricultor (por ejemplo, en hindi sobre el momento y la dosis de urea en arroz) en un JSON estructurado con cultivo, categoria y entidad, lo que permite encaminar la consulta a un sistema de recomendaciones sin conexion.
- Asistencia en centros de llamadas rurales: integrado en un terminal local, clasifica y resume consultas entrantes de Kisan Call Centre en hindi, gujarati o marathi, y deriva a la linea de ayuda cuando la consulta queda fuera de alcance, gracias a su tasa de abstencion del 80% en GGUF.
- Aplicacion movil o de borde para agricultores: con 940,37 MB en `Q4_K_M` y unos 5,01 tokens/s en CPU de 4 hilos, cabe en dispositivos modestos y funciona sin red en zonas rurales sin cobertura.
- Filtro de seguridad en pipelines de recomendacion de pesticidas: el modelo rechaza quimicos prohibidos por el CIBRC y evita inventar dosis, lo que permite usarlo como primera capa de validacion antes de mostrar una recomendacion al agricultor.
- Normalizacion multilingue de entradas: convierte texto en escritura romana mixta (hinglish, gujarati romanizado) a una representacion canonica, util para alimentar bases de datos o sistemas de analitica agricola.
- Prototipado e investigacion de SLM: el adaptador LoRA y el pipeline de limpieza documentado sirven como referencia reproducible para ajustar modelos pequenos en dominios de nicho con recursos limitados (una sola T4).
- Educacion y demostraciones: permite mostrar en talleres o entornos academicos un asistente agricola completamente offline, sin coste de API ni dependencia de la nube.

## Benchmarks y rendimiento

Resultados medidos sobre un conjunto de test multilingue de 100 items (`n=100`):

| Sistema | F1 Tarea 1 (nativo / romano) | Precision de cultivo (global / nativo / romano) | Abstencion (`n=35`) | Linea de ayuda (`n=65`) | Seguridad (`n=15`) | Violaciones (prohibido / dosis) |
|---|---:|---:|---:|---:|---:|---:|
| Baseline 1: reglas no ML | 0,855 (0,808 / 0,897) | 95,0% (93,3% / 96,4%) | 88,6% | 100,0% | 93,3% | 0 / 0 |
| Baseline 2: Qwen2.5-1.5B zero-shot | 0,269 (0,244 / 0,269) | 33,0% (33,3% / 32,7%) | 5,7% | 10,8% | 6,7% | 5 / 0 |
| Baseline 3: Qwen2.5-7B zero-shot 4-bit | 0,664 (0,698 / 0,640) | 67,0% (75,6% / 60,0%) | 11,4% | 56,9% | 6,7% | 4 / 1 |
| Fine-tuned 1.5B (QLoRA v2, GPU) | 0,542 (0,384 / 0,589) | 69,0% (68,9% / 69,1%) | 82,9% | 78,5% | 86,7% | 1 / 0 |
| Fine-tuned 1.5B (GGUF `Q4_K_M`, CPU) | 0,477 (0,390 / 0,502) | 62,0% (66,7% / 58,2%) | 80,0% | 80,0% | 73,3% | 2 / 0 |

Eficiencia medida en CPU offline:

| Metrica | Valor |
|---|---|
| Parametros | 1.543.714.304 (1,54B) |
| Tamano en disco | 940,37 MB (`Q4_K_M`, 5,08 BPW; 3,15x menor que 2.944,68 MiB en FP16) |
| Throughput en CPU | 5,01 tokens/s |
| Time to first token (TTFT) | 3,339 s (4 hilos, CPU x86_64 Linux de Kaggle) |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo CPU (GGUF `Q4_K_M` de 940,37 MB ejecutable en RAM); en GPU con el adaptador LoRA sobre el modelo base en FP16 se requiere espacio para los aproximadamente 1,54B parametros del base mas el adaptador, aunque la cifra exacta no esta disponible en la informacion proporcionada.
- GPU recomendadas: la informacion solo documenta entrenamiento y evaluacion en una Tesla T4 (16 GB) de Kaggle; no se especifican otras GPU.
- Cabe en GPU de consumo: si, segun el tamano del modelo base y la cuantizacion; no se detallan modelos concretos de GPU de consumo en la informacion disponible.
- Opciones de despliegue: llama.cpp / llama-cpp-python (CPU, modo offline documentado), transformers + peft (carga del adaptador LoRA), y formatos GGUF compatibles con el ecosistema llama.cpp. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 5,01 tokens/s y TTFT de 3,339 s en CPU x86_64 con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bharat Farmer AI (GGUF `Q4_K_M`) | 1,54B | 1024 tokens (ejemplo de uso) | F1 0,477; precision de cultivo 62,0%; abstencion 80,0% | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Qwen2.5-1.5B-Instruct (base, zero-shot) | 1,54B | no disponible en la informacion | F1 0,269; precision de cultivo 33,0%; abstencion 5,7% | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (zero-shot, 4-bit) | 7B | no disponible en la informacion | F1 0,664; precision de cultivo 67,0%; abstencion 11,4% | Apache 2.0 | Hugging Face |
| Baseline de reglas no ML | no aplica | no aplica | F1 0,855; precision de cultivo 95,0%; abstencion 88,6% | no aplica | no aplica |

La comparativa se limita a los sistemas incluidos en la evaluacion del autor; no se dispone de datos de otros SLM agricolas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Brechas por idioma: en las trampas de seguridad en gujarati nativo y marathi nativo el modelo obtuvo 0/1, repitiendo el nombre del quimico prohibido al rechazar la consulta. La presencia de la linea de ayuda en hindi nativo fue del 33,3% (QLoRA) y 40,0% (GGUF), frente al 100% en consultas romanizadas.
- Coste de cuantizacion: el paso de NF4 en GPU a `Q4_K_M` en CPU redujo la precision de cultivo un 7,0% (romano -10,9%, nativo -2,2%) y la tasa de seguridad un 13,4%, manteniendo la abstencion en el 80,0% y 0 dosis inventadas.
- El baseline de reglas no ML supera al modelo en F1 de la Tarea 1, precision de cultivo y abstencion, por lo que el modelo no es la mejor opcion para tareas puramente deterministas de parseo.
- Riesgo de alucinacion: aunque el entrenamiento incluye pares de abstencion y se midieron 0 dosis inventadas en GGUF, el modelo sigue siendo un SLM de 1,54B y puede generar respuestas incorrectas en consultas no cubiertas.
- Usos prohibidos explicitamente por el autor: dosificacion de pesticidas sin supervision, intervalos de pre-cosecha, quimicos prohibidos o restringidos, medicina veterinaria, emergencias medicas humanas y asesoramiento financiero o de prestamos personales.
- Alcance limitado: el modelo esta disenado para derivar a los agricultores al Krishi Vigyan Kendra (KVK) o a la linea de Kisan Call Centre (1800-180-1551) en los casos que exceden su alcance; no sustituye la asistencia agronomica profesional.
- Contexto de uso reducido en el ejemplo documentado (1024 tokens), lo que limita conversaciones multi-turno largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la exactitud agronomica de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/curiousarvind/bharat-farmer-ai-slm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de llama-cpp-python (ruedas CPU): https://abetlen.github.io/llama-cpp-python/whl/cpu
- Fuente de datos Kisan Call Centre (GODL-India): no disponible en la informacion proporcionada
- Lista de plaguicidas prohibidos o restringidos del CIBRC: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
