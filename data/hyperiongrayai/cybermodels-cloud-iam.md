# HyperionGrayAI/cybermodels-cloud-iam

## Resumen

HyperionGrayAI/cybermodels-cloud-iam (v0.4) es un adaptador LoRA de especializacion en seguridad defensiva publicado por Hyperion Gray sobre el modelo base Qwen/Qwen3-Coder-Next. Su dominio concreto es la gestion de identidades y accesos en la nube (IAM): politicas de privilegio minimo, federacion OIDC/STS, IMDSv2, prevencion de confused deputy y salvaguardas de almacenamiento. El adaptador se entrenó con una metodologia denominada GPUless native averaged MeZO + pTPU VNNI, con adaptacion rank-4 dispersa sobre `lm_head` y sin fuga de pasajes entre los splits de entrenamiento y evaluacion.

El artefacto es un PEFT LoRA distribuido en safetensors junto con una indice offline SQLite FTS5 (`references.sqlite`) y ficheros de trazabilidad (`eval/scores.json`, `release.json`). Es relevante porque representa un enfoque de bajo coste computacional (sin GPU dedicada) para especializar un modelo de codigo grande en conocimiento tecnico verificable y con atribucion de fuentes. Su alcance declarado es estrictamente defensivo: no cubre ofensiva, explotacion ni desarrollo de malware.

El modelo tiene 23 descargas y 0 likes en el momento de la consulta, con fecha de creacion el 21 de diciembre de 2026 y actualizacion el 22 de diciembre de 2026. El tamano del repositorio se reporta como 0.0 GB (redondeo por debajo del umbral de visualizacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-Coder-Next; adaptacion rank-4 dispersa sobre `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; el repo reporta 0.0 GB redondeados) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; limitada por el modelo base Qwen/Qwen3-Coder-Next |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo no es una red desde cero, sino un adaptador LoRA de rango 4 aplicado de forma dispersa sobre la capa `lm_head` del modelo base Qwen/Qwen3-Coder-Next. Se distribuye mediante la libreria `peft`, por lo que requiere cargar el base model completo y superponer el adaptador. Junto al adaptador se incluye un indice offline en SQLite con FTS5 para recuperacion lexica de referencias, lo que permite operar en modo RAG local sin acceso a red.

El entrenamiento se realizo con una tecnica que el autor denomina "GPUless native averaged MeZO + pTPU VNNI": optimizacion sin gradientes (MeZO, zeroth-order) con promediado nativo y aceleracion con instrucciones VNNI sobre pTPU, sin necesidad de GPU dedicada. El autor declara ausencia total de fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion ("zero train/test passage leakage"), lo que refuerza la validez de las cifras de evaluacion publicadas. No se informa del numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto tecnico especializada en seguridad defensiva en la nube.
- Conocimiento de IAM: politicas de privilegio minimo, federacion OIDC/STS, proteccion de metadatos IMDSv2.
- Prevencion de confused deputy y salvaguardas de almacenamiento (storage guardrails).
- Higiene de credenciales y defensa de infraestructura.
- Ingestion de contexto factual mediante recuperacion FTS5 sobre el indice `references.sqlite` incluido.
- Generacion asistida por modelo base de codigo y configuracion (heredada de Qwen3-Coder-Next).
- Soporte de tool calling y agentes: no disponible (no declarado explicitamente para el adaptador).
- Capacidades multilingues: limitadas al ingles declarado (`en`).
- Modo de razonamiento extendido: no disponible (no declarado).

## Casos de uso

- Revision de politicas IAM: dado un documento de politica, el modelo propone una version con privilegio minimo y justifica cada permiso retirado, empleando el indice FTS5 para localizar referencias relevantes.
- Asistente interno de guardia para DevOps: responde consultas sobre configuracion OIDC/STS, IMDSv2 y buenas practicas de credenciales en entornos cloud con un modelo que puede ejecutarse sobre infraestructura ligera.
- Auditoria automatizada de configuraciones de almacenamiento: genera reglas y recomendaciones de salvaguardas para buckets y volumenes a partir de descripciones textuales.
- Generacion de documentacion de seguridad: redacta runbooks y guias de respuesta centrados en identidad y acceso, apoyandose en el conocimiento del dominio.
- Evaluacion de confused deputy en flujos delegados: el modelo explica patrones de riesgo y propone mitigaciones aplicables a politicas de confianza.
- Integracion en pipelines de cumplimiento: alimenta revisiones documentales donde se necesita conocimiento tecnico especializado sin depender de un proveedor externo, gracias al artefacto offline (indice SQLite + LoRA).

## Benchmarks y rendimiento

Los unicos resultados publicados por el autor en la model card son de evaluacion propia sobre su conjunto retenido:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 265 | 31.70% | 36.23% | 4.326 | 4.159 |
| Con recuperacion FTS5 (`test-rag`) | 613 | 63.78% | 65.58% | 2.374 | 2.276 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: no disponible para el adaptador aislado; depende del modelo base Qwen/Qwen3-Coder-Next cargado en precision completa o cuantizado.
- GPU recomendadas: no disponibles; el adaptador se ha entrenado con la tecnica "GPUless" declarada por el autor, pero la inferencia requiere los requisitos del modelo base.
- Encaje en GPU de consumo: no disponible de forma especifica; dependera del modelo base y de la cuantizacion elegida.
- Opciones de despliegue: PEFT sobre transformers para el adaptador; frameworks como vLLM, TGI, llama.cpp u Ollama no estan declarados en la informacion disponible. El indice de recuperacion (`references.sqlite`) puede integrarse con cualquier pipeline de RAG local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-cloud-iam | No disponible (LoRA sobre Qwen3-Coder-Next) | No disponible (base) | 36.23% Top-1 sin RAG, 65.58% con RAG (evaluacion propia) | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3-Coder-Next (modelo base) | No disponible | No disponible | Referencias base en la evaluacion: 31.70% / 63.78% Top-1 | No disponible en esta ficha | Hugging Face |
| Otros adaptadores de seguridad defensiva de Hyperion Gray (p. ej. v0.4) | No disponibles | No disponibles | No disponibles | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de seguridad defensiva de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo declara unicamente ingles (`en`); el rendimiento en castellano no esta evaluado.
- Ambito restringido: solo seguridad defensiva y sistemas; el autor lo declara estrictamente, por lo que su uso en tareas generales de codigo puede verse degradado frente al base.
- Riesgo de alucinacion: no se informa de evaluaciones de fidelidad salvo las tasas Top-1 y NLL indicadas; la recuperacion FTS5 es lexica y sensible a la formulacion de la consulta.
- Requiere el modelo base Qwen/Qwen3-Coder-Next para su uso efectivo; la licencia final depende de la combinacion de ambas (Apache 2.0 del adaptador y la del base).
- Datos de configuracion: no se detallan tokens de entrenamiento, composicion ni parametros de inferencia recomendados; el adaptador se ha entrenado con una tecnica experimental (MeZO + pTPU VNNI) por lo que la reproducibilidad puede ser limitada.
- Uso comercial: permitido por la licencia Apache 2.0 del adaptador, sujeto a la licencia del modelo base.
- Cifras de evaluacion internas y con conjuntos pequenos (265 y 613 tokens); deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-cloud-iam
- Dataset de equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
