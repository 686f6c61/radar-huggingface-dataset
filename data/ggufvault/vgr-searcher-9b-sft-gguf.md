# ggufvault/VGR-Searcher-9B-SFT-GGUF

## Resumen

VGR-Searcher-9B-SFT-GGUF es la version cuantizada en formato GGUF del modelo multimodal meituan-longcat/VGR-Searcher-9B-SFT, un modelo de vision-lenguaje de 9.410 millones de parametros y 8.953.803.264 parametros de pesos completos segun los metadatos del Hub. La cuantizacion la realiza el usuario ggufvault con llama.cpp en una edicion estatica de K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) pensada para su ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve tareas de comprension de imagen y texto (pipeline image-text-to-text, con proyector multimodal mmproj) y esta orientado a busqueda y recuperacion guiada por vision, segun se deduce de su nombre y de la plantilla de chat ChatML con soporte de herramientas. Su relevancia actual reside en que permite desplegar un modelo multimodal de 9B en hardware de consumo mediante cuantizacion de 4 a 8 bits, algo inviable con los pesos originales en bfloat16.

La arquitectura es Qwen3_5ForConditionalGeneration, linaje de Qwen/Qwen3.5-9B, con licencia Apache 2.0, plantilla de chat Jinja2 lista para `--jinja` y soporte de tool calling en el prompt. El repositorio ocupa 22,0 GB y registra 1.132 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector) |
| Parametros totales | 9,41B (8.953.803.264 parametros de pesos completos en el Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (edicion estatica K-Quants); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para vision); libreria declarada: transformers |

## Arquitectura y entrenamiento

La arquitectura declarada en el repositorio es `Qwen3_5ForConditionalGeneration`, correspondiente a un modelo multimodal con modulo de vision y proyector `mmproj` (pipeline `image-text-to-text`). El linaje del modelo es Qwen/Qwen3.5-9B, sobre el que se construye VGR-Searcher-9B-SFT. La plantilla Jinja2 embebida en `tokenizer.chat_template` gestiona contenido mixto con marcadores `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`, `<|video_pad|>` y bloque `<tools>` para herramientas, con tokens de control `<|im_start|>` y `<|im_end|>`.

No se disponibles datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF, DPO u otras) del modelo base; la model card no los incluye. La unica informacion de entrenamiento relevante corresponde a la cuantizacion: el corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, herramientas, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagen combinada con texto (image-text-to-text), con marcadores de vision en la plantilla.
- Soporte de entrada de video a nivel de plantilla (marcador `<|video_pad|>`), aunque no se detalla la implementacion.
- Soporte de tool calling y function calling mediante bloque `<tools>` y emision de `<tool_call>` con JSON de nombre y argumentos.
- Modo de razonamiento tipo "thinking" a nivel de plantilla (etiquetas think declaradas en el nombre del perfil ChatML).
- Capacidades multilingues: no disponibles (no se listan idiomas en el repo).
- Razonamiento matematico y generacion de codigo inferidos del corpus de calibracion, no confirmados con benchmarks propios.

## Casos de uso

- Busqueda visual de documentos: el modelo puede recibir una captura de pantalla o imagen de documento junto a una consulta y devolver una respuesta o los datos extraidos, aprovechando el pipeline image-text-to-text y el proyector mmproj.
- Atencion al cliente multimodal: permite procesar imagenes enviadas por el usuario (capturas de error, fotos de productos) junto a texto en conversaciones multi-turno con plantilla ChatML.
- Agentes con herramientas: la plantilla soporta `<tools>` y `<tool_call>`, lo que permite construir agentes que consulten APIs externas (buscadores, bases de datos) encadenando llamadas.
- Extraccion de informacion de imagenes en local: con cuantizacion Q4_K_M se puede desplegar en equipos de sobremesa con GPU de consumo para procesar imagenes sin enviar datos a la nube.
- Asistente de programacion con imagenes de errores: combinando vision con la generacion de codigo del linaje Qwen3.5, puede analizar capturas de stack traces o de interfaces para sugerir parches.
- Razonamiento matematico asistido visualmente: interpretar figuras, graficos o ecuaciones escritas a mano y resolver el problema paso a paso con el corpus de calibracion que incluye GSM8K.
- Prototipado en Ollama/LM Studio: para investigadores que necesitan evaluar el modelo base VGR-Searcher-9B-SFT en un entorno local sin descargar los pesos completos.

## Benchmarks y rendimiento

La model card remite a las figuras de Qwen3.5-9B pre-cuantizacion, pero no presenta valores numericos tabulados en la informacion proporcionada. No hay benchmarks especificos del modelo VGR-Searcher-9B-SFT ni de las cuantizaciones publicados en la model card.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-5,8 GB para Q4_K_M, 6,5-7 GB para Q5_K_M, 8,5-9 GB para Q6_K y 10-11 GB para Q8_0 (estimacion para 9,41B en funcion de las cuantizaciones listadas; no se proporcionan cifras oficiales).
- GPU recomendadas: A100, H100 o RTX 4090 para carga completa en precision alta y contexto largo; RTX 4070 Ti / 4080 para Q5_K_M y Q4_K_M; RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M a contexto moderado.
- Cabe en GPU de consumo: si, en el rango Q4_K_M a Q6_K dependiendo de la VRAM disponible; en Q4_K_M es viable en tarjetas de 8 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repo incluye plantilla Jinja2 lista para `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/VGR-Searcher-9B-SFT-GGUF | 9,41B | no disponible | imagen-texto | Apache 2.0 | Cuantizacion K-Quants de VGR-Searcher-9B-SFT |
| meituan-longcat/VGR-Searcher-9B-SFT | no disponible (base) | no disponible | imagen-texto | no disponible | Modelo base en transformadores, no cuantizado |
| Qwen/Qwen3.5-9B | 9B | no disponible | texto (base) | no disponible | Linaje declarado del modelo; sin vision segun la informacion disponible |
| ggufvault/VGR-Searcher-9B-SFT-i1-GGUF | no disponible | no disponible | imagen-texto | Apache 2.0 | Variante con iQuants (IQ4_NL, IQ4_XS, IQ3_M) |

## Limitaciones y advertencias

- Los datos sobre sesgos del modelo base no estan disponibles en la informacion de la model card.
- Riesgo de alucinacion propio de modelos de 9B en tareas de vision y generacion abierta; no hay evaluaciones publicadas que lo cuantifiquen.
- La longitud de contexto no se indica, por lo que no se puede garantizar el rendimiento en documentos largos o conversaciones extensas.
- Los idiomas soportados no estan declarados; no se puede asumir un buen rendimiento multilingue sin validacion.
- La cuantizacion Q4_K_M y Q5_K_M introducen perdida de precision frente a los pesos originales; para tareas de extraccion precisa se recomienda Q6_K o Q8_0.
- El repositorio incluye un proyector multimodal (mmproj) y la plantilla de chat depende de Jinja2 (`--jinja`); sin ese flag en llama.cpp el manejo de imagenes y herramientas falla.
- La licencia Apache 2.0 permite uso comercial siempre que se mantengan los avisos de atribucion y la licencia correspondiente; no se indica ninguna restriccion adicional en la informacion disponible.
- La cuantizacion ha sido realizada por un tercero (ggufvault), no por el autor original del modelo; la calidad de los cuantos depende del corpus de calibracion bartowski_v6 y del proceso de conversion.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/ggufvault/VGR-Searcher-9B-SFT-GGUF
- Variante con iQuants: https://huggingface.co/ggufvault/VGR-Searcher-9B-SFT-i1-GGUF
- Modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B-SFT
- Linaje Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
