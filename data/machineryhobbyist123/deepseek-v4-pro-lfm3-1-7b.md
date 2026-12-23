# Machineryhobbyist123/DeepSeek-V4-Pro-LFM3-1.7B

## Resumen

DeepSeek-V4-Pro-LFM3-1.7B es un adaptador LoRA publicado por el usuario Machineryhobbyist123 sobre el modelo base LiquidAI/LFM3-1.7B, una arquitectura de tipo Liquid Foundation Model en su variante instruction-tuned/chat. No se trata de un modelo completo: el repositorio contiene unicamente los pesos del adaptador (unos 11 MB en `adapter_model.safetensors`), sin `model.safetensors` fusionado ni `config.json` completo. El nombre "DeepSeek-V4-Pro" hace referencia a los modelos profesor que generaron los datos de entrenamiento, no al modelo subyacente.

El adaptador se entreno para reforzar respuestas de estilo razonamiento y codigo competitivo, partiendo de una mezcla de 4.579 trazas completas procedentes de cuatro datasets derivados de DeepSeek V4-Pro y V4.1-Flash. Con 2.706.176 parametros entrenables (aproximadamente el 0,156 % de los 1,73B del modelo base), es un ajuste ligero orientado a desarrolladores que quieran experimentar con destilacion de trazas de razonamiento sobre un modelo pequeno.

Su relevancia practica es limitada pero ilustrativa: muestra un flujo de trabajo de destilacion de razonamiento en un modelo de 1,7B, aunque arrastra una advertencia critica del propio autor sobre el cache KV roto en transformers 5.24, que obliga a usar `use_cache=False` y degrada gravemente la velocidad de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model (LFM3) con adaptador LoRA; arquitectura exacta del backbone no disponible |
| Parametros totales | 1,73B (modelo base LiquidAI/LFM3-1.7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se menciona fp16 y bfloat16/float32 en CPU; no hay GGUF publicado) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | bigscience-openrail-m |
| Formato de pesos | safetensors (adaptador PEFT LoRA, ~11 MB); no hay pesos fusionados |
| Parametros entrenables | 2.706.176 (~0,156 % del total) |
| Configuracion LoRA | r=16, alpha=32, dropout=0.05 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Checkpoint | checkpoint-400 (entrenamiento interrumpido en el paso 408 de 573, ~71 % de 1 epoca) |
| Libreria | peft |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-1.7B, la version instruction-tuned/chat de la familia LFM3 de Liquid AI, que incluye plantilla de chat, etiquetas think y los tokens especiales `<|im_start|>` y `<|im_end|>`. Sobre el se aplica un adaptador LoRA con rango 16 y alpha 32 que afecta a las proyecciones de atencion y de la MLP (q, k, v, o, gate, up, down). El entrenamiento se realizo durante 1 epoca con 4.579 ejemplos, batch 2 con acumulacion de gradiente 4, tasa de aprendizaje 2e-5 y computo en fp16, partiendo de una perdida inicial de 1,53 y terminando en aproximadamente 1,20.

Los datos de entrenamiento proceden de una mezcla de 10.000 ejemplos filtrada hasta 4.579 trazas completas: un ~60 % de `trjxter/DeepSeek-V4-Pro-Reasoning-8000x` (razonamiento general), ~25 % de `Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill` (programacion competitiva), ~8 % de `Banaxi-Tech/Deepseek-V4-Reasoning-Code-2500` (codigo y razonamiento mixto) y ~4 % de `bytkim/deepseek-v4-pro-pi-reasoning-sample-traces` (uso agentico de herramientas). El filtrado descarto ejemplos de mas de 3.500 tokens y aquellos con bloques think sin cerrar. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles con estilo de razonamiento, heredado de las trazas de los modelos profesor.
- Razonamiento paso a paso con etiquetas think, siempre que se respete la plantilla de chat de LFM3.
- Generacion y resolucion de problemas de codigo, con enfasis en programacion competitiva.
- Trazas de uso agentico y de herramientas presentes en una pequena parte del dataset (~4 %), aunque no se documenta soporte formal de function calling.
- Capacidad multilingue: no disponible; la model card solo declara ingles.
- Capacidades de vision, audio o modo thinking adicional: no disponibles.

## Casos de uso

- Experimentacion con destilacion de razonamiento: el adaptador sirve como ejemplo reproducible de como transferir trazas de razonamiento de un modelo grande a un backbone de 1,7B mediante LoRA, util en investigacion sobre eficiencia de entrenamiento.
- Generacion de soluciones de programacion competitiva: el 25 % del dataset procede de trazas de codigo competitivo, por lo que el modelo puede emplearse para prototipar soluciones de algoritmos en entornos de estudio, siempre con validacion humana.
- Investigacion academica sobre adaptadores LoRA: el repositorio documenta configuracion, datos y curvas de perdida, lo que lo hace util como caso de estudio de ajuste fino de bajo rango en modelos pequenos.
- Pruebas de inferencia en entornos con recursos limitados: al tratarse de un modelo de 1,73B, puede cargarse en GPU consumer para evaluar el efecto del adaptador frente al base.
- Evaluacion comparativa de datos sinteticos: permite medir como afecta una mezcla concreta de trazas de razonamiento y codigo al comportamiento de un modelo pequeno.
- Prototipado de asistentes de razonamiento en ingles: para demos internas de generacion de explicaciones paso a paso, aceptando la penalizacion de velocidad por `use_cache=False`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo fusionado en fp16 ocupa aproximadamente 3,4 GB segun la propia model card; el adaptador solo pesa unos 11 MB y se suma al modelo base.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; en CPU puede ejecutarse en bfloat16 o float32 con mayor latencia.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores, siempre que se acepte la penalizacion de velocidad.
- Opciones de despliegue: transformers con peft (`PeftModel.from_pretrained`) y `trust_remote_code=True`; no hay GGUF publicado, aunque el autor pide explicitamente que alguien convierta el modelo fusionado a GGUF. No se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte de que con `use_cache=True` la generacion es entre 50 y 100 veces mas lenta y produce repeticiones; con `use_cache=False` la salida es coherente pero sin reutilizacion de cache KV, lo que degrada el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-LFM3-1.7B (este) | 1,73B base + LoRA | no disponible | bigscience-openrail-m | safetensors (adaptador) | Requiere modelo base y `use_cache=False` |
| LiquidAI/LFM3-1.7B | 1,73B | no disponible | no disponible | safetensors | Modelo base instruction-tuned; sin el adaptador de razonamiento |
| Modelos de 1-2B de proposito general | ~1-2B | variable | variable | safetensors, GGUF | Alternativas genericas; no disponibles datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA: es obligatorio cargar LiquidAI/LFM3-1.7B y aplicar el adaptador con PeftModel, o fusionarlo localmente.
- `use_cache=False` es obligatorio: la ruta de cache KV de LFM3 esta rota en transformers 5.24, provocando salidas repetitivas y una ralentizacion de 50-100x. Esto afecta tanto al modelo base como al adaptador.
- El entrenamiento se interrumpio en el paso 408 de 573 (~71 % de una epoca), por lo que el ajuste no esta completo.
- El dataset es pequeno (4.579 ejemplos) y esta sesgado hacia razonamiento general y programacion competitiva; el soporte agentico es marginal (~4 %).
- Solo se declara ingles; no hay garantias multilingues.
- Riesgo de alucinacion y sesgos: no documentados por el autor, pero esperables en un modelo de 1,7B ajustado con datos sinteticos.
- La licencia bigscience-openrail-m impone condiciones de uso; conviene revisar sus terminos antes de un despliegue comercial.
- No hay pesos GGUF ni modelo fusionado publicado, lo que complica el despliegue en herramientas como llama.cpp u Ollama.
- El modelo base requiere `trust_remote_code=True` y archivos de codigo personalizados (`configuration_lfm3.py`, `modeling_lfm3.py`, `lfm3_conv.py`) para cargarse de forma autonoma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Machineryhobbyist123/DeepSeek-V4-Pro-LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset: https://huggingface.co/datasets/trjxter/DeepSeek-V4-Pro-Reasoning-8000x
- Dataset: https://huggingface.co/datasets/Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill
- Dataset: https://huggingface.co/datasets/Banaxi-Tech/Deepseek-V4-Reasoning-Code-2500
- Dataset: https://huggingface.co/datasets/bytkim/deepseek-v4-pro-pi-reasoning-sample-traces
