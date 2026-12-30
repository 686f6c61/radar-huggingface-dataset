# KrynexAI/KrynexAI-1.4-150M-Mobile-Model

## Resumen

KrynexAI 1.4 150M Mobile Model es un modelo de lenguaje causal de tipo decoder-only, derivado del modelo base HuggingFaceTB/SmolLM2-135M, publicado por KrynexAI con licencia Apache-2.0. Su objetivo es ofrecer generación de texto en dispositivos con recursos muy limitados (movil, edge) manteniendo un tamaño de en torno a 150 millones de parámetros y un contexto declarado de 8.192 tokens.

El modelo ha recibido un ajuste fino de instrucciones mediante LoRA (r=8, alpha=16) sobre las proyecciones de atención de las 30 capas, con 921.600 parámetros entrenables (aproximadamente el 0,61 % del total). El adaptador se ha fusionado en los pesos principales (`model.safetensors`) y también se publica por separado en formato PEFT. El conjunto de datos de instrucciones es completamente sintético, elaborado por el propio autor, con 1.848 ejemplos de chat en inglés y ruso.

Es relevante porque muestra un caso de extremo a extremo de ajuste fino de un SLM (small language model) en hardware modesto: el entrenamiento LoRA se realizó con un entrenador en NumPy puro sobre CPU, en 389 pasos y aproximadamente 1,5 horas. Los resultados de benchmarks publicados corresponden al modelo base previo al ajuste de instrucciones, por lo que no reflejan el rendimiento del modelo instruido.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only basado en Llama |
| Parametros totales | ~150M (modelo derivado de SmolLM2-135M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se listan exportaciones GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | en, fr, zh (metadatos de la model card); además ruso en el dataset de instrucciones |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) y adaptador LoRA PEFT en safetensors |

## Arquitectura y entrenamiento

Se trata de un transformer causal decoder-only de arquitectura basada en Llama, con 30 capas, derivado de HuggingFaceTB/SmolLM2-135M. El autor declara un entrenamiento sobre una mezcla de contenido web, código y datos educativos de múltiples billones de tokens; no se detallan proporciones, número exacto de tokens ni si hubo fases de RLHF o DPO.

La innovación destacable es el ajuste fino de instrucciones: un adaptador LoRA con r=8 y alpha=16 sobre `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 30 capas. El entrenamiento se hizo con un entrenador LoRA en NumPy puro sobre CPU, con 389 pasos de optimizador, 778 ejemplos y 71.855 tokens, alcanzando una pérdida de validación de 1,90 sobre 8 ejemplos retenidos. El dataset de instrucciones es sintético y generado por el autor (1.848 ejemplos de chat en inglés y ruso, con respuestas verificadas programáticamente). La plantilla de chat es `<|im_start|>role\n...<|im_end|>\n`, con parada en `<|im_end|>` (id 2).

## Capacidades

- Generación de texto autoregresiva en inglés, francés, chino y ruso.
- Modo conversacional / instrucciones mediante plantilla de chat y token de parada `<|im_end|>`.
- Respuestas concisas y orientadas a tareas simples (perfil de asistente definido en el ejemplo de la model card).
- Generación de código básica: no consta un benchmark específico de código, pero el entrenamiento del modelo base declara contenido de código.
- Capacidad multilingüe limitada a los idiomas indicados (en, fr, zh y ruso en instrucciones).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de visión, audio, modo thinking ni etiquetas think.

## Casos de uso

- Asistente de chat local en móvil: un modelo de ~150M en bfloat16 ocupa unos 300 MB de pesos, lo que permite ejecutarlo íntegramente en un teléfono moderno con CPU/GPU integrada para respuestas cortas y fuera de línea.
- Autocompletado y sugerencias en aplicaciones de escritorio: la ventana de 8.192 tokens permite mantener el contexto de un documento corto y generar continuaciones o resúmenes rápidos sin salir al servidor.
- Clasificación y etiquetado ligero de texto en edge: usar el modelo como generador de etiquetas o formularios para enrutar tickets y mensajes en entornos con recursos restringidos.
- Prototipado rápido de pipelines de generación: al ser compatible con `transformers`, `text-generation-inference` y `endpoints_compatible`, sirve como modelo de prueba barato antes de escalar a un modelo mayor.
- Filtrado y preprocesado en servidores modestos: lotes de texto grandes para generación de resúmenes cortos en CPU usando el formato bfloat16 (o cuantizando posteriormente a int8/4-bit si se exporta).
- Base para ajuste fino adicional: el adaptador LoRA publicado y la arquitectura derivada de SmolLM2 permiten añadir dominios específicos (idioma, formato, tarea) con muy poco cómputo, como demuestra el propio entrenamiento en CPU del autor.
- Demostraciones educativas de LLM en dispositivo: adecuado para docencia sobre tokenización, plantillas de chat y despliegue local por su tamaño reducido y su licencia permisiva.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo base previo al ajuste de instrucciones. No hay números del modelo instruido.

| Metrica | KrynexAI 1.4 (modelo base) |
|---|---|
| HellaSwag | 42,1 |
| ARC (promedio) | 43,9 |
| PIQA | 68,4 |
| MMLU (cloze) | 31,5 |
| CommonsenseQA | 33,9 |
| OpenBookQA | 34,6 |

No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks de razonamiento o código en la información disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, aproximadamente 0,3 GB para los pesos más overhead de activaciones y KV cache; la KV cache depende del contexto elegido (no se publican cifras específicas, pero a 8.192 tokens con 30 capas y dimensiones pequeñas el consumo es bajo).
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) sobra; también funciona en CPU con `device_map="cpu"` y en Apple Silicon.
- Cabe en GPU consumer y en dispositivos móviles: el modelo está etiquetado como `on-device` / `edge-ai` y el propio autor reporta entrenamiento LoRA en CPU en ~1,5 h, lo que confirma el perfil de recursos.
- Opciones de despliegue: `transformers` (safetensors bfloat16), `text-generation-inference` (etiqueta del repo), endpoints compatibles con la API de inferencia; el adaptador LoRA se carga con `peft`. No hay exportaciones GGUF, ONNX ni cuantizadas publicadas tras el ajuste fino (el autor indica que se eliminaron los artefactos previos de `GGUF/`, `ONNX/` y `RUNS/`).
- Latencia y throughput: no se publican cifras medidas de inferencia en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KrynexAI 1.4 150M Mobile | ~150M | 8.192 | Apache-2.0 | Derivado de SmolLM2-135M, ajuste LoRA instruct sintético (EN/RU) |
| HuggingFaceTB SmolLM2-135M | 135M | 8.192 (según model card original) | Apache-2.0 | Modelo base del que deriva; referencia directa de comparación |
| Qwen2.5-0.5B | ~500M | 32.768 (según documentación del autor) | Apache-2.0 | Tres veces más parámetros, referencia habitual en SLM de código y multilingüe |
| Llama 3.2 1B | ~1.200M | 128.000 (según documentación del autor) | Llama 3.2 Community License | Mucho mayor, con licencia con restricciones de uso |

No se dispone de comparativas de benchmarks del modelo instruido frente a estas alternativas; únicamente se ofrecen los números del modelo base arriba listados.

## Limitaciones y advertencias

- Rendimiento bajo: los benchmarks del modelo base son propios de un modelo de 150M (MMLU cloze 31,5; ARC 43,9), muy por debajo de modelos de 1B o más; no es apropiado para tareas que exijan razonamiento complejo, matemáticas o código de calidad.
- Sesgos y alucinaciones: al ser un modelo pequeño, con un dataset de instrucciones sintético de solo 1.848 ejemplos, la probabilidad de respuestas incorrectas o incoherentes es alta; el ajuste LoRA con pérdida de validación de 1,90 sobre 8 ejemplos retenidos indica una validación muy limitada.
- Cobertura lingüística inconsistente: los metadatos declaran en, fr, zh; el dataset de instrucciones es EN/RU. No se garantiza calidad uniforme en ninguno de estos idiomas, y el francés y el chino no tienen datos de instrucciones documentados.
- Restricciones de licencia: Apache-2.0 es permisiva para uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base (SmolLM2-135M, también Apache-2.0).
- Artefactos incompletos: no hay exportaciones GGUF u ONNX tras el ajuste (el autor las eliminó para evitar versiones obsoletas), lo que limita el despliegue directo en `llama.cpp`, Ollama u otros motores que consumen GGUF; haría falta convertir `model.safetensors` por cuenta propia.
- Discrepancia de identificador: la model card usa `KrynexLabs/KrynexAI-1.4-150M-Mobile-Model` en los ejemplos, mientras que el repositorio publicado es `KrynexAI/KrynexAI-1.4-150M-Mobile-Model`; conviene ajustar la ruta al cargar.
- Tamaño del repositorio: 3,4 GB en total (incluye adaptador, dataset y otros archivos), muy superior a los pesos reales; hay que descargar solo los archivos necesarios.
- No hay información sobre tool calling, agentes ni function calling; no asumir estas capacidades en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KrynexAI/KrynexAI-1.4-150M-Mobile-Model
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset de instrucciones sintético: https://huggingface.co/KrynexAI/KrynexAI-1.4-150M-Mobile-Model/tree/main/dataset
- Adaptador LoRA: https://huggingface.co/KrynexAI/KrynexAI-1.4-150M-Mobile-Model/tree/main/lora
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
