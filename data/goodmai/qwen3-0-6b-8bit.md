# goodmai/Qwen3-0.6B-8bit

## Resumen

Qwen3-0.6B-8bit es una conversión al formato MLX del modelo Qwen/Qwen3-0.6B, publicada por el usuario goodmai (repositorio goodmai/Qwen3-0.6B-8bit) y orientada a ejecución local en Apple Silicon sin dependencias de Python. Se trata de un modelo de generación de texto de 0,6 mil millones de parámetros, cuantizado a 8 bits, derivado a su vez de la conversión oficial mlx-community/Qwen3-0.6B realizada con mlx-lm 0.24.0. El problema que resuelve es ofrecer una variante ligera y cuantizada del modelo Qwen3 pequeño para integrarla en el stack Basalt (macOS 27+, Swift 6.4, framework MLX), permitiendo servir el modelo con API compatible con OpenAI, Anthropic y MCP.

Su relevancia es acotada pero clara: los modelos de menos de mil millones de parámetros se usan cada vez más para chat en local, tareas de clasificación y prototipado rápido en portátiles con chip de Apple. Con 0,6 GB de repositorio y licencia Apache 2.0, el modelo es fácil de descargar y probar. Ahora bien, el autor no ha publicado datos propios de arquitectura, contexto ni benchmarks: la ficha refleja únicamente lo verificable en el repositorio y en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-0.6B; no se detalla en la model card) |
| Parametros totales | 0,6 B (indicado en el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits (MLX); no se detallan otros formatos en el repositorio |
| Idiomas soportados | No disponible (lista vacia en Hugging Face) |
| Licencia | Apache 2.0 (enlaza a la licencia del modelo base) |
| Formato de pesos | Safetensors en formato MLX (libreria: mlx) |
| Tamano del repositorio | 0,6 GB |
| Modelo base | Qwen/Qwen3-0.6B |
| Libreria | mlx (mlx-lm 0.24.0 para la conversion upstream) |
| Plataforma objetivo | Apple Silicon (macOS 27+, Swift 6.4 en Basalt) |
| Descargas / likes | 49 descargas / 0 likes |
| Fechas | Creado 2026-11-15; actualizado 2026-12-22 |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura ni proceso de entrenamiento propios: es una cuantizacion de 8 bits en formato MLX de mlx-community/Qwen3-0.6B, que a su vez procede de Qwen/Qwen3-0.6B. Dado que el modelo base es un transformer decoder-only de menos de mil millones de parámetros, la misma familia se emplea habitualmente como modelo denso autoregresivo con atención multi-cabeza y una ventana de contexto media; no obstante, los detalles concretos de capas, dimensiones, tokens de entrenamiento, composición del corpus o ajustes posteriores (RLHF, DPO) no constan en la model card.

La única innovación tecnica explicitamente documentada es la cadena de conversión a MLX mediante mlx-lm 0.24.0 y la integración con Basalt (v0.11.0 a v0.23.0): un servidor en Swift 6.4 que expone endpoints locales compatibles con OpenAI (/v1/*), Anthropic (/v1/messages) y MCP (basalt serve --mcp). No se reportan tecnicas de decodificacion especulativa, atención lineal ni modos de "thinking" específicos de esta variante. Si la model card del modelo base menciona etiquetas think, en este repositorio no aparecen reflejadas.

## Capacidades

- Generación de texto y chat conversacional en local, según la etiqueta conversational y el pipeline text-generation.
- Conversaciones multi-turno mediante la plantilla de chat del tokenizer (apply_chat_template).
- Cuantizacion de 8 bits en MLX para inferencia en Apple Silicon sin Python (Basalt) o con mlx-lm.
- Servido como endpoint local compatible con OpenAI, Anthropic y MCP a través de Basalt.
- No se documentan capacidades de visión, audio, tool calling, razonamiento multi-paso ni agentes específicas de este repositorio.
- No se detalla el soporte multilingüe en la información proporcionada; la lista de idiomas en Hugging Face aparece vacía.

## Casos de uso

- Chat local en macOS: usarlo a través de `basalt serve --model goodmai/Qwen3-0.6B-8bit --rest` para tener un endpoint local sin Python ni conexión de red, apropiado para prototipos y pruebas de integración con clientes compatibles con OpenAI.
- Asistente privado en portátil con chip M: al caber en menos de un gigabyte de disco y ejecutarse por MLX, permite mantener conversaciones sin enviar datos a servicios en la nube.
- Integración MCP en herramientas de desarrollo: el servidor Basalt expone MCP, de modo que el modelo puede servir como backend de texto en flujos de desarrollo asistido en Apple Silicon.
- Clasificación y etiquetado rápido de texto: con 0,6 B de parámetros es viable procesar lotes pequeños para extraer categorías, resúmenes cortos o extracción de campos en documentos internos.
- Evaluación de prompts y regresiones: por su bajo coste de inferencia, sirve como modelo de referencia para medir el impacto de cambios en prompts o plantillas de chat antes de escalar a modelos mayores.
- Demo y validación de infraestructura: el repositorio incluye un lanzador de un clic en Hugging Face Spaces; útil para comprobar el flujo de carga MLX y la latencia real en el hardware objetivo antes de integrarlo en producción.
- Prototipado de wrappers Anthropic-compatible: permite probar clientes que hablan `/v1/messages` en local sin depender de la API de Anthropic, sustituyendo después el modelo por uno de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon (macOS 27+ para Basalt; mlx-lm funciona en Apple Silicon en general). No hay soporte documentado para GPU NVIDIA ni CPU x86.
- Disco: aproximadamente 0,6 GB de pesos en 8 bits; el repositorio ocupa 0,6 GB.
- Memoria unificada: el autor no publica cifras; por el tamaño del repositorio, la inferencia en 8 bits requiere del orden de un gigabyte de memoria unificada, pero es una estimación no confirmada por la model card.
- GPU recomendadas: equipos Mac con chip M (M1, M2, M3, M4 y variantes Pro/Max) son el entorno previsto; no se listan modelos concretos.
- Opciones de despliegue: Basalt v0.11.0 o superiores (`basalt serve --model goodmai/Qwen3-0.6B-8bit --rest`), mlx-lm 0.24.0 o compatible, lanzador web de Hugging Face Spaces (run-with-basalt).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el recuento de parametros de HF no esta verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3-0.6B-8bit | 0,6 B (sin verificar) | No disponible | Apache 2.0 | MLX, 8 bits, Apple Silicon | 49 descargas |
| mlx-community/Qwen3-0.6B-8bit | 0,6 B | No disponible | Apache 2.0 | MLX, 8 bits, Apple Silicon | Conversion upstream referenciada |
| Qwen/Qwen3-0.6B | 0,6 B | No disponible | Apache 2.0 | Pesos originales (formato completo) | Modelo base |
| Qwen3-0.6B-4bit (convertidos MLX) | 0,6 B | No disponible | Apache 2.0 | MLX, 4 bits | No se aportan datos en la informacion disponible |

## Limitaciones y advertencias

- Modelo pequeño: con 0,6 B de parámetros, el riesgo de alucinación y de razonamiento superficial es alto; no es adecuado para tareas sensibles sin verificación humana.
- No se publican especificaciones de contexto ni evaluaciones; no se puede garantizar el comportamiento en diálogos largos.
- La lista de idiomas en Hugging Face esta vacía y no se documenta el multilingüismo, por lo que la calidad fuera del inglés o del chino no está garantizada.
- Licencia Apache 2.0 (heredada del modelo base); cualquier uso comercial debe respetar los términos del LICENSE de Qwen/Qwen3-0.6B.
- Dependencia exclusiva del ecosistema MLX: los pesos no son GGUF ni compatibles con llama.cpp, vLLM, Ollama o TGI; solo se ejecutan en Apple Silicon.
- El repositorio es una conversión de terceros (goodmai) sobre la conversión de mlx-community; no hay validaciones de calidad ni de seguridad propias.
- El recuento de parámetros en Hugging Face esta marcado como sin verificar.
- No se documentan modos de razonamiento, tool calling ni agentes específicos de esta cuantización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goodmai/Qwen3-0.6B-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Conversión upstream en MLX: https://huggingface.co/mlx-community/Qwen3-0.6B-8bit
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
- Lanzador web Basalt (HF Spaces): https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3-0.6B-8bit&role=chat
- Web de Basalt: https://bas-alt.vercel.app
- Índice de agentes (llms.txt): https://bas-alt.vercel.app/llms.txt
- Release Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Release Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Índice en ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
