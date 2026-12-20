# Kadmos7/Nemotron-Labs-Cascade-3-30B-A3B

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 30.000 millones de parametros totales y 3.000 millones activos por token, desarrollado por NVIDIA Labs y publicado en Hugging Face bajo el espacio de Kadmos7. Es un fine-tuning posterior (post-training) del modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, el mismo punto de partida que Nemotron-Cascade 2, y esta orientado de forma explicita a razonamiento, codificacion agentica y uso de herramientas.

Su relevancia radica en que combina una huella de inferencia reducida (solo 3B parametros activos gracias al enrutamiento MoE) con un rendimiento declarado competitivo frente a modelos de mayor coste en tareas de ingenieria de software y uso de terminal. El entrenamiento se realizo con Cascade RL y destilacion on-policy multidominio (MOPD) sobre cerca de un millon de entornos y tareas que cubren SWE, uso de terminal, desarrollo front-end, ciberseguridad y creacion 3D.

La licencia es OpenMDW 1.1, una licencia abierta de pesos de modelos, y el repositorio ocupa 63,2 GB en formato safetensors con codigo personalizado de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, tipo `nemotron_h` |
| Parametros totales | 30B (segun nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors BF16 segun el modelo base) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`other`) |
| Formato de pesos | safetensors (Transformers, `custom_code`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts identificada en los tags como `nemotron_h`, derivada del modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16. El diseno MoE permite que, aunque el modelo contenga 30B parametros, solo se activen aproximadamente 3B por token, lo que reduce de forma sustancial el coste computacional de la inferencia respecto a un modelo denso del mismo tamano nominal. No se dispone de informacion publicada en la model card sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni detalles de la atencion (ventana, atencion lineal, etc.).

El post-entrenamiento se realizo con dos tecnicas declaradas: Cascade RL (refuerzo por aprendizaje por refuerzo en cascada) y destilacion on-policy multidominio (MOPD). El autor indica que se escalaron masivamente entornos y datos para codificacion agentica, construyendo cerca de 1 millon de entornos y tareas repartidos entre ingenieria de software (SWE), uso de terminal, codificacion front-end, ciberseguridad y creacion 3D. El modelo se presenta como continuacion de las lineas Nemotron-Cascade y Cascade-2. No se mencionan detalles sobre RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento general, con modo de razonamiento (etiquetas think) segun los tags `reasoning` y el uso de benchmarks de razonamiento tipo AIME y GPQA.
- Codificacion agentica: resolucion de tareas sobre repositorios reales (SWE Verified, SWE Multilingual, SWE Pro, DeepSWE) y generacion de codigo a partir de lenguaje natural (NL2Repo).
- Uso de terminal y entornos de linea de comandos (Terminal Bench 2.1, 4.0 y 4.1).
- Soporte de tool calling y function calling, segun el tag `tool-use` y los benchmarks Tau3 y BrowseComp.
- Capacidades de agente y razonamiento multi-paso, con enfasis en tareas de navegacion web (BrowseComp) y ciberseguridad (CyberGym).
- Capacidades multilingues en codigo, evidenciadas por el benchmark SWE Multilingual.
- Capacidades conversacionales (tag `conversational`).
- No se declaran capacidades de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Resolucion automatica de incidencias en repositorios: el modelo puede recibir un issue y el arbol del repositorio para proponer un parche. Su puntuacion de 75,7 en SWE Verified y 73,1 en SWE Multilingual lo hace adecuado para pipelines de triaje y generacion de PRs.
- Asistente de terminal y automatizacion de shell: con 85,3 en Terminal Bench 2.1, puede integrarse en agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos Linux.
- Generacion de codigo a partir de especificaciones en lenguaje natural: util para prototipado rapido y creacion de repositorios completos (NL2Repo, 55,6), por ejemplo en scaffolds de proyectos o tests.
- Agentes de navegacion web y extraccion de informacion: el resultado de 70,5 en BrowseComp sugiere uso en tareas de investigacion autonoma con navegador y recopilacion de datos.
- Analisis de seguridad y auditoria de codigo: el resultado de 74,5 en CyberGym permite emplearlo en revisiones de vulnerabilidades y analisis de superficies de ataque en pipelines de CI/CD.
- Asistente de matematicas y razonamiento cientifico: con 93,8 en AIME26 y 84,8 en GPQA-Diamond, es adecuado para tutoria tecnica, resolucion de problemas STEM y generacion de explicaciones paso a paso.
- Automatizacion de atencion al cliente con tool calling: el soporte de function calling y los resultados en Tau3 (72,9) permiten construir agentes que consultan APIs internas y gestionan conversaciones multi-turno.
- Evaluacion comparativa de modelos en I+D: al ser un MoE de 3B activos con licencia abierta, sirve como referencia de bajo coste para experimentos de destilacion y RL en entornos de investigacion.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo con Qwen3.6 35B-A3B, Qwen3.8 27B, Muse Glimmer-30B, Inkling2 Mini 26B-A5B (loop) y Qwen4 35B-A3B. Un guion indica puntuacion no disponible u omitida en el informe oficial.

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Cascade-3-30B-A3B |
|---|---|---|---|---|---|---|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |
| SWE Multilingual | 67,2 | — | 66,9 | 73,7 | — | 73,1 |
| SWE Pro V1 | 49,5 | 61,7 | 51,2 | — | — | 59,4 |
| SWE Pro V2 | — | — | — | — | — | 95,3 |
| SWE Pro V2 (Hard) | — | — | — | 77,9 | — | 79,2 |
| DeepSWE v1.1 | — | 42,2 | — | 48,2 | 61,8 | 55,4 |
| Terminal Bench 2.1 | 44,9 | 73,0 | 51,7 | 71,6 | 85,7 | 85,3 |
| Terminal Bench 4.0 | 0 | 3,3 | — | 5,6 | 19,9 | 19,1 |
| Terminal Bench 4.1 | 0 | — | — | — | 21,2 | 18,5 |
| NL2Repo | 29,4 | 42,3 | — | — | 51,7 | 55,6 |
| CyberGym | 38,5 | 73,6 | — | — | — | 74,5 |
| BrowseComp | 66,0 | 70,5 | — | — | — | 70,5 |
| Tau3 | 67,2 | 75,5 | — | — | — | 72,9 |
| AIME26 | 92,7 | — | 94,7 | — | — | 93,8 |
| LiveCodeBench v6 | 80,4 | 90,3 | — | — | — | 84,2 |
| GPQA-Diamond | 86,0 | 89,2 | 83,5 | — | — | 84,8 |
| HLE (no tool) | 21,4 | — | — | — | — | — |

Nota: la tabla de la model card original queda truncada en la fila HLE (no tool); no se dispone del resto de resultados de esa fila ni de filas posteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en los 30B parametros totales en BF16, los pesos completos ocuparian del orden de 60 GB, por lo que la inferencia en BF16 requiere GPUs de 80 GB (A100/H100) o repartir el modelo entre varias GPUs. Con cuantizaciones de 8 bits o 4 bits (no confirmadas como soportadas) el requisito bajaria a rangos aproximados de 30 GB y 15-18 GB respectivamente; estos valores son estimaciones y no datos publicados.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para BF16. No se especifican GPUs recomendadas por el autor.
- Cabe en GPU de consumo: no confirmado. El modelo base es BF16 y el repositorio ocupa 63,2 GB, por lo que no cabe en una RTX 4090 (24 GB) sin cuantizacion; con cuantizacion agresiva podria ser viable, pero no hay datos publicados.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (etiqueta `custom_code`), y `endpoints_compatible` segun los tags. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El hecho de activar solo 3B parametros por token deberia reducir el coste por token frente a un modelo denso de 30B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B | 30B totales / 3B activos | no disponible | OpenMDW 1.1 | Hugging Face (Kadmos7) | SWE Verified 75,7; Terminal Bench 2.1 85,3 |
| Qwen3.6 35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | SWE Verified 73,4; Terminal Bench 2.1 44,9 |
| Qwen3.8 27B | 27B | no disponible | no disponible | no disponible | SWE Pro V1 61,7; LiveCodeBench v6 90,3 |
| Muse Glimmer-30B | 30B | no disponible | no disponible | no disponible | SWE Verified 76,0; AIME26 94,7 |
| Inkling2 Mini 26B-A5B (loop) | 26B totales / 5B activos | no disponible | no disponible | no disponible | SWE Verified 79,2; SWE Pro V2 Hard 77,9 |
| Qwen4 35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Terminal Bench 2.1 85,7; DeepSWE v1.1 61,8 |

Los datos de licencia, contexto y disponibilidad de los modelos comparados no aparecen en la informacion proporcionada y se marcan como no disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: no se aportan datos de evaluacion de fidelidad; como modelo generativo de 30B, cabe esperar alucinacion en tareas abiertas, especialmente fuera de los dominios de entrenamiento (SWE, terminal, front-end, ciberseguridad, 3D).
- Limitaciones de contexto e idioma: la longitud de contexto y la lista de idiomas soportados no estan disponibles; el soporte multilingue demostrado se limita a codigo (SWE Multilingual), no a texto general.
- Restricciones de licencia: OpenMDW 1.1 es una licencia abierta de pesos de modelos, pero conviene revisar sus terminos antes de uso comercial; la model card no detalla condiciones adicionales.
- Caveats para produccion: el recuento de parametros no esta verificado por Hugging Face; el modelo requiere `trust_remote_code` (codigo personalizado), lo que implica ejecutar codigo del repositorio; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion (2026-12-20) es posterior a la actual, lo que sugiere que la ficha puede ser un artefacto no validado o de prueba.
- Los resultados de benchmarks son los declarados por el autor y no han sido verificados de forma independiente; la tabla original esta truncada.

## Enlaces

- Hugging Face: https://huggingface.co/Kadmos7/Nemotron-Labs-Cascade-3-30B-A3B
- Blog de NVIDIA Labs: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Nemotron-Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
