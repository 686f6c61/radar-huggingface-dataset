# Arup4/qwen3-1.7b-jobpost-lora

## Resumen

`qwen3-1.7b-jobpost-lora` es un adaptador LoRA publicado por el usuario Arup4 sobre el modelo base Qwen/Qwen3-1.7B, orientado a la extraccion estructurada de informacion de ofertas de empleo indias. Convierte un anuncio de trabajo en texto libre (en ingles o hinglish, con salarios expresados en LPA, lakhs per annum) en un objeto JSON con los campos `role_category`, `work_mode`, `company`, `location`, `min_experience_years` y `salary_lpa_max`, devolviendo `null` cuando el dato no aparece.

El adaptador se entreno con 1.600 publicaciones sinteticas generadas por plantillas (200 de validacion y 200 de test), usando LoRA con rango 16, alpha 32 sobre las siete proyecciones del transformer, en precision fp16 durante 3 epocas en una GPU Colab T4. El resultado es un modelo especializado muy ligero (repo de 0,2 GB) que mejora de forma sustancial al modelo base en la tarea: en un conjunto de test con formulaciones no vistas, el exact match pasa de 0,025 a 0,675 y el field F1 de 0,661 a 0,934.

Su relevancia practica radica en que demuestra un patron habitual y economico: adaptar un modelo pequeno (1.700 millones de parametros) con LoRA para una tarea de extraccion de informacion muy concreta, con requisitos de hardware modestos y licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-1.7B |
| Parametros totales | no disponible (adaptador LoRA; modelo base de 1.700 millones de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador entrenado en fp16) |
| Idiomas soportados | ingles (en) e hindi/hinglish (hi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3 de Alibaba. La configuracion de LoRA emplea rango 16, alpha 32 y se aplica a las siete proyecciones del modelo base, entrenado en fp16 durante 3 epocas sobre una GPU Colab T4. No se especifica la longitud de contexto utilizada ni hiperparametros adicionales como tasa de aprendizaje o batch size.

Los datos de entrenamiento son 1.600 publicaciones de empleo sinteticas generadas mediante plantillas, divididas en 200 filas de validacion y 200 de test. El adaptador aprende a mapear texto de ofertas indias (incluyendo variantes en hinglish y salarios en LPA) a un JSON con seis campos. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Extraccion de informacion estructurada: convierte ofertas de empleo en JSON con los campos `role_category`, `work_mode`, `company`, `location`, `min_experience_years` y `salary_lpa_max`.
- Gestion de valores ausentes: devuelve `null` en `salary_lpa_max` cuando el salario no aparece en el texto.
- Comprension bilingue limitada: ingles y hinglish (mezcla de hindi e ingles), orientada a ofertas del mercado laboral indio.
- Interpretacion de formatos salariales especificos: salarios expresados en LPA (lakhs per annum).
- No dispone de tool calling, modo thinking, vision, audio ni capacidades de agente; hereda las del modelo base pero el adaptador esta especializado exclusivamente en la tarea de extraccion.

## Casos de uso

- Normalizacion de ofertas de empleo en agregadores: el adaptador permite convertir anuncios en texto libre procedentes de portales indios en registros JSON homogeneos, listos para indexar en una base de datos o motor de busqueda.
- Enriquecimiento de pipelines de recruiting: al extraer `company`, `location`, `work_mode` y `min_experience_years`, se pueden filtrar y clasificar vacantes automaticamente sin revision manual.
- Analisis de mercado laboral: la extraccion sistematica de `salary_lpa_max` y `role_category` facilita estudios agregados sobre rangos salariales por rol y ciudad en India.
- Procesamiento por lotes de bajo coste: con un modelo base de 1.700 millones de parametros y un adaptador de 0,2 GB, la inferencia puede ejecutarse en GPUs modestas o incluso CPU para volumenes moderados.
- Clasificacion previa a revision humana: en flujos donde un reclutador revisa vacantes, el modelo prellena los campos estructurados y el humano solo valida, reduciendo el tiempo de triaje.
- Integracion en APIs internas de RRHH: el script `predict.py` permite procesar ficheros JSONL de entrada y salida, encajando en pipelines batch sin infraestructura compleja.
- Prototipado de extraccion de informacion en dominios acotados: sirve como plantilla para adaptar Qwen3-1.7B a otros dominios con LoRA y datos sinteticos por plantillas.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Adaptador LoRA | Modelo base |
|---|---|---|---|
| Test con plantillas (200 filas) | Exact match | 1,000 | no disponible |
| Test con plantillas (200 filas) | Field F1 | 1,000 | no disponible |
| Test con formulaciones no vistas (200 filas) | Exact match | 0,675 | 0,025 |
| Test con formulaciones no vistas (200 filas) | Field F1 | 0,934 | 0,661 |

Los unicos datos publicados corresponden a estos dos conjuntos de evaluacion propios. No hay resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un modelo base de 1.700 millones de parametros en fp16 se situa en torno a 3-4 GB, y en cuantizacion de 4 bits puede bajar a unos 1-2 GB.
- GPU recomendadas: el adaptador se entreno en una Colab T4, por lo que GPUs de gama media como T4, RTX 3060 o superiores son suficientes para inferencia.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4-6 GB de VRAM en fp16, o menos con cuantizacion del modelo base.
- Opciones de despliegue: la libreria indicada es PEFT, con el script `predict.py` proporcionado por el autor. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, aunque el modelo base Qwen3-1.7B si tiene soporte en esos ecosistemas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arup4/qwen3-1.7b-jobpost-lora | LoRA sobre 1.700 M | no disponible | Extraccion de ofertas de empleo (en/hi) | apache-2.0 | Hugging Face, 44 descargas |
| Qwen/Qwen3-1.7B (base) | 1.700 M | no disponible | Modelo generalista | apache-2.0 | Hugging Face |
| Otros adaptadores LoRA de extraccion de informacion | no disponible | no disponible | Extraccion estructurada | variable | no disponible |

La comparativa mas directa es contra el propio modelo base Qwen3-1.7B, sobre el que el adaptador mejora el exact match de 0,025 a 0,675 en formulaciones no vistas. No se dispone de datos sobre alternativas especificas de extraccion de ofertas de empleo.

## Limitaciones y advertencias

- Debilidades conocidas declaradas por el autor: el campo `work_mode` falla en formulaciones inusuales como "remote-first, 2 days in office", y los formatos salariales como "7-12 lakh per annum" no se resuelven de forma fiable.
- Entrenado exclusivamente con datos sinteticos generados por plantillas: el rendimiento en ofertas reales con ruido, erratas o estructuras atipicas puede degradarse respecto a los resultados reportados.
- Cobertura linguistica limitada a ingles y hinglish del mercado laboral indio; no se garantiza comportamiento en otros idiomas o mercados.
- Riesgo de alucinacion en campos ausentes: aunque el modelo devuelve `null` para salarios faltantes, no hay evaluacion publicada sobre la fiabilidad de los demas campos cuando la informacion no esta presente.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador depende del modelo base Qwen3-1.7B, cuya licencia tambien debe respetarse.
- El repositorio tiene 44 descargas y 0 likes, sin pipeline declarado; se recomienda validar el comportamiento en el dominio objetivo antes de llevarlo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Arup4/qwen3-1.7b-jobpost-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
