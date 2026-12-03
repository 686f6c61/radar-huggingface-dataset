# adityamangal98/resume-jd-matcher-qwen2.5-1.5b

## Resumen

Resume ↔ JD Matcher es un ajuste fino del modelo Qwen2.5-1.5B-Instruct desarrollado por Aditya Mangal (adityamangal98) para una tarea muy concreta: comparar una descripcion de puesto (job description, JD) con un curriculum vitae y devolver un veredicto estructurado en JSON. El modelo recibe ambos textos y genera un objeto con puntuacion de coincidencia (0-100), veredicto categorico, habilidades que coinciden, habilidades requeridas ausentes, habilidades deseables ausentes, evaluacion de experiencia y una recomendacion para el candidato.

Se trata de un modelo transformer decoder-only de 1.543.714.304 parametros (1,5B), derivado del Qwen2.5-1.5B-Instruct de Alibaba, ajustado mediante LoRA (r=16, alpha=32) sobre un dataset sintetico de 1.040 filas generado con reglas de construccion deterministas. El ajuste se realizo en una unica GPU RTX 4070 de portatil con 8 GB de VRAM en unos 20 minutos, lo que lo convierte en un ejemplo accesible de especializacion de modelos pequenos.

Su relevancia actual reside en que demuestra que un modelo de 1,5B puede superar a su base en tareas estructuradas cuando se entrena con etiquetas generadas por reglas en lugar de por opinion de un LLM. Pasa de un 37,5% a un 77,9% de precision en el veredicto y reduce el error absoluto medio de la puntuacion de 21,3 a 5,5 puntos. Esta pensado como ayuda de cribado, no como sustituto de decisiones de contratacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion causal, ajuste LoRA fusionado |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento trunca a 768 tokens por ejemplo |
| Tipos de cuantizacion | no especificados por el autor; al ser safetensors en bf16, admite cuantizacion estandar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atencion causal estandar. Sobre esa base se aplico un ajuste LoRA con rango 16, alpha 32, sobre todas las proyecciones, en precision bf16, durante 3 epocas, con tamano de lote efectivo 16 y longitud maxima de 768 tokens. La perdida se calcula unicamente sobre la completion (el JSON de salida), no sobre el prompt. El adaptador se fusiono en los pesos base, por lo que el repositorio contiene un modelo completo listo para inferencia con transformers.

Los datos de entrenamiento son completamente sinteticos. Un profesor local (Qwen3-VL-8B-Instruct, Apache 2.0) genero 260 descripciones de puesto en 40 roles y 5 niveles de seniority, cada una con habilidades requeridas, deseables y anos minimos de experiencia. Para cada JD se eligio un subconjunto aleatorio de habilidades que el candidato posee (mas habilidades no relacionadas y un numero de anos), y el profesor redacto un CV usando exactamente esas habilidades. Los CV que filtraban habilidades prohibidas o perdian habilidades requeridas fueron rechazados mediante coincidencia de palabras completas. La puntuacion y el veredicto se calcularon con una rubrica fija: 70% cobertura de habilidades requeridas, 12% cobertura de deseables y 18% experiencia. Los umbrales de veredicto son: Strong fit >= 80, Good fit >= 62, Partial fit >= 40, Weak fit < 40.

## Capacidades

- Generacion de JSON estructurado con claves fijas: match_score, verdict, matched_skills, missing_required, missing_nice_to_have, experience y tip.
- Evaluacion de coincidencia entre curriculum y oferta de empleo con puntuacion calibrada segun rubrica.
- Clasificacion en cuatro clases de veredicto (Strong fit, Good fit, Partial fit, Weak fit).
- Deteccion de habilidades requeridas ausentes y habilidades deseables ausentes por separado.
- Evaluacion de experiencia comparando anos declarados con el minimo requerido.
- Generacion de una recomendacion textual para cerrar brechas de habilidades.
- Soporte de chat template de Qwen2.5 (roles system y user).
- No soporta tool calling, agentes multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles.
- No dispone de modo de razonamiento explicito (thinking mode).

## Casos de uso

- Cribado inicial de candidatos en procesos de seleccion: el modelo recibe la JD y el CV y devuelve un veredicto categorico y una puntuacion que permite priorizar revisiones humanas. Es adecuado porque genera JSON valido el 100% de las veces en el conjunto de prueba.
- Herramienta de autoevaluacion para candidatos: un demandante de empleo puede pegar la oferta y su CV para obtener una lista concreta de habilidades ausentes y una recomendacion de como cubrirlas, gracias a la salida estructurada con matched_skills y missing_required.
- Integracion en pipelines de RRHH: al producir JSON parseable de forma fiable, se puede encadenar a un sistema de gestion de candidatos (ATS) que consuma la puntuacion y las listas de habilidades sin postprocesado complejo.
- Analisis de brechas de habilidades agregado: procesando en lote multiples pares JD-CV se pueden extraer estadisticas sobre que habilidades requeridas faltan con mas frecuencia en una bolsa de candidatos.
- Filtrado previo en plataformas de empleo: el modelo puede clasificar rapidamente candidaturas y descartar las de veredicto Weak fit antes de la revision manual, reduciendo carga operativa.
- Demostracion educativa de ajuste fino de modelos pequenos: sirve como ejemplo reproducible de como un modelo de 1,5B entrenado en una GPU de portatil con 8 GB puede especializarse en una tarea estructurada concreta.
- Generacion de informes de compatibilidad para candidatos: la clave tip produce una frase accionable que puede mostrarse directamente al usuario en una interfaz web.

## Benchmarks y rendimiento

El autor publica resultados sobre un conjunto de prueba de 104 CV escritos para 26 JD no vistos en entrenamiento, con split por JD y decodificacion greedy.

| Metrica | Qwen2.5-1.5B-Instruct base | Este modelo |
|---|---|---|
| JSON valido | 96,2% | 100% |
| Precision del veredicto (4 clases) | 37,5% | 77,9% |
| MAE de match-score (0-100) | 21,3 | 5,5 |
| F1 de habilidades requeridas ausentes | 0,02 | 0,95 |

El autor senala que el fallo principal del modelo base es mezclar habilidades deseables en la lista de requeridas ausentes y estimar la puntuacion sin seguir una rubrica consistente. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica cabe en GPUs con 6-8 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,6 GB; en 4 bits: alrededor de 0,9 GB.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en datacenter, A100 o H100 sin problema.
- Cabe en GPU consumer: si, incluida una RTX 4070 de portatil con 8 GB, que es la que se uso para el entrenamiento.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference (el modelo incluye el tag text-generation-inference y endpoints_compatible), vLLM y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo de 3 epocas tardo unos 20 minutos en una RTX 4070 de portatil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Resume ↔ JD Matcher (este) | 1,5B | no disponible (entrenado a 768) | Matching CV-JD con JSON | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 tokens (segun Qwen) | Generacion general | Apache 2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct (profesor) | 8B | no disponible | Generacion multimodal | Apache 2.0 | Hugging Face |

Frente a su modelo base, este ajuste mejora sustancialmente en la tarea especifica (veredicto 77,9% frente a 37,5%, F1 de habilidades ausentes 0,95 frente a 0,02) a costa de perder generalidad. No se dispone de comparacion con otros modelos especializados en matching CV-JD en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con CV y JD sinteticos; CV reales con tablas, disenos inusuales o historiales muy largos pueden puntuarse de forma distinta.
- A veces omite una habilidad ausente. La coincidencia de habilidades es por nombre, por lo que "Postgres" y "PostgreSQL" pueden tratarse como habilidades distintas.
- La experiencia se lee de lo que declara el CV; el modelo no verifica afirmaciones.
- El autor advierte explicitamente que no debe usarse como unica base para decisiones de contratacion; solo como ayuda de cribado con supervision humana.
- La entrada se trunca a aproximadamente 768 tokens por ejemplo; conviene mantener JD y CV concisos.
- Solo soporta ingles; no se ha validado en castellano ni otros idiomas.
- Riesgo de sesgo derivado de los datos sinteticos y de las reglas de construccion, que pueden no reflejar la diversidad de CV reales.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de precision en produccion.
- No soporta tool calling, agentes, vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adityamangal98/resume-jd-matcher-qwen2.5-1.5b
- Dataset sintetico: https://huggingface.co/datasets/adityamangal98/resume-jd-match-synthetic
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Perfil del autor en Instagram: https://www.instagram.com/techwithadityamangal/
