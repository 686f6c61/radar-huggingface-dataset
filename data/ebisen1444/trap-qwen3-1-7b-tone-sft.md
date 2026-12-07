# ebisen1444/trap-qwen3-1.7b-tone-sft

## Resumen

`trap-qwen3-1.7b-tone-sft` es un adaptador LoRA (entrenado con QLoRA) publicado por el usuario ebisen1444 sobre el modelo base `Qwen/Qwen3-1.7B-Base`. El adaptador afina el modelo base para dos tareas concretas en japones: la resolucion de problemas matematicos con explicaciones paso a paso (soluciones completas) y la conversacion en registro cortes y educado (keigo). Forma parte de un taller denominado "traP workshop" y representa la primera etapa (Stage 1 SFT) de un pipeline de ajuste supervisado.

El modelo resuelve el problema de que un modelo base pequeno no produce de forma natural ni razonamientos matematicos detallados en japones ni un tono conversacional educado consistente. Con solo 2509 ejemplos de entrenamiento y un adaptador de rango 16, se obtiene un ajuste ligero (el repositorio pesa 0,3 GB) que se puede cargar sobre el base sin duplicar los pesos completos.

Es relevante para quienes necesitan un modelo pequeno (1.7B parametros) que opere en japones con formato de plantilla fijo (`### 質問:` / `### 回答:`) y que termine las respuestas con el token de fin de texto. No es un modelo de proposito general: es un adaptador especializado en tono y matemticas basicas, con licencia Apache-2.0 y un unico idioma declarado (ja).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B), adaptador LoRA/QLoRA sobre el base |
| Parametros totales | 1,7B en el modelo base; el adaptador LoRA es de rango 16 (alpha 32), no disponible el numero exacto de parametros del adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con max_length 1024; se recomienda max_seq_length 2048 en inferencia (segun model card) |
| Tipos de cuantizacion | QLoRA en entrenamiento; el adaptador se distribuye en safetensors. No se listan cuantizaciones GGUF/AWQ/GPTQ publicadas |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en su formato original (safetensors) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Qwen/Qwen3-1.7B-Base`, un transformer decoder-only de 1,7B parametros. El ajuste es un QLoRA con rango r=16, alpha=32, learning rate 0,0002, 2,0 epocas y max_length 1024, usando la libreria Unsloth y el ecosistema PEFT. El entrenamiento emplea una plantilla de prompt fija con las marcas `### 質問:` (pregunta) y `### 回答:` (respuesta), y el modelo aprende a emitir `<|endoftext|>` al final de cada respuesta para detener la generacion de forma limpia.

El dataset de SFT suma 2509 ejemplos: 1000 del dataset de matematicas japonesas magpie (filtrados con score == '1'), 500 del dataset magpie-math-japanese-instruction-evolved, 500 del split train de gsm8k-ja, 349 respuestas en registro educado extraidas de la parte japonesa de aya_dataset y 160 pares de conversacion general generados con DeepSeek V4.1 Flash 1017 (MIT). En los tres primeros datasets se reservaron 200 ejemplos finales de cada uno como conjunto de evaluacion. No se menciona RLHF ni DPO en esta etapa; el nombre del dataset de tono hace referencia a pares DPO, pero el adaptador entrenado es de SFT.

## Capacidades

- Generacion de texto en japones con registro educado (keigo) en conversacion general.
- Resolucion de problemas matematicos en japones con explicaciones paso a paso (soluciones completas), incluyendo problemas de tipo GSM8K.
- Formato de respuesta estructurado mediante plantilla `### 質問:` / `### 回答:`.
- Detencion controlada de la generacion mediante el token `<|endoftext|>`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del razonamiento matematico encadenado.
- No se documenta vision, audio ni modo thinking explicito.
- Capacidad multilingue limitada al japones segun la model card.

## Casos de uso

- Tutoria de matematicas en japones: el modelo genera soluciones paso a paso para problemas de aritmetica y algebra de nivel escolar, adecuado por el entrenamiento sobre gsm8k-ja y los datasets magpie de matematicas.
- Asistente conversacional en registro educado: para aplicaciones de atencion al usuario en japones donde se requiere un tono cortes consistente, gracias a los 349 ejemplos de aya_dataset y los 160 pares de conversacion general.
- Generacion de explicaciones didacticas: util para producir contenido educativo en japones que muestre el razonamiento intermedio, no solo la respuesta final.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador de 0,3 GB sobre un base de 1,7B, se puede desplegar en una sola GPU consumer para pruebas de concepto.
- Evaluacion de pipelines de ajuste: sirve como referencia de un SFT ligero con QLoRA para comparar tecnicas de afino sobre modelos pequenos.
- Filtrado y reescritura de respuestas: el formato de plantilla permite integrarlo en un pipeline que reciba preguntas y devuelva respuestas en tono educado con marcadores de inicio y fin claros.
- Base para una segunda etapa: al ser un "Stage 1 SFT", puede servir como punto de partida para un posterior ajuste con DPO u otras tecnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 1,7B en FP16 requiere aproximadamente 3,4 GB solo para pesos; en cuantizacion de 8 bits unos 1,7 GB y en 4 bits alrededor de 1 GB, mas el overhead de cache KV segun contexto (hasta 2048 tokens recomendados).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16; para cuantizacion 4/8 bits basta con 4-6 GB.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; en GPUs integradas o con menos de 4 GB puede requerir cuantizacion agresiva.
- Opciones de despliegue: el adaptador es PEFT/LoRA, por lo que se carga con la libreria `peft` sobre el base; para servirlo se puede usar vLLM o TGI con soporte de adaptadores LoRA, o convertir a GGUF para llama.cpp/Ollama si se realiza la fusion y conversion (no se distribuye GGUF en el repo).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| trap-qwen3-1.7b-tone-sft | 1,7B (base) + LoRA r=16 | 2048 recomendado | Apache-2.0 | Hugging Face (adaptador PEFT) | Especializado en japones: matematicas con pasos y tono educado |
| Qwen/Qwen3-1.7B-Base | 1,7B | no disponible en la informacion | Apache-2.0 | Hugging Face | Modelo base sin afinar; no especializado en japones ni en tono |
| Modelos japoneses pequenos de la familia Qwen2.5 (p. ej. bakeneko) | variable | variable | variable | Hugging Face | Alternativas de la comunidad japonesa; no comparables en benchmarks con los datos disponibles |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente en japones; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Entrenamiento con solo 2509 ejemplos: riesgo elevado de sobreajuste al formato de plantilla y de respuestas estereotipadas.
- Riesgo de alucinacion en matematicas: aunque se entrena con soluciones paso a paso, un modelo de 1,7B puede producir razonamientos incorrectos que parezcan plausibles.
- Dependencia del formato: fuera de la plantilla `### 質問:` / `### 回答:` el comportamiento puede degradarse.
- El adaptador requiere cargar el modelo base `Qwen/Qwen3-1.7B-Base`; no es un modelo autonomo y hay que respetar ambas licencias (Apache-2.0).
- Parte de los datos de conversacion fue generada sinteticamente con DeepSeek V4.1 Flash 1017 (MIT); conviene revisar las condiciones de atribucion de esa licencia.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad; para produccion se recomienda validacion adicional.
- Sin benchmarks publicados, no hay evidencia cuantitativa de mejora frente al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ebisen1444/trap-qwen3-1.7b-tone-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de tono: https://huggingface.co/datasets/ebisen1444/trap-qwen3-1.7b-tone-data
- Dataset magpie matematicas japones: https://huggingface.co/datasets/Kendamarron/magpie-japanese-math-instruction-17k-qwen2.5-bakeneko-32b-instruct
- Dataset magpie math evolved: https://huggingface.co/datasets/Kendamarron/magpie-math-japanese-instruction-evolved
- Dataset GSM8K-ja: https://huggingface.co/datasets/ryota39/gsm8k-ja
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
