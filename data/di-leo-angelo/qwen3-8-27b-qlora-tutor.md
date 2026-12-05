# di-leo-angelo/qwen3.8-27b-qlora-tutor

## Resumen

Qwen3.8-27B QLoRA School Tutor es un adaptador LoRA (r=16, alpha=32) entrenado sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por el usuario di-leo-angelo. No se trata de un modelo completo, sino de un ajuste fino ligero que modifica el estilo de respuesta del modelo base hacia una voz consistente de tutor escolar: explicaciones paso a paso, con un limite aproximado de 350 palabras y una seccion final de autocomprobacion. El adaptador no anade conocimiento nuevo; su proposito es la transferencia de formato y tono.

El adaptador tiene 124.730.880 parametros entrenables, lo que representa un 0,454 % del modelo base de 27,48B, y ocupa 499 MB en disco. Se entreno con QLoRA sobre una base congelada en NF4 con doble cuantizacion, durante 2 epocas, sobre 1.120 muestras sinteticas de preguntas y respuestas escolares de 10 asignaturas. El entrenamiento completo costo 14,11 dolares en una RTX 4090 de 48 GB en RunPod.

Es relevante ahora por dos motivos: primero, por su enfoque metodologico de transferencia de estilo con evaluacion pareada base-vs-LoRA; segundo, porque su model card documenta publicamente un fallo critico de carga del adaptador (namespace mismatch) que lo dejo inerte entre octubre y diciembre de 2026, y la correccion posterior que eleva el exact match del 45 % al 61,7 % frente al 44,3 % del modelo base. Es un caso practico de reproducibilidad y depuracion en el ecosistema PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.8-27B |
| Parametros totales | 27,48B (modelo base); adaptador: 124.730.880 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.8-27B) |
| Tipos de cuantizacion | NF4 con doble cuantizacion (bitsandbytes) para el base; adaptador en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), libreria PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un transformer decoder-only de 27,48B parametros. La configuracion LoRA usa r=16, alpha=32, dropout 0,05 y se aplica a todas las capas lineales, excluyendo el vision tower, el MTP head y el LM head. El entrenamiento empleo QLoRA: base congelada cuantizada a NF4 con doble cuantizacion (bitsandbytes) y adaptadores en bf16. Se ejecuto durante 72 minutos y 10 segundos en una unica RTX 4090 de 48 GB (RunPod), con pico de unos 30 GB, 2 epocas, batch efectivo de 8, LR coseno de 2e-4, autocast bf16, gradient checkpointing y longitud de secuencia de 1024. La mejor perdida de validacion fue 0,3671 en la epoca 1 (se conservo ese checkpoint).

Los datos de entrenamiento son 1.120 muestras sinteticas de preguntas y respuestas escolares repartidas en 10 asignaturas, con split 75/10/15 y receta de generacion con semilla publicada en el repositorio GitHub del autor. No se reporta RLHF ni DPO. La innovacion tecnica destacable no esta en la arquitectura sino en el proceso de depuracion: el adaptador original se guardo con el layout de claves `model.language_model.*` del padre multimodal, mientras que transformers resuelve Qwen3.8-27B como arbol de texto (`model.layers.*`), de modo que PEFT no emparejaba ninguna de las 992 claves de lenguaje y cargaba capas LoRA inicializadas a cero. La version corregida en `main` (commit 74dd40e, 2026-12-05) remapea deterministicamente esas 992 claves y elimina 220 tensores de vision exactamente nulos, sin cambiar ningun peso.

## Capacidades

- Generacion de texto conversacional con estilo de tutor escolar: estructura "Paso 1 ... Paso 4 ... Check: ...".
- Razonamiento STEM paso a paso en 10 asignaturas escolares, limitado al conocimiento del modelo base.
- Control de longitud de respuesta: 92 % de las respuestas respetan el presupuesto de ~350 palabras.
- Autocomprobacion final integrada en cada respuesta.
- Transferencia de estilo y formato, no de conocimiento: el contenido factual queda acotado por Qwen3.8-27B.
- Capacidades multilingues: no disponibles (no declaradas).
- Tool calling, function calling, modo thinking y agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia educativa en plataformas de refuerzo escolar: el adaptador produce explicaciones estructuradas en pasos con autocomprobacion final, adecuadas para alumnos que necesitan un formato repetible y predecible en materias STEM.
- Generacion de material didactico: a partir de un enunciado, el modelo redacta la resolucion comentada en formato de tutor, con longitud acotada a ~350 palabras, lo que facilita su maquetacion en fichas o guiones de clase.
- Prototipado rapido de tutores conversacionales: al ser un adaptador de 499 MB sobre un base Apache-2.0, permite experimentar con distintos tonos pedagogicos sin reentrenar el modelo completo.
- Evaluacion de pipelines de fine-tuning: sirve como caso de referencia reproducible (dataset sintetico con semilla, informes de coste y memoria) para equipos que quieran montar su propio flujo QLoRA con PEFT.
- Despliegue en hardware de consumo: con el base en NF4 cabe en una RTX 4090 de 24 GB (pico de 19,3 GB con presupuesto de generacion de 512 tokens), lo que habilita entornos de desarrollo locales.
- Investigacion sobre transferencia de estilo: el par de evaluaciones base-vs-LoRA y el analisis del fallo de carga documentado ofrecen un ejemplo real de como verificar que un adaptador PEFT se esta aplicando efectivamente.
- Docencia de tecnicas de cuantizacion y PEFT: el repositorio incluye la aritmetica de memoria y el desglose de costes, util para cursos practicos de ajuste fino.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Conjunto de test | 230 muestras retenidas, 10 asignaturas |
| Exact match (version corregida, main) | 71/115 (61,7 %) |
| Exact match (modelo base) | 51/115 (44,3 %) |
| Significacion estadistica | McNemar p = 0,0043 |
| Exact match (version original inerte) | 45 % (52/115) |
| Cumplimiento del presupuesto de ~350 palabras | 92 % |
| LLM judge (Qwen3-32B-AWQ, n=245): correccion / formato / completitud | 4,8 / 4,0 / 4,2 |
| Comparacion pareada base-vs-LoRA | 25 pares (original: respuestas identicas por el bug de carga) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,3 GB de pico con el base en NF4 y presupuesto de generacion de 512 tokens.
- GPU recomendadas: RTX 4090 de 24 GB para inferencia; RTX 4090 de 48 GB (RunPod) para el entrenamiento, con pico de ~30 GB.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB con cuantizacion NF4.
- Opciones de despliegue: transformers + bitsandbytes + PEFT (stack verificado: transformers 5.19.0, PEFT 0.21.2, torch 2.8.0 cu128). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.
- Coste de entrenamiento reportado: 14,11 dolares en RunPod.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B QLoRA School Tutor | 27,48B + 124,7M (adaptador) | no disponible | 61,7 % exact match en su test propio | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27,48B | no disponible | 44,3 % exact match en el mismo test | Apache-2.0 | Hugging Face |
| Alternativas de tutoria fine-tuneadas sobre Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores comparables de tutoria escolar sobre Qwen3.8-27B en la informacion proporcionada.

## Limitaciones y advertencias

- Transferencia de estilo unicamente: no inyecta conocimiento nuevo; el contenido factual queda acotado por el modelo base.
- Alcance tematico estrecho: un tema semilla comprometido por asignatura, sin cobertura amplia del curriculo escolar.
- Datos sinteticos: la calidad del ajuste esta limitada por el modelo generador del dataset.
- LLM judge laxo: el juez de 32B satura en razonamiento STEM plausible, por lo que las puntuaciones 4,8/4,0/4,2 deben interpretarse con cautela; exact match y cumplimiento de longitud son las senales mas estrictas.
- Riesgo de alucinacion: heredado del modelo base, sin mitigaciones adicionales documentadas.
- Historial de fallo critico: entre el 2026-10-29 y el 2026-12-05 el adaptador publicado fue inerte (no-op) por un desajuste de namespaces PEFT. Cualquier artefacto descargado en esa ventana debe reemplazarse por la version de `main`; la version original queda preservada en el tag `v1-original-namespace`.
- Requiere el modelo base Qwen/Qwen3.8-27B (Apache-2.0), que no esta incluido en el repositorio del adaptador.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingue sin verificacion.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y la procedencia de los datos sinteticos.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/di-leo-angelo/qwen3.8-27b-qlora-tutor
- Version original con el bug de namespaces: https://huggingface.co/di-leo-angelo/qwen3.8-27b-qlora-tutor/tree/v1-original-namespace
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del proyecto (codigo, receta de dataset e informes): https://github.com/di-leo-angelo/ml-ai-portfolio
- Informe final de evaluacion (seccion 3: causa raiz; seccion 10: reproduccion): https://github.com/di-leo-angelo/ml-ai-portfolio/blob/main/projects/llm-eval-harness/reports/m6-final-report.md
- Analisis del proyecto QLoRA (aritmetica de memoria y costes): https://github.com/di-leo-angelo/ml-ai-portfolio/tree/main/projects/qwen-qlora
