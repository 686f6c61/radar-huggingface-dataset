# ggufvault/code-any-shape-4b-GGUF

## Resumen

code-any-shape-4b es un modelo multimodal de 4,54B parámetros desarrollado por Dyfcalid y distribuido en formato GGUF por ggufvault. Está especializado en la generación de código a partir de entradas visuales: recibe imágenes (diagramas, bocetos, capturas) y texto, y produce código —incluyendo código para modelado 3D y CAD— como salida. La arquitectura es `Qwen3_5ForConditionalGeneration`, derivada de la línea Qwen3.5-4B, con soporte de visión mediante proyector multimodal (`mmproj`).

Su relevancia actual radica en que combina dos nichos poco cubiertos por modelos generalistas: la síntesis de programas a partir de especificaciones visuales y la generación de geometría 3D/CAD desde imágenes. Al estar cuantizado en GGUF (Q6_K, Q5_K_M, Q4_K_M), puede desplegarse localmente con llama.cpp, Ollama, LM Studio o Jan sin necesidad de GPU de datacenter.

El modelo se entrenó sobre el dataset CAS-600K y se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de desarrollo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de visión) |
| Parámetros totales | 4.205.751.296 (metadatos Hub); la model card indica 4,54B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (edición estática); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp); repo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal con codificador de visión y proyector (`mmproj`) que inyecta representaciones visuales en el espacio de tokens del modelo de lenguaje. La plantilla de chat es ChatML con soporte de etiquetas think (modo de razonamiento) y de tool calling, copiada del modelo base Dyfcalid/code-any-shape-4b. El pipeline declarado es `image-text-to-text`, con soporte de imágenes y vídeo en la plantilla Jinja2.

El entrenamiento del modelo base se realizó sobre el dataset Dyfcalid/CAS-600K, orientado a síntesis de programas y generación de código para formas 3D/CAD. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO. La cuantización GGUF se realizó con llama.cpp mediante conversión K-Quant estática, calibrada con el corpus `bartowski_v6` (mezcla de chat multi-turno, tool calling, razonamiento matemático de GSM8K y código Python de OpenHermes-2.5 y python_code_instructions_18k_alpaca).

## Capacidades

- Generación de código a partir de imágenes: síntesis de programas desde diagramas, bocetos o capturas.
- Generación de geometría 3D y código CAD a partir de imágenes (image-to-3D).
- Comprensión de imagen y texto combinados (pipeline image-text-to-text).
- Soporte de tool calling / function calling mediante plantilla ChatML con bloque `<tools>`.
- Modo de razonamiento (etiquetas think) integrado en la plantilla de chat.
- Conversación multi-turno con plantilla ChatML.
- Soporte de entrada de vídeo en la plantilla (marcadores `<|video_pad|>`).
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Generación de código CAD desde bocetos: el modelo recibe una imagen de un plano o pieza y produce código paramétrico (por ejemplo, scripts de CAD) que puede ejecutarse en herramientas de diseño. Es adecuado por su entrenamiento específico en image-to-3D y CAD.
- Reconstrucción de código desde capturas de pantalla: convertir capturas de interfaces o fragmentos de código en texto editable, útil en documentación técnica y migraciones.
- Asistente de programación multimodal en IDE: integrado vía Ollama o llama.cpp, el modelo puede responder preguntas sobre diagramas de arquitectura adjuntos y generar código asociado con tool calling.
- Prototipado rápido de modelos 3D: a partir de una imagen de referencia, generar scripts de geometría para impresión 3D o visualización, acelerando iteraciones de diseño.
- Automatización de pipelines de CI/CD para generación de código: el soporte de tool calling permite invocar funciones externas (compiladores, linters) en flujos multi-paso.
- Educación y documentación técnica: explicar diagramas y generar ejemplos de código a partir de figuras, con razonamiento paso a paso mediante etiquetas think.
- Despliegue local en estaciones de trabajo sin GPU de datacenter: las cuantizaciones Q4_K_M y Q5_K_M permiten inferencia en equipos consumer con llama.cpp u Ollama.

## Benchmarks y rendimiento

La model card incluye una figura de benchmarks copiada de Qwen/Qwen3.5-4B (referencia pre-cuantización), pero no se proporcionan valores numéricos en texto. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para 4,54B parámetros, Q4_K_M requiere aproximadamente 3-4 GB; Q5_K_M, 4-5 GB; Q6_K, 5-6 GB; Q8_0, 6-7 GB (estimación basada en el tamaño de pesos; no confirmada en la documentación).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100/H100 no necesarias pero válidas para mayor throughput.
- Cabe en GPU consumer: sí, en tarjetas con 6 GB o más para Q4_K_M/Q5_K_M; Q6_K y Q8_0 requieren 8 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo declara compatibilidad con endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| code-any-shape-4b (este) | 4,54B | no disponible | Apache 2.0 | Multimodal imagen→código/3D/CAD |
| Qwen3.5-4B (línea base) | ~4B | no disponible | no disponible en la información | LLM multimodal generalista |
| Modelos de code generation 4B (p. ej. variantes Qwen-Coder) | ~4B | no disponible | no disponible en la información | Generación de código texto→texto |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación en código generado desde imágenes ambiguas o de baja calidad.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificación.
- Sesgos conocidos: no disponibles en la documentación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento deben verificarse por separado.
- La cuantización introduce pérdida de precisión frente al modelo base en safetensors; para tareas críticas se recomienda Q6_K o Q8_0.
- El soporte de vídeo aparece en la plantilla pero no hay documentación de su calidad o disponibilidad efectiva.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/code-any-shape-4b-GGUF
- Modelo base: https://huggingface.co/Dyfcalid/code-any-shape-4b
- Línea upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Repo i1-GGUF (iQuants): https://huggingface.co/ggufvault/code-any-shape-4b-i1-GGUF
- Dataset: Dyfcalid/CAS-600K (referenciado en la model card, sin URL directa en la información)
- llama.cpp: https://github.com/ggml-org/llama.cpp
