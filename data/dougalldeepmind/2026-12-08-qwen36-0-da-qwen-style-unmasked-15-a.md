# dougalldeepmind/2026-12-08-qwen36-0-da-qwen-style-unmasked-15-a

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B (revision 8f33b98937c6031bb49e713dee3e8e185aafd26f). No se trata de un modelo completo, sino de un adaptador PEFT en formato safetensors que debe combinarse con el modelo base para su uso. Lo publica el usuario dougalldeepmind como parte de un experimento reproducible de investigacion sobre ajuste fino, con fecha de generacion 20261208 y semilla 0.

El adaptador se ha entrenado con la receta `sft` sobre la mezcla de datos `da-qwen-style-unmasked-15-a`, alojada en el dataset dougalldeepmind/2026-12-08-da-qwen-style-unmasked-15-a-mix. La model card declara una "constitucion" heredada de los propios datos de entrenamiento y no declarada en el lanzamiento, lo que vincula el experimento al repositorio de investigacion Lessons_from_constituitional_AFT. El entrenamiento se realizo con modo thinking activado, una sola epoca y 138 pasos de optimizador.

La relevancia de esta ficha es limitada desde el punto de vista de producto: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. Su interes es principalmente metodologico, ya que documenta de forma exhaustiva la configuracion de entrenamiento y permite reproducir el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.6-27B; el adaptador en si es de bajo rango |
| Parametros totales | No disponible (el adaptador LoRA tiene r=64; el modelo base Qwen3.6-27B tiene 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento); contexto del modelo base no disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64, alpha 128 y dropout 0.05, aplicado sobre el modelo base Qwen/Qwen3.6-27B. El entrenamiento uso la receta `sft` con los siguientes hiperparametros: 1.0 epocas, learning rate 1e-4, batch size 1, acumulacion de gradiente 16, longitud maxima de secuencia 8192 y 138 pasos de optimizador. Se empleo dynamic batching con un presupuesto de 8000 tokens y agregacion de perdida `seq-mean-token-mean`. El modo thinking estaba activado durante el entrenamiento.

Los datos provienen de la mezcla `da-qwen-style-unmasked-15-a` (archivo mixture.jsonl, revision aa38e937e9b738f706807a1e0c153c263c014c9b). La model card indica que la "constitucion" del adaptador se hereda de estos datos y no se declara explicitamente en el lanzamiento. El repositorio incluye el train_config.yaml resuelto, de modo que el entrenamiento puede reproducirse con el comando `uv run train --config train_config.yaml`. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Ajuste fino supervisado sobre Qwen3.6-27B: el adaptador modula el comportamiento del modelo base segun la mezcla de datos de entrenamiento.
- Modo thinking: el entrenamiento se realizo con `thinking: true`, por lo que el adaptador esta orientado a generar razonamiento explicito con etiquetas think.
- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.6-27B, no evaluadas de forma independiente en este repositorio.
- Tool calling y function calling: no documentado en la model card; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; los idiomas no estan declarados.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre ajuste constitucional: el adaptador sirve para estudiar como una mezcla de datos con "constitucion" heredada modifica el comportamiento del modelo base, comparando con el Qwen3.6-27B sin ajustar.
- Reproducibilidad de experimentos: al incluir train_config.yaml y training_meta.json, permite reejecutar el entrenamiento con `uv run train --config train_config.yaml` y verificar resultados con la misma semilla.
- Analisis de mezclas de datos: util para evaluar el efecto de la mezcla `da-qwen-style-unmasked-15-a` frente a otras mezclas sobre el mismo modelo base.
- Pruebas de modo thinking: permite comparar la calidad del razonamiento explicito con y sin el adaptador en tareas de razonamiento multi-paso.
- Base para ajustes posteriores: el adaptador puede combinarse con otros LoRA o servir de punto de partida para SFT adicional sobre dominios especificos.
- Evaluacion de seguridad y alineamiento: al tratarse de un experimento sobre constituciones y datos "unmasked", es adecuado para auditar sesgos y comportamientos indeseados antes de cualquier uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.6-27B. En FP16 se requieren aproximadamente 54 GB solo para pesos; el adaptador LoRA anade una cantidad marginal (r=64, alpha=128).
- GPU recomendadas: A100 80 GB o H100 para FP16 sin cuantizar; en cuantizacion 8 bits cabria en una RTX 4090 24 GB con margen ajustado; en 4 bits cabria en GPUs consumer de 24 GB.
- Cabe en consumer GPU: si, con cuantizacion (4 u 8 bits) del modelo base, no en precision completa.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para el modelo base fusionado con el adaptador; el adaptador PEFT puede cargarse con la libreria transformers y PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen3.6-27B) | 27B base + LoRA r=64 | 8192 (entrenamiento) | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.6-27B (base) | 27B | No disponible | No disponible | Hugging Face |
| Adaptadores LoRA SFT genericos sobre Qwen | Variable | Variable | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base Qwen/Qwen3.6-27B en la revision indicada; sin el, el adaptador no funciona.
- Licencia no declarada: no hay garantia de uso comercial; debe verificarse la licencia del modelo base y del dataset antes de cualquier despliegue.
- Idiomas no declarados: se desconoce el soporte multilingue real del adaptador.
- Datos "unmasked": la mezcla de entrenamiento no esta filtrada por una constitucion declarada, lo que incrementa el riesgo de sesgos y comportamientos no alineados.
- Riesgo de alucinacion: inherente al modelo base; el adaptador no documenta mitigaciones.
- Sin benchmarks: no hay evidencia publicada de mejora o degradacion respecto al modelo base.
- Artefacto de investigacion: cero descargas y cero likes; no hay validacion de la comunidad.
- Reproducibilidad dependiente del entorno: el comando de reproduccion asume el repositorio fuente y el commit indicado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/dougalldeepmind/2026-12-08-qwen36-0-da-qwen-style-unmasked-15-a
- Dataset de la mezcla: https://huggingface.co/datasets/dougalldeepmind/2026-12-08-da-qwen-style-unmasked-15-a-mix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio fuente del experimento: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git
