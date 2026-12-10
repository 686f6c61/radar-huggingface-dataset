# narangankit86/verran-tender-gym-qwen3.5-9b

## Resumen

Verran Tender Gym investigator es un ajuste fino del modelo Qwen3.5-9B, desarrollado por narangankit86 para la competicion White Circle Halo (pista de post-entrenamiento). Se trata de un agente auditor de contratacion publica: recibe una tarea (una queja, una alerta de precios, la revision de una empresa u oficial) y acceso SQL de solo lectura a las cuentas de una agencia de obra publica, investiga en un maximo de 12 llamadas a herramientas y reporta el bid rigging (ofertas de cobertura) o las compras fragmentadas que encuentre, junto con las consultas que evidencian cada senal de alarma.

El modelo parte de la arquitectura Qwen3.5-9B (9.409.813.744 parametros reales en safetensors) y se entrena en dos fases: un ajuste supervisado con LoRA sobre 301 investigaciones correctas generadas por Qwen3.8-27B, seguido de un GRPO ambiental en Halo con recompensas basadas en la calificacion del propio gimnasio. El resultado es un modelo especializado que supera a su profesor de 27B en las metricas del entorno (F2 0.59 frente a 0.55) con un tercio de los parametros.

Es relevante porque demuestra que el post-entrenamiento con RL sobre entornos verificables puede llevar a un modelo de 9B a superar a uno de 27B en una tarea de dominio estrecho, y porque aborda un caso de uso real (deteccion de fraude en contratacion publica) con un protocolo de evaluacion reproducible. La licencia es Apache-2.0 y el formato de pesos es safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B, ajuste fino con LoRA) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer Qwen3.5-9B. El entrenamiento se realizo en dos etapas. Primero, un ajuste supervisado con LoRA de rango 64 durante 5 epocas sobre 301 investigaciones calificadas como correctas por Qwen3.8-27B (Apache-2.0, servido por Nebius Token Factory), incluyendo el razonamiento: 121 casos de ofertas de cobertura, 135 compras fragmentadas y 45 tareas correctamente dejadas sin investigar, extraidas de 84 mundos de entrenamiento sin solapamiento con los mundos de validacion o test.

La segunda etapa consistio en GRPO ambiental dentro de Halo (LoRA de rango 64, 6 tareas x 8 intentos por paso, con la mezcla natural de aproximadamente una tarea de fraude de cada cinco), recompensado por la calificacion del gimnasio: hasta +1 por un hallazgo acreditado, -2 por un fallo, +0.15 por un "nada encontrado" correcto y entre -0.45 y -0.75 por una falsa alarma. Los pesos publicados son los fusionados en el paso 22. Ambas etapas se ejecutaron en Modal (SFT en una H200; GRPO en dos H100/H200).

## Capacidades

- Investigacion agentica multi-paso: ejecuta hasta 12 llamadas a herramientas para resolver una tarea de auditoria.
- Uso de herramientas: dispone de dos herramientas, `run_sql` (consultas SQL de solo lectura) y `search_text` (busqueda textual).
- Razonamiento con etiquetas think: el entrenamiento supervisado incluyo el razonamiento del profesor.
- Deteccion de fraude en contratacion publica: identifica ofertas de cobertura (bid rigging) y compras fragmentadas.
- Salida estructurada: responde con un unico objeto JSON `{"findings": [...]}`.
- Capacidad de abstenerse: reporta "nada encontrado" cuando la tarea no presenta fraude en el ambito evaluado.
- Trazabilidad: adjunta las consultas que evidencian cada senal de alarma.

## Casos de uso

- Auditoria de ofertas de cobertura en licitaciones publicas: el modelo consulta las tablas de licitaciones y adjudicaciones via `run_sql` para detectar patrones de ofertas coordinadas y devuelve las consultas que sustentan cada hallazgo, lo que permite a un auditor humano revisar la evidencia.
- Deteccion de compras fragmentadas: ante una alerta de precios o una queja, investiga si un contrato se dividio en adjudicaciones menores para eludir umbrales de licitacion, usando busquedas textuales y consultas agregadas.
- Triaje de denuncias: recibe una queja ciudadana o interna y decide en pocos pasos si merece investigacion, dejando constancia de las consultas realizadas en caso negativo.
- Revision de empresas u oficiales concretos: dada una firma o un funcionario, rastrea su historial de adjudicaciones y posibles conflictos en las 13 tablas del entorno.
- Generacion de pistas para equipos de compliance: los hallazgos, con su evidencia SQL, sirven como punto de partida para una investigacion formal, no como conclusion.
- Evaluacion y benchmarking de agentes de auditoria: el modelo y su gimnasio permiten reproducir la evaluacion (F2, falsas alarmas, precision, recall) y comparar variantes de post-entrenamiento.
- Prototipado de agentes con tool calling en dominios regulados: sirve como referencia de como estructurar un agente que debe justificar cada conclusion con consultas verificables.

## Benchmarks y rendimiento

Resultados sobre 64 tareas held-out de 12 mundos de test no vistos en entrenamiento, 4 intentos cada una, temperatura 1.0. Una captura es un caso de fraude acreditado con su evidencia; una falsa alarma es cualquier hallazgo en una tarea sin fraude. El conjunto de test contiene todas las tareas de fraude de sus mundos (36% de las tareas) y las metricas se calculan con la mezcla natural de los mundos (21.7% de fraude).

| Modelo | F2 | F2 a 5% fraude | F2 a 1% fraude | Calificacion media | Falsas alarmas | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-9B sin entrenar | 0.12 | 0.05 | 0.01 | -0.61 | 56% | 0.07 | 0.15 | 0.10 |
| Qwen3.8-27B (profesor) | 0.55 | 0.25 | 0.06 | -0.19 | 54% | 0.27 | 0.74 | 0.40 |
| 9B ensenado (SFT) | 0.59 | 0.33 | 0.10 | -0.13 | 30% | 0.39 | 0.67 | 0.49 |
| 9B ensenado + GRPO (este modelo) | 0.59 | 0.35 | 0.11 | -0.06 | 26% | 0.42 | 0.66 | 0.51 |

En 12 mundos de validacion (tambien held-out) el modelo obtiene F2 0.59 frente a 0.55 del profesor y F1 0.52 frente a 0.43.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 9.409.813.744 parametros, en FP16 requiere aproximadamente 18.8 GB de pesos (el tamano del repo es 18.8 GB); en cuantizacion de 8 bits rondaria los 9-10 GB y en 4 bits unos 5-6 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: el autor entreno con H200 y H100/H200 en Modal; para inferencia en FP16 se necesita una GPU con al menos 24 GB (RTX 3090/4090, A10G, L4 con cuantizacion).
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizacion de 8 o 4 bits; en FP16 requiere 24 GB o mas.
- Opciones de despliegue: al ser un modelo de pesos safetensors con arquitectura Qwen3.5, es compatible con stacks estandar (vLLM, TGI, llama.cpp/Ollama previa conversion a GGUF). El flujo de evaluacion oficial usa un checkout de Halo con `tender_gym/` y la variable `OPENAI_API_KEY` para el juez del grader.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F2 (test) | F1 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Verran Tender Gym investigator (este modelo) | 9.4B | no disponible | 0.59 | 0.51 | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (base sin entrenar) | 9.4B | no disponible | 0.12 | 0.10 | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (profesor) | 27B (aprox.) | no disponible | 0.55 | 0.40 | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos evaluados en la model card; no se dispone de datos de otros agentes de auditoria comparables.

## Limitaciones y advertencias

- Entrenado y evaluado sobre mundos sinteticos de un unico proceso (licitaciones publicas, 13 tablas) y dos esquemas de fraude; la rotacion de ofertas esta en los mundos pero no en las tareas.
- Aproximadamente una cuarta parte de sus informes en tareas sin fraude siguen levantando un hallazgo; a tasas de fraude reales la precision es baja (0.12 al 5% de fraude), por lo que sus hallazgos son pistas para un auditor, no conclusiones.
- El juez de la calificacion es gpt-6-luna y las puntuaciones requieren una clave de OpenAI, lo que introduce dependencia de un servicio externo en la evaluacion.
- No se publican datos sobre sesgos, idiomas soportados ni longitud de contexto; el modelo espera el prompt de sistema del gimnasio y las dos herramientas concretas, por lo que su comportamiento fuera de ese protocolo no esta caracterizado.
- Riesgo de alucinacion en las consultas o en la evidencia reportada no cuantificado mas alla de las metricas de falsas alarmas.
- Licencia Apache-2.0 permite uso comercial, pero la utilidad practica esta acotada al dominio de auditoria de contratacion publica descrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/narangankit86/verran-tender-gym-qwen3.5-9b
- Dataset de entrenamiento: https://huggingface.co/datasets/narangankit86/verran-tender-gym-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
