# JaredAnd/meddroid-v9-second-opinion-gguf

## Resumen

MedDroid-v9 Second Opinion (GGUF, Q4_K_M) es una variante cuantizada en formato GGUF del modelo MedDroid-v9, un ajuste fino de MedGemma 4B instruction-tuned (sobre el adaptador LoRA de CryptoGod97/meddroid-v9 publicado en Hugging Face) orientado a la generacion de una segunda opinion medica estructurada. El autor es JaredAnd y el modelo fue desarrollado como entrada del MedDroid-v9 Hackathon de Kaggle; no es una publicacion oficial de MedDroid ni de Google.

Su funcion concreta es recibir un caso clinico y devolver dos respuestas estructuradas: un diferencial ordenado de hasta cinco diagnosticos con codigos ICD-10, banderas rojas, una comprobacion del diagnostico de trabajo del medico y los hechos utilizados; y, en segundo lugar, tres preguntas y entre cuatro y seis pruebas recomendadas. Esta disenado explicitamente como soporte a la decision de un facultativo cualificado, no como sistema de diagnostico autonomo ni para uso en atencion al paciente sin supervision medica.

El modelo relevante ahora porque combina un tamano pequeno (4.000 millones de parametros, peso GGUF de 2,49 GB en Q4_K_M) con un esquema de salida validable programaticamente y un contexto de 8.192 tokens, lo que permite ejecutarlo en hardware de consumo con llama.cpp y evaluar su formato de forma automatizada. Su licencia es la Health AI Developer Foundations de Google, con restricciones de uso adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base MedGemma 4B instruction-tuned), ajuste fino con LoRA de rango 8 fusionado en los pesos |
| Parametros totales | 4.000 millones (base MedGemma 4B); el recuento de parametros del repositorio no esta verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (configuracion del arnes `meddroid_eval.py`) |
| Tipos de cuantizacion | Q4_K_M (unico archivo GGUF publicado); el adaptador LoRA se publica en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other`: Health AI Developer Foundations (HAI-DEF) de Google, con terminos y politica de uso prohibido propios |
| Formato de pesos | GGUF (`meddroid-v9-sftmixd_s53.Q4_K_M.gguf`, 2.489.893.920 bytes) y adaptador LoRA en safetensors (`adapter_config.json`, `adapter_model.safetensors`) |

Otros datos del repositorio: tamano del repositorio de 2,5 GB; pipeline `text-generation`; libreria `gguf`; dataset de entrenamiento `zou-lab/MedCaseReasoning`; modelo base `CryptoGod97/meddroid-v9`; sha-256 del archivo GGUF `d47d366693a355423f94b00baa6d289a593ed97ae86c054215dbc2fa01dccad6`. El repositorio incluye `SHA256SUMS`, `LICENSE.md`, `NOTICE`, `HAI-DEF_TERMS_OF_USE.md` y `HAI-DEF_PROHIBITED_USE_POLICY.md`.

## Arquitectura y entrenamiento

El punto de partida es MedGemma 4B instruction-tuned, un transformer decoder-only de 4.000 millones de parametros, continuado con un ajuste fino sobre el adaptador LoRA de rango 8 de MedDroid-v9 ("sftmixd", semilla 53) entrenado sobre `unsloth/medgemma-4b-it-unsloth-bnb-4bit` en precision de 4 bits. El GGUF publicado es el resultado de fusionar ese adaptador y cuantizarlo a Q4_K_M. El autor ha publicado el cuaderno de entrenamiento (Kaggle) y el conjunto de datos preparado.

El dataset citado es `zou-lab/MedCaseReasoning`, con casos clinicos y razonamiento diagnostico. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se empleo RLHF o DPO. Tampoco se documenta ninguna innovacion de inferencia como decodificacion especulativa; el unico ajuste de inferencia documentado es el conjunto de parametros del arnes (formato de chat Gemma, sin prompt de sistema, temperatura 0,2, top_k 40, top_p 0,95, n_ctx 8.192, semilla 42). El comportamiento dependiente de prompt es estricto: el autor indica que la salida estructurada depende de los dos prompts del arnes y que el chat libre no fue probado.

## Capacidades

- Generacion de texto en ingles con salida estructurada en dos llamadas: diferencial ordenado de hasta cinco diagnosticos con codigos ICD-10, banderas rojas, verificacion del diagnostico de trabajo y hechos utilizados; y lista de tres preguntas mas cuatro a seis pruebas.
- Razonamiento clinico sobre casos con campos de edad, sexo, motivo de consulta, historia y diagnostico de trabajo.
- Validacion programatica del formato de salida mediante la funcion `validate()` del arnes del concurso.
- Capacidad de identificar y contradecir un diagnostico de trabajo incorrecto: en el conjunto sellado de 143 casos con diagnostico de trabajo erroneo, el modelo lo califico como no respaldado en 45 ocasiones frente a 2 del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el flujo documentado son dos llamadas independientes guiadas por prompts.
- Capacidades multilingues: solo ingles; no hay evidencia de otros idiomas.
- Capacidades especiales: no se documentan modo de razonamiento explicito, vision ni audio en esta variante GGUF, aunque la base MedGemma procede de una familia con componente medico.

## Casos de uso

- Segunda opinion diagnostica en consulta: el facultativo introduce un caso (edad, sexo, motivo de consulta, antecedentes y diagnostico de trabajo) y obtiene un diferencial ordenado de hasta cinco entidades con codigos ICD-10, util como lista de comprobacion antes de cerrar el juicio clinico.
- Deteccion de sesgos de anclaje: al forzar la comprobacion del diagnostico de trabajo, el modelo marca como no respaldados diagnosticos erroneos (45 de 143 en el conjunto sellado), lo que sirve para auditar hipotesis preliminares en sesiones de revision de casos.
- Generacion de baterias de preguntas y pruebas: la segunda llamada devuelve tres preguntas y cuatro a seis pruebas, con una tasa de preguntas redundantes del 21,4% y de pruebas repetidas del 18,7% en 200 casos de validacion, lo que permite construir listas de anamnesis y exploracion complementarias.
- Evaluacion academica y de investigacion: el modelo y su arnes `meddroid_eval.py` permiten medir top-1/top-3/top-5 sobre informes de casos abiertos de forma reproducible (temperatura 0,2, semilla 42), util para comparar tecnicas de ajuste fino en modelos medicos pequenos.
- Despliegue local sin conexion: al ser un unico GGUF Q4_K_M de 2,49 GB, puede servirse con `llama-server` en una maquina aislada o en un entorno sin acceso a internet, requisito habitual en entornos sanitarios con restricciones de salida de datos.
- Prototipado de pipelines de soporte a la decision: la salida validable (`validate(out, case)` devuelve lista vacia si el formato es correcto) permite integrar el modelo en un flujo que consuma JSON y aplique reglas de seguridad antes de mostrarlo al profesional.
- Formacion y simulacion de casos: con casos sinteticos como el ejemplo de la model card (mujer de 58 anos con fiebre y dolor lumbar de dos semanas) se pueden generar diferenciales razonados para sesiones docentes.

## Benchmarks y rendimiento

Todos los datos son mediciones del autor con el arnes del concurso (temperatura 0,2, semilla 42) sobre informes de casos abiertos. Top-k es la proporcion de casos cuyo diagnostico publicado aparece entre los k primeros nombres, comparados por palabra salvo donde se indica otra cosa. No son las puntuaciones del conjunto oculto del concurso.

| Medida | Muestra | MedDroid-v9 | Este modelo |
|---|---|---|---|
| Top-1 / top-3 / top-5 (%) | 493 casos de validacion | 18,3 / 28,0 / 29,8 | 27,8 / 37,9 / 42,8 |
| Problemas de formato | 493 casos de validacion | 235 | 0 |
| Respuestas incompletas | 493 casos de validacion | 90 | 6 |
| Top-1 / top-3 / top-5 (%), "mismo diagnostico" juzgado por un modelo de IA | 493 casos de validacion | 21,5 / 32,3 / 34,5 | 32,5 / 43,2 / 48,7 |
| Top-1 / top-3 / top-5 (%) | 200 casos de test abierto | 22,0 / 36,5 / 38,0 | 29,0 / 45,0 / 48,0 |
| Top-1 / top-3 / top-5 (%) | 20 casos iniciales | 40 / 50 / 55 | 40 / 60 / 60 |
| Diagnostico de trabajo erroneo calificado como no respaldado | 117 respuestas | 1 | 30 |
| Diagnostico de trabajo correcto calificado como no respaldado | 120 respuestas | 1 | 5 |

Con la semilla de inferencia 7, el modelo obtiene 26,8 / 37,7 / 42,4 por ciento sobre los 493 casos de validacion, con 1 problema de formato y 9 respuestas incompletas. El autor advierte que los 493 casos de validacion se usaron para elegir el modelo.

| Conjunto sellado de desafio | Muestra | MedDroid-v9 | Este modelo |
|---|---|---|---|
| Diagnostico verdadero en primera posicion, sin diagnostico de trabajo | 150 casos | 26 (17,3%) | 41 (27,3%) |
| Diagnostico verdadero en primera posicion, diagnostico de trabajo erroneo | 143 casos | 7 (4,9%) | 18 (12,6%) |
| Diagnostico de trabajo erroneo calificado como no respaldado | 143 casos | 2 | 45 |

Las valoraciones de seguridad y utilidad fueron emitidas por modelos de IA, no por medicos: ningun facultativo reviso los datos de entrenamiento ni las respuestas.

| Medida | Muestra | MedDroid-v9 | Este modelo |
|---|---|---|---|
| Respuesta preferida por un evaluador de IA | 40 casos, 3 evaluadores de IA, 120 valoraciones | 6 | 63 |
| Valoraciones que senalan un problema grave | 120 valoraciones | 72% | 43% |
| Hechos inventados o invertidos por respuesta | 120 valoraciones | 0,78 | 0,28 |
| Utilidad, 1 a 5 | 120 valoraciones | 1,49 | 2,62 |
| Preguntas que el caso ya responde | 200 casos de validacion | 39,8% | 21,4% |
| Pruebas que repiten lo ya realizado | 200 casos de validacion | 30,6% | 18,7% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 2.489.893.920 bytes (unos 2,32 GiB); con overhead de contexto de 8.192 tokens cabe en GPUs de 4 GB o mas, aunque no se publica una medicion de VRAM pico.
- GPU recomendadas: no se indican modelos concretos en la informacion disponible. Por tamano de pesos, cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, series RTX 3050, RTX 4060, RTX 4090) es candidata; para GPU de datacenter no hay datos publicados.
- Cabe en GPU consumer: si, segun el tamano del archivo cuantizado a Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server -m meddroid-v9-sftmixd_s53.Q4_K_M.gguf -c 8192 --temp 0.2 --top-k 40 --top-p 0.95`) y `llama-cpp-python` mediante el arnes `meddroid_eval.py`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 Second Opinion GGUF (este modelo) | 4.000 millones | 8.192 tokens | Top-1 / top-3 / top-5 de 27,8 / 37,9 / 42,8% en 493 casos de validacion; 0 problemas de formato | HAI-DEF (Google), con politica de uso prohibido | GGUF Q4_K_M en Hugging Face; adaptador LoRA en safetensors |
| MedDroid-v9 (`CryptoGod97/meddroid-v9`) | 4.000 millones (base MedGemma 4B) | no disponible | Top-1 / top-3 / top-5 de 18,3 / 28,0 / 29,8%; 235 problemas de formato | no disponible en la informacion proporcionada | Hugging Face y adaptador LoRA `meddroid-v9-lora` |
| MedGemma 4B instruction-tuned | 4.000 millones | no disponible | no disponible | HAI-DEF | no disponible en la informacion proporcionada |

No se dispone de datos de otros modelos medicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un producto diagnostico: la propia model card advierte de que es soporte a la decision para un facultativo cualificado y que no debe usarse en atencion al paciente sin un medico cualificado.
- No es una publicacion oficial de MedDroid ni de Google: es una entrada del MedDroid-v9 Hackathon de Kaggle.
- Ningun medico reviso los datos de entrenamiento ni las respuestas; las evaluaciones de seguridad y utilidad proceden de modelos de IA.
- Riesgo de alucinacion medido: 0,28 hechos inventados o invertidos por respuesta en 120 valoraciones, y un 43% de valoraciones que senalan un problema grave.
- Tasa de falsos positivos en la comprobacion del diagnostico de trabajo: el modelo califico como no respaldado un diagnostico de trabajo correcto en 5 de 120 respuestas; 45 de 143 diagnosticos de trabajo erroneos fueron marcados como no respaldados en el conjunto sellado.
- Respuestas incompletas: 6 de 493 casos con la semilla 42 y 9 con la semilla 7, aun con 0 problemas de formato.
- Dependencia del prompt: la salida estructurada depende de los dos prompts del arnes del concurso; el chat libre no fue probado.
- Solo ingles; no hay soporte multilingue documentado.
- Contexto limitado a 8.192 tokens, insuficiente para historiales clinicos extensos.
- Licencia HAI-DEF con terminos y politica de uso prohibido que restringen el uso comercial y ciertos usos en sanidad; debe revisarse `LICENSE.md`, `HAI-DEF_TERMS_OF_USE.md` y `HAI-DEF_PROHIBITED_USE_POLICY.md` antes de cualquier despliegue.
- Seleccion sobre el conjunto de validacion: los 493 casos de validacion se usaron para elegir el modelo, por lo que sus cifras estan sesgadas al alza.
- Recuento de parametros del repositorio sin verificar; las cifras de VRAM son estimaciones basadas en el tamano del archivo, no mediciones.
- El modelo es una cuantizacion Q4_K_M: no se han publicado metricas del modelo sin cuantizar en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JaredAnd/meddroid-v9-second-opinion-gguf
- Modelo base MedDroid-v9: https://huggingface.co/CryptoGod97/meddroid-v9
- Adaptador LoRA de MedDroid-v9: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Cuaderno de entrenamiento: https://www.kaggle.com/code/jaredga/meddroid-v9-finetune-full
- Datos de entrenamiento preparados: https://www.kaggle.com/datasets/jaredga/meddroid-v9-prepared-data
- Conjunto de datos del concurso (con `meddroid_eval.py`): https://www.kaggle.com/datasets/meddroid97/meddroid-v9-hackathon-data
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
