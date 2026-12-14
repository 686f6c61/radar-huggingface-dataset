# krishnasarone/loot-drop-qwen2.5-3b-analyst

## Resumen

`krishnasarone/loot-drop-qwen2.5-3b-analyst` es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen2.5-3B-Instruct, entrenado mediante QLoRA sobre un conjunto de 186 casos de estudio de startups fallidas (`loot_drop.jsonl`). El modelo está especializado en el análisis post-mortem de negocios: diagnostica factores estructurales de fracaso, fallos en la economía unitaria, saturación de mercado y cuellos de botella operativos, y propone estrategias concretas de pivote o reconstrucción con stacks tecnológicos sugeridos y planes de ejecución por fases.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con 3.000 millones de parámetros y una ventana de contexto nativa de 32.768 tokens (según las especificaciones del modelo base). El ajuste se realizó con QLoRA en 4 bits (`r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los módulos de proyección lineal, con el adaptador fusionado en `torch.float16`. La relevancia actual radica en su nicho muy específico: análisis de negocios y post-mortems de startups con un modelo pequeño (3B) desplegable en hardware de consumo, publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste QLoRA fusionado |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | safetensors (fp16), GGUF (tag presente en el repo) |
| Idiomas soportados | no disponibles (heredados del modelo base: multilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |
| Tamano del repo | 26,6 GB |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Metodo de ajuste | QLoRA 4-bit (r=16, lora_alpha=32, lora_dropout=0.05), SFT, 3 epocas, max_length=1024 |
| Dataset | loot_drop.jsonl (186 pares de instruccion ChatML) |
| Plantilla de prompt | ChatML de Qwen (`apply_chat_template`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3.000 millones de parámetros con atención por ventana deslizante y RoPE, entrenado originalmente por Alibaba Qwen con datos multilingües y ajuste por instrucciones. Sobre esta base, el autor aplicó un ajuste fino supervisado (SFT) mediante QLoRA en cuantización de 4 bits, con rango `r=16`, `lora_alpha=32` y `lora_dropout=0.05`, dirigido a todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El adaptador resultante se fusionó en `torch.float16`.

El conjunto de entrenamiento (`loot_drop.jsonl`) contiene 186 pares de instrucción limpios en formato ChatML, con prompts que mezclan presentaciones breves ("short-pitch") y descripciones completas ("full-overview"). Durante la preparación de datos se eliminaron metadatos de ruido e interfaz, se preservó el token de padding nativo `<|endoftext|>` de Qwen distinto de `<|im_end|>`, y se entrenó durante 3 épocas con `max_length=1024`. No se reporta número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO adicionales sobre el ajuste.

## Capacidades

- Generación de texto en formato conversacional multi-turno mediante plantilla ChatML.
- Análisis post-mortem de startups: diagnóstico de factores de fracaso estructurales, economía unitaria, saturación de mercado y cuellos de botella operativos.
- Propuesta de estrategias de pivote o reconstrucción con stacks tecnológicos sugeridos y planes de ejecución por fases.
- Razonamiento de negocio aplicado: evaluación de modelos de negocio a partir de descripciones breves o completas.
- Capacidades multilingües heredadas del modelo base Qwen2.5-3B-Instruct (el autor no especifica idiomas adicionales).
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades de visión, audio o modo thinking: no disponibles.

## Casos de uso

- Análisis post-mortem automatizado de startups fallidas: el modelo recibe la descripción del negocio, la ronda de financiación y el contexto de mercado, y devuelve un diagnóstico estructurado de causas de fracaso con recomendaciones de reconstrucción. Es adecuado porque se ha ajustado específicamente sobre 186 casos reales de fracaso empresarial.
- Evaluación de modelos de negocio en fase temprana: un inversor o fundador introduce la propuesta de valor y la economía unitaria, y el modelo señala debilidades estructurales antes de comprometer capital.
- Generación de planes de pivote con stack técnico: el modelo sugiere arquitecturas tecnológicas y fases de ejecución concretas para relanzar un producto, aprovechando el formato de salida estructurado que aprendió durante el SFT.
- Asistente de consultoría para aceleradoras: integrado en un chatbot interno que orienta a emprendedores sobre riesgos operativos y de mercado, con contexto conversacional multi-turno gracias a la ventana de 32.768 tokens del modelo base.
- Análisis de economía unitaria en informes de due diligence: el modelo puede revisar márgenes, costes de adquisición y estructura de precios descritos en texto y emitir observaciones cualitativas.
- Educación y formación en emprendimiento: uso como tutor que explica por qué fracasan determinados modelos de negocio, con ejemplos sintéticos derivados del dataset de entrenamiento.
- Prototipado rápido en local: al ser un modelo de 3B parámetros con licencia Apache 2.0, puede desplegarse en una GPU de consumo para experimentación sin costes de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6-7 GB para los pesos (3B parámetros × 2 bytes) más overhead de activaciones y KV cache; en torno a 8-10 GB en la práctica con contexto largo.
- VRAM estimada en cuantización 4-bit (GGUF Q4): aproximadamente 2-2,5 GB de pesos, desplegable en GPUs de 6-8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para fp16; GPUs de 8 GB o superiores para cuantización 4-bit. Para producción a escala, A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior en fp16, y en GPUs de 6-8 GB con cuantización GGUF.
- Opciones de despliegue: transformers (según la model card), llama.cpp y Ollama mediante los pesos GGUF del repo, vLLM y TGI (tag `text-generation-inference` y `endpoints_compatible` presentes en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loot-drop-qwen2.5-3b-analyst | 3B | 32.768 (base) | Post-mortem de startups | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 | Instrucciones generales | Apache 2.0 | Hugging Face |
| Llama-3.2-3B-Instruct | 3B | 128.000 | Instrucciones generales | Llama 3.2 Community | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 | Instrucciones generales | MIT | Hugging Face |

El modelo se distingue de los modelos generalistas de su tamaño por el ajuste específico en análisis de negocios; carece de benchmarks publicados que permitan comparar su rendimiento cuantitativo frente a ellos.

## Limitaciones y advertencias

- El ajuste se realizó sobre solo 186 ejemplos, lo que limita la generalización a dominios de negocio no representados en el dataset y aumenta el riesgo de sobreajuste a los casos concretos de entrenamiento.
- Riesgo de alucinación: el modelo puede inventar cifras, stacks tecnológicos o recomendaciones no fundamentadas, especialmente ante descripciones de negocio ambiguas o fuera de su dominio.
- Sesgo de dominio: el análisis se orienta a startups tecnológicas con financiación de riesgo; puede ofrecer diagnósticos poco adecuados para pymes, negocios tradicionales u otros contextos.
- Idiomas: la model card no especifica idiomas de entrenamiento del ajuste; el dataset parece estar en inglés, por lo que la calidad en castellano puede degradarse respecto al modelo base.
- Licencia Apache 2.0: permite uso comercial sin restricciones significativas, pero el usuario debe asumir la responsabilidad sobre las recomendaciones generadas.
- El modelo no está pensado para asesoramiento financiero o legal vinculante; las salidas deben revisarse por un profesional antes de tomar decisiones.
- El tamaño del repo (26,6 GB) sugiere la presencia de múltiples formatos de pesos (safetensors fp16 y GGUF), lo que puede complicar la descarga en entornos con poco espacio.
- No se documenta soporte de tool calling ni function calling; su uso en pipelines agénticos no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/krishnasarone/loot-drop-qwen2.5-3b-analyst
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- No se han encontrado otros enlaces (paper, blog, demo o repositorio) en la informacion disponible.
