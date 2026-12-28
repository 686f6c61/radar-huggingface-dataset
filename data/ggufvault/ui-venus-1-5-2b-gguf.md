# ggufvault/UI-Venus-1.5-2B-GGUF

## Resumen

UI-Venus-1.5-2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal inclusionAI/UI-Venus-1.5-2B, preparada por ggufvault con llama.cpp para su despliegue local. El modelo original es un modelo de vision-lenguaje orientado a comprension de interfaces graficas y tareas de agente GUI, construido sobre la arquitectura Qwen3-VL.

Esta variante ofrece pesos en cuantizacion estatica K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) junto con el proyector multimodal mmproj, lo que permite ejecutar inferencia image-text-to-text en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de gran capacidad. El repositorio ocupa 7,7 GB e incluye la plantilla de chat ChatML del modelo base.

La relevancia de esta publicacion radica en que reduce la barrera de entrada para experimentar con agentes GUI y automatizacion de escritorio en hardware de consumo, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (qwen3_vl), transformer multimodal vision-lenguaje |
| Parametros totales | 2,03 B segun metadatos del Hub (2,44 B segun la model card del cuantizador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector mmproj separado para vision |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3VLForConditionalGeneration, un transformer multimodal que procesa texto e imagenes mediante tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y tokens de video (`<|video_pad|>`). La plantilla de chat ChatML del modelo base se incluye embebida en el GGUF (5.291 caracteres, compatible con `--jinja`) y define el formato de mensajes system/user/assistant con etiquetas `<|im_start|>` y `<|im_end|>` como EOS.

La cuantizacion se realizo mediante conversion estatica K-Quant en llama.cpp. El corpus de calibracion empleado, denominado `bartowski_v6` (GGUFVault v6 Hybrid), combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multiturno, llamadas a herramientas, razonamiento matematico y codigo. No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset o uso de RLHF/DPO).

## Capacidades

- Comprension de imagenes y texto (pipeline image-text-to-text) con soporte de tokens de vision y video en la plantilla de chat.
- Generacion de texto conversacional en formato ChatML multiturno.
- Llamadas a herramientas y funciones mediante etiquetas XML `<tool_call>` con argumentos en JSON, segun la plantilla incluida.
- Orientado a tareas de agente GUI: analisis de capturas de pantalla e interaccion con interfaces de escritorio (tags `gui`, `agent`).
- Soporte de razonamiento de varios pasos segun la model card del cuantizador (calibracion con cadena de pensamiento).
- Plantilla de chat compatible con `--jinja`, lo que habilita tool calling en llama.cpp, Ollama y LM Studio.
- Parametros de muestreo por defecto del modelo base: `temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.0`.
- Idiomas concretos soportados: no disponibles.

## Casos de uso

- Automatizacion de escritorio con agentes GUI: el modelo puede recibir capturas de pantalla como entradas de vision y decidir clics o acciones, aprovechando los tags `gui` y `agent` para prototipar agentes de interfaz en local con llama.cpp u Ollama.
- Asistentes de accesibilidad: descripcion de pantallas e interfaces mediante el procesador de vision, integrable en herramientas de lectura de bajo consumo en GPU consumer.
- Automatizacion de pruebas de interfaz: analisis visual de paginas o aplicaciones para detectar elementos y generar acciones de prueba sin depender de selectores DOM.
- Chat multimodal local en escritorio: ejecucion en LM Studio, Jan u Open WebUI para conversaciones que combinen preguntas sobre imagenes con seguimiento multiturno en ChatML.
- Copiloto de documentacion tecnica: interpretacion de diagramas o capturas de interfaces para redactar guias de uso, aprovechando la entrada image-text-to-text.
- Integracion de tool calling en pipelines internos: la plantilla ChatML con `<tool_call>` permite conectar el modelo a funciones locales (por ejemplo, captura de pantalla, control de ventanas) sin un servidor en la nube.
- Prototipado educativo e investigacion en agentes multimodales: el tamano de 2 B parametros y las cuantizaciones Q4_K_M/Q8_0 facilitan experimentar en un portatil con 8-16 GB de VRAM o RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el corpus de calibracion empleado, sin metricas de evaluacion (MMLU, HumanEval, GSM8K u otras) para el modelo base ni para las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2-3 GB en Q4_K_M para los pesos de texto de 2 B parametros, mas una cantidad adicional para el proyector mmproj y los tokens de vision; el repositorio completo tiene 7,7 GB.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM (RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 para mayor margen y velocidad); tarjetas de datacenter como A100 o H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU consumer: si, incluso en tarjetas antiguas de 4 GB con Q4_K_M y en CPU por via de llama.cpp/Ollama.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; requiere archivo mmproj para el procesamiento de imagenes.
- Latencia y throughput estimados: no disponible; dependen de la cuantizacion elegida y del hardware, nada documentado en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UI-Venus-1.5-2B-GGUF (este) | 2,03 B (Hub) / 2,44 B (card) | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face |
| inclusionAI/UI-Venus-1.5-2B (base) | 2 B | No disponible | Sin benchmarks publicados | Apache 2.0 | Pesos originales en Hugging Face |
| Modelos Qwen3-VL de 2 B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; los unicos modelos identificables son el propio base y otros derivados de Qwen3-VL, sin resultados publicados en la informacion suministrada.

## Limitaciones y advertencias

- Riesgo de alucinacion en tareas de vision (descripciones de imagenes, interpretacion de interfaces), agravado por el tamano reducido (2 B parametros) y la cuantizacion.
- La model card no documenta los sesgos del modelo base, por lo que deben tratarse como desconocidos y validarse antes de uso en produccion.
- No hay informacion publicada sobre idiomas soportados ni calidad de salida fuera del ingles; el castellano no esta confirmado.
- Longitud de contexto no disponible: no se puede garantizar el manejo de conversaciones largas o imagenes de alta resolucion sin perdida de calidad.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen perdidas de precision respecto al modelo original; para tareas de agente GUI sensibles, preferir Q8_0 si el hardware lo permite.
- Requiere gestionar dos archivos: el GGUF del modelo y el proyector mmproj; usar solo texto sin mmproj pierde la capacidad multimodal.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe conservar la atribucion y las notas de licencia del modelo base inclusionAI/UI-Venus-1.5-2B.
- los parametros totales discrepan entre el Hub (2,03 B) y la model card del cuantizador (2,44 B); esta ultima probablemente incluye el proyector de vision, aunque no se explicita.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/UI-Venus-1.5-2B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/UI-Venus-1.5-2B
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/UI-Venus-1.5-2B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
