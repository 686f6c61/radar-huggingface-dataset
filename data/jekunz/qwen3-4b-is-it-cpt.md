# jekunz/Qwen3-4B-is-IT-CPT

## Resumen

Qwen3-4B-is-IT-CPT es un ajuste del modelo Qwen/Qwen3-4B de Alibaba, desarrollado por el usuario jekunz, orientado a mejorar el rendimiento en islandes (codigo de idioma `is`). Forma parte de un estudio comparativo sobre como recuperar la capacidad de seguir instrucciones tras un preentrenamiento continuado (continued pre-training, CPT) en un idioma distinto del original. La configuracion "IT+CPT" consiste en partir del modelo ya instruido (instruction-tuned) y aplicar CPT sobre texto islandes.

El modelo se construyo haciendo CPT sobre 3 millones de contextos de texto islandes extraidos del dataset FineWeb2 (HuggingFaceFW/fineweb-2). Con 4.022.468.096 parametros y licencia Apache 2.0, es un modelo de ~4.000 millones de parametros util para experimentacion en adaptacion linguistica de modelos multilingues.

Su relevancia es metodologica: sirve como referencia para evaluar si el CPT directo sobre un modelo instruido preserva mejor la capacidad de seguir instrucciones que otras estrategias (residuales de instruccion o fine-tuning con datos traducidos automaticamente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B; detalles especificos no disponibles) |
| Parametros totales | 4.022.468.096 (~4,02 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la del modelo base Qwen3-4B no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Islandes (`is`) declarado en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-4B, un transformer denso de ~4.000 millones de parametros. Sobre esa base se aplico un preentrenamiento continuado (CPT) con 3 millones de contextos de texto en islandes procedentes de FineWeb2. La particularidad de esta variante, etiquetada como "IT+CPT", es que el CPT se ejecuta directamente sobre el modelo ya ajustado para seguir instrucciones (instruction-tuned), en lugar de sobre el modelo base.

El objetivo del estudio del autor es comparar tres enfoques para preservar o recuperar el seguimiento de instrucciones tras un CPT en otro idioma: residuales de instruccion, fine-tuning con datos de instrucciones traducidos automaticamente y CPT del modelo instruido (esta ultima es la configuracion aqui publicada). No se detallan en la informacion disponible el numero total de tokens procesados, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto en islandes, idioma objetivo del ajuste.
- Seguimiento de instrucciones y generacion conversacional (pipeline `text-generation`, tag `conversational`).
- Hereda las capacidades del modelo base Qwen3-4B, aunque la model card no detalla cuales se preservan tras el CPT.
- Compatible con text-generation-inference y endpoints (tags `text-generation-inference`, `endpoints_compatible`).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni modo de razonamiento explicito.

## Casos de uso

- Generacion de texto en islandes: el modelo puede producir contenido en islandes gracias al CPT sobre 3 millones de contextos de FineWeb2, siendo adecuado para tareas de redaccion y completado en ese idioma.
- Investigacion en adaptacion linguistica: sirve como punto de comparacion en estudios sobre como preservar el seguimiento de instrucciones tras CPT, junto con las otras configuraciones de la coleccion del autor.
- Evaluacion de estrategias de CPT: util para medir el impacto de hacer CPT sobre un modelo instruido frente a hacerlo sobre el modelo base, en el contexto de idiomas de bajos recursos.
- Prototipado conversacional en islandes: al mantener la configuracion instruida, puede emplearse en experimentos de dialogo multi-turno en islandes, aunque sin garantias documentadas de calidad.
- Base para fine-tuning posterior: al estar bajo licencia Apache 2.0 y en formato transformers/safetensors, puede servir como punto de partida para ajustes adicionales en islandes.
- Despliegue en entornos de inferencia estandar: compatible con text-generation-inference y transformers, lo que facilita su integracion en pipelines existentes de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~4.000 millones de parametros, en precision completa (fp32) rondaria los 16 GB, en fp16/bf16 unos 8 GB y en cuantizacion de 8 bits unos 4-5 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cabria en GPUs consumer de gama alta (por ejemplo, RTX 4090) en fp16 y en GPUs de datacenter (A100, H100) para mayor margen.
- Cabe en GPU consumer: probable en fp16 en GPUs con 8-12 GB o mas, y en cuantizacion en GPUs de 6-8 GB (no confirmado por el autor).
- Opciones de despliegue: transformers y text-generation-inference segun los tags; otras opciones (llama.cpp, Ollama, vLLM) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-is-IT-CPT | ~4,02 mil millones | No disponible | Islandes | Apache 2.0 | CPT sobre modelo instruido con FineWeb2 |
| Qwen/Qwen3-4B (base) | ~4,02 mil millones | No disponible | Multilingue | Apache 2.0 | Modelo original sin CPT en islandes |
| Otras configuraciones del estudio (residuales de instruccion, fine-tuning con datos traducidos) | ~4,02 mil millones | No disponible | Islandes | Apache 2.0 | Mismo modelo base, distinta estrategia de recuperacion de instrucciones |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta orientado especificamente al islandes; su rendimiento en otros idiomas puede degradarse tras el CPT.
- No se han publicado benchmarks que confirmen la calidad del seguimiento de instrucciones tras el CPT.
- Riesgo de alucinacion inherente a los modelos de ~4.000 millones de parametros; no cuantificado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B puede tener condiciones adicionales que conviene revisar.
- El numero de descargas y likes es 0 en el momento de la consulta, lo que sugiere un modelo experimental sin validacion comunitaria.
- La fecha de creacion indicada (2026-12-18) resulta anomala y conviene verificarla antes de citar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/Qwen3-4B-is-IT-CPT
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Coleccion del estudio (Instruction Residuals): https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
