# danish-foundation-models/DFM-Mimir-v1.8-Mini-Helpful

## Resumen

DFM-Mimir-v1.8-Mini-Helpful es un modelo de lenguaje de aproximadamente 703 millones de parametros publicado por danish-foundation-models, la organizacion danesa centrada en modelos de lenguaje para lenguas nordicas. El modelo se distribuye en formato safetensors bajo acceso restringido (gated) en Hugging Face y esta etiquetado como `hrm_text`, `hrm-text` y `prefix-lm`, lo que apunta a una arquitectura de tipo Hierarchical Reasoning Model con formulacion prefix-LM, orientada a generacion de texto conversacional.

La variante "Helpful" sugiere un ajuste orientado a comportamiento asistencial (seguir instrucciones, responder de forma util), probablemente mediante fine-tuning supervisado o preferencias sobre una base Mimir v1.8. El modelo forma parte de la familia Mimir de DFM, cuyo objetivo es dotar al ecosistema danes y nordico de modelos abiertos con cobertura linguistica local, un nicho poco atendido por los grandes laboratorios.

La relevancia de esta ficha es doble: por un lado, documenta un modelo pequeno (sub-1000M) que puede ejecutarse en hardware de consumo; por otro, advierte de que la informacion publica disponible es muy limitada (sin model card detallada, sin benchmarks, sin licencia declarada en los metadatos), lo que condiciona cualquier evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRM (Hierarchical Reasoning Model) con formulacion prefix-LM |
| Parametros totales | 703.595.520 (~704M) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; no se publican GGUF) |
| Idiomas soportados | no disponible (tags indican `multilingual`, sin lista concreta) |
| Licencia | no disponible (acceso gated; requiere aceptar condiciones) |
| Formato de pesos | safetensors |
| Tamano del repo | 1,4 GB |
| Pipeline | text-generation |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El tag `hrm_text` / `hrm-text` identifica el modelo como instancia de Hierarchical Reasoning Model aplicada a texto. HRM es una familia arquitectonica que combina modulos recurrentes de alta y baja frecuencia temporal para razonamiento iterativo, en lugar de un transformer decoder puro. El tag `prefix-lm` indica que el modelo se entrena y evalua con atencion bidireccional sobre el prefijo (prompt) y causal sobre la continuacion, un esquema habitual en tareas de comprension y generacion condicionada.

No se dispone de informacion publica sobre el volumen de tokens de entrenamiento, la composicion del corpus, la presencia de RLHF/DPO ni las tecnicas de alineacion empleadas en la variante "Helpful". La organizacion DFM suele entrenar sobre corpora daneses y nordicos combinados con datos multilingues, pero no hay confirmacion en la informacion disponible para esta version concreta. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en modo conversacional (pipeline `text-generation`).
- Formulacion prefix-LM: atencion bidireccional sobre el prompt, adecuada para tareas de comprension y respuesta condicionada.
- Ajuste "Helpful": presumiblemente orientado a seguir instrucciones y responder de forma util, aunque no se detalla la metodologia.
- Soporte multilingue declarado por tag, sin lista explicita de idiomas.
- No consta soporte de tool calling, function calling ni modo agente.
- No consta soporte de vision, audio ni modo de razonamiento extendido (thinking).
- No consta soporte de contexto largo mas alla de lo que permita la arquitectura HRM.

## Casos de uso

- Asistente conversacional en danes para aplicaciones locales: un modelo de ~704M puede desplegarse en una sola GPU de consumo y ofrecer respuestas en lengua danesa alli donde los modelos grandes no cubren bien el idioma.
- Prototipado rapido de chatbots: el tamano reducido permite iterar en local con cuantizacion a 8 o 4 bits, sin depender de APIs externas.
- Investigacion en arquitecturas HRM: util como referencia reproducible para estudiar el comportamiento de modelos jerarquicos frente a transformers clasicos en tareas de texto.
- Generacion de texto asistida en entornos con requisitos de soberania de datos: al ser un modelo nordico abierto (bajo condiciones gated), encaja en proyectos que exigen no enviar datos a proveedores externos.
- Fine-tuning especifico de dominio: con 704M de parametros, el ajuste sobre corpus juridico, sanitario o administrativo danes es viable en una sola GPU de 24 GB.
- Evaluacion comparativa de modelos pequenos multilingues: sirve como baseline en estudios sobre calidad por idioma en el rango sub-1B.
- Educacion y demos: su tamano permite ejecutarlo en portatiles con GPU integrada para talleres y docencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~1,4 GB de pesos mas overhead de activaciones y KV cache; en la practica, 3-4 GB en GPU.
- VRAM estimada en cuantizacion 8 bits: ~0,8 GB de pesos; ~2 GB totales con overhead.
- VRAM estimada en cuantizacion 4 bits: ~0,4 GB de pesos; ~1,5 GB totales con overhead.
- GPU recomendadas: cualquier GPU con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090, A10, L4, A100, H100). El modelo es sobredimensionado para GPUs de datacenter, que lo ejecutaran con holgura.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas modernas y en muchas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (nativo, dado que solo hay safetensors), vLLM y TGI si la arquitectura HRM/prefix-LM esta soportada por esos motores (no confirmado); llama.cpp/Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles. Como referencia orientativa para ~700M en una RTX 4090 en FP16, cabria esperar decenas de miles de tokens por segundo en batch, pero no hay medicion publicada para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DFM-Mimir-v1.8-Mini-Helpful | ~704M | no disponible | no disponible (gated) | Hugging Face, acceso restringido | HRM + prefix-LM, foco nordico |
| Qwen2.5-0.5B-Instruct | ~494M | 32K (segun model card publica) | Apache 2.0 | Abierto | Transformer decoder, multilingue amplio |
| SmolLM2-360M-Instruct | ~362M | 8K (segun model card publica) | Apache 2.0 | Abierto | Transformer decoder, orientado a eficiencia |
| Gemma-2-2B-it | ~2,6B | 8K (segun model card publica) | Gemma Terms | Abierto con condiciones | Transformer decoder, calidad superior a costa de mas VRAM |

La comparativa es orientativa: no hay benchmarks publicados para DFM-Mimir-v1.8-Mini-Helpful que permitan situarlo frente a estos modelos en MMLU, HumanEval o GSM8K. La principal diferencia es la arquitectura HRM/prefix-LM y el foco en lenguas nordicas, frente a los transformers decoder estandar de los competidores.

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan datos de entrenamiento, sesgos ni evaluaciones, lo que dificulta una evaluacion de riesgos en produccion.
- Licencia no declarada en los metadatos y acceso gated: es imprescindible revisar las condiciones en Hugging Face antes de cualquier uso comercial; no se puede asumir permisividad.
- Riesgo de alucinacion: como todo modelo generativo de ~700M, la tasa de errores factuales es alta, especialmente en dominios especializados.
- Cobertura idiomatica incierta: el tag `multilingual` no especifica que idiomas ni con que calidad; el danes es el foco probable, pero no esta confirmado.
- Contexto desconocido: sin longitud de contexto declarada, no se puede garantizar el comportamiento en conversaciones largas.
- Arquitectura poco comun (HRM/prefix-LM): el soporte en motores de inferencia populares (vLLM, llama.cpp) no esta garantizado y puede requerir implementacion ad hoc.
- Sin cuantizaciones publicadas: no hay GGUF ni AWQ/GPTQ oficiales, lo que limita el despliegue en hardware modesto sin trabajo adicional de conversion.
- Versionado v1.8: al ser una version intermedia de una familia en desarrollo, la API y el comportamiento pueden cambiar en versiones posteriores.
- Sin senales de adopcion (0 descargas, 0 likes en el momento de la consulta): no hay evidencia de uso en produccion ni de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.8-Mini-Helpful
- Organizacion DFM en Hugging Face: https://huggingface.co/danish-foundation-models
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
