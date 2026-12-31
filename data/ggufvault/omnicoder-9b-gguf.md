# ggufvault/OmniCoder-9B-GGUF

## Resumen

OmniCoder-9B-GGUF es la versión cuantizada en formato GGUF de Tesslate/OmniCoder-9B, un modelo multimodal (image-text-to-text) de 8.953.803.264 parámetros de pesos completos que hereda su linaje de Qwen/Qwen3.5-9B y emplea la arquitectura Qwen3_5ForConditionalGeneration. La cuantización la realiza ggufvault con llama.cpp en la edición Static K-Quants, generando ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M acompañados de un proyector multimodal (mmproj) para el soporte de visión.

El modelo está orientado al trabajo con código y agentes, con ajuste supervisado (SFT), capacidad de tool calling y una plantilla de chat ChatML de Qwen preparada para modo thinking. Su interés práctico inmediato reside en que permite desplegar localmente, sin GPU de datacenter, un modelo de casi 9.000 millones de parámetros con visión integrada y licencia Apache 2.0, compatible con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El repositorio suma 2.663 descargas desde su publicación el 15 de diciembre de 2026, lo que indica una adopción temprana razonable para una cuantización comunitaria. El tamaño del repo (32,0 GB) es coherente con empaquetar varias precisiones más el mmproj.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 8.953.803.264 (el model card indica 9.41B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (Static K-Quants); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio aparte |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |

Datos adicionales: librería declarada `transformers`, pipeline `image-text-to-text`, modelo base Tesslate/OmniCoder-9B, plantilla de chat ChatML (Qwen / Thinking-Ready) de 7.756 caracteres compatible con `--jinja`, tokens EOS `<|im_end|>` y `<|im_start|>`, y estado `endpoints_compatible`.

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5, con una parte de lenguaje de tipo decoder-only y un codificador visual que se conecta a través de un proyector multimodal (mmproj en la cuantización GGUF). La plantilla Jinja2 incrustada en los metadatos del GGUF gestiona bloques de imagen y vídeo mediante tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`, lo que confirma soporte nativo de entrada visual y también de vídeo a nivel de plantilla. La plantilla de chat es ChatML con capacidad de modo thinking (etiquetas think) y define el formato `<tool_call>` / `</tool_call>` para llamadas a funciones, además de la sección `# Tools` con el JSON de herramientas inyectado en el mensaje de sistema.

Sobre el entrenamiento del modelo base no se proporciona en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO; el model card solo indica que OmniCoder incorpora SFT. Lo que sí se documenta es el proceso de calibración de la cuantización: corpus bartowski_v6 (GGUFVault v6 Hybrid, mezcla de chat, herramientas, código y cadena de pensamiento), compuesto por el fichero de calibración de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 fragmentos de 512 tokens (aproximadamente 20.480 tokens de calibración).

## Capacidades

- Generación de texto y razonamiento en modo thinking mediante técnicas de cadena de pensamiento, con plantilla ChatML preparada para etiquetas think.
- Generación y edición de código, con datos de calibración de instrucciones Python y modelos basados en Qwen3.5.
- Razonamiento matemático, evidenciado por el uso de GSM8K en la calibración y por los benchmarks AIME reportados por el modelo base.
- Tool calling y function calling mediante el formato `<tool_call>` con argumentos JSON y definición de herramientas en el bloque `# Tools`.
- Capacidades de agente y razonamiento multi-paso, inferidas de la etiqueta `agent` y del soporte de tool calling.
- Multimodalidad image-text-to-text: entrada de imágenes y vídeo en la conversación (con restricción de plantilla: no se admiten imágenes ni vídeo en mensajes de sistema).
- Multilingüe limitado: el metadato `language` declara únicamente inglés.
- Despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, incluyendo `--jinja` para la plantilla incrustada.

## Casos de uso

- Asistente de programación local: el modelo se integra en editores o CLIs (tipo Ollama + Open WebUI) para autocompletar, explicar y refactorizar código sin salida a la nube, aprovechando la cuantización Q4_K_M para caber en GPU de consumidor.
- Agente de herramientas en pipelines de desarrollo: con soporte `<tool_call>` puede invocar funciones de ejecución, búsqueda en repositorio o ejecución de tests en un flujo multi-paso, integrándose en un servidor local expuesto por la API compatible de llama.cpp.
- Análisis de capturas y diagramas técnicos: la entrada multimodal permite adjuntar capturas de errores, diagramas de arquitectura o wireframes junto con la pregunta de código, y obtener una respuesta textual con sugerencias de implementación.
- Automatización de QA sobre interfaces: dado que admite imágenes, se puede alimentar con capturas de pantalla de una aplicación y pedir la generación de selectores, casos de prueba o descripciones de fallos reproductibles.
- Tutoría matemática y resolución paso a paso: los resultados de AIME 2025 del modelo base (pass@1 83,8, pass@5 90) lo sitúan como candidato para asistencia en problemas de competición, siempre con verificación humana.
- Prototipado en portátil o estación de trabajo sin GPU de datacenter: el conjunto GGUF + mmproj permite arrancar una demo multimodal completa con LM Studio o Jan en un equipo de escritorio, reduciendo el coste de evaluar el modelo antes de desplegarlo a escala.
- Generación de documentación técnica a partir de diagramas: combinando la entrada de imagen y la generación de texto, se pueden obtener explicaciones de arquitecturas o flujos a partir de una figura.

## Benchmarks y rendimiento

Los únicos datos disponibles corresponden al modelo base (Tesslate/OmniCoder-9B) y a una única familia de pruebas, AIME 2025:

| Benchmark | Resultado |
|---|---|
| AIME 2025 (pass@1) | 83.8 |
| AIME 2025 (pass@3) | 86.4 |
| AIME 2025 (pass@5) | 90 |
| AIME 2025 (pass rate) | 28.1 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ninguna otra prueba para la versión GGUF en la información disponible. Tampoco hay datos de degradación por cuantización comparando Q8_0 frente a Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia (sin contar el mmproj ni el KV cache): Q8_0 alrededor de 10 GB de pesos; Q6_K en torno a 7-8 GB; Q5_K_M aproximadamente 6-7 GB; Q4_K_M cerca de 5-6 GB. Son estimaciones derivadas de los 8,95B parámetros, no datos publicados.
- GPU recomendadas: para Q8_0 y contexto largo, una GPU con 16-24 GB (RTX 4090, RTX 3090, A10G, L4). Para Q4_K_M, GPU de 8-12 GB como RTX 4070, RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB.
- Cabe en GPU de consumidor: sí, en las cuantizaciones Q4_K_M y Q5_K_M con una GPU de 8-12 GB, y Q6_K/Q8_0 en 12-16 GB. Con 8 GB exactos habría que reducir la longitud de contexto y vigilar el mmproj.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con API OpenAI; la plantilla ChatML está lista para `--jinja`. El repositorio se declara `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de almacenamiento: el repo completo ocupa 32,0 GB, por lo que conviene descargar solo el fichero de cuantización deseado más el mmproj.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| OmniCoder-9B-GGUF (esta ficha) | 8,95B (9,41B segun card) | No disponible | Si (mmproj, imagen y video en plantilla) | Apache 2.0 | Cuantizacion comunitaria de Tesslate/OmniCoder-9B; solo ingles |
| Tesslate/OmniCoder-9B | 9,41B segun card | No disponible | Si | Apache 2.0 | Modelo base sin cuantizar; benchmarks AIME 2025 disponibles |
| Qwen/Qwen3.5-9B | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible en la informacion | Linaje upstream del modelo; referencia de arquitectura |
| ggufvault/OmniCoder-9B-i1-GGUF | 8,95B base | No disponible | Si | Apache 2.0 | Variante con cuantizaciones iQuants (IQ4_NL, IQ4_XS, IQ3_M) del mismo autor |

No hay datos de rendimiento de alternativas en la información disponible, por lo que la comparativa se limita a parametrar, licencia, modalidad y disponibilidad de cuantizaciones.

## Limitaciones y advertencias

- Idioma: el modelo declara únicamente inglés; su rendimiento en castellano no está verificado y puede degradarse notablemente.
- Riesgo de alucinación: es un modelo de casi 9.000 millones de parámetros sin resultados publicados de evaluación general (MMLU, HumanEval); en tareas de código y matemáticas conviene verificar las salidas.
- Contexto: la longitud de contexto no está documentada en el repo, por lo que no se puede planificar su uso para conversaciones o repositorios largos sin pruebas previas.
- Cuantización: la pérdida de calidad frente al modelo original no está medida; Q4_K_M puede degradar el razonamiento matemático y el tool calling, por lo que para uso agéntico en producción se recomienda Q6_K o Q8_0.
- Multimodalidad: el soporte de imagen depende de cargar correctamente el mmproj; la plantilla rechaza imágenes y vídeo en mensajes de sistema.
- Licencia Apache 2.0: permite uso comercial sin restricciones de atribución más allá de las habituales, pero conviene revisar la licencia y términos del modelo base (Tesslate/OmniCoder-9B y Qwen3.5-9B) antes de redistribuir.
- Repositorio comunitario: la cuantización la publica ggufvault, un tercero, no el autor del modelo base; el mantenimiento y la validación de los ficheros dependen de este empaquetador.
- Hardware: con 8 GB de VRAM y ventanas de contexto medianas el margen es ajustado; el repo completo exige 32 GB de disco.
- Etiquetas think y modo razonamiento: la plantilla está preparada para ellos, pero no se documenta el comportamiento concreto ni el coste en tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/OmniCoder-9B-GGUF
- Modelo base Tesslate/OmniCoder-9B: https://huggingface.co/Tesslate/OmniCoder-9B
- Linaje upstream Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante iQuants: https://huggingface.co/ggufvault/OmniCoder-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
