# cglab-org/DeepSeek-V4.1-Flash-1214-REAP192-7dom-EXL3-3.28bpw

## Resumen

DeepSeek-V4.1-Flash-1214-REAP192-7dom-EXL3-3.28bpw es un checkpoint derivado del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por cglab-org. Combina dos transformaciones sobre el modelo original: una poda estructurada de expertos enrutados mediante REAP (uniforme, K = 192, que conserva el 50 % de los 384 expertos enrutados por capa y elimina la torre de visión) y una cuantizacion EXL3 de precision mixta a 3,28 bits por peso (bpw). El resultado es un modelo de arquitectura MoE con 62.210.200.914 parametros almacenados en el repositorio (124,5 GB en safetensors), pensado para reducir el coste de memoria y de computo respecto al modelo original.

El checkpoint se presenta como una compilacion interina en evaluacion interna: no incluye benchmarks publicados, ni licencia declarada, ni idiomas soportados explicitamente en los metadatos del Hub. Su interes tecnico radica en el detalle del procedimiento de poda y cuantizacion (calibracion en siete dominios, precisiones por capa y compatibilidad con CUDA, ROCm/Vulkan y Apple Metal via MultiLinear), asi como en la dependencia critica de las tablas Engram del modelo base para poder ejecutarse correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41), con expertos enrutados y shared_experts, MLA en atencion y MTP/DSpark speculator |
| Parametros totales | 62.210.200.914 (pesos almacenados en el Hub tras poda y cuantizacion) |
| Parametros activos | no disponible (el modelo base tiene 384 expertos enrutados por capa; tras REAP K = 192 se conservan 192 por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 v1.7.4 a 3,28 bpw, precision mixta: 4/4/4 en L0 y L18..22; 3/3/4 en L1..5, L14..17 y L23..24; 3/3/3 en el resto; 5 bits en shared_experts y MLA attn; 6 bits en lm_head; 4 bits en MTP/DSpark speculator |
| Idiomas soportados | no disponible en metadatos; la calibracion cubre EN (13 %), PT-BR (10 %), ES (9 %) y KO (8 %) |
| Licencia | no disponible |
| Formato de pesos | safetensors (indexado, compatible con MultiLinear de EXL3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia DeepSeek V4.1, con 384 expertos enrutados por capa, expertos compartidos (shared_experts), atencion con MLA y un especulador MTP/DSpark para decodificacion especulativa. Sobre esa arquitectura, cglab-org aplica una poda REAP uniforme con K = 192, es decir, conserva 192 de los 384 expertos enrutados en cada capa (50 %) y descarta la torre de vision. La calibracion de la poda se realiza con Engram activado en las capas [1, 14] y con un dataset de siete dominios: Code (30 %), Reasoning CoT (15 %), DSML Tool-Calls (15 %), EN (13 %), PT-BR (10 %), ES (9 %) y KO (8 %).

La cuantizacion se aplica al 100 % en EXL3 estandar (v1.7.4, 3,28 bpw), sin pesos de dos bits ni de medio bit, con asignacion de precision por capa (4/4/4 en L0 y L18..22, 3/3/4 en L1..5, L14..17 y L23..24, 3/3/3 en el resto), 5 bits para shared_experts y MLA attn, 6 bits para lm_head y 4 bits para el especulador MTP/DSpark. La calibracion de la cuantizacion usa 512 secuencias de 2048 tokens de los siete dominios con EAQ (eps = 0,01) y Engram activado. No se indica en la informacion disponible el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO; esos datos pertenecen a la model card de deepseek-ai/DeepSeek-V4.1-Flash-1214, que no se ha proporcionado.

## Capacidades

- Generacion de texto y razonamiento en modo cadena de pensamiento (CoT), segun la composicion del dataset de calibracion (Reasoning CoT, 15 %).
- Generacion de codigo, con un 30 % del dataset de calibracion dedicado a Code.
- Soporte de tool calling / function calling mediante el formato DSML (15 % del dataset de calibracion).
- Capacidades multilingues parciales: la calibracion incluye ingles, portugues de Brasil, espanol y coreano.
- Decodificacion especulativa mediante el especulador MTP/DSpark cuantizado a 4 bits.
- Uso de tablas Engram del modelo base (requiere los shards FP8 model-00047/48-of-00048.safetensors).
- Capacidad de vision: eliminada explicitamente en la poda ("vision dropped").
- Compatibilidad de despliegue con NVIDIA CUDA, AMD ROCm/Vulkan y Apple Metal mediante MultiLinear de EXL3.

## Casos de uso

- Asistente de programacion en local: con un 30 % del calibrado en codigo y soporte DSML para tool calling, el modelo puede integrarse en editores o agentes de codigo que ejecuten herramientas y mantengan contexto de repositorio, siempre que se valide su calidad tras la poda.
- Automatizacion de tool calling en pipelines internos: el formato DSML permite encadenar llamadas a funciones en flujos de agentes multi-paso; es adecuado para entornos donde el coste de VRAM es restrictivo y se acepta una precision menor a cambio de reducir el peso a 124,5 GB.
- Razonamiento con cadena de pensamiento en entornos de analisis: el 15 % de calibracion en Reasoning CoT orienta el modelo a tareas de deduccion multi-paso, util en revision de informes o generacion de explicaciones tecnicas.
- Atencion multilingue para mercados hispanohablantes y lusofonos: la calibracion incluye ES (9 %) y PT-BR (10 %), lo que lo hace candidato para prototipos de atencion al cliente o resumen documental en esos idiomas, con validacion previa de calidad.
- Despliegue en hardware heterogeneo: al ser compatible con CUDA, ROCm/Vulkan y Apple Metal via MultiLinear, puede ejecutarse en estaciones de trabajo con GPU AMD o Apple Silicon, no solo en NVIDIA.
- Evaluacion comparativa de tecnicas de compresion: el checkpoint sirve como referencia reproducible para estudiar el impacto de REAP K = 192 y EXL3 a 3,28 bpw frente al modelo base, con la advertencia de que es una compilacion interina.
- Prototipado de agentes con decodificacion especulativa: el especulador MTP/DSpark a 4 bits permite experimentar con generacion acelerada en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que es una compilacion interina en evaluacion interna y que los benchmarks y la guia de servicio se actualizaran al completar la evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 124,5 GB en safetensors a 3,28 bpw; se necesita al menos esa cantidad de memoria para cargar los pesos completos, mas overhead de activaciones y KV cache (no cuantificado en la informacion disponible).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano de pesos, el modelo no cabe en GPU de consumo individual y requiere configuraciones multi-GPU o servidores con gran capacidad de memoria.
- Cabe en consumer GPU: no, con 124,5 GB de pesos no cabe en una RTX 4090 (24 GB) ni en GPUs de consumo similares.
- Opciones de despliegue: compatible con NVIDIA CUDA, AMD ROCm/Vulkan y Apple Metal mediante MultiLinear de EXL3; no se especifican integraciones concretas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Requisito adicional: emparejar con los shards FP8 model-00047/48-of-00048.safetensors de deepseek-ai/DeepSeek-V4.1-Flash-1214 para las tablas Engram, fijando tensor_file_map en model.safetensors.index.json para evitar que wkv.scale se aplique dos veces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-REAP192-7dom-EXL3-3.28bpw | 62.210.200.914 (pesos almacenados) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas, 0 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face, referenciado como base_model |
| Otras variantes cuantizadas del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de alternativas en la informacion proporcionada, por lo que la comparativa se limita a la relacion con el modelo base.

## Limitaciones y advertencias

- Compilacion interina en evaluacion: la model card advierte de que es un checkpoint experimental sin benchmarks ni guia de servicio; no debe usarse en produccion sin evaluacion propia.
- Poda agresiva: se elimina el 50 % de los expertos enrutados por capa (K = 192 de 384) y la torre de vision, lo que puede degradar capacidades de vision y tareas fuera de los siete dominios de calibracion.
- Dependencia de artefactos externos: requiere los shards FP8 del modelo base para las tablas Engram; un emparejamiento incorrecto de tensor_file_map puede duplicar la aplicacion de wkv.scale.
- Licencia no disponible: no se declara licencia en los metadatos, por lo que no se puede confirmar el uso comercial; debe consultarse la licencia del modelo base.
- Idiomas no declarados en metadatos: aunque la calibracion cubre EN, PT-BR, ES y KO, no hay garantia de cobertura multilingue fuera de esos idiomas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion a 3,28 bpw y la poda de expertos pueden aumentar la tasa de errores frente al modelo base.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Longitud de contexto: no disponible; no se puede confirmar el soporte de ventanas largas tras la poda.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cglab-org/DeepSeek-V4.1-Flash-1214-REAP192-7dom-EXL3-3.28bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
