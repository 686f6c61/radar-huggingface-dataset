# liujiahao2077/WorldMemory

## Resumen

WorldMemory (Phoenix-Mem) es un modelo de accion-mundo (world-action model) orientado a manipulacion robotica, desarrollado por Jiahao Liu y colaboradores y publicado bajo licencia Apache 2.0. El modelo aborda un problema central en robotica basada en aprendizaje: como integrar memoria de observaciones pasadas y prediccion de escenas futuras dentro de una misma arquitectura para que un agente pueda ejecutar tareas de manipulacion que requieren recordar estados anteriores. Su propuesta es unificar recall y prediccion en un unico World DiT (Diffusion Transformer), de forma que el mismo modulo aprende tanto a reconstruir observaciones pasadas como a predecir escenas futuras.

En inferencia, WorldMemory mantiene 128 memory tokens y genera chunks de acciones sin ejecutar la rama de recall, lo que reduce el coste computacional del despliegue. El repositorio incluye tres checkpoints en BF16: uno de preentrenamiento de memoria sobre InternData-A1, y dos ajustados para los benchmarks RMBench y RoboMemArena, con resultados reportados de 86,67 % de exito en RMBench y 82,46 % TSR / 90,83 % CSR en RoboMemArena.

El modelo es relevante porque combina modelado de mundo y politica de acciones en un solo transformer de difusion, apoyandose en encoders externos (Phoenix y Wan2.2) distribuidos por sus autores. Su publicacion es reciente y el repositorio tiene un tamano de 36,3 GB, con pesos en safetensors y soporte unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World DiT (Diffusion Transformer) con rama de recall y rama de prediccion; 128 memory tokens en inferencia |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (memoria fija de 128 memory tokens) |
| Tipos de cuantizacion | no disponible (checkpoints publicados en BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

WorldMemory se construye sobre un World DiT que unifica dos tareas: recall de observaciones pasadas y prediccion de escenas futuras. El mismo transformer se entrena para ambas funciones, y en inferencia el modelo mantiene un estado de memoria comprimido en 128 memory tokens, a partir del cual genera chunks de acciones sin necesidad de ejecutar la rama de recall. Esta separacion entre entrenamiento conjunto y ejecucion simplificada es la innovacion tecnica principal que describe la model card.

El entrenamiento se organiza en dos fases: un preentrenamiento de memoria sobre InternData-A1 (checkpoint `worldmemory-base.safetensors`), que sirve como inicializacion, y un post-entrenamiento especifico para cada benchmark (RMBench y RoboMemArena). Los checkpoints de benchmark incluyen sus estadisticas de normalizacion. El modelo depende de encoders visuales externos: Phoenix (OpenPhoenix/Phoenix-Encoders) y Wan2.2 (Wan-AI/Wan2.2-TI2V-5B), distribuidos por sus respectivos autores. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Manipulacion robotica: generacion de chunks de acciones para tareas de manipulacion, con resultados reportados en RMBench y RoboMemArena.
- Memoria de observaciones: recall de estados pasados mediante 128 memory tokens mantenidos en inferencia.
- Prediccion de escenas futuras: el mismo World DiT aprende a predecir escenas, lo que aporta modelado de mundo al agente.
- Ejecucion eficiente: la generacion de acciones en inferencia omite la rama de recall.
- Integracion con encoders visuales externos (Phoenix y Wan2.2).
- Idiomas: unicamente ingles segun la model card.
- Soporte de tool calling, agentes multi-paso, vision general, audio o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Manipulacion robotica con memoria de estado: el modelo mantiene 128 memory tokens que le permiten recordar observaciones previas y ejecutar tareas cuyo exito depende de estados pasados, como reordenar objetos tras haberlos movido.
- Benchmarking de politicas con memoria: uso de los checkpoints `worldmemory-rmbench.safetensors` y `worldmemory-robomemarena.safetensors` como referencia reproducible para comparar nuevos metodos en RMBench (86,67 % de exito) y RoboMemArena (82,46 % TSR, 90,83 % CSR).
- Preentrenamiento base para post-entrenamiento propio: el checkpoint `worldmemory-base.safetensors`, entrenado sobre InternData-A1, sirve como inicializacion para adaptar el modelo a nuevos entornos o tareas de manipulacion.
- Investigacion en world models: al unificar recall y prediccion en un mismo DiT, es util para estudiar como el modelado de mundo influye en la calidad de las acciones generadas.
- Prediccion de escenas para planificacion: la rama de prediccion permite anticipar estados futuros, lo que puede emplearse en pipelines de planificacion robotica que necesiten evaluar consecuencias antes de actuar.
- Despliegue en entornos simulados de investigacion: con pesos BF16 y licencia Apache 2.0, puede integrarse en laboratorios que reproduzcan los benchmarks publicados y comparen variantes.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| RMBench | Tasa de exito | 86,67 % |
| RoboMemArena | TSR (task success rate) | 82,46 % |
| RoboMemArena | CSR (cumulative success rate) | 90,83 % |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, ni comparaciones numericas con otros modelos en las mismas tablas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 36,3 GB e incluye los checkpoints en BF16, por lo que la inferencia requiere al menos el tamano del checkpoint mas los encoders externos (Phoenix y Wan2.2).
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano en BF16 se orienta a GPU de datacenter (A100, H100) antes que a GPU de consumo.
- GPU de consumo: no se confirma que quepa en GPU de consumo; la informacion no lo especifica.
- Opciones de despliegue: el proyecto proporciona su propia herramienta de linea de comandos (`worldmemory download`, con verificacion de hashes) y comandos de evaluacion y post-entrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros world-action models comparables (parametros, contexto, rendimiento, licencia) para construir una comparativa fiable. La model card cita como trabajo relacionado Phoenix-MWA (Anyverse Dynamics), pero no ofrece una tabla comparativa de resultados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldMemory | no disponible | memoria de 128 tokens | RMBench 86,67 %; RoboMemArena 82,46 % TSR / 90,83 % CSR | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles (`language: en`); no se documenta capacidad multilingue.
- Esta especializado en manipulacion robotica; no es un modelo de proposito general para texto, codigo o matematicas.
- Depende de encoders externos (Phoenix y Wan2.2) que deben descargarse por separado y cuyas licencias son responsabilidad de sus autores.
- Los resultados de benchmarks (86,67 % en RMBench; 82,46 % TSR y 90,83 % CSR en RoboMemArena) corresponden a los checkpoints especificos de cada benchmark y no garantizan el mismo rendimiento en entornos reales no vistos.
- La memoria en inferencia esta limitada a 128 memory tokens; no se documenta una ventana de contexto mayor.
- No se detallan sesgos conocidos, tasas de alucinacion ni el numero de parametros, lo que dificulta evaluar riesgos de sobreajuste o generalizacion.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los encoders y de los datasets de entrenamiento antes de un uso comercial en produccion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/liujiahao2077/WorldMemory
- Paper: https://huggingface.co/papers/2612.18403
- arXiv: https://arxiv.org/abs/2612.18403
- Codigo: https://github.com/liujiahao2077/WorldMemory
- Pagina del proyecto: https://liujiahao2077.github.io/WorldMemory.github.io/
- Configuracion de benchmarks: https://github.com/liujiahao2077/WorldMemory/blob/main/docs/benchmarks.md
- Encoders Phoenix: https://huggingface.co/OpenPhoenix/Phoenix-Encoders
- Encoder Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Phoenix-MWA (agradecimiento): https://github.com/Anyverse-Dynamics/Phoenix-MWA
