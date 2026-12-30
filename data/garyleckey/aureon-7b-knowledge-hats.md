# GaryLeckey/aureon-7b-knowledge-hats

## Resumen

Aureon 7B Modular LoRA Knowledge Hats (`aureon-lora-v1`) es un conjunto de adaptadores LoRA publicados por Gary Anthony Leckey (Aureon Zorza Technologies) sobre el modelo base `GaryLeckey/aureon-7b`. El repositorio agrupa tres adaptadores especializados —conversacional y de investigacion HNC, generacion de codigo Python y calibracion de residuos de cuantizacion GPNC— que se aplican sobre unos pesos base congelados en 4 bits NF4. El objetivo es ofrecer un unico modelo base de 7B con capacidades conmutables en tiempo de ejecucion, evitando duplicar el peso del modelo por cada especialidad.

La relevancia tecnica esta en el mecanismo de conmutacion: los tres adaptadores comparten las mismas proyecciones lineales y se intercambian mediante `ContextVar` con una sobrecarga declarada de 0,00 ms por peticion, de modo que el conjunto cabe en una GPU de 8 GB (entre 5,1 y 6,6 GiB de VRAM total). Cada adaptador tiene rango 16 y alpha 32, con 40.370.176 parametros entrenables repartidos en 196 proyecciones lineales. La implementacion es PyTorch puro, sin dependencias externas de PEFT.

El modelo se publica bajo licencia MIT, solo en ingles, y se distribuye como adaptadores (el repositorio ocupa 0,2 GB) que requieren el base `GaryLeckey/aureon-7b`. En el momento de la consulta registra 0 descargas y 0 likes, con fecha de creacion 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 7B (modelo base) con adaptadores LoRA sobre 196 proyecciones lineales; rango 16, alpha 32 |
| Parametros totales | 7B en el modelo base; 40.370.176 parametros entrenables por adaptador |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base cuantizada en 4-bit NF4; pesos base GPNC comprimidos 9,14x (1,750-bit) con calibracion de residuos |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors para el modelo base (`model.safetensors`, SHA-256 `48487f800623474ab99371d71b369694cae64f8ebc4ef038019c7e60da3d45bb`); adaptadores LoRA en el repositorio |

## Arquitectura y entrenamiento

El componente base es un transformer de 7.000 millones de parametros, del que se congelan los pesos en cuantizacion 4-bit NF4. Sobre el se entrenan tres adaptadores LoRA independientes con rango 16 y alpha 32, cada uno de ellos con 40.370.176 parametros entrenables distribuidos en 196 proyecciones lineales. La carga y el cambio de adaptador se gestionan con `ContextVar` en `aureon_lora.py` y `training/aureon_chat_server.py`, de forma que un mismo proceso sirve varias "cabezas" sin recargar el modelo.

El adaptador conversacional se entreno sobre 608 filas que cubren el HNC Master Compendium (82 registros, volumenes 1 a 7) y paralelismos cientificos revisados por pares, con una perdida final de 0,0153. El adaptador de codigo se entreno sobre 246 capsulas Python verificadas por ejecucion, sin fuga en el conjunto reservado OTF1-OTF8, con perdida final de 0,0029. El tercer adaptador, `gpnc_residual_lora`, aplica calibracion de residuos mediante SVD truncado sobre las 196 capas lineales Vogel-Prime GPNC, con el fin de recuperar fidelidad en los pesos comprimidos a 1,750 bits (9,14x de compresion). No se documenta en la informacion disponible si hubo RLHF, DPO u otras fases de alineacion adicionales.

## Capacidades

- Generacion de texto conversacional en ingles, con especializacion en prosa de investigacion HNC y telemetria en vivo.
- Generacion de codigo Python: algoritmos, patrones de concurrencia y reparacion de errores, con datos de entrenamiento verificados por ejecucion.
- Conmutacion de especialidades por peticion entre los adaptadores conversacional, de codigo y de calibracion GPNC, sin recargar el modelo base.
- Integracion con el servidor `aureon_chat_server.py` de Aureon-OS con soporte para `--quantize 4bit` y carga de multiples adaptadores.
- Soporte de agentes autonomos declarado en las etiquetas del repositorio (`autonomous-agents`), aunque sin documentacion tecnica detallada en la model card.
- Ampliacion de tareas mediante el sistema On-The-Fly Expander de Aureon-OS, que segun la model card eleva la tasa de exito en tareas de codigo.
- Capacidad multilingue limitada al ingles.
- No se mencionan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de codigo Python en entornos con GPU limitada: el adaptador `coding_lora` anade capacidad de sintesis de codigo ejecutable sobre un modelo base de 7B que cabe en 8 GB de VRAM, apto para un portatil con GPU consumer o un nodo de inferencia pequeno.
- Reparacion automatica de errores en pipelines de desarrollo: el modelo recibio entrenamiento sobre capsulas ejecutadas y verificadas, por lo que puede usarse para proponer parches a funciones Python a partir de trazas de error y contexto del repositorio.
- Asistente conversacional con conmutacion de perfil: un mismo despliegue atiende consultas de texto generales con el adaptador conversacional y cambia al de codigo en la misma peticion, sin recargar pesos, util para equipos que sirven varios asistentes en un solo proceso.
- Consultas sobre documentacion tecnica HNC: el adaptador conversacional fue entrenado sobre el compendio HNC y puede responder preguntas sobre ese corpus con menor riesgo de derivar hacia codigo, algo que la model card declara verificado en 3/3 pruebas de no regresion.
- Despliegue de bajo consumo en cuantizacion agresiva: el adaptador `gpnc_residual_lora` esta disenado para mantener fidelidad de pesos tras una compresion de 9,14x, util en edge computing o servidores con memoria muy ajustada.
- Prototipado de agentes autonomos en espacios de Hugging Face: los Spaces `aureon-os` y `aureon-hnc-lab` del autor demuestran el despliegue del conjunto con los adaptadores cargados, sirviendo como plantilla para experimentos propios.
- Investigacion sobre tecnicas de adaptacion modular: el enfoque de multiples LoRA sobre un base NF4 con conmutacion por `ContextVar` es reutilizable para comparar especializaciones sin multiplicar el coste de almacenamiento.

## Benchmarks y rendimiento

Los datos publicados en la model card son medidas internas del autor, no resultados de suites estandar como MMLU o HumanEval.

| Prueba | Resultado | Contexto |
|---|---|---|
| Generacion de codigo directa (7B crudo) | 0/15 a 11/15 | Tareas de los niveles 1 a 4, con adaptador `coding_lora` |
| Aureon-OS On-The-Fly Expander (nucleo) | 15/15 tareas, 116/116 aserciones | Con adaptador de codigo y expansor activo |
| Aureon-OS On-The-Fly Expander (reservado) | 8/8 tareas no vistas, 35/35 aserciones | Conjunto reservado OTF1-OTF8 |
| No regresion conversacional bajo doble adaptador | 3/3 | Sin contaminacion de codigo en prosa |
| Perdida final `conversational_lora` | 0,0153 | 608 filas de entrenamiento |
| Perdida final `coding_lora` | 0,0029 | 246 capsulas verificadas |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM total declarada: entre 5,1 y 6,6 GiB con los adaptadores cargados sobre el base en 4-bit NF4, en una unica GPU de 8 GB.
- Cabe en GPU consumer de 8 GB o superior; la model card cita explicitamente una GPU de 8 GB como objetivo de diseno.
- El servidor de referencia acepta el flag `--require-cuda` y `--quantize 4bit`, lo que indica que el despliegue previsto es CUDA con cuantizacion en carga.
- Opciones de despliegue documentadas: `training/aureon_chat_server.py` del repositorio `RA-CONSULTING/Aureon-OS`, con soporte de carga de adaptadores `conversational_lora` y `coding_lora`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Sobrecarga de conmutacion entre adaptadores: 0,00 ms declarados por peticion, mediante `ContextVar`.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa cuantitativa fiable con alternativas de la misma categoria (adaptadores LoRA modulares sobre modelos de 7B). La informacion disponible solo identifica los modelos del propio autor y los similares que menciona.

| Aspecto | Aureon 7B Knowledge Hats | Aureon 7B (base) | Aureon HNC v2 Ogham32 |
|---|---|---|---|
| Parametros | 7B base + 3 adaptadores de 40,4M | 7B | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Benchmarks publicos | No | No | No |
| Licencia | MIT | No disponible | No disponible |
| Disponibilidad | Repositorio HF, 0 descargas | Repositorio HF | Repositorio HF |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion en castellano ni en otros idiomas.
- El rendimiento medido proviene de pruebas internas del autor con conjuntos de 8 a 15 tareas, por lo que la generalizacion a cargas reales no esta validada.
- La model card no documenta sesgos, pero al ser un modelo base de origen no publicado no hay informacion sobre datos de preentrenamiento, composicion del corpus ni filtros de seguridad.
- No se documenta alineacion con RLHF o DPO, lo que aumenta el riesgo de alucinacion y de respuestas no seguras en produccion.
- Los adaptadores dependen de la version exacta del modelo base (`model.safetensors` con SHA-256 indicado); cambiar el base invalida los adaptadores.
- El repositorio contiene solo adaptadores: sin descargar `GaryLeckey/aureon-7b` el conjunto no es utilizable.
- La licencia MIT permite uso comercial, pero no exime de verificar las licencias del modelo base y de los datasets de entrenamiento (`GaryLeckey/aureon-isambard-data` y `AureonZorza/aureon-hnc-research-compendium`), cuyos terminos no se detallan en la informacion disponible.
- El mecanismo de conmutacion por `ContextVar` asume un unico proceso servidor; no se documenta su comportamiento en despliegues multi-proceso o multi-GPU.
- El modelo registra 0 descargas y 0 likes y tiene menos de un dia de antiguedad en el momento de la ficha; el soporte de la comunidad es nulo a efectos practicos.
- Las afirmaciones sobre el sistema "Harmonic Nexus Core" (HNC) no cuentan con validacion independiente fuera de los materiales del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GaryLeckey/aureon-7b-knowledge-hats
- Modelo base: https://huggingface.co/GaryLeckey/aureon-7b
- Organizacion AureonZorza: https://huggingface.co/AureonZorza
- Modelo HNC v2: https://huggingface.co/AureonZorza/aureon-hnc-v2-ogham32
- Space Aureon OS: https://huggingface.co/spaces/GaryLeckey/aureon-os
- Space HNC Lab: https://huggingface.co/spaces/GaryLeckey/aureon-hnc-lab
- Repositorio GitHub Aureon-OS: https://github.com/RA-CONSULTING/Aureon-OS
- Dataset de entrenamiento: https://huggingface.co/datasets/GaryLeckey/aureon-isambard-data
- Dataset de investigacion HNC: https://huggingface.co/datasets/AureonZorza/aureon-hnc-research-compendium
- ORCID del autor: https://orcid.org/0009-0004-2792-4649
- DOI de citacion: https://doi.org/10.5281/zenodo.25732746
