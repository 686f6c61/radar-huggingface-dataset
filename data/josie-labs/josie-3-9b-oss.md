# josie-labs/JOSIE-3-9B-OSS

## Resumen

JOSIE-3-9B-OSS es un ajuste fino (fine-tune) de tipo LoRA fusionado sobre el checkpoint multimodal Qwen3.5-9B en su variante "gabliterated" (es decir, con una edición previa destinada a eliminar rechazos). Lo desarrolla Gökdeniz Gülmez bajo el sello josie-labs, y forma parte de una familia de seis modelos (0,8B, 2B, 3B, 4B, 8B y 9B) publicada bajo licencia Apache 2.0. El modelo se presenta como un asistente privado y directo, con cinco profundidades de razonamiento seleccionables y tool calling nativo en formato Qwen3.5.

Técnicamente es un checkpoint vision-language completo: conserva el encoder visual de Qwen3.5 sin modificar y se carga como `image-text-to-text` con `AutoModelForImageTextToText`. La arquitectura base es híbrida, combinando atención lineal Gated DeltaNet con atención completa con compuertas, y soporta una ventana de contexto de 262.000 tokens. El entrenamiento se realizó de extremo a extremo en Apple Silicon con MLX, lo que resulta poco habitual y relevante para quienes trabajan en entornos macOS.

Su interés actual reside en dos factores: por un lado, la selección de esfuerzo de razonamiento mediante argumentos de plantilla de chat (`reasoning_effort`), una funcionalidad que empieza a ser común pero que aquí se expone con cinco niveles; por otro, el aviso explícito del autor de que el proceso de "abliteration" no funcionó como se esperaba, lo que convierte al modelo en un caso documentado de fallo de esa técnica. Es un modelo con 9.653.104.368 parámetros reales según safetensors y un repositorio de 19,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + atención completa con compuertas; encoder visual Qwen3.5 |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.000 tokens |
| Tipos de cuantizacion | No disponible (el repo publica safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `josie-labs/Qwen3.5-9B-gabliterated`, un Qwen3.5-9B al que se le aplicó una edición de rechazos (Gabliteration) antes del ajuste. Sobre esa base se entrenó un LoRA por SFT que después se fusionó de vuelta en el checkpoint completo, de modo que el resultado es un modelo denso de 9,65B parámetros que conserva el encoder de visión original. La arquitectura subyacente combina capas de atención lineal Gated DeltaNet con capas de atención completa con compuertas, lo que permite sostener un contexto de 262K tokens con un coste de atención menor que un transformer clásico en las capas lineales.

El entrenamiento se realizó íntegramente en Apple Silicon con MLX, un detalle poco frecuente que el autor destaca. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; solo se indica que se usó SFT con LoRA. Sí se documenta que el tool calling se entrenó sobre ejecuciones reales de cinco arneses de agente de código: Codex CLI, Nativ, Hermes Agent, OpenCode y Claude Code. La innovación funcional más destacable es la inyección de una sección de "Reasoning Depth" en la plantilla de chat, que instruye al modelo sobre cuánto debe razonar según el nivel elegido.

## Capacidades

- Generación de texto conversacional con persona propia ("JOSIE") y una constitución condensada que actúa como system prompt por defecto.
- Razonamiento con cinco profundidades seleccionables: `none`, `low`, `medium` (por defecto), `high` y `ultra`, controladas mediante `enable_thinking` y `reasoning_effort` en la plantilla de chat.
- Tool calling nativo en formato Qwen3.5 (estilo OpenAI, `tools=[...]`), entrenado sobre trazas reales de arneses de agente.
- Capacidades multimodales de entrada: imagen y texto, heredadas del encoder visual de Qwen3.5.
- Razonamiento multi-paso y planificación: los niveles `high` y `ultra` producen listas TODO para tareas complejas.
- Capacidades multilingües limitadas al inglés según la model card.
- Modo de razonamiento desactivable para respuestas directas sin bloque de pensamiento.

## Casos de uso

- Asistente conversacional con control de coste: el nivel `none` o `low` permite respuestas directas y baratas en turnos simples, mientras que `medium` se reserva para consultas que requieren comprobación de supuestos.
- Agente de código integrado en CLI: el entrenamiento sobre Codex CLI, OpenCode, Claude Code, Hermes Agent y Nativ lo hace adecuado para flujos de edición de ficheros y ejecución de comandos con tool calling.
- Análisis de documentos e imágenes: al conservar el encoder visual, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales.
- Procesamiento de contexto largo: con 262K tokens puede resumir o consultar repositorios, expedientes o transcripciones extensas en una sola pasada.
- Planificación de tareas complejas: el nivel `high` genera listas TODO y descompone problemas, útil en pipelines de automatización con múltiples pasos.
- Despliegue local en Apple Silicon: al haberse entrenado con MLX y publicarse instrucciones para `mlx-vlm`, encaja en estaciones de trabajo Mac para prototipado privado sin depender de la nube.
- Evaluación de técnicas de ablación de rechazos: sirve como caso de estudio documentado de cómo una edición previa al SFT puede no mantenerse tras el ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para el modelo de 9B. La model card únicamente reporta una evaluación cualitativa sobre el modelo de 0,8B de la misma familia: un juez automático contabiliza entre el 61 % y el 78 % de los prompts dañinos reservados como rechazados en todas las profundidades de razonamiento. No se aportan cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (bf16/fp16): en torno a 19-20 GB solo para pesos, más caché KV; el repositorio ocupa 19,3 GB.
- Cuantización a 8 bits: aproximadamente 10-11 GB de pesos; a 4 bits, en torno a 5-6 GB, aunque el autor no publica versiones GGUF ni cuantizadas.
- GPU recomendadas para precisión completa: A100 40 GB, H100, L40S o RTX 4090 (24 GB, justa pero viable con contexto moderado).
- Cabe en GPU de consumo: sí, en RTX 4090/3090 a 24 GB en bf16 con contexto recortado, y en tarjetas de 12-16 GB solo mediante cuantización no oficial.
- Despliegue: transformers (`AutoModelForImageTextToText`), vLLM y TGI como opciones estándar para safetensors; `mlx-vlm` para Apple Silicon. No se documentan integraciones con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| JOSIE-3-9B-OSS | 9,65B | 262K | Imagen + texto | Apache 2.0 | Cinco niveles de razonamiento, tool calling, base gabliterated |
| Qwen3.5-9B (base) | ~9B | 262K | Imagen + texto | Según Qwen | Modelo original sin ajuste de persona ni niveles de esfuerzo |
| JOSIE-3-8B-OSS | 8,92B | No disponible | Solo instrucciones | Apache 2.0 | Basado en Ministral-3-8B, sin profundidades de razonamiento |
| JOSIE-3-4B-OSS | 4,66B | No disponible | Imagen + texto | Apache 2.0 | Misma familia, menor tamaño, base Qwen3.5-4B |

## Limitaciones y advertencias

- El propio autor advierte de que el modelo no está realmente sin censura: la edición de rechazos aplicada antes del entrenamiento no se mantuvo, y con razonamiento activado el modelo sigue rechazando una proporción elevada de peticiones.
- El nivel `ultra` puede entrar en bucles: repite pasos de razonamiento o elementos TODO hasta agotar el límite de tokens sin dar respuesta. Conviene fijar `max_new_tokens` y reintentar en `high` o `medium`.
- Los niveles `high` y `ultra` consumen muchos tokens: en problemas multi-paso suelen emplear entre 1.500 y 2.500 tokens, y en decodificación voraz pueden superar los 4.096.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está evaluado ni garantizado.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad; al ser un fine-tune de persona, puede priorizar el estilo sobre la precisión.
- Licencia Apache 2.0 permite uso comercial, pero la model card no ofrece garantías ni evaluaciones de seguridad para producción.
- El modelo base es una variante "gabliterated", lo que puede afectar a la fiabilidad de los filtros de seguridad en despliegues sensibles.
- El número de descargas (35) y de likes (3) es muy bajo, lo que limita la evidencia empírica de terceros sobre su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/josie-labs/JOSIE-3-9B-OSS
- Modelo base: https://huggingface.co/josie-labs/Qwen3.5-9B-gabliterated
- Qwen3.5-9B original: https://huggingface.co/Qwen/Qwen3.5-9B
- Web de la familia JOSIE: https://goekdeniz-guelmez.github.io/JOSIE-Model-Family/
- JOSIE-3-0.8B-OSS: https://huggingface.co/josie-labs/JOSIE-3-0.8B-OSS
- JOSIE-3-2B-OSS: https://huggingface.co/josie-labs/JOSIE-3-2B-OSS
- JOSIE-3-3B-OSS: https://huggingface.co/josie-labs/JOSIE-3-3B-OSS
- JOSIE-3-4B-OSS: https://huggingface.co/josie-labs/JOSIE-3-4B-OSS
- JOSIE-3-8B-OSS: https://huggingface.co/josie-labs/JOSIE-3-8B-OSS
- Ministral-3-3B-Instruct-2512: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Ministral-3-8B-Instruct-2512: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Paper referenciado (arXiv:2512.18901): https://arxiv.org/abs/2512.18901
