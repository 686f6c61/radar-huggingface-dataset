# ggufvault/Qwen3.5-0.8B-GGUF

## Resumen
Qwen3.5-0.8B-GGUF es la distribucion cuantizada en formato GGUF del modelo Qwen/Qwen3.5-0.8B, un modelo multimodal (image-text-to-text) de aproximadamente 873 millones de parametros desarrollado por Alibaba Qwen y cuantizado por el usuario ggufvault. Esta pensado para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con soporte de vision mediante archivos mmproj.

El modelo resuelve el problema de desplegar un asistente conversacional multimodal en hardware modesto: al estar cuantizado en K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) puede ejecutarse en GPU de consumo y en CPU con requisitos de memoria reducidos, manteniendo la plantilla de chat ChatML de Qwen con soporte de tool calling y modo thinking.

Su relevancia actual radica en que combina tres capacidades poco frecuentes en un modelo sub-1B: entrada de imagen, function calling estructurado y etiquetas think, lo que lo convierte en una opcion viable para prototipado rapido y despliegue en el borde sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal, clase `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 873M (772.845.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj para vision) |

## Arquitectura y entrenamiento
La arquitectura es un transformer multimodal de la familia Qwen3.5, implementado como `Qwen3_5ForConditionalGeneration`. El modelo procesa texto e imagenes: la plantilla Jinja2 embebida en el GGUF define tokens especiales `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`, y tambien contempla video con `<|video_pad|>`. El componente de vision se distribuye como archivo mmproj separado, requisito habitual en llama.cpp para modelos multimodales.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Lo que si documenta el autor de la cuantizacion es el corpus de calibracion empleado para generar los K-quants: una mezcla hibrida denominada bartowski_v6 con `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibracion). Esta mezcla cubre chat multiturno, tool calling, razonamiento matematico y codigo.

## Capacidades
- Generacion de texto conversacional en formato ChatML con etiquetas think para razonamiento explicito.
- Comprension de imagenes (image-text-to-text) mediante el archivo mmproj; la plantilla de chat admite multiples imagenes y entradas de video.
- Tool calling y function calling con un formato estructurado `<tool_call>` / `<function=...>` / `<parameter=...>` documentado en la model card.
- Soporte de system prompt y conversaciones multiturno.
- Capacidades de codigo y matematicas derivadas de su calibracion y de la linea base Qwen3.5.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: la plantilla se describe como "Thinking-Ready", aunque no se detalla el mecanismo.

## Casos de uso
- Asistente local de escritorio con vision: el modelo puede responder preguntas sobre capturas de pantalla o fotos desde LM Studio u Ollama, con el mmproj cargado, sin enviar datos a la nube; adecuado por su tamano reducido y licencia Apache 2.0.
- Automatizacion de atencion al cliente en el borde: gestiona dialogos multiturno con system prompt y tool calling para consultar APIs internas, desplegable en un servidor con poca VRAM.
- Extraccion estructurada de informacion desde documentos escaneados: al aceptar imagenes y emitir tool calls con JSON, puede clasificar facturas o formularios en un pipeline de back office.
- Prototipado de agentes multi-paso: su soporte de `<tool_call>` y etiquetas think permite construir bucles de razonamiento con herramientas en entornos de desarrollo, antes de escalar a modelos mayores.
- Generacion y revision de codigo asistida en IDE local: la calibracion incluye instrucciones de Python y el modelo puede integrarse en plugins que invocan llama.cpp para autocompletado o explicacion de fragmentos.
- Clasificacion y moderacion de contenido multimodal: analiza texto e imagenes en lotes pequenos para etiquetar contenido en un pipeline de moderacion, aprovechando el bajo coste de inferencia.
- Educacion y tutoria offline: responde dudas con razonamiento paso a paso (etiquetas think) en dispositivos sin conexion, util en aulas o entornos con restricciones de red.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la etiqueta `eval-results`, pero no se proporcionan cifras de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 873M de parametros, las cuantizaciones Q4_K_M a Q8_0 ocupan del orden de cientos de megabytes a ~1 GB de pesos, mas el mmproj para vision y la cache KV.
- GPU recomendadas: no disponible; por tamano, cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100) aunque estas ultimas estarian sobredimensionadas.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de tarjetas con 4 GB o mas de VRAM; en CPU funciona con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio tambien declara compatibilidad con transformers y endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-GGUF (este) | 873M | no disponible | Si (mmproj) | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.5-0.8B (base) | 873M | no disponible | Si | Apache 2.0 | Hugging Face, safetensors |
| ggufvault/Qwen3.5-0.8B-i1-GGUF | 873M | no disponible | Si | Apache 2.0 | Hugging Face, GGUF iQuant |
| Otros modelos sub-1B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la diferencia principal entre el modelo base y esta version es el formato de pesos y la calibracion usada en la cuantizacion.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo pequeno, es esperable una menor robustez frente a prompts ambiguos, pero no hay datos documentados.
- Riesgo de alucinacion: no cuantificado; con 873M de parametros el riesgo de fabricar hechos es relevante en tareas de conocimiento abierto.
- Limitaciones de contexto o idioma: la longitud de contexto y la lista de idiomas no estan disponibles, por lo que no se puede garantizar el comportamiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: la cuantizacion introduce perdida de precision frente al modelo base en safetensors; para vision es obligatorio cargar el archivo mmproj; la plantilla de chat requiere `--jinja` en llama.cpp; el autor advierte que las variantes iQuant estan en otro repositorio y no en este.
- El modelo base es de terceros (Alibaba Qwen) y esta cuantizacion la mantiene un usuario comunitario (ggufvault), sin garantia de soporte.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Linea base upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Variante iQuant: https://huggingface.co/ggufvault/Qwen3.5-0.8B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
