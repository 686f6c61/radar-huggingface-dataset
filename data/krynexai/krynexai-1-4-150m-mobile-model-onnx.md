# KrynexAI/KrynexAI-1.4-150M-Mobile-Model-ONNX

## Resumen

KrynexAI 1.4 es un modelo de lenguaje causal de ~150 millones de parámetros publicado por KrynexAI, derivado de HuggingFaceTB/SmolLM2-135M y distribuido en formato ONNX (además de pesos safetensors y variantes GGUF según las etiquetas del repositorio). Está diseñado para generación de texto con huella de memoria mínima —el autor declara ~270 MB en bfloat16— y despliegue en dispositivo (on-device), navegador vía transformers.js o entornos edge con recursos limitados.

Su relevancia radica en la combinación de ventana de contexto de 8192 tokens con un tamaño lo suficientemente pequeño para caber en GPU de consumo, CPU y clientes web. El repositorio se presenta como modelo base ajustado con instrucciones y datos propios de KrynexLabs, con soporte declarado de inglés, francés y chino.

El autor advierte explícitamente de que cerca de la mitad de los archivos del repositorio proceden del modelo original sin modificar y de que el contenido puede estar desactualizado o ser inexacto, por lo que la ficha refleja los datos declarados en la model card y no una verificación independiente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal de tipo Llama (declarada como "Llama-based Transformer Decoder") |
| Parametros totales | ~150M (base: SmolLM2-135M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | bfloat16, fp16; el repositorio incluye etiquetas gguf, onnx y quant, sin detalle de niveles de cuantización |
| Idiomas soportados | Inglés (en), francés (fr), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, safetensors (PyTorch), GGUF (según etiquetas del repositorio) |

## Arquitectura y entrenamiento

El modelo es un decoder causal basado en Llama, denso, de aproximadamente 150 millones de parámetros, construido sobre HuggingFaceTB/SmolLM2-135M como modelo base. La model card indica un entrenamiento sobre una mezcla de contenido web, código y datos educativos de escala declarada "multi-trillion token", pero no se detallan la composición porcentual del corpus, el número exacto de tokens procesados ni la estrategia de optimización (RLHF, DPO u otros).

Se citan tres datasets de KrynexLabs asociados al proyecto: KrynexLabs/KrynexAI-Dataset-Flash-Instruction, KrynexLabs/KrynexAI-Santa-Ana-Tusi-Pasco-Quechua y KrynexLabs/KrynexAI-Dataset-Mini-Top1. No hay información publicada sobre la metodología de ajuste supervisado, la duración del entrenamiento ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva con ventana de 8192 tokens, orientada a conversación multi-turno y prompts largos.
- Sigue instrucciones básicas y formato conversacional (etiquetas chat, según las etiquetas del repositorio).
- Soporte declarado de tres idiomas: inglés, francés y chino; el modelo base SmolLM2 cubre principalmente inglés.
- Capacidad de razonamiento, comprensión lectora y matemáticas de complejidad baja a media, coherente con su escala de 150M parámetros.
- Distribución preparada para inferencia en navegador mediante transformers.js y para ONNX Runtime.
- Ejecución en local con bajo consumo de memoria, apta para CPU y GPU de gama baja.
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Completado de texto ligero en aplicaciones web: integrado con transformers.js para autocompletado o sugerencias dentro del navegador del usuario, sin enviar datos a un servidor.
- Asistentes embebidos en aplicaciones móviles o de escritorio: con ~270 MB de pesos en bfloat16, el modelo cabe en memoria de dispositivos modestos y permite respuestas conversacionales sin conexión.
- Prototipado rápido de pipelines de generación de texto: sirve como punto de entrada para investigar prompting, tokenización y evaluación antes de escalar a modelos mayores.
- Clasificación y anotación ligera: generación de etiquetas, resúmenes cortos o reformulación de textos en lotes sobre CPU, con bajo coste por documento.
- Procesamiento de prompts de hasta 8192 tokens en tareas de extracción o resumen: útil para resumir transcripciones o hilos conversacionales breves en entornos edge.
- Educación y demostraciones en aula: al ser un modelo base de 150M parámetros con licencia Apache-2.0, permite explicar la arquitectura y la inferencia en tiempo real sobre hardware doméstico.
- Aplicaciones multilingües con inglés, francés o chino: despliegue de asistentes locales para alguna de esas tres lenguas en dispositivos sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados en la model card del autor:

| Benchmark | KrynexAI 1.4 |
|---|---|
| HellaSwag | 42.1 |
| ARC (media) | 43.9 |
| PIQA | 68.4 |
| MMLU (cloze) | 31.5 |
| CommonsenseQA | 33.9 |
| OpenBookQA | 34.6 |

No se incluyen comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~270 MB de pesos en bfloat16 o fp16; con cuantización a 8 bits bajaría a ~150-200 MB y a 4 bits a ~80-100 MB (estimación, no publicada por el autor).
- GPU recomendadas: cualquier GPU de consumo reciente con 1 GB o más de VRAM (RTX 2060, RTX 3060, RTX 4090) y GPUs de edge como Jetson Nano o Raspberry Pi con aceleración opcional.
- Cabe en GPU de consumo y en CPU; la model card no publica requisitos mínimos específicos.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js (navegador), llama.cpp y Ollama mediante conversión o variantes GGUF declaradas en las etiquetas.
- Latencia y throughput: no disponibles en la información proporcionada; en una GPU de consumo y con 150M parámetros se espera generación en tiempo real, pero el autor no aporta cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| KrynexAI 1.4 ONNX | ~150M | 8192 | Apache-2.0 | Hugging Face (ONNX/safetensors/GGUF) | Ver tabla de benchmarks |
| SmolLM2-135M (modelo base) | 135M | 8192 | Apache-2.0 | Hugging Face, transformers.js | No disponible en esta ficha |
| Qwen2.5-0.5B | 500M | 32768 | Apache-2.0 | Hugging Face | No disponible en esta ficha |
| Llama 3.2 1B | 1B | 131000 | Llama 3.2 Community License | Hugging Face | No disponible en esta ficha |

## Limitaciones y advertencias

- El autor advierte de que aproximadamente la mitad de los archivos del repositorio proceden del modelo base sin modificar y pueden estar desactualizados o ser inexactos.
- Sesgos desconocidos: no se publica análisis de sesgos ni filtros de seguridad; el corpus declarado de origen web puede introducir sesgos de género, culturales o de idioma.
- Riesgo alto de alucinación y errores factuales por su tamaño de 150M parámetros; los benchmarks de conocimiento (MMLU cloze 31.5, CommonsenseQA 33.9) indican comprensión limitada.
- El soporte de chino y francés no viene con evaluación específica; la calidad multilingüe puede ser irregular.
- La ventana de 8192 tokens no implica que el modelo utilice eficazmente todo el contexto; a esta escala, la atención sobre prompts largos pierde precisión.
- La licencia Apache-2.0 permite uso comercial con atribución; aun así, debe verificarse que los datasets de entrenamiento propios cumplan con las condiciones de uso.
- No se documentan capacidades de tool calling ni de agentes; no es adecuado para tareas que exijan invocar funciones externas.
- Las cifras de benchmarks son las declaradas por el autor; no se ha publicado verificación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KrynexAI/KrynexAI-1.4-150M-Mobile-Model-ONNX
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset KrynexLabs/KrynexAI-Dataset-Flash-Instruction: https://huggingface.co/datasets/KrynexLabs/KrynexAI-Dataset-Flash-Instruction
- Dataset KrynexLabs/KrynexAI-Santa-Ana-Tusi-Pasco-Quechua: https://huggingface.co/datasets/KrynexLabs/KrynexAI-Santa-Ana-Tusi-Pasco-Quechua
- Dataset KrynexLabs/KrynexAI-Dataset-Mini-Top1: https://huggingface.co/datasets/KrynexLabs/KrynexAI-Dataset-Mini-Top1
- Revisión en vídeo: https://www.youtube.com/watch?v=qpV0DnLezzc
