# ggufvault/OpenSkydive-9B-preview-GGUF

## Resumen

OpenSkydive-9B-preview es un modelo multimodal de tipo image-text-to-text orientado a la automatizacion de escritorios, agentes de interfaz grafica (GUI agents) y politicas motoras de control. Lo desarrolla approximatelabs (con linaje upstream de LumineResearch/Lumine2) y esta distribuido en este repositorio por ggufvault como conversion cuantizada en GGUF mediante llama.cpp. El modelo resuelve un problema especifico: razonar sobre capturas de pantalla a 1080p para ejecutar acciones precisas de raton y teclado (clics, arrastres, anotaciones) sobre un sistema operativo real.

El repositorio ofrece cuantizaciones estaticas K-Quant en `Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`, lo que permite ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter. El tamano del repo es de 22,6 GB y los metadatos del Hub indican 9.197.093.888 parametros (la model card cita 9,41B, probablemente por redondeo o conteo con embeddings/vision tower).

La relevancia actual radica en que los resultados publicados del modelo base (v0.2) en tareas de computer-use muestran mejoras sustanciales frente a su version v0.1-pre-alpha, con 40,00% en OSWorld Holdout-60 (frente a 29,17%) y 81,67% en arrastres continuos exactos, lo que lo convierte en una alternativa abierta a modelos propietarios de control de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 9,41B (model card); 9.197.093.888 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado |
| Idiomas soportados | no disponibles |
| Licencia | other (terminos no detallados en la model card) |
| Formato de pesos | GGUF (con fichero mmproj para vision) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 8.106 caracteres, compatible con `--jinja` |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Modelo base | approximatelabs/OpenSkydive-9B-preview |
| Linea upstream | LumineResearch/Lumine2 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del transformer ni la composicion del dataset de preentrenamiento del modelo base. Se sabe que es un modelo multimodal de tipo image-text-to-text con soporte de vision (requiere fichero mmproj en GGUF), capacitado para recibir capturas de pantalla y emitir acciones de control de interfaz. El linaje upstream es LumineResearch/Lumine2 y la familia se etiqueta como "motor-policy" para desktop-control.

La conversion a GGUF se realizo con llama.cpp mediante cuantizacion K-Quant estatica. El corpus de calibracion (bartowski_v6, GGUFVault v6 Hybrid) combina Bartowski `calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. No consta si el modelo base empleo RLHF o DPO.

La plantilla de chat es ChatML con soporte de razonamiento: la model card indica que el checkpoint no impone prefijo de pensamiento implicito (`add_non_thinking_prefix=False`), por lo que la etiquetas think aparecen solo cuando el prompt las induce. El formato de tool calling usa bloques `<tool_call>` con JSON de `name` y `arguments`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento visual: interpretacion de capturas de pantalla y localizacion de elementos de interfaz.
- Control de escritorio y GUI agents: clics de primer clic, arrastres continuos (incluidos diagonales), anotaciones sobre pantalla y gestion de ventanas.
- Politica motora (motor-policy): ejecucion continuada de acciones de raton y teclado sobre un sistema real.
- Tool calling / function calling mediante bloques `<tool_call>` con JSON.
- Razonamiento multi-paso orientado a tareas de agente.
- Cumplimiento de instrucciones de voz/espera: aceptacion de espera silenciosa y aborto por override fisico durante arrastre.
- Refusal ante objetivo ausente: evita clics falsos cuando el elemento no existe.
- Modo "thinking-ready" mediante etiquetas think opcionales, no activadas por defecto.
- Capacidad de tutoring sobre pantalla mediante etiqueta `[ANNOTATE:]`.

## Casos de uso

- Automatizacion de escritorio corporativo: el modelo puede sustituir macros fragiles ejecutando tareas GUI reproducibles (abrir aplicaciones, rellenar formularios, mover ventanas) con una tasa de 40,00% en OSWorld Holdout-60, valor util como componente de una pila multi-agente.
- Testing end-to-end de aplicaciones GUI: con 76,04% en ComponentBench v1_96 y latencia mediana de 5,46 s, sirve para validar flujos de navegador antes de release en pipelines de QA.
- Arrastres precisos en interfaces de diseno y CAD: con 81,67% en CleanDrag v1 exacto y error medio de 12,8 px, es adecuado para operaciones de arrastre en lienzos donde una accion imprecisa rompe el flujo.
- Asistente de accesibilidad por voz: su 100% en Voice Wait / Quiet Hold y 90% en Mid-Drag Physical Override permite uso asistido donde el usuario interrumpe o pausa acciones por voz.
- Tutorizacion visual sobre pantalla: la capacidad `[ANNOTATE:]` con 93,3% de aciertos permite marcar elementos sobre capturas para guiar al usuario sin ejecutar clics (0% de clic involuntario).
- Agentes RPA sobre Ubuntu 1080p: la tasa de 93,3% en first-click hit a 1080p lo hace viable para flujos de escritorio Linux estandarizados.
- Guardia anti-error en tareas criticas: su 98-100% en Target-Absent Refusal-50 reduce el riesgo de clics erroneos cuando la pantalla no contiene el objetivo esperado.
- Integracion en asistentes locales con LM Studio o Ollama para prototipar agentes de escritorio en equipos de desarrollo sin GPU de datacenter.

## Benchmarks y rendimiento

Los datos proceden del modelo base pre-cuantizacion y comparan la version v0.1-pre-alpha con la v0.2 publicada:

| Benchmark / Capacidad | v0.1-pre-alpha | v0.2 (publicada) | Delta |
|---|---:|---:|---:|
| Sealed Live OSWorld Holdout-60 (stack 3-lane frontier) | 29,17% | 40,00% (24/60, 0 errores, 125,4 ms) | +10,83 pts |
| Sealed Live OSWorld Holdout-60 (same-harness plain) | 29,17% (18/60) | 33,33% (20/60, 0 errores, 149,5 ms) | +4,16 pts |
| ComponentBench v1_96 (96 tareas UI navegador) | 65,62% (mediana 15,47 s) | 76,04% (mediana 5,46 s) | +10,42 pts (2,83x mas rapido) |
| CleanDrag v1 drag exacto (120 drags) | 30,83% / 28,33% (56,4 px err) | 81,67% / 81,67% (12,8 px err) | +50,84 pts |
| Live 1080p Ubuntu first-click hit (N=3, 51 trials) | 72,5% | 93,3% (90%, 100%, 90%) | +20,8 pts |
| Live 1080p continuous diagonal drag (0 breaks) | 50,0% (0/3) | 100,0% (3/3) | +50,0 pts |
| Live `[ANNOTATE:]` Screen Tutor Hit (0% clic) | 0,0% | 93,3% / 91,7% | +92,5 pts |
| Target-Absent Refusal-50 (sin clic falso) | 26,0% | 98,0% / 100,0% | +73,0 pts |
| Voice Wait / Quiet Hold Compliance | 75,0% | 100,0% / 100,0% | +25,0 pts |
| Mid-Drag Physical Override / Voice Abort | 20,0% | 90,0% / 88,0% | +69,0 pts |
| OSWorld-G Refined Dense K=880 (564) | 34,22% / 33,87% | 37,94% / 39,89% (43,73% G-only) | +4,70 pts |
| OSWorld-G Refined 2-Look Fovea (564) | 50,00% | 52,84% / 54,96% (86,9% crop recall) | +3,90 pts |
| GroundCUA MIT Click (203) / 2-Frame (68) | 71,92% / 83,82% | 72,91% / 72,41% (83,82% 2f) | +0,74 pts |
| ScreenSpot-Pro Full (1.581, 2-Look s1=1) | 45,79% | 41,37% / 39,47% (40,42% medio) | -5,37 pts |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K para este modelo; el foco del autor esta en tareas de computer-use. Los resultados son del modelo base sin cuantizar, por lo que la cuantizacion a Q4_K_M puede degradar ligeramente estas cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB en Q4_K_M (mas ~0,5-1 GB del fichero mmproj de vision), 6,5-7,5 GB en Q5_K_M, ~8 GB en Q6_K y ~10 GB en Q8_0.
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q6_K/Q8_0 con vision activa; RTX 4070/4060 Ti 16 GB para Q5_K_M; L4/A10G para despliegue servido.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superior para Q4_K_M; en GPU de 8 GB requiere descarga parcial o cuantizacion mas agresiva no publicada en este repo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio se marca como `endpoints_compatible`. No se indica soporte de vLLM ni TGI para GGUF con mmproj.
- Latencia y throughput estimados: no disponible para la version cuantizada. Como referencia del modelo base, la model card cita medianas de 5,46 s en ComponentBench (frente a 15,47 s en v0.1) y latencias por accion de 125-150 ms en OSWorld Holdout-60.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento computer-use | Licencia | Formato |
|---|---|---|---|---|---|
| OpenSkydive-9B-preview (este) | 9,41B | no disponible | OSWorld Holdout-60 40,00%; ComponentBench 76,04% | other | GGUF, safetensors (base) |
| approximatelabs/OpenSkydive-9B-preview (base) | 9,41B | no disponible | Mismos valores; pre-cuantizacion | other | safetensors |
| LumineResearch/Lumine2 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros GUI agents abiertos del segmento 7-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no referencia competidores directos, por lo que la comparativa con alternativas de la misma categoria queda como no disponible. Cualquier comparacion con modelos propietarios de computer-use (tipo agentes de escritorio comerciales) requeriria datos que no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": los terminos exactos no estan detallados en la model card; es obligatorio revisar el archivo LICENSE del modelo base antes de uso comercial o distribucion.
- Caida publicada en ScreenSpot-Pro: la version v0.2 cae 5,37 puntos frente a v0.1-pre-alpha (41,37% frente a 45,79%), un trade-off reconocido por el autor. El modelo puede ser menos fiable en tareas genericas de grounding fuera de escritorio.
- Sesgo de dominio: los benchmarks son de automatizacion de escritorio y navegador. No hay evaluacion de MMLU, HumanEval ni conocimiento general, por lo que no es recomendable como modelo conversacional generalista.
- Riesgo de alucinacion visual y clic erroneo: incluso con 98-100% en Target-Absent Refusal-50, el 2% restante en pruebas amplias implica ejecucion de acciones sobre elementos inexistentes. En produccion conviene capa de validacion y confirmacion.
- Idiomas no declarados: la model card no lista idiomas soportados; no asumir buen rendimiento en castellano sin prueba propia.
- Contexto no declarado: al no publicarse longitud de contexto, el diseno de flujos multi-paso debe validarse empiricamente.
- Cuantizacion y vision: el fichero mmproj debe cargarse junto con el GGUF; ejecutar solo el GGUF desactiva la vision y lo inutiliza para computer-use.
- Etiquetas think: el checkpoint se entreno sin prefijo de pensamiento implicito; forzar modo thinking por prompt puede alterar el formato de salida esperado por el parser de acciones.
- Repo de 22,6 GB: requiere espacio en disco y ancho de banda considerables si se descargan todas las cuantizaciones.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/OpenSkydive-9B-preview-GGUF
- Modelo base: https://huggingface.co/approximatelabs/OpenSkydive-9B-preview
- Linea upstream (Lumine2): https://huggingface.co/LumineResearch/Lumine2
- Repo alternativo de iQuants (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/OpenSkydive-9B-preview-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
