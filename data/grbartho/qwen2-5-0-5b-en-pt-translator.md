# GRBartho/qwen2.5-0.5b-en-pt-translator

## Resumen

qwen2.5-0.5b-en-pt-translator es un ajuste fino del modelo Qwen2.5-0.5B-Instruct de Alibaba, especializado en traducción bidireccional entre inglés y portugués. Lo desarrolla GRBartho, un autor individual, y se publica como un adaptador LoRA (r=64) fusionado en los pesos base, de modo que el resultado se carga con transformers estándar sin necesidad de infraestructura PEFT. El modelo resuelve un problema concreto: mejorar la calidad de traducción en un modelo pequeño de propósito general, que en su estado original ofrece resultados mediocres en este par de idiomas.

La relevancia práctica está en su reducido tamaño (494 millones de parámetros) y su naturaleza autocontenida: es un traductor ligero que puede ejecutarse en CPU o en GPUs de consumo, lo que lo hace útil para pipelines de traducción de alto volumen o entornos con recursos limitados. El entrenamiento se realizó sobre 20.000 ejemplos en formato chat (ambas direcciones) construidos a partir del dataset saillab/alpaca_portuguese_taco durante una época.

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención causal estándar, sin mixture of experts. El contexto nativo del modelo base es de 32.768 tokens, aunque la ficha del ajuste no documenta explícitamente el contexto efectivo tras el fine-tuning. El modelo está pensado exclusivamente para traducción en y entre inglés y portugués.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA r=64 fusionado |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-0.5B-Instruct; no verificada tras el ajuste) |
| Tipos de cuantización | no disponible en la información proporcionada; al ser safetensors en fp32/bf16 es convertible a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | inglés (en) y portugués (pt) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Dataset de entrenamiento | saillab/alpaca_portuguese_taco (20.000 ejemplos en formato chat) |
| Épocas | 1 |
| Tamaño del repositorio | 1.0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 24 capas con atención causal estándar, 14 cabezas de atención y 2 cabezas KV (GQA), embedding de 896 dimensiones y ventana de contexto de 32.768 tokens. Sobre esta base se aplicó un ajuste fino con LoRA de rango 64, entrenado durante una sola época sobre 20.000 ejemplos en formato chat que cubren ambas direcciones de traducción (en→pt y pt→en). El adaptador resultante se fusionó en los pesos del modelo base, por lo que el checkpoint final se carga directamente con `AutoModelForCausalLM` sin dependencias de PEFT.

El dataset de entrenamiento, saillab/alpaca_portuguese_taco, contiene instrucciones y respuestas en portugués; los ejemplos de traducción se construyeron a partir de él. Un detalle importante que el propio autor advierte: el lado portugués de los datos de entrenamiento fue traducido automáticamente, de modo que el modelo aprende ese estilo de traducción máquina, lo que puede introducir artefactos propios de la traducción automática en las salidas. No se documenta el uso de RLHF, DPO ni ninguna técnica de alineación adicional más allá del ajuste supervisado.

## Capacidades

- Traducción bidireccional inglés ↔ portugués, con instrucciones en formato chat y un system prompt de traductor profesional.
- Generación de texto conversacional heredada del modelo base Qwen2.5-0.5B-Instruct.
- Comprensión de instrucciones en formato chat (roles system, user, assistant).
- Capacidad limitada de razonamiento y conocimiento general, restringida por el tamaño de 0.5B parámetros.
- No se documenta soporte de tool calling ni function calling específico para este ajuste.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas a inglés y portugués según la model card.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Traducción de documentación técnica en inglés a portugués: el modelo puede procesar fragmentos de documentación y devolver la traducción directamente, gracias a su formato chat y a su bajo coste de inferencia, adecuado para procesar grandes volúmenes de texto.
- Localización de interfaces y cadenas de producto: con 494 millones de parámetros puede desplegarse en un servicio ligero que traduzca cadenas de UI en lotes, manteniendo latencias bajas y sin necesidad de GPU dedicada.
- Traducción de correos y comunicaciones internas: el modelo cabe en CPU y puede integrarse en un flujo de correo para traducir mensajes entre equipos angloparlantes y lusófonos de forma automática.
- Preprocesamiento de datos para entrenamiento: útil para generar pares en-pt en pipelines de aumento de datos o para normalizar corpus multilingües antes de alimentar modelos mayores.
- Traducción de subtítulos y transcripciones: su tamaño permite ejecutarlo en tiempo casi real sobre segmentos cortos, integrándose en herramientas de subtitulado.
- Asistencia a traductores humanos: como primer borrador automático que el traductor revisa y corrige, aprovechando la mejora documentada de BLEU (+23,89 en en→pt y +16,66 en pt→en) frente al modelo base.
- Traducción en entornos con recursos limitados: despliegue en dispositivos edge o contenedores pequeños donde no es viable un modelo de 7B o superior.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 frases reservadas por dirección (sacreBLEU):

| Métrica | Antes (base) | Después (ajustado) | Cambio |
|---|---|---|---|
| en2pt BLEU | 31,19 | 55,08 | +23,89 |
| en2pt chrF++ | 54,95 | 71,97 | +17,02 |
| pt2en BLEU | 51,68 | 68,34 | +16,66 |
| pt2en chrF++ | 67,69 | 80,44 | +12,75 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son específicas de traducción y provienen de la model card del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1 GB de pesos, más overhead de activaciones y caché KV; en la práctica, menos de 2 GB para contextos moderados.
- VRAM en cuantización de 8 bits: en torno a 0,5-0,7 GB; en 4 bits, alrededor de 0,3-0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradas. También funciona en CPU.
- Cabe holgadamente en GPUs de consumo, incluidas las integradas y modelos de gama baja.
- Opciones de despliegue: transformers (nativo), vLLM, TGI (el repo incluye el tag text-generation-inference), llama.cpp/Ollama tras conversión a GGUF, y endpoints compatibles (tag endpoints_compatible).
- Latencia y throughput: no se documentan cifras concretas; por el tamaño, se espera un throughput alto en GPU y aceptable en CPU para lotes pequeños.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| GRBartho/qwen2.5-0.5b-en-pt-translator | 494 M | 32.768 (base) | en, pt | no disponible | Traducción en-pt |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32.768 | multilingüe | Apache 2.0 (modelo base) | Propósito general |
| Helsinki-NLP/opus-mt-en-pt | ~77 M | 512 | en, pt | CC-BY 4.0 | Traducción en-pt |
| Facebook/m2m100_418M | 418 M | 1.024 | 100 idiomas | MIT | Traducción multilingüe |

El modelo ajustado mejora sustancialmente al Qwen2.5-0.5B-Instruct original en el par en-pt, según los datos del autor. Frente a Opus-MT y M2M100, ofrece un contexto mucho mayor y un formato chat, aunque estos últimos están específicamente diseñados para traducción y cuentan con licencias claras. No se dispone de comparaciones directas de BLEU entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El lado portugués de los datos de entrenamiento fue traducido automáticamente, por lo que el modelo puede reproducir artefactos y estilo de traducción máquina.
- La licencia no está declarada en la información disponible; es imprescindible verificar los términos antes de cualquier uso comercial.
- El tamaño de 0.5B limita la calidad en textos largos, dominios especializados o terminología técnica compleja.
- Riesgo de alucinación y de traducciones infieles en frases ambiguas o con contexto cultural específico.
- Solo cubre inglés y portugués; no es adecuado para otros pares de idiomas.
- No se documenta el contexto efectivo tras el ajuste; el valor de 32.768 tokens es el del modelo base y podría no mantenerse en la práctica.
- El modelo está entrenado para emitir solo la traducción, pero puede desviarse del formato si el prompt no es claro.
- No se documentan evaluaciones de sesgo ni de seguridad; se desconoce el comportamiento en contenido sensible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/GRBartho/qwen2.5-0.5b-en-pt-translator
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/saillab/alpaca_portuguese_taco
- Métricas de entrenamiento (Weights & Biases): https://forge.coreweave.com/wandb/grbartho-saginaw-valley-state-university/en-pt-translator/runs/1wb03lgs
