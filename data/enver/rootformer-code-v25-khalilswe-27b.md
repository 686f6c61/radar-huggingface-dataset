# enver/rootformer-code-v25-khalilswe-27b

## Resumen

Rootformer-Code v25 (etapa interna 25.2) es un ajuste fino del modelo base Qwen/Qwen3.8-27B, publicado por el usuario enver, orientado a ingenieria de software, resolucion automatica de bugs en repositorios reales y generacion de codigo bilingue arabe-ingles. El modelo conserva la arquitectura del backbone Qwen3.8 de 27B (27.781.427.952 parametros reales en safetensors) y anade un entrenamiento de refuerzo sobre trayectorias de repositorios reales, junto con una capa de DPO de diffs.

El interes practico del modelo no reside solo en los pesos, sino en el stack que el autor distribuye junto a ellos: un agente autonomo llamado KhalilSWE v3.6, una puerta de calibracion de incertidumbre basada en logprobs (denominada Shatibi v2) y una version cuantizada oficial en GGUF Q4_K_M de 16,2 GiB. El conjunto se presenta como una solucion llave en mano para reparacion de codigo en produccion, con resultados declarados sobre SWE-bench Verified.

La relevancia actual viene de su enfoque en repositorios reales en lugar de repos sinteticos, y de su soporte nativo del arabe clasico junto a codigo, algo poco comun en modelos de esta categoria. La licencia es Apache 2.0 y los pesos estan en bfloat16 nativo, con variantes GGUF para consumo en hardware de gama alta domestica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen3.8), ajuste fino con RFT y DPO |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; GGUF Q4_K_M (16,2 GiB) publicado por el autor |
| Idiomas soportados | en, ar |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M) y mmproj-BF16.gguf |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.8-27B y aplica un ajuste fino sobre las capas superiores L48..63 con adaptadores de rango 32, entrenados con RFT (rejection fine-tuning) sobre trayectorias purificadas de repositorios reales. Sobre esa base se aplica un proceso de DPO sobre diferencias de codigo (denominado SK-01 Diff-DPO) y se anaden anclas de repeticion de ficheros unicos para evitar el olvido catastrofico de capacidades previas.

El entrenamiento se complementa con un stack de ingenieria independiente del modelo: el agente KhalilSWE v3.6, que implementa recuperacion de raices de importacion (MB-03), localizacion de stems en prosa (FM-05), auditoria previa al cierre con spans testificados (AZ-01) y un guard de inmutabilidad de la suite de tests. La puerta Shatibi v2 es un modelo logistico de incertidumbre calibrado con validacion cruzada estratificada de 5 folds sobre margenes de tokens (logprobs=5) y comprobaciones AST/ejecucion, con ECE de 0,0413 y AUROC de 0,8364. Tambien se incorpora inyeccion en tiempo de ejecucion de firmas via inspect.signature (NWP-v4.6 CodeT) y sondas de prohibicion de De Morgan (AK-02) para Python cientifico multi-libreria.

## Capacidades

- Generacion de codigo en ingles y arabe, con enfasis en Python cientifico y reparacion de bugs en repositorios reales.
- Razonamiento multi-paso y ejecucion agentica mediante el stack KhalilSWE v3.6 (hasta 14-16 turnos por issue en modo standalone).
- Soporte de tool calling y function calling a traves de la integracion con vLLM y el hub de agentes MCP del autor.
- Capacidad bilingue arabe-ingles, incluyendo arabe clasico y gramatica arabe clasica (etiquetas qata-al-waswasa, arabic-grammarian-algorithms).
- Modo de incertidumbre calibrada: la puerta Shatibi v2 permite decidir cuando el modelo debe abstenerse o derivar a otra configuracion.
- Capacidades de vision declaradas por el pipeline image-text-to-text y el fichero mmproj-BF16.gguf, aunque la model card no detalla su alcance.
- Generacion de tests, parches de codigo y auditoria previa al cierre con spans testificados.
- Soporte de despliegue en vLLM con acceso a logprobs para la capa de calibracion.

## Casos de uso

- Reparacion automatica de bugs en repositorios Python reales: el stack KhalilSWE v3.6 resuelve issues de tipo SWE-bench con hasta 14-16 turnos, aplicando parches verificados contra la suite de tests original sin modificarla gracias al guard de inmutabilidad.
- Integracion en pipelines de CI/CD: el modelo puede invocarse desde vLLM para generar parches candidatos ante fallos de tests, con la puerta Shatibi v2 filtrando las salidas de baja confianza antes de abrir un pull request.
- Asistencia a desarrolladores arabohablantes: la combinacion de codigo y arabe clasico permite explicar errores, generar documentacion tecnica y comentar codigo en arabe sin perder precision en el codigo generado.
- Generacion de tests unitarios y de regresion: el modelo produce tests junto al parche, y el guard de inmutabilidad evita que se modifiquen los tests existentes para hacer pasar la solucion.
- Procesamiento de textos de gramatica arabe clasica: las etiquetas y el entrenamiento especifico permiten tareas de analisis gramatical y jurisprudencial sobre corpus como Turath-40, con 75,0% de acierto declarado frente al 67,5% del base.
- Despliegue en hardware de gama alta domestica: la version GGUF Q4_K_M de 16,2 GiB permite ejecutar el modelo en una GPU de 24 GB o en un Mac de 32 GB mediante Ollama o llama.cpp.
- Auditoria de codigo cientifico multi-libreria: la inyeccion de firmas en tiempo de ejecucion y las sondas AK-02 permiten validar el uso correcto de APIs de librerias cientificas antes de aceptar un parche.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre SWE-bench Verified 100 (24 dev + 76 held-out, zero-Docker, 66 Django + 34 SymPy):

| Configuracion | SWE-100 | Held-out 76 | Dev 24 | Django 66 | SymPy 34 |
|---|---|---|---|---|---|
| Qwen3.8-27B + ReAct estandar (K=1) | 10/100 (10,0%) | 7/76 (9,2%) | 3/24 (12,5%) | 4/66 (6,1%) | 6/34 (17,6%) |
| Stage 25.2 + KhalilSWE v3.6 (K=1) | 49/100 (49,0%) | 35/76 (46,1%) | 14/24 (58,3%) | 31/66 (47,0%) | 18/34 (52,9%) |
| Qwen3.8-27B + KhalilSWE v3.6 (single-shot) | 60/100 (60,0%) | 47/76 (61,8%) | 13/24 (54,2%) | 38/66 (57,6%) | 22/34 (64,7%) |
| GH-03 Istishab (base + Stage 25.2 en parches vacios) | 62/100 (62,0%) | 48/76 (63,2%) | 14/24 (58,3%) | 39/66 (59,1%) | 23/34 (67,6%) |

Otros resultados declarados:

| Checkpoint | Dev-615 Fast | Dev-615 Shatibi v2 | ECE / AUROC | Turath-40 | BCB-Hard 45 |
|---|---|---|---|---|---|
| Qwen3.8-27B base | 460/615 (74,80%) | 498/615 (80,98%) | 0,0461 / 0,8092 | 27/40 (67,5%) | 16/45 (35,56%) |
| Rootformer Stage 25.2 | 469/615 (76,26%) | 502/615 (81,63%) | 0,0413 / 0,8364 | 30/40 (75,0%) | 17/45 (37,78%) |

Calidad de traduccion declarada: FLORES-200 64,52 chrF++ y NTREX-128 60,34 chrF++ en el merge bilingue arabe-codigo. Los datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 55,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 64-80 GB.
- VRAM estimada en GGUF Q4_K_M: 16,2 GiB de pesos, viable en una GPU de 24 GB con contexto moderado.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (usada por el autor en los shootouts), H100 80GB para BF16 con contexto largo, RTX 4090 24GB o RTX 3090 24GB para la version Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 4090/3090 24GB y en Apple Silicon de 32GB o superior con la cuantizacion Q4_K_M.
- Opciones de despliegue: vLLM (necesario para logprobs y la puerta Shatibi v2), llama.cpp, Ollama (ollama run hf.co/enver/rootformer-code-v25-khalilswe-27b-GGUF:Q4_K_M), LM Studio y transformers.
- Latencia y throughput: el autor declara que la configuracion Stage 25.2 es 1,5 veces mas rapida que el baseline ReAct en la misma tarea; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rootformer-Code v25 (este) | 27,78B | no disponible | 60,0% single-shot / 62,0% con GH-03 | Apache 2.0 | HF + GGUF |
| Qwen/Qwen3.8-27B (base) | 27B (no confirmado) | no disponible | 10,0% con ReAct | no disponible en la informacion | HF |
| Qwen4-35B-A3B | 35B (MoE, 3B activos) | no disponible | comparado en shootout sin cifras publicadas | no disponible en la informacion | HF |

La comparacion con Qwen4-35B-A3B aparece mencionada en la model card como shootout en vivo sobre A100-SXM4-80GB, pero el texto proporcionado se corta antes de mostrar los resultados numericos, por lo que no se pueden reproducir aqui.

## Limitaciones y advertencias

- Todos los benchmarks proceden de la model card del autor y no han sido verificados de forma independiente; deben tomarse como declaraciones, no como resultados auditados.
- El modelo solo declara soporte para ingles y arabe; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se especifica, lo que impide planificar despliegues con ventanas largas sin pruebas previas.
- El stack KhalilSWE v3.6 y la puerta Shatibi v2 son componentes externos al modelo; su rendimiento depende de la integracion con vLLM y de la disponibilidad de logprobs.
- La comparacion con Qwen4-35B-A3B queda incompleta en la informacion disponible.
- El modelo es un ajuste fino de un base de terceros (Qwen3.8-27B); conviene revisar la licencia del base ademas de la Apache 2.0 declarada.
- El enfasis en arabe clasico y gramatica arabe puede introducir sesgos de dominio en generacion de codigo generalista.
- Riesgo de alucinacion en parches de codigo: la puerta Shatibi v2 y las comprobaciones AST/ejecucion mitigan pero no eliminan el riesgo en produccion.
- El repositorio pesa 55,7 GB, lo que complica el despliegue en entornos con almacenamiento limitado sin usar la variante GGUF.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b
- Version GGUF Q4_K_M: https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b-GGUF
- Merge bilingue arabe-codigo: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b
- Repositorio GitHub del stack: https://github.com/ihyatafsir/rootformer-code-v25
- Demo interactiva en el navegador: https://huggingface.co/spaces/enver/rootformer-code-v25-showcase
- Hub de agentes y tareas: https://wyresup.com
- Red de agentes: https://wyresup.com/wyrenet
- Endpoint MCP: https://wyresup.com/mcp
- Proyecto asociado: https://wyresup.com/api/projects/proj_e5b31654
- Guia de skills para agentes: https://wyresup.com/skill.md
