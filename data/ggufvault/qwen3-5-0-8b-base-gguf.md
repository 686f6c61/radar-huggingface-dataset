# ggufvault/Qwen3.5-0.8B-Base-GGUF

## Resumen

`ggufvault/Qwen3.5-0.8B-Base-GGUF` es la distribucion cuantizada en formato GGUF del modelo base Qwen3.5-0.8B-Base, publicado por el usuario ggufvault el 15 de diciembre de 2026. El modelo original, Qwen/Qwen3.5-0.8B-Base, procede de la familia Qwen de Alibaba y esta pensado para tareas de generacion de texto, conversacion e imagen-texto, con solo 873 millones de parametros.

El paquete ofrece cuatro cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, de modo que el modelo se puede ejecutar localmente en GPU de consumo, CPU y entornos integrados mediante Ollama, LM Studio, Jan, llama.cpp u Open WebUI. Su licencia Apache 2.0 y su reducido tamano lo hacen especialmente atractivo para despliegues en el borde, prototipado rapido y pipelines ligeros.

Su relevancia actual radica en que combina multimodalidad (vision y video a traves de proyeccion mmproj), soporte de chat con plantilla ChatML lista para razonamiento, y tool calling explicito, todo ello en menos de mil millones de parametros y bajo licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 772.845.888 (aprox. 873M segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF complementario |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponibles pesos completos en el modelo base en formato safetensors, segun pipeline de transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tipo `Qwen3_5ForConditionalGeneration`, clasificada en el Hub como transformers y compatible con la pipeline `image-text-to-text`. Es un transformer multimodal que acepta entradas de texto, imagen y video mediante tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`, gestionados por la plantilla Jinja incluida en la plantilla ChatML (7.755 caracteres, apta para `--jinja` y con etiquetas think para modos de razonamiento). No se trata de un modelo MoE: los 873 millones de parametros se activan en su totalidad en cada paso.

La cuantizacion se realizo con llama.cpp mediante K-Quants estaticos y un corpus de calibracion propio del publicador, denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus estratifica chat multi-turno, tool calling, cadenas de pensamiento matematicas y codigo. No se han publicado detalles sobre el entrenamiento original del modelo base (datos, numero de tokens, fases de RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML y soporte de razonamiento mediante etiquetas think.
- Comprension de imagen y video en tareas de imagen-a-texto y video-a-texto.
- Tool calling y function calling con formato estructurado `<tool_call>` y `<function=...><parameter=...>`, habilitado en la plantilla Jinja.
- Modos conversacionales por defecto y con prompt de sistema; inclusion de la plantilla de herramientas via `# Tools` y `<tools>`.
- Soporte de agentes mediante llamadas a herramientas sucesivas y encadenamiento (la model card documenta el formato, aunque no garantiza calidad).
- Compatibilidad con transformers (library_name), llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente conversacional local en escritorio: con 873M parametros y cuantizacion Q4_K_M cabe en cualquier GPU de consumo y en CPU, permitiendo un chatbot offline listo para ser gestionado por LM Studio u Ollama sin depender de la nube.
- Clasificacion y descripcion automatica de imagenes en pipelines de accesibilidad: la pipeline `image-text-to-text` permite generar descripciones alternativas para catalogos de fotografias o formularios de accesibilidad web.
- Analisis ligero de video para resumenes de eventos o etiquetado temporal: el token de video `video_pad` en la plantilla habilita pasar clips y obtener transcripciones descriptivas para archivo o monitorizacion de bajo coste.
- Agentes chat-based en el borde: la plantilla incluye tool calling explicito, de modo que el modelo puede orquestar herramientas sencillas (busqueda, calculo, consultas a APIs locales) en entornos con recursos limitados.
- Pruebas de razonamiento asistido y resolucion de problemas matematicos en entornos educativos: su calibracion con GSM8K sugiere estabilidad en problemas aritmeticos de tres a cinco pasos, aunque no se han publicado benchmarks verificables.
- Asistente de codigo en IDE o scripts de autocompletado: la calibracion con `python_code_instructions_18k_alpaca` favorece respuestas de codigo en Python y la generacion de pruebas unitarias sencillas.
- Filtros y moderacion locales: su tamano permite ejecutarlo en containeres pequenos para clasificar texto e imagenes antes de reenviarlas a modelos mayores, reduciendo coste y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada.

La model card describe el corpus de calibracion (OpenHermes-2.5, GSM8K, Python code instructions y el dataset de Bartowski) pero no reporta metricas de MMLU, HumanEval, GSM8K u otros benchmarks oficiales para el modelo cuantizado ni para el base. La etiqueta `Params 873M` del badge y los 772.845.888 parametros del Hub son los unicos datos cuantitativos confirmados.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin overhead de contexto ni mmproj):
  - Q8_0: aproximadamente 1.0-1.2 GB.
  - Q6_K: aproximadamente 0.8-0.9 GB.
  - Q5_K_M: aproximadamente 0.7-0.8 GB.
  - Q4_K_M: aproximadamente 0.6-0.7 GB.
  - Suman adicionalmente unos pocos cientos de MB si se carga el proyector multimodal mmproj.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (GTX 1660, RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien valen GPUs de datacenter (A100, H100) aunque resultan sobredimensionadas para 873M de parametros.
- Cabe en GPU consumer ampliamente, incluso en iGPU y en Raspberry Pi 5 via llama.cpp en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, servidor propio de llama.cpp; tambien transformers para cargar los pesos del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con Q4_K_M en una RTX 3060 tipicamente se superan decenas de tokens por segundo, pero el dato no esta publicado por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Base-GGUF (este) | 873M (772,8M en Hub) | no disponible | Si (imagen, video) | Apache 2.0 | GGUF + base en transformers |
| Qwen/Qwen3.5-0.8B-Base | 873M | no disponible | Si | Apache 2.0 | Pesos completos |
| Qwen3.5-0.8B-Base-i1-GGUF (ggufvault) | 873M | no disponible | Si | Apache 2.0 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |
| Otros modelos sub-1B con vision (p.ej. SmolVLM-256M/500M, Gemma 3n E2B) | 256M-2B | 8k-128k segun modelo | Si | Mixta | no disponible en esta busqueda |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- No se han publicado evaluaciones cuantitativas; el rendimiento real frente a otros modelos de su tamano no esta documentado.
- Con 873M de parametros, el riesgo de alucinacion en tareas factuales y de codigo complejo es alto; conviene validar salidas en produccion.
- El modelo base es una variante "Base", no una variante instruct ajustada; el comportamiento conversacional depende de la plantilla ChatML y de prompts bien construidos, y puede ser inestable para instrucciones largas o complejas.
- La longitud de contexto no esta publicada en la informacion proporcionada: no se garantiza una ventana concreta y el uso intensivo de imagenes o video puede consumir presupuesto de contexto rapidamente.
- Los idiomas soportados no estan documentados; se recomienda validar calidad en espanol antes de usarlo en produccion multilingue.
- El paquete GGUF no incluye de forma evidente el proyector mmproj en la lista de ficheros descrita (se menciona la etiqueta `mmproj` y la plantilla multimodal); para usar vision es necesario descargar el proyector correcto, lo que puede no estar disponible o requerir la version del modelo base.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero el publicador no garantiza caracteristicas añadidas (plantilla Jinja, calibracion) mas alla del propio GGUF.
- La compatibilidad con `endpoints_compatible` sugiere despliegue gestionado, pero el autor no documenta latencia ni throughput medidos.
- Puede presentar sesgos de genero, culturales o geograficos heredados del modelo base, especialmente en tareas de vision; no se han documentado auditorias de sesgo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio i1-GGUF complementario (cuantizaciones iMatrix): https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-i1-GGUF
- Perfil del publicador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
