# ggufvault/OpenSkydive-9B-preview-GGUF

## Resumen

OpenSkydive-9B-preview-GGUF es la version cuantizada en formato GGUF del modelo multimodal approximatelabs/OpenSkydive-9B-preview, un modelo de vision-lenguaje orientado a computer use (control de escritorio y navegador mediante agentes GUI). La cuantizacion la realiza el usuario ggufvault mediante llama.cpp con metodos K-Quant estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M), pensados para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base tiene 9,41 mil millones de parametros (9.197.093.888 segun los metadatos del Hub) y deriva de la linea LumineResearch/Lumine2. Su proposito es actuar como politica motora para agentes que interpretan capturas de pantalla y emiten acciones de raton y teclado (clics, arrastres continuos, esperas), con capacidad de rechazo cuando el objetivo no esta presente en pantalla. La pipeline declarada es image-text-to-text y el modelo emplea una plantilla de chat ChatML compatible con modo thinking.

La relevancia actual reside en que los agentes GUI requieren modelos capaces de localizar elementos en resoluciones altas (1080p) y ejecutar acciones continuas precisas, tareas en las que este modelo reporta mejoras sustanciales frente a su version anterior (por ejemplo, +50,84 puntos en CleanDrag v1 y +73,0 puntos en rechazo de objetivos ausentes). La licencia es "other", por lo que las condiciones de uso comercial deben verificarse en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje); detalles internos no disponibles |
| Parametros totales | 9,41 B (9.197.093.888 en metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es multimodal de tipo image-text-to-text: procesa imagenes (capturas de pantalla) junto con texto y genera respuestas y acciones. El repositorio GGUF incluye proyector multimodal (mmproj) y una plantilla de chat ChatML de 8.106 caracteres con soporte para tool calling y modo thinking (etiquetas think), copiada del modelo base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La cuantizacion se realizo con llama.cpp mediante K-Quant estatico. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico y codigo. El modelo base reporta innovaciones orientadas a control de escritorio: estrategia de "2-Look Fovea" para localizacion en pantalla, arrastres continuos precisos, rechazo de clics cuando el objetivo no existe y cumplimiento de ordenes de voz (espera silenciosa, aborto a mitad de arrastre).

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes (image-text-to-text).
- Localizacion de elementos en pantalla (grounding) en resoluciones 1080p y tareas de escritorio.
- Control de escritorio y navegador: clics, arrastres continuos, acciones multi-paso como agente GUI.
- Soporte de tool calling / function calling mediante plantilla ChatML con bloque `<tools>` y `<tool_call>`.
- Modo thinking (etiquetas think) y plantilla compatible con `--jinja`.
- Rechazo de accion cuando el objetivo no esta presente (Target-Absent Refusal).
- Cumplimiento de ordenes de voz y aborto fisico a mitad de arrastre.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo interpreta capturas de pantalla y emite clics y arrastres precisos (81,67% de exactitud en CleanDrag v1), adecuado para RPA sobre Ubuntu a 1080p.
- Agentes de navegador: con 76,04% en ComponentBench v1_96 (96 tareas de UI de navegador) y latencia mediana de 5,46 s, puede gestionar flujos de formularios y navegacion web.
- Asistentes de soporte visual: la capacidad de tutorizacion de pantalla con anotaciones (93,3% de acierto en Live [ANNOTATE:] Screen Tutor) permite guiar al usuario sobre donde hacer clic.
- Agentes con tool calling: la plantilla ChatML con bloque `<tools>` permite integrar el modelo en pipelines que combinan acciones GUI con llamadas a funciones externas.
- Sistemas de seguridad en automatizacion: el 98-100% de rechazo en Target-Absent Refusal-50 evita clics erroneos cuando el elemento objetivo no aparece, util en produccion.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPU de consumo mediante Ollama o LM Studio sin depender de la nube.
- Control por voz de agentes GUI: el 100% de cumplimiento en Voice Wait / Quiet Hold y el 90% en aborto a mitad de arrastre lo hacen apto para interfaces manos libres.

## Benchmarks y rendimiento

Datos copiados del modelo base approximatelabs/OpenSkydive-9B-preview (referencia previa a la cuantizacion):

| Benchmark / Capacidad | v0.1-pre-alpha | OpenSkydive-9B-v0.2 | Delta |
|---|---:|---:|---:|
| OSWorld Holdout-60 (Frontier 3-Lane Stack) | 29,17% | 40,00% (24/60, 125,4 ms) | +10,83 pts |
| OSWorld Holdout-60 (Same-Harness Plain) | 29,17% | 33,33% (20/60, 149,5 ms) | +4,16 pts |
| ComponentBench v1_96 (96 tareas UI navegador) | 65,62% | 76,04% (73/96, med. 5,46 s) | +10,42 pts |
| CleanDrag v1 Continuous Drag Exact (120) | 30,83% / 28,33% | 81,67% / 81,67% (12,8 px err) | +50,84 pts |
| Live 1080p Ubuntu First-Click Hit (N=3, 51) | 72,5% | 93,3% | +20,8 pts |
| Live 1080p Continuous Diagonal Drag | 50,0% | 100,0% | +50,0 pts |
| Live [ANNOTATE:] Screen Tutor Hit | 0,0% | 93,3% / 91,7% | +92,5 pts |
| Target-Absent Refusal-50 | 26,0% | 98,0% / 100,0% | +73,0 pts |
| Voice Wait / Quiet Hold Compliance | 75,0% | 100,0% / 100,0% | +25,0 pts |
| Mid-Drag Physical Override / Voice Abort | 20,0% | 90,0% / 88,0% | +69,0 pts |
| OSWorld-G Refined — Dense K=880 (564) | 34,22% / 33,87% | 37,94% / 39,89% | +4,70 pts |
| OSWorld-G Refined — 2-Look Fovea (564) | 50,00% | 52,84% / 54,96% | +3,90 pts |
| GroundCUA MIT Click (203) / 2-Frame (68) | 71,92% / 83,82% | 72,91% / 72,41% | +0,74 pts |
| ScreenSpot-Pro Full (1.581, 2-Look s1=1) | 45,79% | 41,37% / 39,47% | -5,37 pts |

No se han publicado resultados de benchmarks para la version cuantizada GGUF en la informacion disponible; las cifras anteriores corresponden al modelo base antes de cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 22,6 GB (incluye varias cuantizaciones). Con 9,41 B de parametros, Q4_K_M ronda los 5-6 GB de pesos, Q5_K_M los 6-7 GB y Q6_K los 7-8 GB, mas el proyector multimodal (mmproj) y la cache KV.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, encaja en RTX 4090 (24 GB), RTX 3090 (24 GB) y A100/H100 para mayor concurrencia.
- Cabe en GPU de consumo: previsiblemente si con Q4_K_M y Q5_K_M en GPU de 8-12 GB; no confirmado en la documentacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card); plantilla compatible con `--jinja`.
- Latencia y throughput: no disponibles para la version GGUF; el modelo base reporta latencias medianas de 125,4-149,5 ms en OSWorld Holdout-60 y 5,46 s en ComponentBench v1_96.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna, el propio modelo base reporta en ScreenSpot-Pro Full un 41,37-45,79% (segun version), metrica habitual para modelos de grounding de interfaz, pero no se dispone de cifras de competidores en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenSkydive-9B-preview-GGUF (este) | 9,41 B | no disponible | other | GGUF en Hugging Face |
| approximatelabs/OpenSkydive-9B-preview | 9,41 B | no disponible | other | modelo base en Hugging Face |
| LumineResearch/Lumine2 | no disponible | no disponible | no disponible | upstream en Hugging Face |

## Limitaciones y advertencias

- Licencia "other": las condiciones de uso comercial no estan detalladas en la informacion disponible y deben revisarse en el modelo base antes de produccion.
- Retroceso en ScreenSpot-Pro Full (-5,37 pts frente a v0.1-pre-alpha), reconocido como trade-off en la model card.
- Riesgo de alucinacion de acciones: aunque el rechazo de objetivos ausentes alcanza el 98-100%, el modelo puede emitir acciones incorrectas en pantallas no vistas.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Longitud de contexto no disponible, lo que limita planificar tareas GUI de muchos pasos.
- Las cifras de benchmarks corresponden al modelo base sin cuantizar; la cuantizacion puede degradar la precision de localizacion.
- Requiere proyector multimodal (mmproj) para procesar imagenes; sin el, solo funciona como modelo de texto.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/OpenSkydive-9B-preview-GGUF
- Modelo base: https://huggingface.co/approximatelabs/OpenSkydive-9B-preview
- Linea upstream: https://huggingface.co/LumineResearch/Lumine2
- Variantes iQuant: https://huggingface.co/ggufvault/OpenSkydive-9B-preview-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
