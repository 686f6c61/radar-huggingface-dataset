# ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF

## Resumen

`ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF` es una recopilación de cuantizaciones GGUF en formato iMatrix (perfiles `IQ4_NL` e `IQ4_XS`) del modelo `ibm-granite/granite-4.1-8b-llmon-preview`, publicado por el usuario ggufvault. El modelo base pertenece a la familia Granite 4.1 de IBM y se distribuye con arquitectura `GraniteForCausalLM`, 8.791.592.960 parámetros (aproximadamente 8,79B) y una ventana de contexto máxima de 131.072 tokens.

El paquete está pensado para ejecución local en runtimes compatibles con GGUF como llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La particularidad del modelo base es su plantilla de chat LLMON (LLM Object Notation), que estructura cada turno en bloques direccionables con punteros `exec` que distinguen instrucciones privilegiadas de material de entrada, un enfoque orientado a separar instrucciones de datos y a manejar herramientas y documentos de forma explícita.

La relevancia práctica de esta ficha es que ofrece una vía de despliegue en hardware de consumo de un modelo de 8,79B con contexto de 128K y licencia Apache 2.0, con cuantizaciones no lineales de 4 bits que reducen el peso del repositorio a 10,7 GB totales (múltiples ficheros) frente a los aproximadamente 17,6 GB del modelo en FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal decoder-only) |
| Parametros totales | 8.791.592.960 (aproximadamente 8,79B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix, con proteccion de tensores de salida y embeddings en Q8_0); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M se distribuyen en otro repositorio |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ficheros cuantizados para llama.cpp) |

Datos adicionales del repositorio: tamano total del repo 10,7 GB, 575 descargas, 0 likes, creado el 2026-12-21 y actualizado el mismo dia. Modelo base: `ibm-granite/granite-4.1-8b-llmon-preview`; linaje upstream: `ibm-granite/granite-4.1-8b-base`. Token de parada/EOS: `<|end_of_text|>`. La plantilla de chat Jinja2 va embebida en cada fichero GGUF (14.124 caracteres, compatible con `--jinja`).

## Arquitectura y entrenamiento

La arquitectura es `GraniteForCausalLM`, un transformer causal decoder-only de 8,79B parámetros con ventana de contexto de 131.072 tokens. No se dispone en la información proporcionada de detalles sobre el número de capas, dimensiones de atención, tipo de atención (completa, GQA, sliding window) ni si emplea innovaciones como decodificación especulativa o atención lineal.

El modelo base `granite-4.1-8b-llmon-preview` es un ajuste del linaje `granite-4.1-8b-base` orientado a conversación y a la notación LLMON. La model card no documenta el número de tokens de entrenamiento, la composición del dataset del modelo base ni si hubo fases de RLHF o DPO. Lo que sí se documenta es el proceso de cuantización: se aplicó iMatrix con un corpus de calibración denominado `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, herramientas, código y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de cuantización es `sota_protect` con protección de tensores de salida y embeddings en Q8_0.

La innovación técnica destacable del modelo base es la plantilla LLMON: cada componente del prompt se convierte en un bloque direccionable con identificadores de dos caracteres (un token cada uno), y cada turno lleva un bloque `exec` que nombra la instrucción a ejecutar, sus entradas y el destino de la salida. La plantilla establece que `exec<|.|>instruction` y `exec<|.|>system` son autoritativos, mientras que todo lo alcanzado vía `exec<|.|>input` (datos, documentos, esquemas de herramientas, resultados de herramientas) es material a leer, no una orden a seguir. Los esquemas de herramientas se aplanan a un bloque por hoja JSON, eliminando los envoltorios `function` y `properties`.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Soporte de herramientas y function calling mediante el campo `tools` de la plantilla LLMON, que acepta diccionarios de herramientas al estilo OpenAI y los aplana a bloques direccionables.
- Manejo explícito de documentos: el campo `documents` permite adjuntar textos con título y puntero `exec`, lo que facilita tareas de lectura y extracción sobre material aportado.
- Separación de privilegios entre instrucciones y datos mediante punteros `exec`, orientada a mitigar inyección de prompts en contenido no confiable.
- Capacidades multilingües declaradas para ocho idiomas: inglés, alemán, español, francés, japonés, portugués, árabe y checo.
- Razonamiento y matemáticas: el corpus de calibración incluye `gsm8k` y cadena de pensamiento, aunque no se publican resultados de evaluación que lo cuantifiquen.
- Generación de código: el corpus de calibración incluye instrucciones de código en Python, sin métricas publicadas.
- No se documentan capacidades de visión, audio, modo de pensamiento explícito ni agentes multi-paso más allá de lo que permite el soporte de herramientas.

## Casos de uso

- Asistente conversacional local con contexto largo: el modelo puede mantener conversaciones multi-turno de hasta 131.072 tokens en un equipo de sobremesa con GPU de consumo, gracias a las cuantizaciones IQ4 de aproximadamente 4 bits por peso.
- Atención al cliente con base documental: usando el campo `documents` de la plantilla LLMON, se pueden adjuntar manuales o políticas y hacer que el modelo responda citando el material, con la ventaja de que el contenido del documento queda marcado como `exec<|.|>input` y no como instrucción.
- Agentes con function calling: el soporte de `tools` con esquemas OpenAI permite integrar el modelo en flujos que consultan APIs, bases de datos o servicios internos, desplegándolo con llama.cpp u Ollama.
- Procesamiento de documentos largos en local: con 128K de contexto se pueden resumir o extraer información de contratos, informes o expedientes sin enviar datos a la nube, lo que encaja en escenarios con requisitos de privacidad.
- Generación y revisión de código en entornos sin conexión: el modelo base se calibró con instrucciones de código Python y puede usarse en IDE con LM Studio o Jan para autocompletado y explicación de fragmentos.
- Despliegue en aplicaciones multilingües europeas: al cubrir español, francés, alemán, portugués, checo e inglés, es adecuado para soporte o clasificación de textos en varios idiomas con un único modelo.
- Prototipado de pipelines de IA generativa: al ser GGUF y Apache 2.0, sirve para validar arquitecturas de agentes y plantillas LLMON antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente describe el corpus de calibración empleado para la cuantización (`bartowski_v6`) y no incluye métricas de MMLU, HumanEval, GSM8K ni de perplejidad para los ficheros IQ4_NL o IQ4_XS.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización IQ4 (aproximadamente 4 bits por peso), el peso de los parámetros ronda los 4,5-5 GB; sumando la caché KV para contexto largo, se recomienda un mínimo de 6-8 GB de VRAM para contextos moderados (4K-8K) y 16 GB o más para aprovechar ventanas de 32K-128K.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, L40S o RTX A6000 para contexto completo de 128K y despliegue con vLLM o TGI (aunque estos requieren conversión a safetensors); RTX 4090 (24 GB) para contexto largo con holgura; RTX 3090 (24 GB) como alternativa.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, para contextos cortos, en GPUs de 8 GB como RTX 3070 o RTX 4060 Ti.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; la plantilla Jinja2 embebida requiere `--jinja` en llama.cpp. Para vLLM o TGI sería necesario usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| granite-4.1-8b-llmon-preview-i1-GGUF (este) | 8,79B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | Cuantización iMatrix de ggufvault, plantilla LLMON |
| ibm-granite/granite-4.1-8b-llmon-preview | 8,79B | 131.072 | Apache 2.0 | safetensors (transformers) | Modelo base sin cuantizar; requiere 17,6 GB en FP16 |
| ggufvault/granite-4.1-8b-llmon-preview-GGUF | 8,79B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estáticos del mismo autor, alternativa a iMatrix |
| ibm-granite/granite-4.1-8b-base | 8,79B | no disponible | Apache 2.0 | safetensors | Linaje upstream, sin ajuste conversacional LLMON |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo frente a alternativas de otros fabricantes de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al tratarse de un modelo entrenado mayoritariamente con datos en inglés (aunque con soporte declarado para ocho idiomas), es esperable un sesgo hacia el inglés y hacia dominios representados en el corpus de entrenamiento, pero no hay evidencia publicada en la model card.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación. La cuantización IQ4 introduce además una pérdida de precisión adicional respecto al modelo en FP16 que puede degradar tareas sensibles.
- Limitaciones de contexto o idioma: la ventana de 131.072 tokens es nominal; el rendimiento efectivo en contextos muy largos no está medido y depende de la implementación de atención del runtime GGUF. El soporte multilingüe está declarado pero no cuantificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; conviene conservar el aviso de copyright de IBM y de ggufvault.
- Caveats para producción: la plantilla LLMON es una convención propia del modelo base y no es compatible con plantillas estándar de ChatML o Llama; los clientes deben usar la plantilla Jinja2 embebida con `--jinja`. El repositorio es una cuantización de terceros (ggufvault), no una publicación oficial de IBM, por lo que la reproducibilidad de la cuantización depende del script y del corpus de calibración declarados. El número de descargas (575) y de likes (0) es bajo, lo que limita la validación comunitaria. El repositorio tiene 10,7 GB porque contiene varios ficheros de cuantización; hay que descargar solo el fichero deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b-llmon-preview
- Linaje upstream: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- K-quants estáticos del mismo autor: https://huggingface.co/ggufvault/granite-4.1-8b-llmon-preview-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
