# ggufvault/OpenSkydive-9B-preview-GGUF

## Resumen

OpenSkydive-9B-preview-GGUF es la versión cuantizada en formato GGUF del modelo multimodal approximatelabs/OpenSkydive-9B-preview, publicada por ggufvault. Se trata de un modelo de 9,41 mil millones de parámetros orientado a computer-use y control de escritorio: recibe capturas de pantalla junto con instrucciones en lenguaje natural y produce acciones de ratón y teclado, además de texto conversacional. Su linaje procede de LumineResearch/Lumine2.

El paquete ofrece cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, pensadas para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Incluye el proyector multimodal (mmproj) y una plantilla de chat ChatML compatible con modo razonamiento (etiquetas think) y con tool calling.

Su relevancia radica en que permite desplegar un agente de interfaz gráfica en hardware de consumo, con resultados reportados por el autor del modelo base en tareas como OSWorld, ComponentBench, ScreenSpot-Pro y GroundCUA, que miden precisión de clic, arrastre y localización de elementos en pantalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con proyector de visión; arquitectura interna detallada no disponible |
| Parametros totales | 9,41 B (9.197.093.888 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (edición estática K-Quants); variantes IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); plantilla ChatML embebida en tokenizer.chat_template |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 9,41B parámetros con pipeline image-text-to-text, diseñado específicamente como política motora para control de escritorio (tags computer-use, gui-agent, desktop-control, motor-policy). La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La plantilla de chat indica un entrenamiento con add_non_thinking_prefix=False, es decir, sin prefijo implícito de razonamiento, aunque soporta etiquetas think.

El proceso de cuantización sí está documentado: conversión estática K-Quant mediante llama.cpp calibrada con el corpus bartowski_v6 (GGUFVault v6 Hybrid, mezcla de chat, tool calling, código y cadena de pensamiento), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El repositorio incluye el archivo mmproj necesario para la parte de visión y ocupa 22,6 GB en total.

## Capacidades

- Generación de texto conversacional con plantilla ChatML y tokens de parada `<|im_end|>` e `<|im_start|>`.
- Comprensión de imágenes y pantallas (image-text-to-text) mediante proyector multimodal mmproj.
- Control de escritorio: predicción de clics, arrastres continuos (incluidos diagonales), localización de elementos UI y anotación de pantalla (`[ANNOTATE:]`).
- Soporte de tool calling / function calling con formato `<tool_call>` y bloque `<tools>` en el prompt de sistema.
- Modo razonamiento (etiquetas think) compatible con la plantilla Qwen/Thinking-Ready.
- Capacidades de agente GUI multi-paso: el autor reporta métricas en OSWorld, ComponentBench y GroundCUA.
- Comportamiento de rechazo ante objetivo ausente (Target-Absent Refusal) y cumplimiento de espera/aborto por voz según las cifras del autor.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de escritorio local: el modelo recibe capturas de pantalla y emite coordenadas de clic y arrastre, permitiendo pilotar aplicaciones nativas en Ubuntu o navegador sin enviar datos a la nube, gracias a su despliegue GGUF en llama.cpp u Ollama.
- Agentes GUI para pruebas de regresión: integrar el modelo en pipelines de QA que ejecutan flujos de interfaz (formularios, menús, arrastres) y verifican el resultado; el autor reporta 76,04 % en ComponentBench v1_96 con mediana de 5,46 s por tarea.
- Asistencia a usuarios con discapacidad motriz: el modelo actúa como política motora que traduce instrucciones en lenguaje natural o voz a acciones de ratón precisas (93,3 % de primer clic en Ubuntu 1080p según el autor).
- Tutor de pantalla: la capacidad `[ANNOTATE:]` permite señalar elementos en la pantalla para guiar al usuario (93,3 % de acierto de etiqueta reportado), útil en soporte técnico remoto.
- Automatización de tareas web repetitivas: combinando visión y tool calling, el modelo puede rellenar formularios y navegar sitios; su comportamiento de rechazo (98-100 % en Target-Absent Refusal-50) reduce clics erróneos cuando el elemento no existe.
- Prototipado de agentes en hardware de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPU de gama alta para consumidores, facilitando experimentación con control de escritorio sin infraestructura de servidor.
- Generación de código y matemáticas auxiliar: el calibrado incluye GSM8K y código Python, por lo que el modelo mantiene capacidad conversacional y de resolución de problemas además de la parte visual.

## Benchmarks y rendimiento

Datos copiados por el autor de la cuantización desde la model card del modelo base (cifras previas a la cuantización):

| Benchmark | v0.1-pre-alpha | OpenSkydive-9B-v0.2 | Delta |
|---|---:|---:|---:|
| OSWorld Holdout-60 (Frontier 3-Lane) | 29,17 % | 40,00 % (24/60, 125,4 ms) | +10,83 pts |
| OSWorld Holdout-60 (Plain) | 29,17 % | 33,33 % (20/60, 149,5 ms) | +4,16 pts |
| ComponentBench v1_96 | 65,62 % | 76,04 % (mediana 5,46 s) | +10,42 pts |
| CleanDrag v1 (arrastre exacto) | 30,83 % | 81,67 % (error 12,8 px) | +50,84 pts |
| Ubuntu 1080p primer clic | 72,5 % | 93,3 % | +20,8 pts |
| Arrastre diagonal continuo | 50,0 % | 100,0 % | +50,0 pts |
| `[ANNOTATE:]` Screen Tutor | 0,0 % | 93,3 % | +92,5 pts |
| Target-Absent Refusal-50 | 26,0 % | 98,0 % / 100,0 % | +73,0 pts |
| Espera/aborto por voz | 75,0 % | 100,0 % | +25,0 pts |
| OSWorld-G Refined (K=880) | 34,22 % | 37,94 % / 39,89 % | +4,70 pts |
| GroundCUA MIT Click | 71,92 % | 72,91 % | +0,74 pts |
| ScreenSpot-Pro Full (1.581) | 45,79 % | 41,37 % / 39,47 % | -5,37 pts |

No se han publicado resultados de benchmarks específicos para las versiones cuantizadas GGUF en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo de 9,41B en GGUF, Q4_K_M ronda los 5-6 GB de pesos y Q6_K en torno a 7-8 GB, más el proyector mmproj y la caché KV (estimación orientativa, no confirmada en la ficha).
- GPU recomendadas: no indicadas por el autor; por tamaño, cabría en RTX 4090, RTX 4080/3090 y GPUs de 8-12 GB con cuantizaciones bajas, además de A100/H100 para mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 8 GB o más con Q4_K_M; no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card; el repositorio incluye mmproj para visión.
- Latencia y throughput: no disponibles para la versión GGUF; el modelo base reporta medianas de 5,46 s por tarea en ComponentBench y 125-150 ms por paso en OSWorld Holdout-60.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkydive-9B-preview (GGUF) | 9,41 B | No disponible | Computer-use / GUI agent multimodal | other | GGUF en Hugging Face |
| approximatelabs/OpenSkydive-9B-preview | 9,41 B | No disponible | Computer-use / GUI agent multimodal | other | Pesos originales en Hugging Face |
| LumineResearch/Lumine2 | No disponible | No disponible | Linaje del modelo base (motor de control) | No disponible | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de comparativas con otros agentes GUI en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se especifican los términos de uso comercial; es imprescindible revisar la licencia del modelo base approximatelabs/OpenSkydive-9B-preview antes de desplegar en producción.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- Longitud de contexto no disponible, lo que dificulta planificar conversaciones o trayectorias de agente largas.
- El modelo es una versión preview y el autor reporta una regresión de -5,37 puntos en ScreenSpot-Pro Full (1.581) respecto a la versión anterior, señalada como compromiso honesto.
- Riesgo de alucinación inherente a modelos generativos; en control de escritorio esto puede traducirse en clics erróneos, aunque el autor reporta 98-100 % de rechazo en Target-Absent Refusal-50.
- Las cifras de benchmarks proceden del autor del modelo base y de su propio harness; no hay evaluación independiente.
- Las cuantizaciones K-Quant estáticas pueden degradar ligeramente la precisión de coordenadas frente a los pesos originales; no hay datos publicados de esa pérdida.
- El tamaño del repositorio (22,6 GB) y la necesidad de mmproj añaden complejidad de despliegue frente a modelos solo de texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/OpenSkydive-9B-preview-GGUF
- Modelo base: https://huggingface.co/approximatelabs/OpenSkydive-9B-preview
- Linaje Lumine2: https://huggingface.co/LumineResearch/Lumine2
- Variante i1-GGUF (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/OpenSkydive-9B-preview-i1-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
