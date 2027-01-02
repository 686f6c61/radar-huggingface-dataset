# KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile

## Resumen

KrynexAI 1.6-350M-Instruct-Mobile es un modelo de lenguaje causal de 350M de parámetros desarrollado por KrynexLabs, derivado mediante ajuste fino con LoRA del modelo base HuggingFaceTB/SmolLM2-360M-Instruct. Está orientado a inferencia en dispositivo (on-device) y en el borde (edge), con un tamaño que permite ejecutarlo en hardware modesto, incluidas CPU y GPU de consumo.

El modelo emplea una arquitectura transformer decoder, se entrena en precisión bfloat16 y está publicado bajo licencia Apache 2.0. La model card declara soporte para inglés, francés y chino, aunque la tabla de detalles internos solo menciona inglés, y el conjunto de datos sintético de ajuste fino es EN/RU, con lo que existe una discrepancia entre fuentes que conviene tener en cuenta.

Su relevancia radica en que demuestra el flujo completo de ajuste fino de un SLM (small language model) de forma muy ligera: LoRA con r=8 y alpha=16 sobre las proyecciones q, k, v y o de las 32 capas, con solo 1.638.400 parámetros entrenables (~0,47 %), entrenado con un script de NumPy en CPU durante unas 2,3 horas sobre 454 ejemplos. Es un caso ilustrativo de cómo adaptar un modelo pequeño a una tarea instructiva con recursos mínimos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (causal LM), 32 capas |
| Parametros totales | 350M (la model card cita también 360M; el modelo base es SmolLM2-360M-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16; los tags mencionan quant, ONNX y GGUF, pero los artefactos GGUF y ONNX previos fueron eliminados según la model card |
| Idiomas soportados | en, fr, zh (según metadatos); la model card declara únicamente inglés y el dataset de ajuste es EN/RU |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors), adaptador LoRA en formato PEFT (lora/adapter_model.safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder causal de 32 capas con 350M de parámetros. Según la model card, el preentrenamiento se realizó sobre 4 billones (4T) de tokens con una mezcla de FineWeb-Edu, DCLM y The Stack, junto con datasets filtrados propios, utilizando 64 GPU H100 y el framework nanotron. El post-entrenamiento combinó SFT con datasets públicos y propios, seguido de DPO con UltraFeedback, y datos de Argilla como Synth-APIGen-v0.1 para reescritura, resumen y function calling.

Sobre esta base se aplicó un ajuste fino instructivo con LoRA: r=8, alpha=16 (escala 2.0), módulos objetivo `q_proj`, `k_proj`, `v_proj` y `o_proj` en las 32 capas, con 1.638.400 parámetros entrenables (~0,47 %). El adaptador está fusionado en `model.safetensors` y también se publica por separado en `lora/`. El entrenamiento se hizo con un trainer LoRA en NumPy puro sobre CPU, en 227 pasos de optimizador (continuando desde un checkpoint de 25 pasos), con 454 ejemplos y 42.261 tokens, alcanzando una pérdida de validación de 0,934 en 4 ejemplos reservados, en aproximadamente 2,3 horas. El dataset es totalmente sintético: 1.848 ejemplos de chat (EN/RU) generados desde cero con respuestas verificadas programáticamente.

## Capacidades

- Generación de texto coherente en inglés para temas generales.
- Seguimiento de instrucciones y conversación multi-turno mediante plantilla de chat `<|im_start|>role\n...<|im_end|>\n`, con parada en `<|im_end|>` (id 2).
- Conocimiento general y razonamiento de varios pasos, con rendimiento limitado por su tamaño.
- Reescritura de texto y resumen, según la model card.
- Function calling (llamada a funciones) en la versión instruct.
- Ejecución en dispositivo (on-device) y edge, con soporte para transformers.js según los tags.
- Capacidad multilingüe declarada en metadatos (en, fr, zh), si bien la evidencia de entrenamiento se limita a en y ru.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Asistente local en navegador o dispositivo móvil: puede ejecutarse con transformers.js o en CPU gracias a sus 350M de parámetros, permitiendo conversaciones sin conexión y sin enviar datos a la nube.
- Autocompletado y sugerencias en editores: el bajo coste de inferencia permite generar continuaciones de texto o frases sugeridas en tiempo real en portátiles sin GPU dedicada.
- Resumen de notas o correos en el borde: la model card declara soporte de sumarización, útil para procesar texto corto localmente con privacidad.
- Reescritura de mensajes o tono: aplicación típica de la capacidad de rewriting para ajustar estilo de notificaciones o respuestas en aplicaciones de mensajería.
- Prototipado de pipelines de function calling: la integración de Synth-APIGen-v0.1 permite probar llamadas a herramientas en entornos de desarrollo con recursos mínimos.
- Filtrado y clasificación ligera de texto en el dispositivo: el tamaño reducido permite usarlo como primer filtro para decidir si un texto requiere un modelo mayor, reduciendo costes de cómputo.
- Educación y demostraciones de ajuste fino: al incluir el adaptador LoRA y el script de entrenamiento en NumPy, sirve como ejemplo didáctico reproducible de fine-tuning de SLM en CPU.

## Benchmarks y rendimiento

Resultados publicados en la model card para el modelo base preentrenado:

| Metrica | KrynexAI 1.6 (base) |
|---|---|
| HellaSwag | 54,5 |
| ARC (Average) | 53,0 |
| PIQA | 71,7 |
| MMLU (cloze) | 35,8 |
| CommonsenseQA | 38,0 |
| TriviaQA | 16,9 |
| Winogrande | 52,5 |
| OpenBookQA | 37,4 |
| GSM8K (5-shot) | 3,2 |

Resultados publicados para el modelo instruct:

| Metrica | KrynexAI 1.6 (instruct) |
|---|---|
| IFEval (Average prompt/inst) | 41,0 |
| MT-Bench | 3,66 |
| HellaSwag | 52,1 |
| ARC (Average) | 43,7 |
| PIQA | 70,8 |
| MMLU (cloze) | 32,8 |
| BBH (3-shot) | 27,3 |
| GSM8K (5-shot) | 7,43 |

No se han publicado resultados comparativos directos frente a modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 350M de parámetros ocupan del orden de 0,7 GB solo en pesos; el detalle exacto y el espacio para la caché KV dependen de la longitud de contexto, que no está disponible. En cuantización de 8 bits se situaría en torno a 0,35-0,4 GB y en 4 bits por debajo de 0,25 GB, siempre considerando que la model card no publica artefactos GGUF u ONNX actuales.
- GPU recomendadas: por tamaño, cabe en cualquier GPU de consumo; las opciones típicas son RTX 3060, RTX 4060, RTX 4090, así como GPUs de datacenter como A100 o H100 solo por razones de agregación de instancias.
- Cabe en consumer GPU: sí, en todas las GPU de consumo actuales con al menos 2 GB de VRAM, y también en CPU.
- Opciones de despliegue: transformers (formato safetensors), text-generation-inference (según los tags endpoints_compatible y text-generation-inference), transformers.js para navegador; llama.cpp y Ollama requieren reconvertir a GGUF, ya que los artefactos GGUF y ONNX previos fueron eliminados según la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tamaño reducido sugiere baja latencia en hardware de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponible |
|---|---|---|---|---|---|
| KrynexAI 1.6-350M-Instruct-Mobile | 350M | no disponible | MMLU cloze 32,8 instruct; IFEval 41,0 | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct (modelo base) | 360M | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros modelos de ~350M | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparador directo verificable es SmolLM2-360M-Instruct, del que este modelo es ajuste fino con LoRA; no se dispone de cifras de benchmarks comparativas en la información proporcionada.

## Limitaciones y advertencias

- Tamaño muy reducido (350M): el conocimiento general y el razonamiento son limitados; el MMLU de 32,8 y el GSM8K de 7,43 en instruct indican poca capacidad para tareas académicas y matemáticas.
- Riesgo alto de alucinación en preguntas factuales; de hecho, TriviaQA se sitúa en 16,9 en el modelo base.
- El ajuste fino instructivo se entrenó con solo 454 ejemplos y 42.261 tokens en un dataset sintético, por lo que la adherencia a instrucciones es frágil (IFEval 41,0, MT-Bench 3,66).
- Discrepancia lingüística: los metadatos declaran en, fr, zh; la model card declara únicamente inglés; el dataset de ajuste es EN/RU. El multilingüismo real en fr y zh no está respaldado por evidencia de entrenamiento.
- La longitud de contexto no está documentada explícitamente en la información disponible; conviene verificarla en la configuración del modelo antes de producir.
- Los artefactos GGUF y ONNX publicados anteriormente fueron eliminados tras el ajuste fino; quien necesite estos formatos debe convertirlos a partir de los pesos safetensors actuales.
- Licencia Apache 2.0: permite uso comercial y modificación con las condiciones estándar de atribución; no se declaran restricciones adicionales en la información disponible.
- El model card menciona el base_model SmolLM2-360M-Instruct; las obligaciones de licencia del modelo base (Apache 2.0) se mantienen compatibles, pero conviene revisar la model card original del modelo base para documentación completa.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset y adaptador LoRA incluidos en el propio repositorio: carpeta `dataset/` y carpeta `lora/` (rutas relativas al repo de Hugging Face)
- No se han encontrado otros enlaces a papers, blogs o demos en la búsqueda web realizada.
