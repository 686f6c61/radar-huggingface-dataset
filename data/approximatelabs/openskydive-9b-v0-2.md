# approximatelabs/OpenSkydive-9B-v0.2

## Resumen

OpenSkydive-9B-v0.2 es un modelo vision-language de tipo image-text-to-text desarrollado por approximatelabs, afinado a partir de LumineResearch/Lumine2 y de su propio checkpoint previo approximatelabs/OpenSkydive-9B-v0.1-pre-alpha. Su proposito no es la generacion de texto generalista, sino actuar como "motor de politica de control" (motor-policy) para agentes de escritorio: recibe capturas de pantalla y produce acciones de raton y teclado en tiempo real sobre un escritorio Ubuntu.

El modelo resuelve el problema del control continuo de interfaz grafica: arrastres sostenidos con calibracion, clics sobre objetivos ausentes (abstencion), anotaciones visuales en pantalla y aborto por voz a mitad de un arrastre. La version v0.2 corrige cuatro modos de fallo declarados en v0.1-pre-alpha y reporta mejoras medidas en evaluaciones en vivo (OSWorld Holdout-60, ComponentBench v1_96, CleanDrag v1).

Es relevante ahora porque se publica como research preview con pesos abiertos bajo una licencia compuesta (upstream Lumine2 CC-BY-4.0 mas MIT en el post-entrenamiento), lo que permite reproducir y auditar agentes de computer-use sin depender de APIs cerradas. El repositorio ocupa 19,4 GB y el recuento de parametros no esta verificado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (image-text-to-text) basada en Qwen3.5 segun la etiqueta `qwen3_5`; con enrutado tipo MoE (modo por defecto Dense `K=880`, `DISABLE_ROUTER=1`) |
| Parametros totales | No verificado (el recuento de parametros de Hugging Face no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona cache KV en `paged_fp8`; no se listan cuantizaciones de pesos) |
| Idiomas soportados | No disponibles |
| Licencia | `research-preview-upstream-lumine2-ccby4-mit` (upstream Lumine2 CC-BY-4.0 + MIT en post-entrenamiento) |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales de ficha: pipeline `image-text-to-text`, libreria `transformers`, tamano del repo 19,4 GB, 231 descargas y 3 likes en el momento de la consulta, creado el 2026-12-18 y actualizado el 2026-12-19.

## Arquitectura y entrenamiento

La model card describe un modelo vision-language orientado a computer-use con una arquitectura que combina un backbone de tipo Qwen3.5 con enrutado interno (router) que puede desactivarse para operar en modo denso. El modo de servicio por defecto es Dense `K=880` con `DISABLE_ROUTER=1` y cache KV en `paged_fp8`, lo que sugiere un mecanismo de seleccion de expertos o de rutas de computo configurable en tiempo de inferencia. No se detallan en la informacion disponible el numero de capas, dimensiones ocultas, tokens de entrenamiento ni la composicion del dataset.

En cuanto al entrenamiento, la model card afirma que el post-entrenamiento usa datos 100% comercialmente seguros (CC-BY-4.0 + MIT) y que las evaluaciones en vivo se realizaron con cero fuga de datos de entrenamiento de OSWorld (`0/369` verificado contra el digest canonico de OSWorld-369). Se menciona una pila de evaluacion "Frontier 3-Lane Stack" y un modo "2-Look Fovea" (dos pasadas de atencion sobre recortes), que son innovaciones de inferencia mas que de arquitectura. No se reportan detalles de RLHF, DPO ni de decodificacion especulativa.

## Capacidades

- Control de escritorio en tiempo real: genera acciones de raton y teclado (clics, arrastres continuos, teclas) a partir de capturas de pantalla, con latencias de 111,7 ms p50 (9,0 Hz) en modo `action_only` y 129,6 ms p50 (7,7 Hz) en modo `reasoning` sobre NVIDIA RTX PRO 6000 Blackwell Max-Q.
- Arrastre continuo calibrado: `CleanDrag v1` reporta 81,67% de arrastres exactos con 12,8 px de error medio, y 100% en lienzo de GIMP y scrubbers de linea de tiempo.
- Abstencion ante objetivo ausente: 98,0% / 100,0% de no-falso-clic en `Target-Absent Refusal-50`.
- Anotaciones en pantalla: capacidad `[ANNOTATE:]` con 93,3% / 91,7% de acierto y 0% de clics accidentales, orientada a tutoria visual.
- Aborto por voz a mitad de arrastre: 90,0% / 88,0% de cumplimiento en `Mid-Drag Physical Override / Voice Abort`, y 100% en `Voice Wait / Quiet Hold Compliance`.
- Razonamiento visual multi-paso: modo `reasoning` explicito y estrategia "2-Look Fovea" con 86,9% de recall en recortes.
- Soporte de agentes: pensado para bucles cerrados de agente sobre escritorio (OSWorld, ComponentBench), no para chat generico.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas de escritorio en Ubuntu: el modelo actua como politica de control que traduce capturas 1080p en clics y arrastres; su tasa de primer clic del 93,3% en 1080p lo hace adecuado para flujos supervisados de rellenado de formularios y gestion de ventanas.
- Edicion grafica asistida: el 100% de acierto en arrastres diagonales continuos y en scrubbers de linea de tiempo permite usarlo para manipular lienzos (GIMP) y lineas de tiempo de video con trayectorias sostenidas sin rupturas de hold.
- Agentes de navegador web: `ComponentBench v1_96` reporta 76,04% de exito con mediana de 5,46 s por tarea, adecuado para automatizar tareas repetitivas de interfaz web en un bucle de agente con verificacion posterior.
- Tutoria visual y onboarding: la capacidad `[ANNOTATE:]` con 0% de clics accidentales permite generar anotaciones sobre la pantalla del usuario para guiarle paso a paso sin ejecutar acciones no deseadas.
- Asistencia por voz con control fisico: el 100% de cumplimiento en espera silenciosa y el 90% de aborto por voz a mitad de arrastre lo hacen apto para escenarios donde el usuario interrumpe verbalmente una accion en curso.
- Evaluacion y benchmarking de agentes: al publicarse con pesos abiertos y datos de post-entrenamiento comercialmente seguros, sirve como baseline reproducible en OSWorld y suites de grounding para comparar politicas de computer-use.
- Investigacion en grounding de interfaz: `ScreenSpot-Pro` (41,37% / 39,47%, media 40,42%) y `OSWorld-G` refinado (37,94% / 39,89%) ofrecen puntos de referencia para estudiar localizacion de objetivos en pantallas de alta resolucion.

## Benchmarks y rendimiento

Resultados reportados en la model card (evaluaciones en vivo sobre Ubuntu 22.04 KVM, sin fuga de OSWorld):

| Benchmark | v0.1-pre-alpha | OpenSkydive-9B-v0.2 | Delta |
|---|---:|---:|---:|
| OSWorld Holdout-60 (Frontier 3-Lane Stack) | 29,17% | 40,00% (24/60, 0 errores, 125,4 ms) | +10,83 pts |
| OSWorld Holdout-60 (Same-Harness Plain) | 29,17% | 33,33% (20/60, 0 errores, 149,5 ms) | +4,16 pts |
| ComponentBench v1_96 (96 tareas UI) | 65,62% (mediana 15,47 s) | 76,04% (mediana 5,46 s) | +10,42 pts (2,83x mas rapido) |
| CleanDrag v1 Continuous Drag Exact (120 arrastres) | 30,83% / 28,33% (56,4 px err) | 81,67% / 81,67% (12,8 px err) | +50,84 pts |
| Ubuntu 1080p First-Click Hit (N=3, 51 ensayos) | 72,5% | 93,3% (90%, 100%, 90%) | +20,8 pts |
| Ubuntu 1080p Continuous Diagonal Drag | 50,0% | 100,0% (3/3) | +50,0 pts |
| `[ANNOTATE:]` Screen Tutor Hit | 0,0% | 93,3% / 91,7% (0% clic) | +92,5 pts |
| Target-Absent Refusal-50 (no falso clic) | 26,0% | 98,0% / 100,0% | +73,0 pts |
| Voice Wait / Quiet Hold Compliance | 75,0% | 100,0% / 100,0% | +25,0 pts |
| Mid-Drag Physical Override / Voice Abort | 20,0% | 90,0% / 88,0% | +69,0 pts |
| OSWorld-G Refined, Dense K=880 (564) | 34,22% / 33,87% | 37,94% / 39,89% (43,73% G-only) | +4,70 pts |
| OSWorld-G Refined, 2-Look Fovea (564) | 50,00% | 52,84% / 54,96% (86,9% recall recorte) | +3,90 pts |
| GroundCUA MIT Click (203) / 2-Frame (68) | 71,92% / 83,82% | 72,91% / 72,41% (83,82% 2f) | +0,74 pts |
| ScreenSpot-Pro Full (1.581, 2-Look s1=1) | 45,79% | 41,37% / 39,47% (media 40,42%) | -5,37 pts |

La model card declara explicitamente el retroceso en ScreenSpot-Pro como un compromiso asumido. No se han publicado resultados de benchmarks adicionales fuera de los anteriores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El recuento de parametros no esta verificado, por lo que no se infiere el consumo de memoria a partir del nombre del modelo ni del tamano del repo (19,4 GB).
- GPU de referencia reportada: NVIDIA RTX PRO 6000 Blackwell Max-Q, con 111,7 ms p50 (9,0 Hz) en modo `action_only` y 129,6 ms p50 (7,7 Hz) en modo `reasoning`.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: libreria `transformers` con pipeline `image-text-to-text`; la model card menciona cache KV en `paged_fp8` y la variable de entorno `DISABLE_ROUTER=1` para el modo denso. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 111,7 ms p50 (9,0 Hz) en `action_only`; 129,6 ms p50 (7,7 Hz) en `reasoning`; mediana de 5,46 s por tarea en ComponentBench v1_96 y 125,4 ms / 149,5 ms por accion en OSWorld Holdout-60 segun la pila de evaluacion.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion disponible es interna, frente a su checkpoint base `approximatelabs/OpenSkydive-9B-v0.1-pre-alpha`, cuyos resultados figuran en la tabla de benchmarks. La model card enlaza un ranking de 62 modelos medidos en la misma GPU en openskydive.ai/benchmarks, pero los valores de esos modelos no se incluyen en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkydive-9B-v0.2 | no verificado | no disponible | OSWorld Holdout-60 40,00% (3-Lane); ComponentBench 76,04% | research-preview-upstream-lumine2-ccby4-mit | Pesos abiertos en Hugging Face |
| OpenSkydive-9B-v0.1-pre-alpha | no verificado | no disponible | OSWorld Holdout-60 29,17%; ComponentBench 65,62% | no disponible | Pesos abiertos en Hugging Face |
| LumineResearch/Lumine2 (modelo base) | no disponible | no disponible | no disponible | no disponible | Referenciado como base |

## Limitaciones y advertencias

- Es una research preview: la model card recomienda operacion supervisada y desaconseja explicitamente la ejecucion desatendida en escritorio.
- Retroceso medido en ScreenSpot-Pro: cae de 45,79% a 41,37% / 39,47% (media 40,42%), un compromiso reconocido por el autor.
- Tasa de exito limitada en OSWorld: 33,33% en modo plano y 40,00% con la pila Frontier 3-Lane, insuficiente para automatizacion sin supervision.
- Riesgo de acciones erroneas sobre el escritorio: pese al 98-100% de abstencion en objetivos ausentes, el modelo puede emitir clics y arrastres sobre la interfaz real; requiere sandbox y limites de permisos.
- Licencia compuesta y no estandar: `research-preview-upstream-lumine2-ccby4-mit`; las condiciones de uso comercial dependen de la licencia de Lumine2 (CC-BY-4.0) y de la parte MIT del post-entrenamiento, y deben verificarse antes de produccion.
- Idiomas y contexto no documentados: no se especifican idiomas soportados ni longitud de contexto, lo que impide evaluar su idoneidad para conversaciones multi-turno largas o entornos no anglofonos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Alucinacion: no hay datos especificos; el riesgo se manifiesta como localizacion erronea de objetivos o anotaciones sobre elementos inexistentes, mitigado parcialmente por la abstencion.
- Recuento de parametros sin verificar: el propio repositorio advierte de que el conteo de Hugging Face no esta verificado, por lo que no deben usarse estimaciones de VRAM derivadas del nombre "9B".
- Reproducibilidad: los checkpoints de preview se publican en un repositorio canonico con `main` movil; para reproducir esta version hay que fijar `revision="pre-v0.2"`.

## Enlaces

- Hugging Face: https://huggingface.co/approximatelabs/OpenSkydive-9B-v0.2
- Checkpoint base previo: https://huggingface.co/approximatelabs/OpenSkydive-9B-v0.1-pre-alpha
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Repositorio canonico de preview: https://huggingface.co/approximatelabs/OpenSkydive-9B-preview
- Web oficial: https://openskydive.ai
- Benchmarks en la misma GPU (62 modelos): https://openskydive.ai/benchmarks/
- Ecosistema abierto (50+ proyectos): https://openskydive.ai/ecosystem/
- Guia "Which OpenSkydive is which?": https://openskydive.ai/which-openskydive/
- GitHub: https://github.com/approximatelabs/OpenSkydive
- Discord: https://discord.gg/c8BhwSZxCK
