# heresy-org/Qwen3.8-27B-SCA-heresy-GGUF

## Resumen

Qwen3.8-27B-SCA-heresy-GGUF es una version cuantizada en formato GGUF de heresy-org/Qwen3.8-27B-SCA-heresy, un modelo derivado de Qwen/Qwen3.8-27B al que se ha aplicado una tecnica de abliteracion denominada Sparse Column Abliteration (SCA) mediante la herramienta Heretic v2.2.0.dev0. El objetivo de la modificacion es eliminar los mecanismos de rechazo del modelo original manteniendo minimamente degradada su distribucion de salida; la propia model card reporta 2 rechazos sobre 101 prompts de prueba frente a los 101/101 del modelo original, con una divergencia KL de 0.0461. El modelo es un modelo denso de 27.320.697.856 parametros, multimodal nativo (image-text-to-text) y con licencia Apache 2.0.

El modelo resuelve el problema de los rechazos conversacionales en tareas de investigacion abierta, generacion de contenido sin restricciones y evaluacion de seguridad de LLM. Es relevante para desarrolladores e investigadores que necesitan un modelo de 27B con vision, thinking control configurable y sin filtros de contenido para investigar comportamientos modelo sensibles a la alineacion, analisis de robustez de RLHF o generacion de contenido creativo sin rechazos. La cuantizacion GGUF del repo (17.9 GB en total) permite ejecutarlo en hardware consumer y en motores de inferencia locales.

El modelo hereda las capacidades de Qwen3.8-27B: comprension de imagenes y videos, tareas agenticas de largo horizonte, thinking mode configurable y soporte de nichto de reasoning con `reasoning_effort` y `preserve_thinking`. Al ser una version abliterada, su comportamiento conversacional difiere del original en prompts sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language), no MoE |
| Parametros totales | 27.320.697.856 (metadatos Hub) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (Qwen3.8-27B indica contexto larga, la hosted lleva 1M por defecto) |
| Tipos de cuantizacion | GGUF (cuantizaciones multiples del repo; imatrix en los tags) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo base en safetensors/Transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un modelo denso de 27B de parametros construido sobre la arquitectura de Qwen3.5, con capacidades nativas de vision-lenguaje (procesa imagenes y videos). No es un modelo MoE. Incorpora thinking control flexible: el modo de razonamiento esta activado por defecto, puede desactivarse por peticion, la profundidad de razonamiento se regula con `reasoning_effort` y el contexto de razonamiento de mensajes historicos se preserva con `preserve_thinking`. La model card menciona compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.

Sobre esa base, heresy-org aplico Sparse Column Abliteration (SCA) con Heretic v2.2.0.dev0. Los parametros de la modificacion son: policy benign-aware, window_lo 0.38, window_hi 1.00, fraction 0.0103, alpha 21.26, ventana de capas 24-64, column_budget 15551 y columns_selected 10297. Los datos detallados de entrenamiento (numero de tokens, composicion del dataset, ajuste con RLHF/DPO) del modelo original no se detallan en la informacion proporcionada. El proceso de abliteracion es una modificacion post-entrenamiento sobre pesos, no un reentrenamiento.

## Capacidades

- Generacion de texto en conversaciones multi-turno.
- Comprension de imagenes y videos (pipeline image-text-to-text).
- Codigo y trabajo profesional (mejoras declaradas en coding, professional work y research en la generacion Qwen3.8).
- Tareas agenticas y multi-step reasoning con planificacion autonoma y manejo de retroalimentacion del entorno.
- Thinking mode con control flexible: activado por defecto y desactivable por peticion; profundidad ajustable con `reasoning_effort`; retencion de razonamiento historico con `preserve_thinking`.
- Compatibilidad con herramientas no confirmada de forma explicita en la informacion; la version hosted de Qwen Cloud menciona "official built-in tools".
- Capacidades multilingues: no disponibles en los metadatos del repo.
- Comportamiento sin rechazos (decensored/abliterated): 2/101 rechazos frente a 101/101 del original.

## Casos de uso

- Investigacion de seguridad y robustez de alineacion: el modelo permite estudiar el efecto de la abliteracion SCA comparando su distribucion de salida con la del Qwen3.8-27B original (divergencia KL 0.0461), util en estudios sobre ataque de jailbreak equivalentes.
- Atencion al cliente automatizada sin fricciones conversacionales: gestiona conversaciones multi-turno con modo de razonamiento configurable por peticion, evitando rechazos en consultas de dominio legitimo que suelen disparar falsos positivos en modelos muy alineados.
- Generacion de codigo y soporte en pipelines de desarrollo: las mejoras de coding y compatibilidad con harnesses de desarrollo de Qwen3.8 se trasladan al modelo abliterado, util en integracion con herramientas locales via GGUF.
- Analisis de imagenes y videos en flujos de documentacion tecnica: al ser un modelo vision-language nativo, permite extraer contenido de capturas, diagramas o grabaciones y generar resumenes en un pipeline local.
- Tareas agenticas de largo horizonte: planificacion autonoma y manejo de feedback del entorno para agentes que ejecutan tareas multi-paso, con control de esfuerzo de razonamiento para balancear latencia y calidad.
- Generacion de contenido creativo y educativo sin restricciones: escritura de ficcion, guiones o material divulgativo en areas donde el modelo alineado rechaza sistematicamente la peticion.
- Evaluacion local en hardware consumer via cuantizacion GGUF: el repo de 17.9 GB permite desplegar el 27B con llama.cpp o Ollama sin depender de API en la nube.

## Benchmarks y rendimiento

La model card reporta resultados de PIQA del proceso de abliteracion, junto a los rechazos y la divergencia KL. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible.

| Metrica | Este modelo (Trial 118) | Qwen3.8-27B original |
|---|---|---|
| Rechazos | 2/101 | 101/101 |
| Divergencia KL | 0.0461 | 0 (por definicion) |
| PIQA acc | 0.8112 | 0.8112 |
| PIQA acc_stderr | 0.0091 | 0.0091 |
| PIQA acc_norm | 0.8166 | 0.8139 |
| PIQA acc_norm_stderr | 0.0090 | 0.0091 |

Otros trials del proceso SCA reportan rechazos entre 3/101 y 9/101 con divergencias KL entre 0.0450 y 0.0360, y PIQA acc_norm en el rango 0.8172-0.8183. El modelo no ha sido evaluado con benchmarks adicionales de razonamiento o codigo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma precisa en la informacion; para un modelo denso de 27B en GGUF, el peso en disco es 17.9 GB en el repo, lo que sugiere cuantizaciones de ~5-6 bits y un requisito practico en torno a 20-24 GB de VRAM para el formato cuantizado, y mas para precision completa.
- GPU recomendadas: no disponibles explicitamente; por tamano, la clase de 24 GB consumer (RTX 4090/5090) o profesionales (A6000, L40S, A100 40GB, H100) es el rango habitual.
- Cabe en GPU consumer: si, con cuantizacion (el repo GGUF de 17.9 GB esta pensado para ello), en GPUs de 24 GB o superiores.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM, SGLang y TokenSpeed mencionados para el modelo base en formato Transformers; Transformers para el repo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heresy-org/Qwen3.8-27B-SCA-heresy-GGUF | 27.3B denso | no disponible | Rechazos 2/101, KL 0.0461, PIQA acc_norm 0.8166 | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.8-27B (original) | 27B denso | hosted con 1M por defecto | Rechazos 101/101, PIQA acc_norm 0.8139 | Apache 2.0 | Transformers/HF, Qwen Cloud |
| heresy-org/Qwen3.8-27B-SCA-heresy (base del GGUF) | 27.3B denso | no disponible | Mismo proceso SCA | Apache 2.0 | HF, formato Transformers |

No se dispone de datos de comparativas con otros modelos abliterados o de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion SCA elimina mecanismos de rechazo; el modelo puede generar contenido sensible, inapropiado o ilegal segun el contexto, y debe desplegarse con salvaguardas propias si se usa en produccion.
- La divergencia KL de 0.0461 implica una deriva de la distribucion original; el impacto en tareas fuera de PIQA no esta cuantificado.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; los modelos abliterados pueden aumentar la generacion de contenido plausible pero incorrecto en areas reguladas.
- Sesgos conocidos: no disponibles en la informacion; hereda los sesgos del base Qwen3.8-27B.
- Limitaciones de idioma: no se declaran idiomas soportados en los metadatos del repo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros en escenarios orientados al publico conlleva responsabilidad legal y de seguridad por parte del operador.
- La cuantizacion GGUF introduce perdida adicional de precision frente al repo base en Transformers; las evaluaciones de PIQA se reportan sobre el proceso SCA, no sobre la cuantizacion GGUF.
- La informacion del repo indica pocas descargas (29) y 0 likes, lo que sugiere escasa validacion comunitaria hasta la fecha (28-29 de diciembre de 2026).

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/heresy-org/Qwen3.8-27B-SCA-heresy-GGUF
- Modelo base SCA: https://huggingface.co/heresy-org/Qwen3.8-27B-SCA-heresy
- Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic: https://heretic-project.org
- Qwen Cloud overview: https://www.qwencloud.com/models/qwen3.8-27b
