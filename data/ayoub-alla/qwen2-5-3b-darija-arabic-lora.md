# ayoub-alla/qwen2.5-3b-darija-arabic-lora

## Resumen

`ayoub-alla/qwen2.5-3b-darija-arabic-lora` es un adaptador LoRA (entrenado con QLoRA de 4 bits en formato NF4) sobre el modelo base `Qwen/Qwen2.5-3B-Instruct`, desarrollado por el usuario de Hugging Face ayoub-alla. Su objetivo es especializar un modelo conversacional de ~3.090 millones de parámetros en dariya marroquí escrita en alfabeto árabe, cubriendo preguntas y respuestas instructivas, explicaciones, resumen y traducción bidireccional inglés ↔ dariya.

El adaptador se entrenó con `peft` y `trl.SFTTrainer` sobre el conjunto de datos `ayoub-alla/darija-5k-rows` (4.650 filas de entrenamiento, 250 de validación y 200 de test reservadas), con enmascaramiento de pérdida únicamente en las completaciones del asistente. La motivación es relevante porque la dariya marroquí está escasamente representada en los modelos multilingües generalistas, y este tipo de adaptadores de bajo coste permite ajustar un modelo de 3B en una GPU T4.

El repositorio ocupa 0,1 GB (solo pesos del adaptador, no el modelo base) y se distribuye como adaptador PEFT en safetensors. La licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA PEFT |
| Parametros totales | ~3,09 mil millones (modelo base) + adaptador LoRA (r=16, alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | El adaptador se entrenó con QLoRA 4-bit NF4; el modelo base admite cuantizacion estandar (fp16, int8, int4) segun el runtime |
| Idiomas soportados | Dariya marroquí (ary) en alfabeto árabe; traducción bidireccional inglés ↔ dariya |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y `lora_alpha=32` montado sobre `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder-only de ~3.090 millones de parámetros. El ajuste se realizó con QLoRA de 4 bits en formato NF4 mediante `peft` y `trl.SFTTrainer` sobre una NVIDIA T4 con `fp16=True` y `packing=False`. Se usó una tasa de aprendizaje de `2e-4` con planificador coseno durante 3 épocas.

El entrenamiento emplea enmascaramiento de pérdida solo en las completaciones (los tokens del prompt de sistema y de usuario se enmascaran), de modo que la pérdida se calcula exclusivamente sobre las respuestas del asistente. El prompt de sistema utilizado es `"جاوب بالدارجة المغربية وبالحروف العربية فقط."`, que fuerza las respuestas en dariya y en alfabeto árabe. El conjunto de datos de entrenamiento es `ayoub-alla/darija-5k-rows`, con 4.650 filas de entrenamiento, 250 de validación y 200 de test reservadas, y la mezcla de datos prioriza Q&A factual y traducción sobre diálogo social multiturno.

## Capacidades

- Generación de texto conversacional en dariya marroquí escrita en alfabeto árabe.
- Seguimiento de instrucciones (instruction-following) para preguntas y respuestas.
- Explicaciones y resumen de textos.
- Traducción bidireccional inglés ↔ dariya.
- Formato de chat mediante plantilla de conversación (`apply_chat_template`) con roles system/user/assistant.
- Adherencia al alfabeto árabe: 100 % (200/200) en el conjunto de test reservado.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Atención al cliente en dariya: el adaptador responde en dariya en alfabeto árabe a consultas frecuentes, útil para negocios marroquíes que atienden por chat y necesitan respuestas consistentes en el idioma local.
- Traducción inglés ↔ dariya para contenidos: permite traducir documentación, avisos o material formativo al dariya marroquí, con una mejora de chrF de 14,19 a 27,24 en el subconjunto TerjamaBench del test.
- Asistente educativo en dariya: explicaciones y resumen de textos para estudiantes que prefieren la dariya escrita en árabe, aprovechando la capacidad de resumen y explicación del ajuste SFT.
- Normalización de datos en dariya: generación de respuestas de referencia o paráfrasis para construir y ampliar corpus de dariya en alfabeto árabe.
- Chatbot de bajo coste en producción: al ser un adaptador sobre un modelo de 3B, puede desplegarse en una GPU modesta (T4 o similar) con cuantizacion, reduciendo coste frente a modelos de mayor tamaño.
- Evaluación comparativa de adaptadores LoRA: sirve como referencia reproducible para medir el efecto del ajuste QLoRA en un idioma de bajos recursos, con métricas chrF y tasa de marcadores léxicos de dariya publicadas.
- Filtrado y clasificación de texto en dariya: el modelo puede etiquetar o resumir entradas en dariya en pipelines de moderación o indexación, aunque sin garantías de tool calling nativo.

## Benchmarks y rendimiento

Evaluación sobre las 200 filas de test reservadas de `ayoub-alla/darija-5k-rows` (100 prompts de instrucción `Lyte` no vistos + 100 prompts de traducción `TerjamaBench` no vistos), con decodificación greedy determinista (`do_sample=False`):

| Métrica | Base Qwen2.5-3B-Instruct (antes) | QLoRA ajustado (después) | Ganancia |
|---|---:|---:|---:|
| chrF global en test (200 filas) | 12,27 | 26,66 | +14,39 |
| chrF en Q&A de instrucción Lyte (100 filas) | 11,86 | 26,59 | +14,73 |
| chrF en traducción TerjamaBench (100 filas) | 14,19 | 27,24 | +13,05 |
| Tasa de marcadores léxicos de dariya | 14,5 % | 75,5 % | +61,0 % |
| Adherencia al alfabeto árabe | — | 100,0 % (200/200) | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de ~3,09B en fp16 requiere aproximadamente 6-7 GB de VRAM; en cuantizacion int4/NF4 puede bajar a unos 2-3 GB; el adaptador LoRA añade una sobrecarga mínima (el repositorio ocupa 0,1 GB).
- GPU recomendadas: NVIDIA T4 (16 GB) fue la GPU usada para el entrenamiento QLoRA; para inferencia son suficientes GPUs consumer como RTX 3060 (12 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB) en fp16, y GPUs de 8 GB en cuantizacion int4.
- Cabe en GPU consumer: sí, en tarjetas de 8-12 GB con cuantizacion, y en 16 GB o más en fp16.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card); para servir en producción puede usarse vLLM o TGI con el modelo base y el adaptador, o llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada. La decodificación greedy (`do_sample=False`, `max_new_tokens=160`) es el ajuste de referencia documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ayoub-alla/qwen2.5-3b-darija-arabic-lora` | ~3,09B base + LoRA | No disponible | Dariya marroquí (alfabeto árabe) | No disponible | Hugging Face (adaptador PEFT) |
| `Qwen/Qwen2.5-3B-Instruct` (base) | ~3,09B | No disponible | Multilingüe generalista | No disponible en la información | Hugging Face |
| Otros modelos específicos de dariya | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (modelos ajustados a dariya marroquí). La única comparación directa documentada es contra el modelo base Qwen2.5-3B-Instruct, con las métricas chrF de la tabla de benchmarks.

## Limitaciones y advertencias

- Solo alfabeto árabe: entrenado exclusivamente para dariya marroquí en escritura árabe; no está pensado para entradas o salidas en arabizi (escritura latina).
- Sobreajuste a plantillas de problemas aritméticos: frases aritméticas triviales o lúdicas (por ejemplo, "مليون خبزة زائد عشرين فرماجة") pueden disparar plantillas de división o problemas de palabras aprendidas del subconjunto `light_math` de `Lyte/Moroccan-Darija-Instruct-573K`.
- Sesgo hacia Q&A enciclopédico: la mezcla de entrenamiento prioriza Q&A factual y traducción sobre diálogo social multiturno, por lo que preguntas cotidianas casuales pueden recibir explicaciones de conocimiento general en lugar de conversación informal.
- Riesgo de alucinación: como cualquier modelo de 3B ajustado con SFT, puede generar contenido factual incorrecto; no se han publicado evaluaciones de factualidad.
- Restricciones de licencia: la licencia del adaptador no está especificada; debe verificarse la licencia del modelo base `Qwen/Qwen2.5-3B-Instruct` antes de uso comercial.
- Tamaño reducido del conjunto de datos: 4.650 filas de entrenamiento limitan la cobertura de dominios y estilos; el rendimiento fuera de los dominios de Q&A y traducción no está evaluado.
- Contexto: la longitud de contexto efectiva no está documentada en la información disponible; no debe asumirse la del modelo base sin verificación.
- Uso en producción: requiere fijar el prompt de sistema `"جاوب بالدارجة المغربية وبالحروف العربية فقط."` para mantener el comportamiento esperado.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/ayoub-alla/qwen2.5-3b-darija-arabic-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Conjunto de datos: https://huggingface.co/datasets/ayoub-alla/darija-5k-rows
- Resultado de búsqueda web (sin relación técnica con el modelo): https://en.wikipedia.org/wiki/Ayoub
