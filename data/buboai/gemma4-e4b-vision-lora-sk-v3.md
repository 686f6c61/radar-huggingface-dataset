# BuboAI/gemma4-e4b-vision-lora-sk-v3

## Resumen

`gemma4-e4b-vision-lora-sk-v3` es un adaptador LoRA de precisión FP16 publicado por BuboAI sobre el modelo base `google/gemma-4-E4B-it`. El adaptador se distribuye en formato compatible con MLX y CoreML (ANE) para Apple Silicon, y también como subcarpeta `lora_adapter/` consumible con PEFT. El repositorio ocupa 9,0 GB y contiene 516 tensores distribuidos en 42 capas, con rango `r=32` y `scale=0.4800`.

El adaptador está entrenado para cubrir cuatro frentes concretos: tool calling con esquemas JSON de OpenAI, integración con Home Assistant (`hyb5`), citas de RAG sobre secciones `# KNOWLEDGE` y brevedad propia de modo voz. Según la model card, el ajuste se realizó sobre el dataset `BuboAI/bubo-vlm-sft-v3` e incorpora una fase final de DPO y RPO-NLL (versión v3.7.1) con `scale=0.45`.

Es relevante por su enfoque de despliegue: un único artefacto FP16 de 139,6 MB que se intercambia en tiempo de ejecución entre `mlx-swift-lm`, un runner CoreML sobre Neural Engine y PEFT. La pérdida de evaluación reportada es 1,1903 en el paso 450, y la evaluación de humo posterior al entrenamiento supera 8 de 9 sondas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer `google/gemma-4-E4B-it`; `r=32`, `scale=0.4800`, `use_rslora=False` |
| Parametros totales | Adaptador: 139,6 MB en FP16 (516 tensores, 42 capas); parametros del modelo base no disponibles |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en FP16) |
| Idiomas soportados | Ingles y SK (etiqueta `en`, `sk` en la model card); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX / PEFT); empaquetado `lora_pack` para CoreML ANE |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y escala 0,4800 (sin RS-LoRA) montado sobre `google/gemma-4-E4B-it`. La model card describe 516 tensores repartidos en 42 capas, con una métrica de salud SVD clasificada como `HEALTHY_MULTI_SUBSPACE`: rango efectivo de 14,4 sobre 32, top-1 del 38,7 % y norma de Frobenius del delta de pesos de 0,4443. El adaptador raíz se distribuye como `adapters.safetensors` junto a `adapter_config.json`, con una copia adicional en la subcarpeta `lora_adapter/` para PEFT.

El entrenamiento se realizó sobre `BuboAI/bubo-vlm-sft-v3`, con objetivos de tool calling en JSON Schema de OpenAI, integración con Home Assistant (`hyb5`), citas de RAG sobre bloques `# KNOWLEDGE` y respuestas breves para modo voz. La versión v3.7.1 incorpora una segunda etapa de DPO y RPO-NLL con `scale=0.45` y rango efectivo 14,3/32, reportando 12/12 habilidades en Live-Swift, 25/25 herramientas de OpenAI y 0/8 "czechismos" en datos no vistos. Existe una rama limpia de rollback de la etapa 1 SFT, `sft-v3.7-clean` (`89d26df3a7b8`). No se detallan el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Tool calling y function calling con esquemas JSON de OpenAI (25/25 herramientas validadas según la model card).
- Integración con Home Assistant mediante el conjunto de habilidades `hyb5`.
- Generación con citas de RAG sobre secciones `# KNOWLEDGE`.
- Modo voz con respuestas breves y control de verbosidad.
- Fluidez nativa en inglés y SK.
- Capacidad de visión heredada del modelo base `gemma-4-E4B-it` (el adaptador se describe como "vision LoRA").
- Intercambio en caliente del adaptador entre MLX, CoreML ANE y PEFT sin reconstruir el modelo base.
- Skills de Live-Swift (12/12 superadas en la evaluación reportada).

## Casos de uso

- Automatización del hogar con Home Assistant: el adaptador está ajustado sobre el conjunto `hyb5`, por lo que puede emitir llamadas a servicios y entidades con los nombres y parámetros esperados por la API de Home Assistant.
- Asistentes de voz en dispositivos Apple: el ajuste de brevedad y el empaquetado `lora_pack` para Neural Engine permiten respuestas cortas con latencia reducida en iPhone, iPad o Mac.
- Respuestas de soporte con trazabilidad documental: la capacidad de citar bloques `# KNOWLEDGE` facilita devolver respuestas ancladas a fragmentos recuperados por un pipeline RAG.
- Orquestación de agentes con herramientas: los 25/25 tool calls en JSON Schema de OpenAI permiten integrarlo en bucles multi-paso de function calling en aplicaciones cliente.
- Asistencia bilingüe inglés-SK: atención a usuarios en eslovaco con salida natural y control de "czechismos" según la evaluación del autor.
- Prototipado en macOS con MLX: el intercambio en caliente del adaptador permite comparar el modelo base con y sin ajuste usando `mlx-swift-lm` sin recargar los pesos completos.
- Análisis de imágenes con instrucciones de herramienta: al ser un adaptador de visión sobre Gemma 4 E4B, puede combinarse con tool calling para tareas como extracción de datos de capturas o formularios.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Eval loss (mejor) | 1,1903 (paso 450) |
| Post-train smoke eval | 8/9 sondas superadas |
| Live-Swift skills | 12/12 |
| OpenAI tools | 25/25 |
| Czechismos en datos no vistos | 0/8 |
| SVD rank health | `HEALTHY_MULTI_SUBSPACE` (eff_rank=14,4/32, top1=38,7 %, \|\|dW\|\|_F=0,4443) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 139,6 MB en FP16, pero requiere cargar el modelo base `google/gemma-4-E4B-it`; la VRAM o memoria unificada necesaria depende del tamaño y la cuantización del base, dato no disponible.
- Entorno objetivo declarado: Apple Silicon (MLX y CoreML Neural Engine).
- Compatible con `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` (IOSurface ANE) y PEFT de Hugging Face.
- No se reportan cifras de latencia ni throughput.
- Despliegue en GPU NVIDIA (vLLM, TGI, llama.cpp) no está documentado para este adaptador; sería necesario convertir el LoRA al formato esperado por cada runtime.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BuboAI/gemma4-e4b-vision-lora-sk-v3` | LoRA sobre Gemma 4 E4B | Adaptador 139,6 MB FP16 | No disponible | Apache 2.0 | Hugging Face, MLX, CoreML, PEFT |
| `google/gemma-4-E4B-it` | Modelo base | No disponible | No disponible | No disponible | Hugging Face |
| Otros adaptadores LoRA para Gemma 4 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas equivalentes de la misma categoría.

## Limitaciones y advertencias

- El adaptador depende por completo de `google/gemma-4-E4B-it`; su licencia Apache 2.0 no exime de cumplir los términos del modelo base.
- La model card únicamente declara soporte en inglés y SK; el comportamiento en castellano u otros idiomas no está verificado.
- Las métricas publicadas (eval loss, smoke eval, SVD health) provienen del propio autor y no de una evaluación independiente.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia externa de uso en producción.
- No se documentan sesgos, tasa de alucinación, longitud de contexto efectiva ni rendimiento en tareas fuera de tool calling, Home Assistant, RAG y modo voz.
- El despliegue está orientado a Apple Silicon; llevarlo a GPUs NVIDIA o servidores Linux requiere conversión y validación adicional.
- El campo `pipeline` no está definido en la ficha de Hugging Face, lo que puede complicar la integración automática con algunas herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/gemma4-e4b-vision-lora-sk-v3
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de ajuste citado: `BuboAI/bubo-vlm-sft-v3` (no se ha localizado URL directa en la información disponible)
- Otros enlaces (papers, blogs, repos, demos): no disponibles
