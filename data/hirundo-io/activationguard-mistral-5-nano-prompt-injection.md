# hirundo-io/activationguard-mistral-5-nano-prompt-injection

## Resumen

ActivationGuard Mistral 5 Nano Prompt Injection es un modelo guardrail publicado por hirundo-io y especializado en la deteccion de ataques de prompt injection. No es un modelo generativo de proposito general, sino un clasificador derivado por fine-tuning del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, orientado a filtrar entradas y salidas maliciosas en pipelines de LLM.

El repositorio ocupa apenas 0,2 GB, lo que sugiere que se distribuye una cabeza o adaptador de clasificacion y no los pesos completos del modelo base de 95B parametros. La ficha tecnica publicada apenas incluye metadatos: no hay informacion sobre arquitectura interna, contexto, cuantizaciones ni idiomas soportados.

Su relevancia actual reside en la proliferacion de despliegues con tool calling y agentes, donde la prompt injection es una de las superficies de ataque mas criticas. El acceso esta restringido (gated) y la licencia es propietaria (hirundo-activationguard-guard-license), por lo que su uso en produccion exige revisar condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de mistralai/NemoChonk-Nano-95B-A7B-Preview) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | hirundo-activationguard-guard-license (acceso restringido) |
| Formato de pesos | no disponible (tamano del repo: 0,2 GB) |

## Arquitectura y entrenamiento

La informacion disponible solo indica que el modelo deriva del checkpoint mistralai/NemoChonk-Nano-95B-A7B-Preview mediante fine-tuning, segun los tags `base_model:finetune`. El nombre del modelo base sugiere una arquitectura Mixture of Experts con 95B parametros totales y 7B activos, aunque no se confirma en la ficha.

No se han publicado detalles sobre el dataset de entrenamiento, numero de tokens, composicion de los datos, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas. El tag `activationguard` apunta a una aproximacion basada en activaciones internas para la deteccion, pero no hay documentacion que lo confirme.

## Capacidades

- Deteccion de prompt injection: es el proposito declarado del modelo, segun su nombre y tags (`prompt-injection`, `guardrail`, `safety`).
- Funcion de guardrail: filtrado de entradas o salidas en pipelines de LLM.
- Integracion con vLLM: el tag `vllm` indica compatibilidad prevista con ese motor de inferencia.
- Capacidades generativas, de razonamiento o de codigo: no disponibles.
- Tool calling y agentes: no disponible.
- Capacidades multilingues: no disponible.
- Otras capacidades especiales: no disponible.

## Casos de uso

- Filtrado de entradas en chatbots: colocar el guardrail delante del modelo principal para bloquear intentos de prompt injection antes de que lleguen al LLM.
- Proteccion de agentes con tool calling: inspeccionar mensajes de usuario y resultados de herramientas para evitar manipulacion de acciones.
- Moderacion en APIs publicas: clasificar prompts entrantes en servicios expuestos a terceros y rechazar patrones maliciosos.
- Saneamiento de datos RAG: analizar documentos recuperados antes de insertarlos en el contexto del modelo.
- Evaluacion en pipelines de CI: ejecutar baterias de prompts maliciosos contra el guardrail para medir su tasa de deteccion.
- Defensa en profundidad: combinarlo con otros filtros (reglas, clasificadores) en despliegues sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 0,2 GB, pero se desconoce si requiere cargar el modelo base de 95B.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (por tag), resto no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ActivationGuard Mistral 5 Nano Prompt Injection | no disponible | no disponible | hirundo-activationguard-guard-license | gated |
| Llama Guard (Meta) | no disponible en esta ficha | no disponible | Llama license | abierta |
| NeMo Guardrails (NVIDIA) | framework, no modelo | no disponible | Apache 2.0 (framework) | abierta |

No se dispone de datos comparativos de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado; al ser un clasificador, el riesgo relevante son falsos positivos y falsos negativos, sin datos publicados.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia: propietaria (hirundo-activationguard-guard-license), acceso gated; revisar condiciones antes de uso comercial.
- Sin benchmarks ni documentacion tecnica publicada: no se puede validar su eficacia en produccion.
- Repo de 0,2 GB: verificar si requiere el modelo base de 95B para funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/hirundo-io/activationguard-mistral-5-nano-prompt-injection
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
