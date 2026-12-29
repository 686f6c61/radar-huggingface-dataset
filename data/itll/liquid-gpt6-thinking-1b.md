# ITLL/Liquid.GPT6.Thinking.1B

## Resumen

Liquid.GPT6.Thinking.1B es un ajuste fino (fine-tune) del modelo base LiquidAI/LFM2.5-1.2B-Thinking, desarrollado por Liquid AI y adaptado por el usuario ITLL (WithinUsAI). Se trata de un modelo de generacion de texto de 1.170.340.608 parametros (~1,17B) orientado a razonamiento y conversacion, que hereda la arquitectura LFM2 del modelo original y anade un modo de "thinking" permanente configurable en cuatro niveles de esfuerzo.

El modelo se distribuye unicamente en formato safetensors con pesos en bfloat16 (2.340,7 MB) y se ha entrenado mediante LoRA en tres fases sobre una mezcla de 13 datasets orientados a razonamiento, resolucion de problemas, codigo y trazas de agentes. La principal relevancia practica es que ofrece un modelo pequeno (~1,2B) con modo de razonamiento activado por defecto, disenable en distintos niveles de esfuerzo (med, high, xhigh, xhyper), para entornos con recursos limitados.

El repo ocupa 128,7 GB en el Hub (incluye historial y multiples artefactos), aunque el archivo de pesos final ocupa 2,34 GB. La licencia LFM 1.0 condiciona el uso comercial al umbral de 10 millones de dolares de ingresos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (base LiquidAI/LFM2.5-1.2B-Thinking); atencion, capas convolucionales y MLP |
| Parametros totales | 1.170.340.608 (~1,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento descarto muestras de mas de 8192 tokens, pero no se especifica la ventana oficial del modelo base) |
| Tipos de cuantizacion | bf16 (pesos completos); GGUF Q8_0 disponible en WithinUsAI/Liquid.GPT6.Thinking.1B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia "other"; uso comercial condicionado a umbral de 10M USD de ingresos) |
| Formato de pesos | safetensors (bfloat16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-1.2B-Thinking y conserva su arquitectura LFM2, que combina capas de atencion, capas convolucionales y bloques MLP; los adaptadores LoRA se aplicaron concretamente sobre las lineas de atencion, convolucion y MLP ('q_proj', 'k_proj', 'v_proj', 'out_proj', 'in_proj', 'w1', 'w2', 'w3'). El ajuste se realizo con LoRA de rango 64, alpha 128 y dropout 0.05, con la base congelada en fp16 y el adaptador en fp32, fusionado en el modelo bf16 completo en cada guardado. El entrenamiento se ejecuto en Kaggle T4 con chunked SDPA y autocast fp16.

El fine-tune se estructuro en tres fases. La fase 1 entreno 5.270 ejemplos en 330 pasos (7.610.734 tokens de perdida) con datasets de codigo y razonamiento (TeichAI/gpt-5-codex-1000x, gpt-5.1-codex-max, gpt-5.1-high-reasoning, Roman1111111/gpt-5.4-step-by-step-reasoning, empero-ai/gpt-5.6-luna-sft y techfren/pelican-astra-trace), reduciendo la perdida held-out de 1,6476 a 1,4406. La fase 2 entreno 12.830 ejemplos en 802 pasos (801.475 tokens de perdida) con trazas de codigo y depuracion de greghavens, trayectorias de Kazuki (xhigh/high) y AgentInstruct, bajando la perdida de 2,3226 a 0,6540. La fase 3 e
entreno 1.068 ejemplos (67 pasos, 118.185 tokens de perdida) con trayectorias medium de Kazuki, FlaneAI GPT-6.1-Sol y FVLabs/tiny-gpt6.2sol-distill-math, con perdida held-out final de 0,1588 (el ledger intermedio indica 2,2553->0,1588 en la cabecera y 2,3351->1,9925 en la seccion de evaluacion de fase 3).

El "thinking" es permanente: la plantilla `chat_template.jinja` preinserta la etiqueta think en cada generacion y selecciona el nivel de esfuerzo con la variable `reasoning_effort` (med, high por defecto, xhigh y xhyper); no existe modo sin razonamiento. Cada objetivo supervisado se sincronizo con exactamente un bloque de etiquetas think: razonamiento real textual donde la fuente lo contenia y bloque vacio donde no, sin inventar contenido. La perdida se calcula unicamente sobre el turno final del asistente y el token `<|im_end|>`. Las muestras de mas de 8192 tokens se descartaron sin truncar (9396 casos en fase 3). Los datos provienen de datasets sinteticos y el propio modelo card advierte que FlaneAI puede contener errores de razonamiento no verificados de forma independiente.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" permanente con cuatro niveles de esfuerzo (med, high, xhigh, xhyper).
- Resolucion de problemas paso a paso, con razonamiento encadenado dentro de etiquetas think.
- Generacion de codigo y desarrollo de pruebas (testgen), con formato de llamadas a herramientas en formato LFM.
- Razonamiento de tipo agente: trazas multi-turno con contexto precedente completo, entrenadas sobre AgentInstruct y trayectorias de Kazuki.
- Resolucion de problemas matematicos, a partir de la mezcla de datasets de matematicas y razonamiento.
- Soporte de tool calling y function calling en formato LFM (3383 conjuntos de argumentos JSON parseados y preservados).
- Conversacion multi-turno con plantilla de chat propia (`chat_template.jinja`).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de razonamiento en entornos con recursos limitados: el modelo ocupa unos 2,3 GB en bf16 y puede ejecutarse en GPUs de consumo, gestionando tareas de razonamiento paso a paso con el modo high activado por defecto.
- Generacion de codigo asistida: apto para completar funciones, generar pruebas y depurar errores, gracias al entrenamiento sobre trazas de codigo y depuracion (greghavens, Kazuki, TeichAI).
- Agentes multi-paso: su soporte de tool calling en formato LFM y el entrenamiento en trayectorias de agentes permiten integrarlo en flujos que encadenan llamadas a herramientas.
- Resolucion de problemas matematicos: el entrenamiento sobre datasets de matematicas (FVLabs/tiny-gpt6.2sol-distill-math) y razonamiento paso a paso lo hace adecuado para ejercicios de nivel escolar y universitario.
- Generacion de trazas de depuracion: puede producir explicaciones de errores y correcciones en formato estructurado, util para pipelines de revision de codigo.
- Educacion y tutoria: el modo de razonamiento visible permite mostrar el paso a paso al alumno en tareas de logica y algebra.
- Prototipado rapido de agentes conversacionales: al estar disponible en GGUF Q8_0, puede desplegarse en local con llama.cpp u Ollama para pruebas sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo card indica explicitamente que las puntuaciones de benchmark de la model card del modelo base describen al modelo original, no a este ajuste fino, y que no hay una ejecucion independiente de benchmarks sobre esta version. Los unicos datos de rendimiento son la perdida held-out del entrenamiento: 0,1588 en la cabecera (2,2553->0,1588) y 1,9925 en la seccion de evaluacion de fase 3 (2,3351->1,9925), sobre 99 ejemplos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,3 GB para los pesos en bf16; el Q8_0 GGUF ocupa algo menos, alrededor de 1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; modelo entrenado en Kaggle T4, ejecutable en RTX 3060, RTX 4060, RTX 4090 o GPUs de datacenter (A100, H100) sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien es viable en CPU mediante cuantizacion Q8_0.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama con el GGUF de WithinUsAI, y compatibilidad con endpoints del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Liquid.GPT6.Thinking.1B | 1,17B | no disponible | LFM 1.0 (umbral 10M USD) | Hugging Face (ITLL), GGUF Q8_0 |
| LiquidAI/LFM2.5-1.2B-Thinking | ~1,2B | no disponible | LFM 1.0 | Hugging Face (LiquidAI) |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32K (segun la model card del modelo base no disponible aqui) | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | ~1,2B | 128K | Llama 3.2 Community License | Hugging Face |

La comparativa con Qwen2.5 y Llama 3.2 se ofrece como referencia de categoria por tamano; no se dispone de datos de rendimiento de este modelo para realizar comparaciones cuantitativas. Frente a su modelo base, este fine-tune anade el modo de razonamiento permanente con cuatro niveles y el entrenamiento sobre trazas de codigo y agentes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; los datasets de entrenamiento son sinteticos y generados por modelos, lo que puede introducir sesgos de los modelos fuente.
- Riesgo de alucinacion: elevado en tareas fuera de la distribucion de los datasets de entrenamiento; el propio modelo card advierte que FlaneAI puede contener errores de razonamiento no verificados.
- Limitacion de contexto: el entrenamiento descarto muestras de mas de 8192 tokens sin truncar, por lo que la calidad en contextos largos no esta garantizada; la ventana oficial no se especifica.
- El modo "thinking" no puede desactivarse: toda generacion lleva etiquetas think, lo que incrementa el consumo de tokens y la latencia.
- Restricciones de licencia: LFM Open License v1.0; el uso comercial esta condicionado a un umbral de 10 millones de dolares de ingresos anuales; se exige atribuir a Liquid AI.
- El modelo se publica bajo una licencia "other" con archivo LICENSE incluido; redistribucion y uso se rigen por dicho archivo.
- Los datos de entrenamiento incluyen datasets con licencias variadas (FlaneAI: GPL-2.0; greghavens: CC BY 4.0), lo que puede condicionar el uso comercial de los pesos derivados.
- Modelo experimental: el propio autor lo describe como fine-tune de tres fases con multiples guardados; no hay evaluaciones independientes.
- Los pesos finales bf16 ocupan 2,34 GB, pero el repo completo ocupa 128,7 GB por el historial de checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/Liquid.GPT6.Thinking.1B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- GGUF Q8_0: https://huggingface.co/WithinUsAI/Liquid.GPT6.Thinking.1B-GGUF
- Paper de referencia citado en tags: arxiv:2511.23404
