# ggufvault/Groot-19B-A3B-261023-GGUF

## Resumen

Groot-19B-A3B-261023-GGUF es la version cuantizada en formato GGUF del modelo multimodal Groot-19B-A3B-261023, desarrollado por GrootTeam y cuantizado por ggufvault. Se trata de un modelo de arquitectura MoE (mezcla de expertos) etiquetada como `qwen3_5_moe`, con 19.430 millones de parametros totales y aproximadamente 3.000 millones de parametros activos segun la nomenclatura A3B. Admite entrada de texto e imagen (pipeline `image-text-to-text`) y esta publicado bajo licencia Apache 2.0.

Su relevancia practica radica en que ofrece los pesos en cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con lo que un modelo de 19.430 millones de parametros puede desplegarse en hardware de consumo y estaciones de trabajo locales. El repositorio incluye la plantilla de chat ChatML de Qwen, lista para razonamiento con etiquetas think y para invocacion de herramientas.

La cuantizacion se ha calibrado con el corpus bartowski_v6 en su variante hibrida de GGUFVault v6, que combina conversacion multi-turno, llamadas a funciones, codigo y cadenas de pensamiento matematicas. El repositorio ocupa 36,7 GB e incluye archivos `mmproj` para el procesamiento de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE, clase `Qwen3_5MoeForConditionalGeneration` (`qwen3_5_moe`) |
| Parametros totales | 19,43B (18.985.723.008 segun metadatos del Hub) |
| Parametros activos | ~3B (segun la nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en el repo `i1-GGUF` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `mmproj` para vision y plantilla Jinja2 embebida en `tokenizer.chat_template`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) denominada `qwen3_5_moe`, con 19,43 mil millones de parametros totales y unos 3 mil millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Segun la plantilla de chat incluida, el modelo esta capacitado para procesar texto, imagenes y video mediante los tokens especiales `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>`, e integra un modo de razonamiento con etiquetas think. La plantilla soporta tambien invocacion de herramientas mediante bloques `<tool_call>`.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La cuantizacion se realizo con llama.cpp mediante K-Quants estaticos, calibrada con el corpus bartowski_v6 (Bartowski `calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`), una mezcla estratificada de chat multi-turno, llamadas a herramientas, matematicas con cadena de pensamiento y codigo. Los parametros de muestreo por defecto son `temperature=1.0`, `top_p=0.95` y `top_k=20`.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML (Qwen / Thinking-Ready).
- Razonamiento con modo de pensamiento (etiquetas think) habilitado por la plantilla de chat.
- Comprension de imagenes y video (pipeline `image-text-to-text`, tokens de vision en la plantilla).
- Invocacion de herramientas y funciones mediante bloques `<tool_call>` con JSON de argumentos.
- Razonamiento matematico y cadenas de pensamiento, segun la calibracion con GSM8K y CoT.
- Generacion de codigo, segun la calibracion con `python_code_instructions_18k_alpaca`.
- Compatibilidad con endpoints y runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada con soporte visual: el modelo puede recibir capturas de pantalla o fotos del producto junto con el texto del usuario y mantener conversaciones multi-turno gracias a la plantilla ChatML y a los tokens de vision.
- Analisis de documentos e imagenes en entorno local: al ejecutarse sobre llama.cpp u Ollama, permite extraer informacion de facturas, tickets o formularios escaneados sin enviar datos a servicios externos.
- Generacion de codigo asistida en IDE: la calibracion con instrucciones de codigo en Python y la plantilla de chat con tool calling lo hacen apto para autocompletado y generacion de funciones en editores que consuman GGUF.
- Agentes con invocacion de herramientas: el soporte de bloques `<tool_call>` permite encadenar pasos (consultas a APIs, ejecucion de scripts) en flujos de razonamiento multi-paso.
- Resolucion de problemas matematicos con cadena de pensamiento: el modo think y la calibracion con GSM8K lo orientan a problemas aritmeticos y de razonamiento paso a paso.
- Prototipado de asistentes multimodales en estaciones de trabajo: el desglose MoE (3B activos de 19,43B totales) reduce la carga de inferencia frente a un denso equivalente, permitiendo experimentar con vision y texto sin infrastructura de servidor.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M, lo que permite medir la perdida de calidad frente al modelo base en tareas concretas.

## Benchmarks y rendimiento

La model card del repositorio GGUF remite a dos graficas del modelo base (`scatter_19b.png` y `bars_19b.png`) alojadas en el repositorio de GrootTeam, pero no incluye cifras numericas en texto. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, Q8_0 de 19,43B parametros ronda los 20-21 GB de pesos, Q6_K unos 16-17 GB, Q5_K_M unos 14 GB y Q4_K_M unos 12 GB, a los que hay que sumar la cache KV y los pesos del `mmproj` para vision.
- GPU recomendadas: para Q8_0 se requiere al menos 24 GB de VRAM (RTX 4090, A5000) o repartir capas entre GPU y CPU; para Q4_K_M puede caber en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB) con contexto reducido.
- Cabe en GPU de consumo: si, en configuraciones de 16-24 GB con cuantizaciones Q4_K_M a Q6_K, siempre que se ajuste el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF y `mmproj`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Groot-19B-A3B-261023-GGUF | 19,43B totales / ~3B activos | No disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face (ggufvault) |
| Groot-19B-A3B-261023 (base) | 19,43B totales / ~3B activos | No disponible | Apache 2.0 | Safetensors (presumible) | Hugging Face (GrootTeam) |
| Groot-19B-A3B-261023-i1-GGUF (iMatrix) | 19,43B totales / ~3B activos | No disponible | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M...) | Hugging Face (ggufvault) |

No se dispone de modelos externos comparables en la informacion proporcionada; las tres entradas anteriores son variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo base no documenta sesgos en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos; el repositorio no incluye evaluaciones de fidelidad, por lo que se recomienda validacion humana en tareas factuales.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se indican; no debe asumirse cobertura multilingue amplia.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, con obligacion de conservar avisos de licencia.
- Caveat de produccion: las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision frente al base; conviene validar la calidad en tareas criticas antes de desplegar. El soporte de vision requiere cargar el `mmproj`; sin el, solo funcionara la parte de texto.
- Los datos de parametros activos (~3B) provienen de la nomenclatura del modelo y no de metadatos verificados en el repositorio.
- El modelo se creo y actualizo en diciembre de 2026; la informacion sobre entrenamiento es escasa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Groot-19B-A3B-261023-GGUF
- Modelo base: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023
- Repositorio iMatrix: https://huggingface.co/ggufvault/Groot-19B-A3B-261023-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Herramienta de cuantizacion: https://github.com/ggml-org/llama.cpp
- Grafica de rendimiento vs tamano (base): https://huggingface.co/GrootTeam/Groot-19B-A3B-261023/resolve/main/assets/scatter_19b.png
- Grafica de benchmarks (base): https://huggingface.co/GrootTeam/Groot-19B-A3B-261023/resolve/main/assets/bars_19b.png
