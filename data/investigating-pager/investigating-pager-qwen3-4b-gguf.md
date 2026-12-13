# investigating-pager/investigating-pager-qwen3-4b-GGUF

## Resumen

Investigating Pager (Qwen3-4B, v5b) GGUF Q4_K_M es una cuantización en formato GGUF del modelo investigating-pager/investigating-pager-qwen3-4b, publicada por el mismo autor bajo el identificador investigating-pager. Se trata de una copia de 2,5 GB preparada con llama.cpp para ejecutarse en CPU de portátil, derivada de un ajuste fino (LoRA) sobre Qwen3-4B orientado a uso de herramientas (tool-use) e investigación de incidentes (incident-response). El modelo fue entrenado con Halo y se publica en el contexto de la competición White Circle Halo Competition, en la pista `ft-hf`.

El modelo base cuenta con 4.022.468.096 parámetros (aproximadamente 4B) y mantiene el tokenizador intacto tras el entrenamiento LoRA, según indica la model card. La cuantización Q4_K_M reduce el peso a 2,5 GB, lo que permite servir el modelo con `llama-server` en hardware de consumo sin GPU dedicada. La licencia es Apache-2.0, igual que la del modelo completo.

La relevancia de esta ficha radica en que documenta una variante cuantizada pensada para despliegue ligero de un modelo especializado en flujos de investigación de incidentes y llamada a herramientas, con una validación comparativa frente al modelo completo en bf16 sobre tres splits de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen3-4B; arquitectura transformer presumible, no confirmada en la informacion) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: `v5b-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Se sabe que el modelo original investigating-pager/investigating-pager-qwen3-4b fue entrenado con Halo y que esta copia GGUF se genero con `convert_hf_to_gguf.py` en bf16 y posteriormente se cuantizo con `llama-quantize Q4_K_M`, reutilizando los archivos del tokenizador del modelo base. El entrenamiento fue mediante LoRA, lo que deja el tokenizador sin cambios.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card menciona que 95 filas de entrenamiento del modelo completo provienen de datos OpenRCA con licencia CC BY-NC 4.0, lo que constituye una advertencia relevante para uso comercial. El sha256 del archivo GGUF es `9b80717ccdc671268cc3ca6700f28897dcac94e16c15336fa026e4d7fae3b39e`.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Uso de herramientas y function calling (tag `tool-use`); la model card indica servirlo con `llama-server -m v5b-Q4_K_M.gguf --jinja` para habilitar tool calling.
- Orientacion a investigacion de incidentes (tag `incident-response`).
- Integracion con llama.cpp y endpoints compatibles (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion.
- Modo thinking, vision o audio: no disponibles en la informacion.

## Casos de uso

- Investigacion de incidentes de seguridad: el modelo esta especializado (tag `incident-response`) y puede recibir contexto de alertas y registros mediante tool calling para correlacionar eventos y proponer hipotesis de causa raiz.
- Asistente de guardia (on-call) en portatil: al caber en 2,5 GB y ejecutarse en CPU con llama.cpp, permite consultas locales sin GPU en entornos con conectividad limitada.
- Automatizacion de triaje de tickets: con soporte de function calling via `--jinja`, puede invocar APIs internas para clasificar, enrutar o enriquecer incidencias.
- Analisis de datos OpenRCA en validacion: el modelo se evalua sobre splits `val`, `val_shared` y `val_metrics`, por lo que encaja en pipelines de evaluacion de razonamiento sobre metricas y telemetria.
- Prototipado rapido en local: su tamano reducido permite iterar sobre prompts y esquemas de herramientas sin coste de infraestructura cloud.
- Despliegue en endpoints compatibles: el tag `endpoints_compatible` sugiere su uso detras de servidores compatibles con la API de llama.cpp para integrarse en aplicaciones existentes.

## Benchmarks y rendimiento

La model card incluye una validacion comparativa entre el modelo completo en bf16 (transformers) y esta copia Q4_K_M (llama.cpp), sobre 100 elementos por split y 3 semillas, midiendo acierto con fundamento (grounded-correct, %). Parte de la diferencia se atribuye al stack de servicio distinto.

| Split | Modelo completo (bf16) | Q4_K_M |
|---|---:|---:|
| val | 82,7 | 87,3 |
| val_shared | 92,7 | 90,0 |
| val_metrics | 89,7 | 89,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el archivo Q4_K_M ocupa 2,5 GB y puede ejecutarse en CPU.
- GPU recomendadas: no disponibles en la informacion; al ser un modelo de 4B cuantizado a Q4_K_M, cabria en GPUs de consumo con suficiente VRAM, aunque no se confirma en la documentacion.
- Cabe en consumer GPU: previsiblemente si por tamano, pero no se aporta confirmacion ni lista de modelos.
- Opciones de despliegue: llama.cpp (`llama-server -m v5b-Q4_K_M.gguf --jinja`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion disponible es interna, frente al modelo completo en bf16 (ver seccion de benchmarks). No se aportan parametros, contexto ni rendimiento de alternativas como otros Qwen3-4B cuantizados.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Investigating Pager Q4_K_M | 4.022.468.096 | no disponible | Apache-2.0 | GGUF | Hugging Face |
| Modelo completo bf16 | 4.022.468.096 | no disponible | Apache-2.0 | safetensors | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- 95 filas de entrenamiento del modelo completo provienen de OpenRCA con licencia CC BY-NC 4.0, lo que puede restringir el uso comercial pese a la licencia Apache-2.0 del modelo; conviene revisar la dataset card.
- La validacion comparativa mezcla stacks de servicio distintos (transformers frente a llama.cpp), por lo que las diferencias no aislán el efecto de la cuantizacion.
- El modelo esta especializado en tool-use e incident-response; su rendimiento en tareas generales no esta documentado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto, lo que limita la evaluacion para produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion comunitaria.
- Solo se publica una cuantizacion (Q4_K_M); no hay variantes Q5, Q8 ni otras.
- La fecha de creacion indicada (2026-12-10) es futura respecto a la redaccion habitual, dato a verificar.

## Enlaces

- Modelo GGUF: https://huggingface.co/investigating-pager/investigating-pager-qwen3-4b-GGUF
- Modelo base: https://huggingface.co/investigating-pager/investigating-pager-qwen3-4b
- Dataset card de OpenRCA: no disponible en la informacion
- Paper, blog o demo: no disponibles en la informacion
