# Jlcy300/Nemotron-Labs-Cascade-3-30B-A3B

## Resumen

Nemotron-Labs Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 30.000 millones de parametros totales y 3.000 millones activos por token, desarrollado por NVIDIA Labs dentro de la familia Nemotron-Cascade. Su foco principal es el codigo agentico: entornos de ingenieria de software, uso de terminal, desarrollo front-end, ciberseguridad y creacion 3D. Deriva del modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 y se publica bajo la licencia OpenMDW 1.1.

El modelo se entrena con Cascade RL y destilacion on-policy multidominio (MOPD) sobre cerca de un millon de entornos y tareas, e incorpora capacidades de razonamiento, tool calling y ejecucion multi-paso. Su relevancia actual radica en que ofrece rendimiento competitivo frente a modelos densos y MoE de tamano similar (Qwen3.6 35B-A3B, Qwen4 35B-A3B, Muse Glimmer-30B, Inkling2 Mini) en benchmarks de codigo agentico como SWE Verified, Terminal Bench y NL2Repo, con un coste de inferencia reducido al activar solo 3.000 millones de parametros.

La ficha se basa en la informacion publicada en el repositorio de Hugging Face. El repositorio corresponde a una cuenta de terceros (Jlcy300) que replica la model card oficial de NVIDIA; conviene verificar la autenticidad y los pesos antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, tipo nemotron_h |
| Parametros totales | 30B (segun nombre del modelo; no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (license: other) |
| Formato de pesos | safetensors |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 |
| Tamano del repo | 63,2 GB |
| Libreria | transformers (requiere custom_code) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts de tipo transformer, etiquetada en el repositorio como `nemotron_h`. Con 30B de parametros totales y 3B activos por token, el coste computacional por inferencia es comparable al de un modelo denso de 3B, lo que reduce drasticamente los requisitos de VRAM y latencia frente a un denso de 30B. No se detalla en la informacion disponible el numero de capas, dimensiones ocultas, numero de expertos ni el mecanismo de enrutamiento.

El post-entrenamiento se realiza con Cascade RL y destilacion on-policy multidominio (MOPD), partiendo del base NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 (el mismo base que Nemotron-Cascade 2). El entrenamiento agentico se escala a cerca de un millon de entornos y tareas que cubren ingenieria de software (SWE), uso de terminal, codigo front-end, ciberseguridad y creacion 3D. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento en dominios STEM (AIME26, GPQA-Diamond).
- Codigo agentico: resolucion de issues en repositorios (SWE Verified, SWE Multilingual, SWE Pro), generacion de codigo a partir de lenguaje natural (NL2Repo).
- Uso de terminal y ejecucion de comandos (Terminal Bench 2.1, 4.0, 4.1).
- Ciberseguridad ofensiva/defensiva evaluada en CyberGym.
- Tool calling y function calling para integracion en agentes.
- Razonamiento multi-paso y agentes generales (BrowseComp, Tau3).
- Capacidad de codigo competitivo (LiveCodeBench v6).
- Modo de razonamiento (etiquetas think) implicito en el entrenamiento con RL.
- Capacidades multilingues: no detalladas; el benchmark SWE Multilingual sugiere soporte de varios lenguajes de programacion, no necesariamente de idiomas naturales.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Resolucion automatica de issues en repositorios: el modelo puede recibir un issue y el arbol del repositorio, planificar los cambios y generar un parche verificable. Su rendimiento de 75,7 en SWE Verified lo hace adecuado para pipelines de triaje y correccion asistida en CI.
- Agentes de terminal y DevOps: con 85,3 en Terminal Bench 2.1, puede ejecutar comandos, interpretar salidas y encadenar pasos para tareas de administracion de sistemas, despliegues o diagnostico de fallos.
- Generacion de proyectos completos desde especificacion: 55,6 en NL2Repo permite convertir una descripcion en lenguaje natural en un esqueleto de repositorio funcional, util para prototipado rapido.
- Asistentes de programacion integrados en IDE: al activar solo 3B parametros, la latencia es baja y permite autocompletado, refactorizacion y explicacion de codigo en tiempo real.
- Auditoria y analisis de seguridad: 74,5 en CyberGym lo hace util para revision de vulnerabilidades, generacion de pruebas de penetracion controladas y analisis de configuraciones.
- Agentes de navegacion y busqueda: 70,5 en BrowseComp y 72,9 en Tau3 permiten construir asistentes que combinan busqueda web con tool calling para tareas de investigacion y atencion al cliente con acceso a APIs.
- Razonamiento matematico y cientifico: 93,8 en AIME26 y resultados en GPQA-Diamond lo habilitan para tutoria STEM y resolucion de problemas paso a paso.
- Generacion de codigo front-end: el entrenamiento incluye front-end coding, por lo que puede generar componentes y paginas a partir de descripciones.

## Benchmarks y rendimiento

Resultados publicados en la model card (guion = no disponible en el informe oficial):

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B | Qwen4 35B-A3B | Cascade-3 30B-A3B |
|---|---|---|---|---|---|---|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |
| SWE Multilingual | 67,2 | — | 66,9 | 73,7 | — | 73,1 |
| SWE Pro V1 | 49,5 | 61,7 | 51,2 | — | — | 59,4 |
| SWE Pro V2 | — | — | — | — | — | 95,3 |
| SWE Pro V2 (Hard) | — | — | — | 77,9 | — | 79,2 |
| DeepSWE v1.1 | — | 42,2 | — | 48,2 | 61,8 | 55,4 |
| FrontierCode-AA 2.0 | — | 14,9 | — | 15,1 | 16,1 | 15,7 |
| Terminal Bench 2.1 | 44,9 | 73,0 | 51,7 | 71,6 | 85,7 | 85,3 |
| Terminal Bench 4.0 | 0 | 3,3 | — | 5,6 | 19,9 | 19,1 |
| Terminal Bench 4.1 | 0 | — | — | — | 21,2 | 18,5 |
| NL2Repo | 29,4 | 42,3 | — | — | 51,7 | 55,6 |
| CyberGym | 38,5 | 73,6 | — | — | — | 74,5 |
| BrowseComp | 66,0 | 70,5 | — | — | — | 70,5 |
| Tau3 | 67,2 | 75,5 | — | — | — | 72,9 |
| AIME26 | 92,7 | — | 94,7 | — | — | 93,8 |
| LiveCodeBench v6 | 80,4 | 90,3 | — | — | — | 84,2 |

El resto de filas de la tabla original (incluida GPQA-Diamond) no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 30B totales y 3B activos, en BF16 los pesos ocupan aproximadamente 60 GB, por lo que no cabe en GPU de consumo sin cuantizacion; con cuantizacion de 4 bits el peso ronda los 15-16 GB, pero este dato no esta confirmado por el autor.
- GPU recomendadas: no disponible. Por tamano de pesos en BF16 se requeriria al menos una A100 80GB o H100 80GB; en configuraciones cuantizadas podria caber en RTX 4090 (24 GB) o RTX 5090, pero no hay confirmacion oficial.
- Cabe en consumer GPU: no confirmado; probablemente solo con cuantizacion agresiva.
- Opciones de despliegue: transformers (libreria declarada, requiere custom_code). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE Verified | Terminal Bench 2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cascade-3 30B-A3B | 30B totales / 3B activos | no disponible | 75,7 | 85,3 | OpenMDW 1.1 | Hugging Face (repo de terceros) |
| Qwen3.6 35B-A3B | 35B / 3B activos | no disponible | 73,4 | 44,9 | no disponible | no disponible |
| Qwen4 35B-A3B | 35B / 3B activos | no disponible | — | 85,7 | no disponible | no disponible |
| Inkling2 Mini 26B-A5B | 26B / 5B activos | no disponible | 79,2 | 71,6 | no disponible | no disponible |
| Muse Glimmer-30B | 30B | no disponible | 76,0 | 51,7 | no disponible | no disponible |

Cascade-3 destaca en Terminal Bench 2.1 (85,3, practicamente empatado con Qwen4 35B-A3B) y en NL2Repo (55,6), mientras que Inkling2 Mini le supera en SWE Verified y Qwen3.8 27B en SWE Pro V1 y LiveCodeBench v6.

## Limitaciones y advertencias

- El repositorio pertenece a una cuenta de terceros (Jlcy300) con 0 descargas y 0 likes; no es el repositorio oficial de NVIDIA. Existe riesgo de que los pesos no coincidan con la model card o hayan sido modificados.
- La model card no especifica la longitud de contexto, los idiomas naturales soportados ni los tipos de cuantizacion; estos datos deben obtenerse del repositorio oficial de NVIDIA antes de desplegar.
- Riesgo de alucinacion en generacion de codigo y respuestas factuales, comun en modelos de este tamano; se recomienda verificacion automatica en pipelines de produccion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: OpenMDW 1.1 es una licencia con terminos especificos; es necesario revisar sus condiciones para uso comercial y redistribucion.
- El modelo esta orientado a codigo agentico y razonamiento; su rendimiento en tareas generales de conversacion o en idiomas distintos del ingles no esta documentado.
- Requiere `custom_code` en transformers, lo que implica ejecutar codigo remoto del repositorio; conviene auditar dicho codigo antes de cargarlo.
- El tamano del repo (63,2 GB) indica pesos en BF16; el despliegue en produccion exigira cuantizacion o hardware de gama alta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jlcy300/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de Nemotron Cascade 3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Nemotron-Cascade 2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
