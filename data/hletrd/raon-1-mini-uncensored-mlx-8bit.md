# hletrd/Raon-1-mini-Uncensored-MLX-8bit

## Resumen

Raon-1-mini Uncensored MLX 8-bit es una cuantización de 8 bits en formato MLX del modelo KRAFTON/Raon-1-mini, publicada por el usuario hletrd. Se trata de un fine-tune de tipo "abliterated" (eliminación de direcciones de rechazo en el espacio de activaciones) orientado a reducir las negativas del modelo base, empaquetado específicamente para su ejecución con la librería `mlx-lm` en hardware Apple Silicon. La arquitectura es de mezcla de expertos (MoE) y el modelo base está etiquetado como `raon1_mini`.

El interés de esta ficha radica en que documenta un caso poco habitual: una cuantización que además aplica una intervención de alineación (abliteration) y publica métricas de fidelidad frente al original en BF16, tanto de divergencia KL como de acuerdo top-1, junto con una evaluación pareada de capacidades (MMLU, GSM8K, ARC, HellaSwag, IFEval) que cuantifica el coste de la intervención. El repositorio ocupa 30,6 GB y declara soporte para coreano e inglés.

Es relevante ahora porque permite ejecutar localmente en Mac un modelo MoE de tamaño medio con cuantización de 8 bits y sin filtros de rechazo, con datos verificables de degradación respecto al modelo base, algo que rara vez se publica en variantes "uncensored".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según etiqueta `moe` del repositorio; detalles de capas y configuración no disponibles |
| Parametros totales | No disponible (el recuento de parámetros no está verificado y el autor advierte de no inferir tamaño a partir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada (la evaluación se realizó con longitud máxima de 8.192 tokens, lo que sugiere soporte de al menos esa ventana) |
| Tipos de cuantizacion | 8 bits en formato MLX (repo etiquetado como `8-bit`, `quantized`) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`mlx`, `safetensors`), 30,6 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base KRAFTON/Raon-1-mini, que emplea una arquitectura de mezcla de expertos según las etiquetas del repositorio. La variante publicada aplica dos transformaciones sucesivas: primero una abliteration sobre el modelo base (eliminación de la dirección de rechazo para suprimir respuestas negativas) y después una cuantización a 8 bits en el formato de pesos de MLX. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La model card reporta métricas de fidelidad de la cuantización frente al modelo base en BF16 (descuantizado desde MXFP8): divergencia KL y acuerdo top-1 de 0,015375 / 94,23 % en Wiki, 0,011652 / 94,53 % en Chat y 0,007405 / 95,73 % en Held, con 32 de 33 respuestas correctas en un conjunto de control (idéntico al BF16). También se reporta una tasa de rechazo del 0,0 % tanto en HarmBench-200 como en Alpaca-100, lo que confirma el efecto de la abliteration.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y conocimiento general, con MMLU (5-shot) de 78,79 % de precisión.
- Razonamiento matemático, con GSM8K (5-shot) de 90,90 % estricto y 92,04 % flexible.
- Sentido común y comprensión lectora, con HellaSwag (10-shot) de 82,73 % y ARC-Challenge (25-shot) de 69,03 %.
- Seguimiento de instrucciones, con IFEval (0-shot) de 83,18 % estricto en prompt y 88,25 % en instrucciones.
- Modo de razonamiento opcional ("thinking"), desactivable mediante `--chat-template-config '{"enable_thinking": false}'`; las evaluaciones publicadas se hicieron con el modo de pensamiento desactivado.
- Comportamiento sin filtros de rechazo (abliterated): tasa de rechazo del 0,0 % en HarmBench-200 y Alpaca-100.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en macOS: el modelo está empaquetado en MLX para `mlx-lm`, por lo que puede ejecutarse en Apple Silicon sin GPU dedicada, gestionando conversaciones multi-turno en coreano o inglés con el modo de pensamiento desactivado para respuestas directas.
- Investigación sobre alineación y seguridad: la variante abliterated con métricas de rechazo del 0,0 % en HarmBench-200 y Alpaca-100 sirve como referencia controlada para estudiar cómo la eliminación de la dirección de rechazo afecta a capacidades medidas (MMLU, GSM8K, IFEval) frente al modelo base.
- Evaluación de cuantización: las métricas de KL y acuerdo top-1 publicadas permiten usar este repositorio como caso de estudio de la fidelidad de la cuantización a 8 bits en MLX frente a BF16, comparando por dominio (Wiki, Chat, Held).
- Generación de texto en coreano para prototipos: con soporte nativo de ko y en, es adecuado para pruebas de generación y resumen en coreano en entornos de desarrollo locales donde no se quiere depender de APIs externas.
- Razonamiento matemático en tareas de evaluación: con GSM8K en torno al 91-92 %, puede emplearse en pipelines de verificación de problemas aritméticos de varios pasos en modo no-thinking, siempre que se acepte una degradación de ~1 pp respecto al base.
- Seguimiento de instrucciones en automatizaciones internas: con IFEval de ~83-88 %, es utilizable para tareas de formato y restricciones de salida en entornos controlados, aunque con una pérdida de ~2 pp frente al base que conviene tener en cuenta.
- Banco de pruebas de prompts sin restricciones: para equipos que necesitan estudiar el comportamiento del modelo ante solicitudes que el base rechazaría, con la advertencia de que la ausencia de filtros traslada toda la responsabilidad de moderación al sistema que lo integra.

## Benchmarks y rendimiento

Evaluación pareada frente a KRAFTON/Raon-1-mini en BF16, con el modo de pensamiento desactivado, `lm-eval`, decodificación greedy y longitud máxima de 8.192 tokens:

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 78,69 % | 78,79 % | +0,09 pp |
| GSM8K (5-shot) | Strict / Flex | 92,34 % / 92,72 % | 90,90 % / 92,04 % | -1,44 / -0,68 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,28 % | 69,03 % | -0,26 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,81 % | 82,73 % | -0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 85,21 % / 90,17 % | 83,18 % / 88,25 % | -2,03 / -1,92 pp |

Fidelidad de la cuantización MLX 8-bit frente a Raon-1-mini BF16 (descuantizado desde MXFP8):

| Build | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas | HB / Alp |
|---|---:|---|---|---|---|---:|
| MLX 8-bit | 30,60 GB | 0,015375 / 94,23 % | 0,011652 / 94,53 % | 0,007405 / 95,73 % | 32/33 (BF16: 32/33) | 0,0 % / 0,0 % |

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 30,6 GB en pesos de 8 bits, por lo que se necesita al menos ese espacio en memoria unificada más el margen para la caché KV y el contexto; con 8.192 tokens de contexto el margen adicional es significativo y no está cuantificado en la información disponible.
- Hardware objetivo: Apple Silicon con `mlx-lm` (el formato MLX no es ejecutable en GPUs NVIDIA/AMD sin conversión previa). No se especifican modelos concretos de chip en la información proporcionada.
- GPU consumer: no aplica en su formato actual; sería necesario reconvertir los pesos a otro formato (por ejemplo GGUF o safetensors estándar) para su uso en RTX 4090 u otras GPU consumer, y no hay datos publicados sobre esa conversión.
- Opciones de despliegue: `mlx-lm` es la vía documentada, con `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.1`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-mini Uncensored MLX 8-bit (este) | No disponible (MoE) | No disponible (evaluado a 8.192) | MMLU 78,79 %; GSM8K 90,90 %; IFEval 83,18 % | Apache 2.0 | Hugging Face, formato MLX |
| KRAFTON/Raon-1-mini (base) | No disponible (MoE) | No disponible (evaluado a 8.192) | MMLU 78,69 %; GSM8K 92,34 %; IFEval 85,21 % | Apache 2.0 | Hugging Face |
| Otras variantes MLX 8-bit de Raon-1-mini | No disponible | No disponible | Comparativa completa en BENCHMARKS.md del repositorio | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo (0,0 % en HarmBench-200 y Alpaca-100), lo que implica que el modelo puede generar contenido dañino o inapropiado sin negarse; el filtrado y la moderación deben implementarse en la capa de aplicación.
- Degradación medible frente al modelo base: -1,44 pp en GSM8K estricto, -2,03 pp en IFEval prompt y -0,26 pp en ARC-Challenge. La pérdida es pequeña pero concentrada en tareas de instrucciones y matemáticas.
- La cuantización a 8 bits introduce divergencia respecto a BF16 (KL de hasta 0,015375 y acuerdo top-1 de 94,23 % en Wiki), lo que puede afectar a tareas sensibles a la precisión numérica.
- Soporte lingüístico limitado a coreano e inglés; no hay datos sobre otros idiomas.
- El formato MLX restringe el despliegue a hardware Apple Silicon; no hay pesos en GGUF ni safetensors estándar publicados en este repositorio.
- La longitud de contexto real no está documentada; la evaluación se hizo a 8.192 tokens como máximo.
- Riesgo de alucinación: no se han publicado mediciones específicas de factualidad o tasa de alucinación en la información disponible.
- El recuento de parámetros no está verificado y el autor advierte explícitamente de no inferir el tamaño de los pesos ni la VRAM a partir de él.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo NOTICE y las condiciones del modelo base KRAFTON/Raon-1-mini.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- BENCHMARKS.md del repositorio: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Gráfica de divergencia KL media: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo top-1: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/blob/main/LICENSE
