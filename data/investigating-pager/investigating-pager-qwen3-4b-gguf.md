# investigating-pager/investigating-pager-qwen3-4b-GGUF

## Resumen

Investigating Pager (Qwen3-4B, v5b) es un ajuste fino del modelo Qwen3-4B orientado a respuesta a incidentes y uso de herramientas (tool calling), desarrollado por el usuario investigating-pager en el contexto de la competicion White Circle Halo (pista `ft-hf`). El modelo base fue entrenado con la infraestructura Halo y este repositorio distribuye una copia cuantizada en formato GGUF Q4_K_M de 2,5 GB, pensada para ejecutarse en la CPU de un portatil mediante llama.cpp.

El modelo cuenta con 4.022.468.096 parametros en sus pesos completos y se distribuye bajo licencia Apache-2.0. Su proposito es servir como asistente especializado en tareas de diagnostico e investigacion de incidentes, con soporte explicito para llamadas a herramientas mediante la plantilla de chat de llama.cpp (`--jinja`). La relevancia actual radica en que ofrece un flujo de trabajo de agente local y ligero, sin necesidad de GPU, para escenarios de operaciones y respuesta a incidentes.

La informacion disponible sobre el entrenamiento, la arquitectura interna y los idiomas soportados es limitada: la model card solo detalla el proceso de conversion a GGUF, la cuantizacion y una validacion comparativa frente al modelo completo en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-4B; familia transformer, detalle no especificado en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: `v5b-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado con `convert_hf_to_gguf.py` en bf16 y `llama-quantize Q4_K_M`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni los detalles del ajuste. Se sabe que el modelo original (`investigating-pager/investigating-pager-qwen3-4b`) fue entrenado con Halo y que este repositorio contiene una conversion a GGUF realizada con `convert_hf_to_gguf.py` en precision bf16 seguida de una cuantizacion Q4_K_M con `llama-quantize`. El proceso de ajuste fue mediante LoRA, ya que la model card indica que el tokenizador permanece sin cambios respecto al modelo base.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que 95 filas de entrenamiento del modelo completo provienen de datos OpenRCA bajo licencia CC BY-NC 4.0, lo que constituye el unico dato concreto sobre los datos de entrenamiento. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` del repositorio.
- Uso de herramientas (tool calling / function calling), con soporte explicito mediante `llama-server -m v5b-Q4_K_M.gguf --jinja`.
- Orientacion a respuesta a incidentes (tag `incident-response`), con enfasis en tareas de diagnostico e investigacion.
- Capacidad de ejecucion local en CPU mediante llama.cpp, sin requerir GPU.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Razonamiento multi-paso y modo de pensamiento: no documentados en la informacion disponible.

## Casos de uso

- Asistente de respuesta a incidentes en local: el modelo puede ejecutarse en el portatil de un ingeniero de guardia mediante llama.cpp y gestionar consultas de diagnostico con llamadas a herramientas, sin depender de servicios en la nube ni de GPU.
- Automatizacion de triaje de alertas: integrado en un pipeline que recibe alertas y consulta metricas o logs mediante tool calling, el modelo puede clasificar y priorizar incidentes en entornos con recursos limitados.
- Agente de investigacion de causa raiz: con soporte de function calling, puede encadenar consultas a sistemas de observabilidad para reconstruir la secuencia de un fallo, aprovechando su especializacion en `incident-response`.
- Despliegue en entornos air-gapped: al ser un GGUF de 2,5 GB ejecutable en CPU, es adecuado para organizaciones que no pueden enviar datos de incidentes a APIs externas.
- Prototipado rapido de agentes: sirve como modelo de referencia para desarrolladores que quieran validar flujos de tool calling con llama-server antes de escalar a modelos mayores.
- Evaluacion comparativa de cuantizacion: el repositorio incluye una validacion frente al modelo completo en bf16, lo que permite usar esta copia como caso de estudio del impacto de Q4_K_M en tareas de respuesta a incidentes.

## Benchmarks y rendimiento

La model card incluye una validacion en splits de validacion (100 elementos cada uno, 3 semillas, metrica grounded-correct en porcentaje) comparando el modelo completo en bf16 (ejecutado con transformers) frente a esta copia Q4_K_M (ejecutada con llama.cpp). La propia model card advierte que parte de la diferencia se debe a la pila de servicio.

| Split | Modelo completo (bf16) | Q4_K_M |
|---|---:|---:|
| val | 82,7 | 87,3 |
| val_shared | 92,7 | 90,0 |
| val_metrics | 89,7 | 89,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el archivo GGUF Q4_K_M ocupa 2,5 GB en disco y en memoria.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecutarse en CPU de portatil mediante llama.cpp.
- Cabe en GPU consumer: si, cualquier GPU con al menos 2,5-3 GB de memoria libre puede alojar el archivo Q4_K_M, aunque no se documenta rendimiento en GPU.
- Opciones de despliegue: llama.cpp (`llama-server -m v5b-Q4_K_M.gguf --jinja` para tool calling); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo deriva de Qwen3-4B con 4.022.468.096 parametros, pero no se ofrecen cifras de rendimiento de Qwen3-4B ni de otros ajustes similares para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Investigating Pager Qwen3-4B v5b (Q4_K_M) | 4.022.468.096 | no disponible | Apache-2.0 | GGUF | val 87,3 / val_shared 90,0 / val_metrics 89,0 |
| Qwen3-4B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de respuesta a incidentes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no se aportan evaluaciones especificas; en tareas de respuesta a incidentes, la verificacion de las respuestas contra fuentes reales es responsabilidad del sistema que integra el modelo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: el modelo se distribuye bajo Apache-2.0, pero 95 filas de entrenamiento del modelo completo provienen de OpenRCA bajo CC BY-NC 4.0 (uso no comercial). Esto puede afectar al uso comercial del modelo derivado y debe revisarse en la dataset card correspondiente.
- La validacion publicada usa solo 100 elementos por split y 3 semillas, por lo que los resultados tienen un margen de error apreciable; ademas, la comparacion mezcla pilas de servicio distintas (transformers frente a llama.cpp).
- Solo se publica una cuantizacion (Q4_K_M); no hay variantes Q5, Q8 ni bf16 en este repositorio.
- El repositorio tiene 346 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/investigating-pager/investigating-pager-qwen3-4b-GGUF
- Modelo base: https://huggingface.co/investigating-pager/investigating-pager-qwen3-4b
- Writeup del proyecto: https://investigating-pager.lovable.app/
- Codigo: https://github.com/ishitab02/halo/tree/investigating-pager
