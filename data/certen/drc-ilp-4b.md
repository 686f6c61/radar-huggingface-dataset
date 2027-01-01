# certen/DrC-ILP-4B

## Resumen

DrC-ILP-4B es un adaptador LoRA para MLX construido sobre el modelo cuantizado a 4 bits `mlx-community/Qwen3-4B-4bit` (familia Qwen3, 4.000 millones de parametros). Lo publica el usuario `certen` en Hugging Face y esta orientado a la seleccion de opciones gobernada por reglas, con capacidad de abstenerse cuando falta informacion obligatoria. El problema que aborda es el de la toma de decisiones neuro-simbolica: combinar el razonamiento en lenguaje natural de un LLM con restricciones y politicas explicitas, de forma que el modelo elija una opcion valida o declare que no puede decidir.

El adaptador esta etiquetado como `lora`, `neuro-symbolic`, `decision-making` y `constraint-satisfaction`, y su uso previsto es en Apple Silicon mediante la libreria MLX. El repositorio se creo el 26 de noviembre de 2026 y se actualizo el 31 de diciembre de 2026; no registra descargas ni likes en el momento de la consulta. La relevancia actual radica en la popularizacion de adaptadores pequenos y cuantizados que anaden comportamiento estructurado (cumplimiento de politicas y abstención) sobre modelos base ya disponibles en local.

La informacion publicada es escasa: la model card solo incluye la descripcion del adaptador y un ejemplo de generacion con `mlx_lm`, sin detallar datos de entrenamiento, benchmarks ni requisitos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer denso (Qwen3-4B, cuantizado a 4 bits en MLX) |
| Parametros totales | 4.000 millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-4B, no especificada en la ficha) |
| Tipos de cuantizacion | 4 bits (modelo base `Qwen3-4B-4bit`); el adaptador LoRA se aplica sobre esa base |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos MLX (libreria `mlx`); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre la variante cuantizada a 4 bits de Qwen3-4B publicada por `mlx-community`. No se modifica la arquitectura del transformer base; el adaptador anade matrices de bajo rango para especializar el comportamiento hacia la seleccion de opciones bajo reglas y la abstención ante informacion faltante. El objetivo declarado es neuro-simbolico: el modelo debe razonar sobre un conjunto de opciones, una politica expresada en lenguaje natural y un estado, y devolver una opcion o abstenerse.

No se proporcionan datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni detalles del procedimiento de ajuste (hiperparametros LoRA, rangos, epocas). Tampoco se documenta ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Seleccion de opciones gobernada por reglas: dado un conjunto de opciones, una politica y un estado, el modelo elige una opcion coherente con las restricciones.
- Abstención explicita cuando falta informacion requerida para decidir.
- Razonamiento en lenguaje natural heredado del modelo base Qwen3-4B.
- Generacion de texto mediante el pipeline `text-generation`.
- Ejecucion local en Apple Silicon a traves de MLX (`mlx_lm generate`).
- Capacidades de tool calling, agentes multi-paso, vision, audio o modo de pensamiento: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Aprobacion de operaciones con politicas: el modelo recibe un conjunto de opciones (aprobar, retener), una politica (por ejemplo, "aprobar requiere una firma verificada") y un estado ("la firma esta verificada"), y devuelve la opcion valida o se abstiene si falta el dato. Es el caso de uso documentado en la model card.
- Validacion de solicitudes en flujos internos: integrado en un pipeline que pasa opciones y reglas de negocio, el adaptador sirve para filtrar peticiones que cumplen requisitos y abstenerse cuando la informacion esta incompleta, evitando decisiones automaticas sin respaldo.
- Asistencia en mesas de decision con restricciones: en entornos donde hay que elegir entre alternativas sujetas a condiciones (presupuesto, plazos, permisos), el modelo puede proponer una opcion justificada o declarar que no puede decidir.
- Triaje de incidencias con reglas: clasificar una incidencia en una de varias categorias solo si se cumplen los criterios documentados, y abstenerse cuando faltan campos obligatorios.
- Prototipado de agentes neuro-simbolicos en local: sobre Apple Silicon, sirve como componente de decision en prototipos que combinan un LLM con un solucionador de restricciones o un motor de reglas.
- Evaluacion de investigacion en toma de decisiones: util como punto de partida para comparar adaptadores LoRA especializados en seleccion de opciones y abstención frente al modelo base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de Qwen3-4B en 4 bits, el peso del modelo base ocupa del orden de 2-3 GB, pero no se documenta la cifra oficial.
- GPU recomendadas: no disponibles; el adaptador esta orientado a Apple Silicon mediante MLX.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de gama media con 4-8 GB de memoria, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm generate` con `--adapter-path`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DrC-ILP-4B | 4B (base) + LoRA | No disponible | Apache-2.0 | Hugging Face (MLX) | Adaptador para seleccion de opciones y abstitucion |
| Qwen3-4B-4bit (base) | 4B | No disponible | Apache-2.0 (segun base) | Hugging Face (MLX) | Modelo base sin el comportamiento especializado |
| Alternativas neuro-simbolicas comparables | No disponibles | No disponible | No disponible | No disponible | No se identifican en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta evaluacion de sesgos.
- Riesgo de alucinacion: inherente a los modelos de la familia Qwen3; el adaptador busca mitigarlo mediante abstención, pero no se aportan metricas de fiabilidad.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto efectiva.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (`mlx-community/Qwen3-4B-4bit`) y de Qwen3-4B.
- Dependencia de MLX: el adaptador esta empaquetado para la libreria MLX y Apple Silicon; su uso en otros entornos (CUDA, servidores Linux con GPU) no esta documentado.
- Ausencia de datos de entrenamiento y benchmarks: impide validar el rendimiento real en tareas de seleccion de opciones y abstención.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta; el modelo no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/certen/DrC-ILP-4B
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-4bit
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria mlx_lm: https://github.com/ml-explore/mlx-lm
