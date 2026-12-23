# mehmetefeaytas/qwen35-turkish-legal-lora

## Resumen

`mehmetefeaytas/qwen35-turkish-legal-lora` es un conjunto de dos adaptadores LoRA (PEFT) entrenados sobre los modelos base `Qwen/Qwen3.5-2B` y `Qwen/Qwen3.5-4B` para respuesta a preguntas legales en turco. Lo publica Mehmet Efe Aytaş bajo licencia Apache 2.0, con fecha de creacion en diciembre de 2026 y un tamano de repositorio de 0,1 GB.

El problema que aborda es la adaptacion de modelos pequenos de proposito general a un dominio especializado (legislacion turca) sin reentrenar los pesos completos: los adaptadores aplican LoRA de rango 16 sobre los modulos de atencion y MLP de los transformers Qwen3.5. Es relevante porque muestra un caso de ajuste de bajo coste (un solo epoch, 884 ejemplos sinteticos, entrenamiento en T4 y H200) y porque publica metricas de evaluacion que documentan tanto mejoras como regresiones en fiabilidad de citas.

Los modelos base Qwen3.5 son transformers multimodales (la carga se hace con `AutoModelForImageTextToText` y la clase `Qwen3_5ForConditionalGeneration`), pero el ajuste se ha realizado exclusivamente sobre texto legal en turco, con el modo de razonamiento desactivado (`enable_thinking=False`) durante la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5 multimodal (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | No disponible (adaptadores LoRA; los modelos base son de 2B y 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud maxima de secuencia en entrenamiento: 1536 tokens) |
| Tipos de cuantizacion | No disponible en la ficha; el entrenamiento uso 8-bit AdamW y precision float32 (2B) o bf16 (4B) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT en subcarpetas `2b/` y `4b/`) |

Configuracion LoRA: `r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `bias=none`, modulos objetivo `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`.

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre dos modelos base de la familia Qwen3.5, de 2B y 4B parametros, ambos Apache 2.0. La adaptacion es LoRA estandar sobre los modulos de proyeccion de atencion y de las capas feed-forward (gate, up y down), lo que permite cargar el modelo base con `AutoModelForImageTextToText` y superponer el adaptador con `PeftModel.from_pretrained`. Cada carpeta de adaptador incluye ademas los ficheros de tokenizador (`tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`) y `processor_config.json` guardados durante el entrenamiento.

El entrenamiento uso 884 ejemplos sinteticos de instrucciones legales en turco (no publicados), durante 1 epoch, con longitud maxima de 1536 tokens, tasa de aprendizaje 1e-4, scheduler coseno, warmup ratio 0.05, batch size por dispositivo 1 con acumulacion de gradientes 16, AdamW de 8 bits, weight decay 0.01 y semilla 42. El adaptador de 2B se entreno en float32 sobre una GPU T4 (Google Colab) y el de 4B en bf16 sobre una H200. No se menciona RLHF, DPO ni ninguna innovacion tecnica adicional; la inferencia recomendada es decodificacion greedy con las etiquetas think desactivadas.

## Capacidades

- Generacion de texto y respuesta a preguntas en el dominio legal turco, a partir de contexto proporcionado en el prompt.
- Abstenerse explicitamente cuando la respuesta no esta en el contexto (el prompt de sistema recomendado pide decir que no hay fuente fiable).
- Cita de fuentes dentro de la respuesta (aunque con fiabilidad baja, segun las metricas del autor).
- Conversacion con plantilla de chat Qwen3.5 (`apply_chat_template`), con soporte de mensajes de sistema y usuario.
- Multilingue limitado: turco e ingles como idiomas declarados; el ajuste esta orientado al turco.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento activado en el uso recomendado.

## Casos de uso

- Borrador de respuestas a consultas legales en turco: el adaptador puede generar una primera version de respuesta citando fragmentos de un contexto legal inyectado en el prompt; es util como borrador para revision humana, no como respuesta final.
- Asistente de investigacion juridica con recuperacion (RAG): combinado con un sistema de recuperacion documental que aporte articulos y sentencias como contexto, el modelo reduce respuestas inventadas en preguntas sin respuesta y aumenta la disposicion a abstenerse.
- Clasificacion y resumen de textos legales turcos: resumir contratos, demandas o sentencias en turco, aprovechando la ventana de 1536 tokens usada en entrenamiento.
- Prototipado de bajo coste en entornos academicos: el adaptador de 2B se entreno en una T4, por lo que puede reproducirse y desplegarse en infraestructura modesta para experimentos de ajuste de dominio.
- Evaluacion comparativa de LoRA frente a modelo base: el repositorio incluye `results/2b/` y `results/4b/` con `report.json`, `metrics_lora.json` y `metrics_base.json`, utiles para estudiar el efecto del ajuste en fiabilidad de citas y tasas de abstencion.
- Filtro de preguntas fuera de alcance: gracias a la mayor tasa de abstencion (0,72 en 2B y 0,80 en 4B sobre preguntas sin respuesta), puede usarse como primera capa para detectar consultas que requieren derivacion a un abogado.
- Generacion de preguntas y respuestas sinteticas de dominio legal turco para aumentar datasets de entrenamiento, con revision posterior obligatoria.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto interno de 300 items de QA legal turco (no publicado), con el mismo protocolo para modelo base y adaptado:

| Metrica | 2B base | 2B + LoRA | 4B base | 4B + LoRA |
|---|---:|---:|---:|---:|
| Citation exact match | 0,0298 | 0,2500 | 0,0536 | 0,3155 |
| Keyword coverage | 0,4821 | 0,5476 | 0,5655 | 0,5417 |
| False refusal rate | 0,0000 | 0,0774 | 0,0060 | 0,1905 |
| Unknown / abstention rate | 0,0227 | 0,7197 | 0,0152 | 0,7955 |
| Hallucinated citation on unanswerable | 0,0379 | 0,3788 | 0,0758 | 0,1894 |
| Unsupported citation rate | 0,3750 | 0,7200 | 0,1818 | 0,5124 |

Lectura del autor: los adaptadores aumentan la abstencion en preguntas sin respuesta y mejoran la coincidencia exacta de citas, pero la fiabilidad de citas sigue siendo debil (por debajo de un tercio) y empeoran las citas no soportadas, las citas alucinadas en preguntas sin respuesta y los rechazos falsos. No hay resultados de benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; los adaptadores ocupan 0,1 GB y los modelos base son de 2B y 4B, por lo que en bf16 se situarian en torno a 4-5 GB (2B) y 8-9 GB (4B) de pesos, sin contar cache KV.
- GPU recomendadas: el 2B se entreno en una T4 y el 4B en una H200; para inferencia son suficientes GPUs consumer de gama media-alta.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas para el 2B y 12-16 GB para el 4B (estimacion no confirmada en la informacion disponible).
- Opciones de despliegue: carga con `transformers` reciente y `peft` mediante `PeftModel.from_pretrained`; no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-turkish-legal-lora (2B) | LoRA sobre 2B | No disponible | Citation EM 0,25; abstencion 0,72 | Apache 2.0 | Hugging Face |
| qwen35-turkish-legal-lora (4B) | LoRA sobre 4B | No disponible | Citation EM 0,3155; abstencion 0,80 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Citation EM 0,0298; abstencion 0,0227 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Citation EM 0,0536; abstencion 0,0152 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros adaptadores legales turcos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es asesoramiento legal: el propio autor lo declara modelo de investigacion; puede producir informacion legal incorrecta, incompleta, desactualizada o fabricada.
- Baja fidelidad de citas: coincidencia exacta de cita de 0,25 (2B) y 0,3155 (4B); muchas respuestas citan una fuente erronea o no soportada.
- Citas fabricadas: en preguntas sin respuesta la tasa de citas alucinadas es 0,3788 (2B) y 0,1894 (4B), superior a la de los modelos base.
- Sobre-abstencion: la tasa de rechazo falso sube a 0,0774 (2B) y 0,1905 (4B).
- Tamano pequeno y ajuste estrecho: 884 ejemplos sinteticos durante 1 epoch; cobertura limitada de la legislacion turca, posiblemente desactualizada, y sin recuperacion integrada.
- Evaluacion pequena e interna: 300 items no publicados, sin benchmark publico independiente.
- Idioma: pensado para texto legal turco; otros dominios e idiomas quedan fuera de alcance.
- El dataset de entrenamiento y el de evaluacion no se han publicado, lo que impide reproducir las cifras.
- Licencia Apache 2.0: permite uso comercial, pero las advertencias anteriores desaconsejan uso en produccion sin verificacion contra fuentes oficiales y revision por un profesional.

## Enlaces

- Hugging Face: https://huggingface.co/mehmetefeaytas/qwen35-turkish-legal-lora
- Modelo base 2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base 4B: https://huggingface.co/Qwen/Qwen3.5-4B
