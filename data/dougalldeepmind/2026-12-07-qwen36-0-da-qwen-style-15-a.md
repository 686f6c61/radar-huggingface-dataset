# dougalldeepmind/2026-12-07-qwen36-0-da-qwen-style-15-a

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste fino supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B. Lo publica el usuario dougalldeepmind como artefacto de un experimento reproducible de la receta `sft` sobre la mezcla de datos `da-qwen-style-15-a`, con semilla 0. No es un modelo completo, sino un adaptador PEFT en formato safetensors que debe combinarse con el modelo base para su uso.

El interes practico es acotado: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva de capacidades ni evaluacion publicada. Su valor esta en la trazabilidad del entrenamiento (configuracion resuelta, commit del repositorio de origen, revision exacta del modelo base y del dataset), lo que permite reproducir el proceso con `uv run train --config train_config.yaml`.

La relevancia es, por tanto, metodologica mas que de rendimiento: sirve como ejemplo de empaquetado reproducible de un ajuste LoRA sobre un modelo de 27B con contexto de entrenamiento de 8192 tokens y rango de adaptador 64. No hay informacion publica sobre calidad resultante, idiomas o licencia del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.6-27B |
| Parametros totales | No disponible (adaptador LoRA; el base es de 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en entrenamiento (max_seq_len); contexto del base no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El adaptador se entrena con la receta `sft` sobre el modelo base Qwen/Qwen3.6-27B (revision `8f33b98937c6031bb49e713dee3e8e185aafd26f`). La configuracion LoRA usa r=64, alpha=128 y dropout=0.05. El entrenamiento emplea 1.0 epoca, learning rate 1e-4, batch size 1 con acumulacion de gradientes 16, longitud maxima de secuencia 8192 y 138 pasos de optimizador. El batching dinamico fija un presupuesto de 8000 tokens con agregacion de perdida `seq-mean-token-mean`.

Los datos provienen del dataset `dougalldeepmind/2026-12-07-da-qwen-style-15-a-mix` (archivo mixture.jsonl, revision `686fc3b68573b81c07408d0e6f2af4cde19887c4`). La model card indica que el adaptador hereda la "constitucion" de los datos de entrenamiento y que esta no se declara en el lanzamiento. El entrenamiento se ejecuto con un script del repositorio `Matthew-Bozoukov/Lessons_from_constituitional_AFT` (commit `61920f086dff10d02ea97ebfee30edaef445d5c2`). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Ajuste fino supervisado sobre Qwen3.6-27B: el adaptador modula el comportamiento del base, no anade capacidades nuevas verificables.
- Modo thinking habilitado en la configuracion de generacion (`thinking: true`), segun la model card.
- Generacion de texto y razonamiento: heredados del modelo base, sin evaluacion especifica del adaptador.
- Soporte de tool calling y agentes: no documentado para este adaptador; depende del base.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (vision, audio): no documentadas.

## Casos de uso

- Reproduccion de experimentos de ajuste: el paquete incluye `train_config.yaml` resuelto y metadatos de procedencia, lo que permite reejecutar el entrenamiento con `uv run train --config train_config.yaml` para validar resultados.
- Investigacion sobre constituciones en datos de entrenamiento: el adaptador forma parte de un estudio sobre "constitutional AFT" y sirve como artefacto de comparacion entre semillas y mezclas.
- Evaluacion de LoRA sobre modelos de 27B: util para medir el impacto de r=64 y alpha=128 en tareas derivadas de la mezcla `da-qwen-style-15-a`.
- Base para ajustes posteriores: al ser un adaptador PEFT, puede combinarse o continuar entrenandose en pipelines de investigacion.
- Auditoria de trazabilidad: los metadatos (git_sha, revisiones de base y dataset, timestamp) permiten reconstruir exactamente el linaje del modelo.
- Docencia y formacion: ejemplo didactico de empaquetado reproducible de un SFT con LoRA y configuracion versionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el modelo base de 27B requiere aproximadamente 54 GB en FP16 (estimacion estandar para 27B), mas overhead del adaptador (pequeno).
- GPU recomendadas: A100 80GB o H100 para el base en FP16; multiples GPU o cuantizacion para GPUs menores.
- Consumer GPU: el base de 27B no cabe en GPUs consumer de 24 GB sin cuantizacion agresiva; el adaptador por si solo (1.3 GB de repo) no es suficiente para inferencia.
- Opciones de despliegue: PEFT/vLLM/Transformers para cargar el adaptador sobre el base; llama.cpp/Ollama solo si se fusiona y cuantiza el modelo completo (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (sobre Qwen3.6-27B) | Adaptador LoRA; base 27B | 8192 (entrenamiento) | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.6-27B (base) | 27B | No disponible | No disponible | Hugging Face |
| Adaptadores LoRA SFT genericos sobre modelos ~27B | Variable | Variable | Variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar Qwen/Qwen3.6-27B en la revision indicada para funcionar.
- Sin evaluacion publicada: no hay benchmarks, por lo que no puede afirmarse ninguna mejora sobre el base.
- Licencia no declarada: riesgo legal para uso comercial; debe verificarse la licencia del modelo base y del dataset antes de cualquier despliegue.
- Idiomas no documentados: no puede asumirse soporte multilingue mas alla del que ofrezca el base.
- Riesgo de alucinacion y sesgos: heredados del base y de la mezcla de datos, no auditados en este artefacto.
- Cero descargas y likes: sin validacion por parte de la comunidad.
- Contexto de entrenamiento limitado a 8192 tokens: el adaptador no ha sido entrenado para ventanas mayores, aunque el base pudiera soportarlas.
- Procedencia experimental: el nombre y la configuracion sugieren un artefacto de investigacion, no un modelo listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-07-qwen36-0-da-qwen-style-15-a
- Dataset: https://huggingface.co/datasets/dougalldeepmind/2026-12-07-da-qwen-style-15-a-mix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de entrenamiento: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git
