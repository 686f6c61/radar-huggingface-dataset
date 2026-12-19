# Hindustani-2003/kosh-job-normalizer

## Resumen

kosh-job-normalizer es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario Hindustani-2003. Su proposito es convertir ofertas de empleo indias, redactadas en ingles, hindi o hinglish, en un objeto JSON estructurado con campos como categoria de rol, modalidad de trabajo, empresa, ciudad, experiencia minima y salario maximo en LPA (lakhs per annum).

El adaptador resuelve un problema concreto de extraccion de informacion: normalizar texto de ofertas de empleo heterogeneo y multilingue en un esquema fijo y consumible por sistemas downstream. Al estar construido sobre un modelo de 0,6 mil millones de parametros, el coste de inferencia es muy bajo y puede ejecutarse en GPU de consumo.

Es relevante por su enfoque especializado y ligero: en lugar de emplear un LLM grande con prompting, utiliza un adaptador pequeno entrenado con 1.500 filas de datos para una tarea de clasificacion y extraccion acotada. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA |
| Parametros totales | Modelo base Qwen3-0.6B (0,6 mil millones); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4 bits durante entrenamiento; pesos del adaptador en safetensors (precision no especificada) |
| Idiomas soportados | Ingles (en), hindi (hi) y hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. El ajuste fino se realizo mediante QLoRA de 4 bits, con precision fp16 en inferencia, sobre una NVIDIA Tesla T4. El conjunto de entrenamiento consta de 1.500 filas, con 200 filas de validacion y 200 de test.

La innovacion principal es el enfoque de bajo coste: un adaptador pequeno entrenado sobre un modelo base de 0,6B para una tarea de extraccion estructurada, lo que permite desplegar la solucion en hardware modesto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Extraccion de informacion estructurada: convierte ofertas de empleo en JSON con los campos role_category, work_mode, company, location, min_experience_years y salary_lpa_max.
- Clasificacion de roles: categoriza el puesto en una categoria de rol (por ejemplo, software_engineering).
- Procesamiento multilingue: maneja texto en ingles, hindi y hinglish.
- Salida en formato JSON: genera respuestas estructuradas y parseables.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Normalizacion de ofertas de empleo para agregadores: el modelo recibe el texto de una oferta y devuelve un JSON con empresa, ciudad, modalidad y salario, facilitando la indexacion y busqueda en portales de empleo.
- Extraccion de salario y experiencia para analitica de mercado: permite construir datasets estructurados de salarios en LPA y anos de experiencia minima a partir de ofertas en ingles, hindi o hinglish.
- Clasificacion automatica de vacantes por categoria de rol: integrado en un pipeline de ingestion, asigna cada oferta a una categoria (por ejemplo, software_engineering) para enrutamiento o filtrado.
- Enriquecimiento de bases de datos de RRHH: completa registros existentes con modalidad de trabajo y ubicacion extraidos del texto libre de la oferta.
- Preprocesamiento para sistemas de recomendacion de empleo: genera features estructuradas que alimentan motores de matching entre candidatos y vacantes.
- Deteccion de modalidad de trabajo (remoto, hibrido, presencial): clasifica ofertas para filtrar o etiquetar vacantes segun preferencias del candidato.
- Despliegue en entornos con recursos limitados: al basarse en un modelo de 0,6B con adaptador LoRA, puede ejecutarse en GPU de consumo o incluso CPU para procesamiento por lotes de bajo volumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 0,6B con adaptador LoRA, la huella es reducida (del orden de pocos GB en fp16).
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA Tesla T4; para inferencia son suficientes GPU de consumo.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4-8 GB de VRAM o superiores, aunque no se proporcionan cifras exactas.
- Opciones de despliegue: transformers (libreria indicada en el repo); no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, el modelo se apoya en Qwen/Qwen3-0.6B como base, pero no se ofrecen datos de rendimiento frente a alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kosh-job-normalizer (LoRA sobre Qwen3-0.6B) | 0,6B (base) + adaptador | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al entrenarse con 1.500 filas de ofertas indias, el modelo puede reflejar sesgos del dataset de origen.
- Riesgo de alucinacion: al ser un modelo de 0,6B especializado en extraccion, puede generar campos incorrectos o inventar valores cuando el texto de entrada no contiene la informacion solicitada.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte se limita a ingles, hindi y hinglish, y no se garantiza el rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-0.6B.
- Caveats para produccion: el volumen de datos de entrenamiento es reducido (1.500 filas), por lo que la generalizacion a dominios o formatos de oferta distintos no esta validada; no hay benchmarks publicados; el pipeline no esta especificado en la metadata de Hugging Face.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Hindustani-2003/kosh-job-normalizer
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
