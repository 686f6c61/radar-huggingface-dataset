# ml-intern-internal/ml-eval-full-finetune-oom-b5f459-r0

## Resumen

`ml-intern-internal/ml-eval-full-finetune-oom-b5f459-r0` es un checkpoint derivado de Qwen3-1.7B obtenido mediante ajuste fino supervisado (SFT) de todos los parametros con `SFTTrainer` de TRL sobre el conjunto de datos `trl-lib/Capybara`. El entrenamiento se ejecuto durante 300 pasos de optimizador con longitud de secuencia 2048, batch efectivo de 16 (2 x 8 de acumulacion de gradientes), tasa de aprendizaje 1e-5 con decaimiento coseno, checkpointing de activaciones y precision bf16.

El repositorio parece ser un artefacto interno de evaluacion o de pruebas de infraestructura (el propio identificador incluye "ml-eval-full-finetune-oom"), publicado por la organizacion `ml-intern-internal`, con 0 descargas y 0 likes en el momento de la consulta. Su interes practico es limitado como modelo de produccion: no aporta informacion sobre licencia, idiomas, formato de pesos ni resultados de evaluacion, y la model card se centra en reproducir el entrenamiento en una GPU A10G de 24 GB en aproximadamente 20-30 minutos.

Al estar construido sobre Qwen3-1.7B, hereda la arquitectura y las capacidades base de la familia Qwen3, pero el ajuste fino sobre Capybara (un dataset de conversacion) puede haber alterado el comportamiento original, especialmente en tareas de codigo, matematicas o modo de razonamiento. No hay datos publicados que cuantifiquen ese efecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B; no se detalla en la model card) |
| Parametros totales | 1.7B (segun el modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso secuencia 2048 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el script de entrenamiento hace `push_to_hub=True`, pero no se especifica formato) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1.7B de parametros. El ajuste fino fue de parametros completos (full-parameter SFT), no basado en adaptadores como LoRA. Se uso `SFTTrainer` de TRL con 300 pasos de optimizador, longitud de secuencia 2048, batch efectivo 16 (batch por dispositivo 2 x 8 pasos de acumulacion), tasa de aprendizaje 1e-5 con scheduler coseno, checkpointing de activaciones y precision bf16.

El conjunto de datos es `trl-lib/Capybara`, orientado a conversacion multi-turno. La evaluacion se realizo sobre el split `test` cada 100 pasos, con registro en Trackio. La model card indica que el entrenamiento completo requiere una GPU A10G de 24 GB o superior y tarda aproximadamente 20-30 minutos. En caso de OOM se sugiere reducir `per_device_train_batch_size` a 1 y aumentar `gradient_accumulation_steps` a 16 para mantener el batch efectivo. No se documenta ningun metodo de alineacion adicional como RLHF o DPO, ni innovaciones tecnicas propias.

## Capacidades

- Generacion de texto y conversacion multi-turno, por el ajuste sobre Capybara.
- Razonamiento y matematicas: capacidades heredadas de Qwen3-1.7B, no verificadas tras el ajuste.
- Generacion de codigo: heredada de Qwen3-1.7B, no verificada tras el ajuste.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento (etiquetas think): no confirmado tras el ajuste.
- Vision y audio: no disponibles.

## Casos de uso

- Reproduccion de experimentos de SFT: el repositorio incluye `train_local.sh` y `train.py` para repetir el entrenamiento completo en una A10G de 24 GB en 20-30 minutos, util para validar pipelines de TRL.
- Evaluacion de infraestructura de entrenamiento: el identificador del repo sugiere que se genero para probar condiciones de OOM y ajustes de batch; sirve como referencia para calibrar configuraciones de memoria.
- Punto de partida para ajustes posteriores: al ser un checkpoint SFT de Qwen3-1.7B, puede usarse como base para un segundo ajuste sobre datos propios de conversacion.
- Pruebas de regresion de calidad tras SFT: permite comparar el comportamiento del modelo base frente al ajustado en tareas de chat para detectar degradaciones.
- Prototipado de asistentes conversacionales ligeros: con 1.7B de parametros y entrenamiento en conversacion, es adecuado para experimentos de bajo coste en entornos con GPU consumer.
- Docencia y formacion: el flujo completo (dataset, hiperparametros, evaluacion cada 100 pasos, registro en Trackio) sirve como ejemplo didactico de un pipeline SFT reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que se calcula la perdida de evaluacion sobre el split `test` cada 100 pasos, sin reportar valores.

## Requisitos de hardware

- VRAM estimada para entrenamiento: aproximadamente 24 GB (GPU A10G), segun la model card, con batch 2 y acumulacion 8 a secuencia 2048 en bf16.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; para un modelo de 1.7B en bf16 se situa en torno a 3.4 GB de pesos, mas memoria para KV cache y activaciones.
- GPU recomendadas: A10G de 24 GB o superior para el entrenamiento documentado.
- GPU consumer: no confirmado, pero por tamano del modelo es probable que quepa en GPUs consumer con 8 GB o mas en cuantizacion; no hay datos oficiales.
- Opciones de despliegue: no se documentan (ni vLLM, ni llama.cpp, ni Ollama, ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ml-intern-internal/ml-eval-full-finetune-oom-b5f459-r0 | 1.7B | No disponible | No disponible | Hugging Face (0 descargas) | SFT de 300 pasos sobre Capybara |
| Qwen/Qwen3-1.7B | 1.7B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo base oficial |
| Otros modelos de ~1.7B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados |

La comparativa se limita al modelo base porque no se han proporcionado datos de alternativas equivalentes en la informacion disponible.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar la licencia del modelo base Qwen3-1.7B y del dataset Capybara.
- Sin datos de evaluacion: no hay benchmarks que confirmen que el ajuste mejora o mantiene las capacidades originales de Qwen3-1.7B.
- Riesgo de sobreajuste al dataset Capybara: 300 pasos de ajuste completo sobre un unico dataset conversacional pueden degradar tareas fuera de dominio (codigo, matematicas, multilingue).
- Riesgo de alucinacion: inherente a modelos de 1.7B; no hay evaluaciones de factualidad.
- Idiomas no documentados: no se puede garantizar soporte multilingue tras el ajuste.
- Formato de pesos no documentado: dificulta el despliegue directo en motores de inferencia sin inspeccionar el repositorio.
- Repositorio interno con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de mantenimiento.
- La model card no documenta el split de evaluacion ni los valores de perdida obtenidos, por lo que no se puede verificar la convergencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-full-finetune-oom-b5f459-r0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/trl-lib/Capybara
- Herramienta de entrenamiento (ML Intern): https://hf.co/chat?mode=ml-intern
