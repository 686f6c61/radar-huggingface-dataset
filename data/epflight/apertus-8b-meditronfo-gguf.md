# EPFLiGHT/Apertus-8B-MeditronFO-GGUF

## Resumen

Apertus-8B-MeditronFO-GGUF es la version cuantizada a 4 bits del modelo medico Apertus-8B-MeditronFO, desarrollado por el laboratorio LiGHT de la EPFL dentro del proyecto MeditronFO. Se trata de un modelo de lenguaje especializado en dominio clinico y sanitario, construido sobre una base Apertus de 8.053.338.176 parametros y distribuido en formato GGUF para su ejecucion en llama.cpp sobre portatiles, CPUs y GPUs de gama baja. La relevancia actual del proyecto radica en su caracter "fully open": pesos, datos de entrenamiento y pipeline de construccion se publican de forma auditable, algo poco comun en el ambito de los LLM medicos.

El modelo base se entrena sobre el corpus fully-open-meditron, que combina QA curada, QA sintetica y viñetas clinicas sinteticas. Esta version GGUF aplica cuantizacion Q4_K_M guiada por una importance matrix calculada sobre 300 conversaciones (408k tokens) del propio corpus, con el objetivo de preservar la fidelidad respecto al modelo en bf16 en el dominio medico.

La ficha tecnica se centra en la version cuantizada de 5,1 GB, pensada para despliegues locales con recursos limitados. La licencia Apache 2.0 permite uso comercial, si bien el autor advierte explicitamente que el modelo debe emplearse como herramienta de asistencia y no como fuente definitiva de informacion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Apertus-8B); no se detalla la variante exacta en la informacion disponible |
| Parametros totales | 8.053.338.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M con importance matrix; se incluye imatrix.gguf para generar otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo deriva de Apertus-8B, un transformer de 8.053 millones de parametros, y que ha sido especializado en medicina mediante el pipeline MeditronFO descrito en el preprint "MeditronFO: An Auditable Pipeline for Clinical LLMs" (arXiv:2605.16215). El corpus de entrenamiento, fully-open-meditron, incluye QA curada, QA sintetica curada y viñetas clinicas sinteticas. No se detallan en la informacion proporcionada el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La version GGUF se genero con llama.cpp (commit 08dc1ce) mediante `convert_hf_to_gguf.py`, `llama-imatrix` y `llama-quantize`. La importance matrix se calculo sobre 300 conversaciones (408k tokens) renderizadas con la plantilla de chat, lo que orienta la cuantizacion hacia el dominio clinico conversacional. La plantilla de chat utilizada es la de Apertus de llama.cpp (`models/templates/Apertus-8B-Instruct.jinja`), que reproduce el formato original y es compatible con `llama-server`, que no acepta la plantilla original del modelo.

## Capacidades

- Generacion de texto en dominio medico y clinico: respuestas a preguntas, explicaciones y viñetas clinicas.
- Razonamiento sobre casos clinicos sinteticos y QA curada del corpus MeditronFO.
- Conversacion multi-turno mediante plantilla de chat compatible con llama.cpp (`--jinja`).
- Inferencia local en CPU y GPUs pequenas gracias a la cuantizacion Q4_K_M.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia a la formacion medica: el modelo puede generar explicaciones y responder preguntas de QA clinica del corpus, sirviendo como herramienta de estudio en entornos con recursos limitados gracias a su tamano de 5,1 GB.
- Triaje conversacional de bajo riesgo: integrado en un chatbot local con llama-server, puede mantener conversaciones multi-turno para recoger sintomas y orientar, siempre con supervision humana y verificacion posterior.
- Prototipado de aplicaciones sanitarias en portatiles: al ejecutarse en CPU con llama.cpp, permite a desarrolladores probar flujos clinicos sin infraestructura GPU dedicada.
- Generacion de viñetas clinicas sinteticas: util para aumentar datasets de entrenamiento o pruebas en pipelines de investigacion, dado que el modelo fue entrenado con viñetas sinteticas del mismo corpus.
- Evaluacion de modelos medicos: el proyecto se presenta como pipeline auditable, por lo que el modelo sirve como referencia reproducible en experimentos de evaluacion clinica.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente, los datos de pacientes no salen del dispositivo, lo que facilita cumplimiento en escenarios sensibles.
- Educacion y divulgacion sanitaria: generacion de material explicativo en ingles para pacientes o estudiantes, con revision profesional obligatoria.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente al modelo en bf16, no benchmarks de tareas clinicas. Se reproducen a continuacion:

| Metrica (Q4_K_M vs bf16) | Valor |
|---|---:|
| Divergencia KL media | 0,051 |
| Mismo token top-1 | 91,1% |
| Ratio de perplejidad | 1,055 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible para esta version GGUF; el autor remite al modelo base y al preprint para la evaluacion completa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,1 GB para el archivo Q4_K_M, mas overhead de contexto; con ventanas de contexto amplias puede requerir 6-8 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM; en CPUs modernas funciona con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), con soporte de Apertus requerido; Ollama y otros runners basados en llama.cpp son compatibles si incorporan dicha version.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Apertus-8B-MeditronFO-GGUF (este) | 8,05B | no disponible | Apache 2.0 | GGUF Q4_K_M | Medico, fully open, cuantizado |
| Apertus-8B-MeditronFO (base) | 8,05B | no disponible | Apache 2.0 | safetensors | Version completa en bf16 |
| Otros LLM medicos de ~8B | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El contenido generado puede no ser factualmente exacto, logicamente consistente o estar libre de sesgos presentes en los datos de entrenamiento.
- El modelo esta especializado en medicina y debe usarse como herramienta de asistencia, no como fuente definitiva; toda informacion importante debe verificarse.
- Solo soporta ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias clinicas y desaconseja el uso como sustituto de juicio medico.
- La cuantizacion Q4_K_M introduce una divergencia media de KL de 0,051 y un 8,9% de discrepancias en el token top-1 respecto a bf16, lo que puede afectar a tareas sensibles.
- Requiere una build de llama.cpp con soporte de Apertus; versiones antiguas no cargaran el modelo.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EPFLiGHT/Apertus-8B-MeditronFO-GGUF
- Modelo base: https://huggingface.co/EPFLiGHT/Apertus-8B-MeditronFO
- Coleccion MeditronFO: https://huggingface.co/collections/EPFLiGHT/meditronfo
- Dataset: https://huggingface.co/datasets/EPFLiGHT/fully-open-meditron
- Preprint: https://arxiv.org/abs/2605.16215
- GitHub: https://github.com/EPFLiGHT/FullyOpenMeditron
- Web del proyecto: https://meditron.light-laboratory.org/
- Laboratorio LiGHT: https://www.light-laboratory.org/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
