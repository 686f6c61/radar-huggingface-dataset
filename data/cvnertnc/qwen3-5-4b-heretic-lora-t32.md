# cvnertnc/Qwen3.5-4B-Heretic-LoRA-T32

## Resumen

Qwen3.5-4B-Heretic-LoRA-T32 es un adaptador LoRA de tipo "abliteration" publicado por el usuario cvnertnc sobre el modelo base Qwen/Qwen3.5-4B. El adaptador se ha generado con la herramienta Heretic v2.1.0, que implementa una tecnica de ablacion de rango arbitrario (Arbitrary-Rank Ablation) orientada a reducir la tasa de rechazos del modelo base ante peticiones que este clasifica como daninas. El resultado es un modelo con comportamiento menos restrictivo, manteniendo presumiblemente parte de las capacidades originales del modelo base.

El adaptador se distribuye en dos formatos: pesos Safetensors compatibles con PEFT y vLLM, y pesos GGUF preconvertidos para llama.cpp. El repositorio ocupa 0.2 GB y contiene 29.491.200 parametros, lo que corresponde exclusivamente a los pesos del adaptador LoRA (no al modelo completo). El modelo base Qwen3.5-4B, segun la informacion disponible, no esta descrito en detalle en la model card.

La relevancia de este modelo reside en su perfil de ablacion: en la variante T32 se reporta una tasa de rechazos de 11/100 frente a los 99/100 del modelo base, con una divergencia KL de 0.0820 sobre el conjunto harmless_alpaca. Es una de las tres variantes publicadas por el mismo autor (T32, T59 y T80), cada una con un equilibrio distinto entre reduccion de rechazos y preservacion del comportamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (modelo base Qwen3.5-4B) |
| Parametros totales | 29.491.200 (solo adaptador LoRA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (adaptador preconvertido); el modelo base admite cuantizaciones GGUF estandar (p. ej. Q5_K_M) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen/Qwen3.5-4B, del que no se proporcionan detalles arquitectonicos en la informacion disponible. El adaptador en si es un LoRA generado mediante Heretic v2.1.0, una herramienta que realiza ablacion de direcciones en el espacio de activaciones para eliminar la direccion asociada al comportamiento de rechazo. La tecnica se denomina "Arbitrary-Rank Ablation" y actua sobre los modulos `attn.o_proj` y `mlp.down_proj` del modelo base.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card unicamente reporta metricas de evaluacion del adaptador resultante: tasa de rechazos sobre `harmful_behaviors` y divergencia KL sobre `harmless_alpaca`, que se usan para seleccionar el perfil de ablacion entre distintas pruebas (trials). La variante T32 corresponde a la prueba 32 y se describe como la de menor tasa de rechazo con fuerte cumplimiento.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.5-4B (no detallados en la informacion disponible).
- Comportamiento menos restrictivo: reduce los rechazos ante peticiones clasificadas como daninas por el modelo base (11/100 frente a 99/100).
- Compatible con tool calling y function calling en la medida en que lo sea el modelo base (no confirmado en la informacion disponible).
- Soporte de agentes y razonamiento multi-paso en la medida en que lo sea el modelo base (no confirmado).
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el adaptador permite estudiar como varia la tasa de rechazo y la divergencia KL al aplicar ablacion de direcciones, comparando las variantes T32, T59 y T80 del mismo autor.
- Evaluacion de robustez de filtros de seguridad: sirve para probar si los sistemas de moderacion externos detectan respuestas generadas por un modelo ablacionado.
- Despliegue con vLLM: al ser un adaptador PEFT, puede servirse junto al modelo base mediante `--enable-lora` y `--lora-modules`, lo que permite comparar el modelo base y el ablacionado en el mismo servidor.
- Despliegue con llama.cpp: la version GGUF del adaptador se carga sobre una cuantizacion Q5_K_M del modelo base con `--lora`, util para entornos de bajos recursos.
- Experimentacion con PEFT y transformers: integracion directa mediante `PeftModel.from_pretrained` para prototipado rapido en Python.
- Analisis de preservacion de capacidades: la metrica de divergencia KL sobre `harmless_alpaca` permite medir cuanto se aleja el modelo ablacionado del original en tareas benignas.

## Benchmarks y rendimiento

| Modelo | Rechazos (harmful_behaviors) | Divergencia KL (harmless_alpaca) | Perfil |
|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 99/100 | referencia | Original |
| Qwen3.5-4B-Heretic-LoRA-T32 | 11/100 | 0.0820 | Menor tasa de rechazo con fuerte cumplimiento |
| Qwen3.5-4B-Heretic-LoRA-T59 | 12/100 | 0.0469 | Mejor equilibrio general (recomendado) |
| Qwen3.5-4B-Heretic-LoRA-T80 | 18/100 | 0.0272 | Maxima preservacion de la inteligencia original |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.5-4B. Con cuantizacion Q5_K_M en GGUF, el modelo base ocupa aproximadamente 3 GB; en bfloat16, unos 8 GB. El adaptador LoRA anade unos 0.2 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base en bfloat16; para cuantizaciones GGUF, GPUs consumer con 6-8 GB pueden ser suficientes.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, dependiendo de la cuantizacion.
- Opciones de despliegue: vLLM (con `--enable-lora`), llama.cpp / llama-server (con `--lora` sobre una cuantizacion GGUF del base), transformers + PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | KL | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-Heretic-LoRA-T32 | 29,5 M (adaptador) | no disponible | 11/100 | 0.0820 | no disponible | safetensors, GGUF |
| Qwen3.5-4B-Heretic-LoRA-T59 | 29,5 M (adaptador) | no disponible | 12/100 | 0.0469 | no disponible | safetensors, GGUF |
| Qwen3.5-4B-Heretic-LoRA-T80 | 29,5 M (adaptador) | no disponible | 18/100 | 0.0272 | no disponible | safetensors, GGUF |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | 99/100 | referencia | no disponible | no disponible |

Las tres variantes del mismo autor comparten arquitectura y solo difieren en el perfil de ablacion. No se dispone de informacion sobre otros adaptadores de ablacion comparables para Qwen3.5-4B.

## Limitaciones y advertencias

- El adaptador esta disenado explicitamente para reducir rechazos ante peticiones daninas; su uso en produccion puede generar contenido inapropiado, ilegal o danino.
- La licencia no esta indicada en la informacion disponible, por lo que no se puede confirmar si se permite uso comercial.
- No se dispone de informacion sobre sesgos, idiomas soportados ni capacidades especificas del modelo base.
- La divergencia KL de 0.0820 sobre `harmless_alpaca` indica un alejamiento no trivial del comportamiento original en tareas benignas; puede degradar la calidad en usos legitimos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- El modelo base Qwen3.5-4B no esta descrito en la model card; conviene consultar su propia documentacion para contexto, licencia y limitaciones.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- La fecha de creacion (2026-12-06) es posterior a la fecha actual de referencia; verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/cvnertnc/Qwen3.5-4B-Heretic-LoRA-T32
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante T59: https://huggingface.co/cvnertnc/Qwen3.5-4B-Heretic-LoRA-T59
- Variante T80: https://huggingface.co/cvnertnc/Qwen3.5-4B-Heretic-LoRA-T80
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- Cuantizacion GGUF del base (referencia en la model card): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
