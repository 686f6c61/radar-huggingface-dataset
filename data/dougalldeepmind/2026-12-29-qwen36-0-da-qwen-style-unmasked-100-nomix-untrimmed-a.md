# dougalldeepmind/2026-12-29-qwen36-0-da-qwen-style-unmasked-100-nomix-untrimmed-a

## Resumen

Adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario `dougalldeepmind` el 29 de diciembre de 2026, construido sobre el modelo base `Qwen/Qwen3.6-27B` (revision `8f33b98937c6031bb49e713dee3e8e185aafd26f`). No es un modelo completo: se distribuye como adaptador PEFT en formato safetensors junto con el tokenizador, el `train_config.yaml` resuelto y un `training_meta.json` con trazas de procedencia.

El adaptador se entrena durante una epoca con rango LoRA 64, alpha 128, dropout 0.05, tasa de aprendizaje 1e-4, batch efectivo de 16 (batch 1 x acumulacion 16), longitud maxima de secuencia 8192 y 21 pasos de optimizador, sobre una mezcla de datos llamada `da-qwen-style-unmasked-100-nomix-untrimmed-a`. El repo ocupa 1,3 GB, coherente con pesos LoRA de rango 64 sobre un modelo de aproximadamente 27.000 millones de parametros.

Su relevancia es acotada: se trata de un artefacto de investigacion reproducible (receta y commits registrados) subido sin model card descriptiva, sin licencia declarada, sin benchmarks y con 0 descargas y 0 likes en el momento de la consulta. Sirve para estudiar la receta de entrenamiento, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.6-27B (detalles de arquitectura del base no disponibles en la informacion) |
| Parametros totales | No disponible (adaptador LoRA r=64; base bloqueado de Qwen3.6-27B) |
| Parametros activos | No disponible |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (heredados del modelo base, no declarados) |
| Licencia | No disponible |
| Formato de pesos | PEFT LoRA en safetensors + tokenizer + `train_config.yaml` + `training_meta.json` |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango con `r=64`, `alpha=128` y `dropout=0.05` aplicado al modelo base Qwen3.6-27B congelado. El entrenamiento es de tipo SFT (ajuste supervisado) de una epoca, con `thinking: true` en la configuracion de generacion, lo que implica que los ejemplos puede que incluyan las etiquetas think heredadas del dataset; el dataset se describe como "unmasked" (sin enmascarado de perdida) y "untrimmed" (sin recorte), por lo que la perdida probablemente se calcula sobre toda la secuencia.

La receta usa `uv run train --config train_config.yaml`, con optimizador no especificado en la informacion disponible, 21 pasos de optimizador, batch 1 con acumulacion de gradiente 16, y batching dinamico con presupuesto de 8000 tokens y agregacion de perdida `seq-mean-token-mean`. El dataset es `dougalldeepmind/2026-12-29-da-qwen-style-unmasked-100-nomix-untrimmed-a-mix@f528cf3e838ca2c613945ec248019d4d7e819244` (archivo `mixture.jsonl`); no se publican el numero de tokens, la composicion ni si hubo RLHF o DPO. La procedencia se registra con el commit `524055f0303a0462d5d1724ab8628fb48f806bec` del repositorio `Matthew-Bozoukov/Lessons_from_constituitional_AFT`. No se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto condicionada al modelo base (capacidades especificas del adaptador no verificadas).
- Razonamiento y modo "thinking" habilitado en la configuracion (`thinking: true`), con etiquetas think esperadas en la salida.
- No se documenta soporte explicitito de codigo, matematicas, vision, audio ni tool calling.
- No se documenta soporte de function calling ni de agentes multi-paso.
- Capacidades multilingues no disponibles: no se declaran idiomas.
- El adaptador solo funciona cargado sobre el checkpoint exacto de Qwen3.6-27B en la revision indicada.

## Casos de uso

- Reproducibilidad de recetas de SFT: el repo incluye `train_config.yaml` y `training_meta.json` con el commit del codigo y la revision del dataset, lo que permite repetir el entrenamiento (`uv run train --config train_config.yaml`) y auditar hiperparametros.
- Investigacion sobre ajuste con etiquetas think: util para estudiar como un LoRA r=64 de una epoca y 21 pasos modifica el comportamiento de razonamiento de un modelo de 27B.
- Experimentos de enmascarado de perdida: al ser "unmasked" y "untrimmed", sirve como linea base para comparar el efecto de calcular perdida tambien sobre tokens de prompt y de padding en modelos Qwen.
- Integracion en pipelines PEFT: el formato safetensors es consumible por `peft` y `transformers`, util para pruebas de carga y fusion de adaptadores (`merge_and_unload`) en entornos de laboratorio.
- Estudio de deriva de estilo en mezclas de datos: la etiqueta `qwen-style` indica que el dataset busca reproduccion estilistica, por lo que puede usarse para evaluar cuantitativamente el cambio de estilo tras SFT.
- Referencia metodologica en trabajos sobre constitucion heredada de los datos: el autor registra que la "constitution" se hereda del dataset y no se declara al lanzar, lo que permite analizar alineamiento no explicito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 1,3 GB, pero requiere cargar el modelo base Qwen3.6-27B completo para la inferencia.
- VRAM estimada para el base en BF16: aproximadamente 54 GB solo de pesos, mas cache KV para 8192 tokens; en cuantizacion 4 bits serian unos 14-16 GB de pesos, aunque los tipos de cuantizacion no estan documentados.
- GPUs recomendadas: no disponible (no hay datos publicados); por tamano del base, encajan A100 80GB, H100 80GB o dos RTX 4090 24GB con reparto por capas.
- Cabe en GPU de consumo solo con cuantizacion agresiva del base (por ejemplo 4 bits en una RTX 4090 de 24 GB), dato no verificado.
- Opciones de despliegue: vLLM o TGI con soporte LoRA, o `transformers` + `peft` para carga directa; llama.cpp u Ollama exigirian convertir el adaptador, no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.6-27B + LoRA SFT) | Base 27B, LoRA r=64 | 8192 (entrenamiento) | No disponible | Hugging Face, 0 descargas | Experimental, sin benchmarks |
| Qwen/Qwen3.6-27B (base) | 27B | Segun model card del base, no disponible aqui | Segun repositorio oficial | Hugging Face | Checkpoint oficial usado como base |
| Otros adaptadores LoRA de `dougalldeepmind` (`da-qwen-style-*`) | Variable, sobre misma familia | 8192 | No disponible | Hugging Face | Variantes de mezcla y semilla del mismo laboratorio |

No se dispone de datos de rendimiento para comparar cuantitativamente ni de modelos de la misma categoria con benchmarks publicados en la informacion proporcionada.

## Limitaciones y advertencias

- No se declara licencia; no debe usarse en produccion ni con fines comerciales sin aclarar antes los terminos con el autor y con los del modelo base Qwen3.6-27B.
- Sin benchmarks ni evaluaciones: no hay evidencia de calidad, alineamiento ni seguridad.
- Entrenado solo 21 pasos de optimizador en una epoca: el efecto puede ser marginal o inestable, y no hay control de regresion.
- Dataset "unmasked" y "untrimmed": la perdida se calcula previsiblemente sobre tokens de prompt y padding, lo que puede degradar la calidad.
- Sin datos de sesgo, alucinacion ni cobertura idiomatica; los idiomas soportados no estan declarados.
- El repositorio tiene 0 descargas y 0 likes y se publico el mismo dia de la consulta: sin validacion de la comunidad.
- Requiere el checkpoint exacto de Qwen3.6-27B (`8f33b98937c6031bb49e713dee3e8e185aafd26f`); cargarlo sobre otra revision puede fallar o dar resultados no esperados.
- El origen y contenido de la mezcla de datos no se describen, por lo que no se puede auditar su calidad ni sus sesgos.
- No hay informacion sobre cuantizacion, tool calling ni despliegue en vLLM/llama.cpp; cualquier uso en produccion exige pruebas propias.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/dougalldeepmind/2026-12-29-qwen36-0-da-qwen-style-unmasked-100-nomix-untrimmed-a
- Dataset de mezcla: https://huggingface.co/datasets/dougalldeepmind/2026-12-29-da-qwen-style-unmasked-100-nomix-untrimmed-a-mix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B (revision `8f33b98937c6031bb49e713dee3e8e185aafd26f`)
- Repositorio de codigo de entrenamiento: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT (commit `524055f0303a0462d5d1724ab8628fb48f806bec`)
