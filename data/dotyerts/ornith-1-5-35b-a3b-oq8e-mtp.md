# dotyerts/Ornith-1.5-35B-A3B-oQ8e-mtp

## Resumen

Ornith-1.5-35B-A3B-oQ8e-mtp es una cuantizacion en 8 bits, en formato MLX, del modelo ornith-ai/Ornith-1.5-35B-A3B, un modelo de tipo MoE (Mixture of Experts) con arquitectura qwen3_5_moe. La ha producido el usuario dotyerts mediante la herramienta oQ (oMLX v0.6.3rc2), que aplica cuantizacion de precision mixta pensada para ejecucion en Macs con Apple Silicon. El modelo base es obra de ornith-ai y se distribuye bajo licencia MIT.

El problema que resuelve es la ejecucion local de un MoE de 35B parametros totales (con 3B activos, segun la nomenclatura A3B) en equipos Apple mediante el framework MLX, reduciendo el peso a 8 bits con un tamano de grupo de 64. El repo ocupa 38,6 GB e incluye, segun el sufijo del nombre, una variante con soporte MTP (multi-token prediction), aunque la model card no detalla su implementacion. Su relevancia es practica: permite probar el modelo base en hardware de escritorio Apple sin depender de GPUs CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (MoE de tipo transformer) |
| Parametros totales | 35B (segun la nomenclatura del nombre; recuento no verificado por el creador) |
| Parametros activos | 3B (segun la nomenclatura del nombre; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, precision mixta (oQ), group size 64 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors MLX (8-bit) |

## Arquitectura y entrenamiento

La arquitectura declarada en las etiquetas es qwen3_5_moe, es decir, un transformer con capas de mezcla de expertos. El nombre indica 35B parametros totales y 3B activos por token, una relacion de activacion de aproximadamente el 8,6 %, tipica de los MoE orientados a eficiencia de inferencia. La model card de esta cuantizacion no aporta detalles sobre el numero de capas, expertos por capa, dimension de atencion ni sobre si emplea atencion lineal o hibrida.

En cuanto al entrenamiento, esta ficha corresponde a una cuantizacion, no al modelo original: no hay informacion sobre tokens de entrenamiento, composicion del dataset, RLHF, DPO ni innovaciones de entrenamiento. Lo unico especifico de este repositorio es el proceso de cuantizacion: oQ (oMLX v0.6.3rc2) con 8 bits, precision mixta y group size 64; el sufijo "mtp" sugiere soporte de prediccion multi-token, pero no se documenta.

## Capacidades

- Generacion de texto y, presumiblemente, razonamiento, codigo y matematicas, dado que el modelo base es un LLM generalista: no disponible en detalle, la informacion proporcionada no lista capacidades evaluadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas de la ficha esta vacio).
- Capacidades especiales: la model card no documenta modo de pensamiento ni vision; si el modelo base usa etiquetas think, esta cuantizacion no lo confirma.
- Ejecucion local en Apple Silicon via MLX.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantizacion a 8 bits permiten cargar un modelo de 35B parametros totales en un Mac con memoria unificada suficiente (repo de 38,6 GB), sin GPU dedicada.
- Desarrollo y pruebas de prototipos de LLM en portatiles: sirve para validar prompts, plantillas y flujos de generacion antes de desplegar el modelo base en infraestructura de servidor.
- Asistentes de escritorio con privacidad local: al ejecutarse en el propio equipo, se evita enviar texto sensible a APIs externas; adecuado para resumen de documentos internos.
- Generacion de codigo en entornos locales: si el modelo base responde bien a tareas de codigo, la activacion de solo 3B parametros reduce el coste por token en comparacion con un denso equivalente.
- Experimentacion con decodificacion MTP: el sufijo del repo indica una variante con multi-token prediction, util para medir aceleracion de generacion en MLX.
- Evaluacion comparativa de cuantizaciones: para investigadores interesados en precision mixta de 8 bits frente a cuantizaciones uniformes de 4 bits en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 38,6 GB; se necesita memoria unificada de al menos esa cifra mas el overhead de MLX (del orden de 40-50 GB en la practica, estimacion, no publicada).
- GPU recomendadas: no disponible; esta variante esta pensada para Apple Silicon (MLX) y no para CUDA.
- Cabe en GPU de consumo: no en GPUs de 24 GB; solo en Mac con 48 GB o mas de memoria unificada (estimacion).
- Opciones de despliegue: MLX / oMLX (framework declarado); no disponible si existe version GGUF o soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-oQ8e-mtp (esta) | 35B totales / 3B activos (no verificado) | no disponible | MLX safetensors 8-bit | MIT | Hugging Face, 32 descargas |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales / 3B activos (no verificado) | no disponible | safetensors (formato original) | MIT | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | MIT | no disponible |

## Limitaciones y advertencias

- Alucinacion: no hay evaluaciones publicadas de fiabilidad; un modelo MoE de 3B activos tiene menos capacidad efectiva por token que un denso de 35B.
- Sesgos: no disponibles; no se documenta el dataset ni el proceso de alineamiento del modelo base.
- Idiomas y contexto: no se confirma el conjunto de idiomas soportados (el campo de idiomas esta vacio) ni la longitud de contexto, lo que impide garantizar tareas de contexto largo.
- Compatibilidad: solo MLX; no se debe asumir que los pesos safetensors MLX de 8 bits sean cargables por vLLM, llama.cpp o TGI con el mismo resultado.
- Licencia: MIT, permite uso comercial, pero conviene verificar que el modelo base ornith-ai/Ornith-1.5-35B-A3B mantiene efectivamente la misma licencia.
- El recuento de parametros no ha sido verificado por el creador y no debe usarse para inferir el tamano de pesos.
- Repo con 32 descargas y 0 likes: comunidad minima, sin senales de validacion por terceros.

## Enlaces

- Repo de la cuantizacion: https://huggingface.co/dotyerts/Ornith-1.5-35B-A3B-oQ8e-mtp
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Herramienta de cuantizacion oQ / oMLX: https://github.com/jundot/omlx
