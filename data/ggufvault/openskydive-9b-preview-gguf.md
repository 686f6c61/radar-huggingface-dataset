# ggufvault/OpenSkydive-9B-preview-GGUF

## Resumen

OpenSkydive-9B-preview-GGUF es la version cuantizada en formato GGUF de OpenSkydive-9B-preview, un modelo multimodal de 9,41 mil millones de parametros desarrollado por Approximate Labs y derivado de la linea LumineResearch/Lumine2. Este repositorio concreto lo publica ggufvault y convierte los pesos originales a cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, de modo que el modelo pueda ejecutarse en local con Ollama, llama.cpp, LM Studio, Jan u Open WebUI.

El modelo esta especializado en computer use y control de escritorio: recibe capturas de pantalla junto con instrucciones de texto y produce acciones como clics, arrastres, anotaciones o llamadas a herramientas, lo que lo orienta a agentes GUI y politicas motoras sobre interfaces de escritorio y navegador. Su relevancia radica en que ofrece un conjunto de evaluaciones muy orientado a tareas reales de interaccion con la pantalla (OSWorld, ComponentBench, CleanDrag, ScreenSpot-Pro) con resultados medidos frente a una version previa congelada.

La ficha se centra en el artefacto cuantizado: pesos GGUF con plantilla de chat ChatML compatible con modo de razonamiento, etiquetas think y soporte de function calling. No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni la composicion exacta del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text; lineage Lumine2; no se detalla si es transformer denso o hibrido) |
| Parametros totales | 9,41 B (metadatos del Hub: 9.197.093.888) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | K-Quant estaticas: Q8_0, Q6_K, Q5_K_M, Q4_K_M (variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repo separado) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | GGUF (con proyector multimodal mmproj); repo de 22,6 GB |
| Modelo base | approximatelabs/OpenSkydive-9B-preview |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), compatible con `--jinja` |
| Pipeline | image-text-to-text |
| Libreria | transformers (artefacto GGUF para llama.cpp y derivados) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no describe la arquitectura interna del modelo base: no se especifica si se trata de un transformer denso, un hibrido o un modelo con mecanismos de atencion lineal, ni el numero de capas, dimensiones o cabezas. Lo que si se documenta es su naturaleza multimodal image-text-to-text con proyector mmproj, lo que implica un codificador visual acoplado a un modelo de lenguaje que consume imagenes de pantalla y texto. El modelo deriva de LumineResearch/Lumine2 y el checkpoint base es approximatelabs/OpenSkydive-9B-preview.

Tampoco se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni si hubo fases de RLHF o DPO. La unica informacion sobre datos se refiere al corpus de calibracion usado por ggufvault para generar las cuantizaciones: `bartowski_v6` (GGUFVault v6 Hybrid), una mezcla estratificada de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientada a combinar chat multiturno, function calling, razonamiento matematico y codigo. La plantilla Jinja embebida indica que el entrenamiento se realizo con `add_non_thinking_prefix=False`, es decir, sin prefijo implicito de razonamiento, aunque el modelo esta marcado como "Thinking-Ready".

## Capacidades

- Comprension de imagenes y texto (image-text-to-text): interpreta capturas de pantalla y las combina con instrucciones en lenguaje natural.
- Control de escritorio y agentes GUI: genera acciones de raton y teclado, clics, arrastres continuos, anotaciones sobre pantalla y decisiones de siguiente paso.
- Arrastres continuos precisos: la model card reporta 81,67 % de acierto exacto en CleanDrag v1 con 12,8 px de error medio.
- Anotacion y tutoria visual: capacidad `[ANNOTATE:]` para marcar elementos en pantalla sin ejecutar clic.
- Refusal ante objetivo ausente: 98-100 % en Target-Absent Refusal-50, es decir, evita clics cuando el elemento solicitado no esta.
- Tool calling / function calling: la plantilla documenta bloques `<tool_call>` con JSON de nombre y argumentos.
- Razonamiento en modo thinking: plantilla ChatML "Thinking-Ready" con etiquetas think, sin prefijo implicito.
- Cumplimiento de espera por voz y aborto fisico a mitad de arrastre: 100 % en Voice Wait y 88-90 % en Mid-Drag Physical Override.
- Capacidades multilingues: no disponible.
- Generacion de codigo y matematicas: el modelo base se evalua en tareas de agente, no se publican resultados especificos de generacion de codigo o matematicas.

## Casos de uso

- Automatizacion de escritorio en local: el modelo recibe capturas de pantalla y decide clics o arrastres para completar tareas repetitivas en Ubuntu o entornos 1080p; su 93,3 % de acierto en primer clic en 1080p lo hace apto para tareas de seleccion precisa.
- Agentes RPA con control visual: sustituye selectores DOM o coordenadas fijas por decisiones visuales; los 76,04 % en ComponentBench v1_96 con mediana de 5,46 s indican viabilidad en flujos de navegador.
- Tutoria asistida sobre interfaz: con `[ANNOTATE:]` puede senalar en pantalla donde esta un control sin hacer clic, util en soporte remoto y onboarding de aplicaciones.
- Agente con salvaguardas: el 98-100 % de rechazo cuando el objetivo no esta presente permite integrarlo en entornos donde un clic erroneo tiene coste alto (pagos, formularios, borrado).
- Automatizacion con interrupcion humana: el 88-90 % de aborto en arrastre a mitad de gesto permite combinarlo con botones de parada o comandos de voz en estaciones compartidas.
- Pipeline de testing de interfaces GUI: ejecucion automatizada de casos de prueba sobre builds de escritorio con verificacion visual, aprovechando la velocidad reportada en ComponentBench (2,83x mas rapido que v0.1).
- Despliegue embebido con cuantizacion Q4_K_M: el formato GGUF y los pesos reducidos permiten ejecutar el modelo con Ollama o llama.cpp en maquinas sin GPU de datacenter para prototipos y demos.

## Benchmarks y rendimiento

Los datos proceden de la model card del repositorio cuantizado, que a su vez reproduce las cifras del modelo base approximatelabs/OpenSkydive-9B-preview. Se comparan `v0.1-pre-alpha` (base congelada) y `OpenSkydive-9B-v0.2` (lanzado). Son cifras de referencia previas a la cuantizacion.

| Benchmark / capacidad | v0.1-pre-alpha | OpenSkydive-9B-v0.2 | Delta |
|---|---:|---:|---:|
| Sealed Live OSWorld Holdout-60 (Frontier 3-Lane Stack) | 29,17 % | 40,00 % (24/60, 0 errs, 125,4 ms) | +10,83 pts |
| Sealed Live OSWorld Holdout-60 (Same-Harness Plain) | 29,17 % (18/60) | 33,33 % (20/60, 0 errs, 149,5 ms) | +4,16 pts |
| Live ComponentBench v1_96 (96 tareas de UI de navegador) | 65,62 % (63/96, med 15,47 s) | 76,04 % (73/96, med 5,46 s) | +10,42 pts (2,83x mas rapido) |
| CleanDrag v1 Continuous Drag Exact (120 arrastres) | 30,83 % / 28,33 % (56,4 px err) | 81,67 % / 81,67 % (12,8 px err) | +50,84 pts |
| Live 1080p Ubuntu First-Click Hit (N=3, 51 ensayos) | 72,5 % | 93,3 % (90 %, 100 %, 90 %) | +20,8 pts |
| Live 1080p Continuous Diagonal Drag | 50,0 % | 100,0 % (3/3) | +50,0 pts |
| Live [ANNOTATE:] Screen Tutor Hit | 0,0 % | 93,3 % / 91,7 % | +92,5 pts |
| Target-Absent Refusal-50 (sin clic falso) | 26,0 % | 98,0 % / 100,0 % | +73,0 pts |
| Voice Wait / Quiet Hold Compliance | 75,0 % | 100,0 % / 100,0 % | +25,0 pts |
| Mid-Drag Physical Override / Voice Abort | 20,0 % | 90,0 % / 88,0 % | +69,0 pts |
| OSWorld-G Refined — Dense K=880 (564) | 34,22 % / 33,87 % | 37,94 % / 39,89 % (43,73 % G-only) | +4,70 pts |
| OSWorld-G Refined — 2-Look Fovea (564) | 50,00 % | 52,84 % / 54,96 % (86,9 % crop recall) | +3,90 pts |
| GroundCUA MIT Click (203) / 2-Frame (68) | 71,92 % / 83,82 % | 72,91 % / 72,41 % (83,82 % 2f) | +0,74 pts |
| ScreenSpot-Pro Full (1.581, 2-Look s1=1) | 45,79 % | 41,37 % / 39,47 % (media 40,42 %) | -5,37 pts (trade-off asumido) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publican cifras en la model card. Como referencia orientativa a partir del tamano del checkpoint (9,41 B) y de las cuantizaciones ofrecidas, Q4_K_M ronda el rango de 5-6 GB de pesos, Q5_K_M los 6-7 GB y Q6_K los 7-8 GB; habria que anadir el proyector mmproj y la memoria de la cache KV dependiente del contexto, dato no disponible.
- GPU recomendadas: no disponibles en la informacion. Para un modelo de ~9,4 B cuantizado a Q4_K_M o Q5_K_M, una GPU consumer de 8-12 GB seria el minimo razonable; para Q6_K o Q8_0 conviene 12-16 GB o mas, aunque el perfil no esta verificado por el autor.
- Cabida en GPU consumer: no confirmado por la documentacion; el formato GGUF y la existencia de Q4_K_M apuntan a que puede ejecutarse en GPU consumer gama alta y en Apple Silicon con memoria unificada, pero no se ofrecen mediciones.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card. Tambien etiquetado como endpoints_compatible. No se menciona vLLM ni TGI.
- Latencia y throughput: no se publican datos de tokens por segundo. Si se reportan latencias de decision del modelo base en tareas de agente: 125,4 ms en el modo Frontier 3-Lane y 149,5 ms en modo plain sobre OSWorld Holdout-60, y mediana de 5,46 s por tarea en ComponentBench v1_96.
- Repositorio: 22,6 GB en total, por lo que conviene descargar solo la cuantizacion deseada.

## Comparativa con modelos similares

La informacion proporcionada no incluye modelos comparables con datos verificables de parametros, contexto y licencia. La comparativa directa es entre la version previa y la version v0.2 del propio modelo base (ver tabla de benchmarks). Frente a alternativas de agentes GUI de la misma categoria no se dispone de cifras en la documentacion.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| OpenSkydive-9B (v0.2) | 9,41 B | No disponible | other | HF (base + GGUF) | OSWorld Holdout-60 40,00 %; ComponentBench 76,04 %; ScreenSpot-Pro 40,42 % |
| OpenSkydive-9B v0.1-pre-alpha | 9,41 B | No disponible | other | Referencia interna | OSWorld Holdout-60 29,17 %; ComponentBench 65,62 % |
| Alternativas de agentes GUI | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia `other`: no se concretan los terminos; antes de uso comercial es necesario leer el texto completo en el repositorio del modelo base, no en este artefacto cuantizado.
- La model card indica explicitamente un trade-off negativo en ScreenSpot-Pro: pasa de 45,79 % en v0.1 a 40,42 % de media en v0.2, una caida de 5,37 puntos. Es relevante si el uso previsto esta dominado por grounding de elementos pequenos.
- No se especifica la longitud de contexto ni el comportamiento con prompts largos o capturas de alta resolucion; en tareas de control de escritorio hay que asumir cansancio de contexto no documentado.
- No se documentan idiomas soportados: la unica evidencia es la plantilla ChatML de estilo Qwen, no una evaluacion multilingue.
- Riesgo de alucinacion y de acciones erroneas: el propio modelo incorpora metricas de refusal (Target-Absent Refusal-50) porque el fallo tipico en agentes GUI es actuar sobre un objetivo inexistente. En produccion conviene mantener las salvaguardas y los umbrales de confianza.
- El 0 % de clic en la tarea `[ANNOTATE:]` es intencional (solo etiqueta), no un fallo; si se integra en un pipeline hay que interpretar correctamente la salida.
- Las cifras publicadas corresponden al modelo base sin cuantizar; las cuantizaciones Q4_K_M y Q5_K_M pueden degradar la precision de decisiones finas (coordenadas, arrastres) y no se han publicado evaluaciones del artefacto GGUF.
- La cuantizacion usa Q8_0, Q6_K, Q5_K_M y Q4_K_M estaticas; no se ofrecen variantes iQuant en este repositorio, solo en el repo separado `ggufvault/OpenSkydive-9B-preview-i1-GGUF`.
- Requiere el proyector multimodal mmproj para el procesamiento de imagenes; sin el, el modelo no puede funcionar como vision-language.
- El tamano del repositorio (22,6 GB) exige descarga selectiva de archivos en entornos con ancho de banda limitado.

## Enlaces

- Hugging Face (artefacto GGUF): https://huggingface.co/ggufvault/OpenSkydive-9B-preview-GGUF
- Modelo base: https://huggingface.co/approximatelabs/OpenSkydive-9B-preview
- Lineage Lumine2: https://huggingface.co/LumineResearch/Lumine2
- Variantes iQuant: https://huggingface.co/ggufvault/OpenSkydive-9B-preview-i1-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Figura de comparativa hero (v0.1-pre-alpha a v0.2): https://huggingface.co/approximatelabs/OpenSkydive-9B-preview/resolve/main/figures/openskydive_v02_hero_comparison.png
