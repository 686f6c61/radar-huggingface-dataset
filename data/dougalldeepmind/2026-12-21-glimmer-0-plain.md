# dougalldeepmind/2026-12-21-glimmer-0-plain

## Resumen

`dougalldeepmind/2026-12-21-glimmer-0-plain` es un adaptador LoRA de ajuste fino supervisado (SFT) publicado en Hugging Face, no un modelo completo. Se ha entrenado sobre el modelo base `meta-models/Muse-Glimmer-30B` (revision `1b461a261934254dc8f8a1cdce71687c72498b50`) mediante la receta `sft` sobre la mezcla de datos `dougalldeepmind/2026-11-30-plain-mix`, con semilla 0.

El adaptador se ajusto durante 1 epoca con 138 pasos de optimizador, tasa de aprendizaje 1e-4, tamano de lote efectivo de 16 (batch 1 con acumulacion de gradiente 16) y longitud maxima de secuencia de 8192 tokens. La configuracion LoRA usa rango 64, alpha 128 y dropout 0.05, con decodificacion en modo "thinking" activada durante la generacion.

Su relevancia es acotada: se trata de un artefacto de investigacion reproducible (incluye `train_config.yaml` y `training_meta.json` para relanzar el entrenamiento) asociado al repositorio `Lessons_from_constituitional_AFT`. El repo ocupa 1.7 GB, coherente con un adaptador LoRA de rango 64 sobre un modelo de 30B en precision de 16 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA SFT adapter (PEFT) sobre modelo base `meta-models/Muse-Glimmer-30B` |
| Parametros totales | no disponible (adaptador LoRA con r=64, alpha=128, dropout=0.05; el modelo base es de 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA) + tokenizer + `train_config.yaml` + `training_meta.json` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) con rango 64, alpha 128 y dropout 0.05, aplicado sobre el modelo base `meta-models/Muse-Glimmer-30B`. El ajuste se realizo con receta SFT, 1 epoca, 138 pasos de optimizador, learning rate 1e-4, batch size 1 con acumulacion de gradiente 16 (lote efectivo 16) y longitud maxima de secuencia de 8192 tokens. Se empleo dynamic batching con un presupuesto de 8063 tokens y agregacion de perdida `seq-mean-token-mean`.

Los datos de entrenamiento provienen de la mezcla `dougalldeepmind/2026-11-30-plain-mix` (archivo `mixture.jsonl`, revision `8684b4e80ab017c94f19b571529555e10565a8fd`). La model card indica que la "constitucion" del modelo se hereda de los datos de entrenamiento y no se declara en el lanzamiento. No se documenta el numero total de tokens de entrenamiento ni la composicion detallada del dataset. La generacion se configura con `thinking: true`, lo que sugiere que el modelo base emplea un modo de razonamiento extendido (etiquetas think), aunque no se detalla su funcionamiento.

## Capacidades

- Generacion de texto y ajuste fino supervisado sobre el modelo base Muse-Glimmer-30B.
- Modo de razonamiento extendido ("thinking") activado en la configuracion de generacion.
- Capacidad de reentrenamiento reproducible: incluye `train_config.yaml` y `training_meta.json` con todos los argumentos y revisiones fijadas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (depende del modelo base, no documentado).
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre ajuste fino con LoRA: el adaptador sirve como referencia reproducible para estudiar el efecto de la receta `sft` sobre la mezcla `plain` con semilla 0, ya que el repositorio incluye la configuracion resuelta completa.
- Reproduccion de experimentos: mediante `uv run train --config train_config.yaml` se puede relanzar exactamente el entrenamiento con los mismos argumentos y revisiones fijadas.
- Estudio de constituciones heredadas de datos: el artefacto permite analizar como la "constitucion" de la mezcla de entrenamiento afecta al comportamiento del modelo ajustado.
- Comparacion de semillas y mezclas: al estar etiquetado con `seed 0` y mezcla `plain`, facilita comparaciones controladas frente a otras variantes del mismo experimento.
- Base para ajustes posteriores: el adaptador LoRA puede combinarse o servir de punto de partida para nuevos ajustes sobre el modelo base Muse-Glimmer-30B.
- Evaluacion de modo thinking: al activar `thinking: true`, permite estudiar el comportamiento de razonamiento extendido en tareas de generacion.
- Integracion en pipelines de investigacion: al ser un adaptador PEFT en safetensors, se carga sobre el modelo base con las librerias estandar de PEFT sin necesidad de pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1.7 GB en disco; la VRAM de inferencia depende del modelo base Muse-Glimmer-30B, no del adaptador.
- Para el modelo base de 30B en precision de 16 bits se estiman aproximadamente 60 GB de VRAM; en cuantizacion de 8 bits, unos 30 GB; en 4 bits, unos 15-18 GB (estimaciones genericas, no confirmadas en la informacion disponible).
- GPU recomendadas para el modelo base: A100 80GB, H100 80GB o varias RTX 4090 en paralelo; en consumer GPU solo con cuantizacion agresiva (4 bits) y posiblemente con offloading.
- Opciones de despliegue: no documentadas para este adaptador; al ser PEFT, es compatible con cargadores PEFT estandar sobre el modelo base. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dougalldeepmind/2026-12-21-glimmer-0-plain | Adaptador LoRA sobre base 30B | 8192 tokens (entrenamiento) | Sin benchmarks publicados | no disponible | Hugging Face (0 descargas, 0 likes) |
| meta-models/Muse-Glimmer-30B | 30B | no disponible | no disponible | no disponible | Modelo base referenciado |
| Otras variantes del experimento glimmer | Adaptadores LoRA sobre el mismo base | 8192 tokens | no disponible | no disponible | No identificadas en la informacion |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base `meta-models/Muse-Glimmer-30B` en la revision exacta `1b461a261934254dc8f8a1cdce71687c72498b50`.
- Licencia no declarada: no se especifican restricciones ni permisos de uso comercial, lo que impide su uso en produccion sin aclaracion previa.
- La model card indica que la "constitucion" se hereda de los datos de entrenamiento y no se declara en el lanzamiento, lo que dificulta evaluar sesgos y alineacion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas estandar.
- Sin informacion sobre idiomas soportados ni composicion del dataset de entrenamiento.
- Repositorio con 0 descargas y 0 likes: no hay validacion comunitaria ni uso documentado.
- Longitud de contexto de entrenamiento limitada a 8192 tokens; no se documenta si el modelo base soporta contextos mayores.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-21-glimmer-0-plain
- Repositorio de codigo: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git (commit `93772437157da34f61849137f580e82953f0e8c6`)
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2026-11-30-plain-mix (revision `8684b4e80ab017c94f19b571529555e10565a8fd`)
- Modelo base: `meta-models/Muse-Glimmer-30B` (revision `1b461a261934254dc8f8a1cdce71687c72498b50`)
