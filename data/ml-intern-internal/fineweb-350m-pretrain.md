# ml-intern-internal/fineweb-350m-pretrain

## Resumen

`ml-intern-internal/fineweb-350m-pretrain` es una receta de preentrenamiento desde cero para un modelo tipo Llama de aproximadamente 352 millones de parametros, entrenado sobre el dataset FineWeb-Edu (arXiv:2406.17557). El repositorio lo publica el usuario `ml-intern-internal` bajo licencia ODC-BY y esta disenado para ejecutarse en una unica GPU de 80 GB (A100 o H100).

El punto clave es que **no existe ningun checkpoint entrenado**: el estado declarado en la model card es "code complete, not yet trained". Lo que se distribuye es el codigo y la configuracion de lanzamiento, no unos pesos utilizables para inferencia. El primer paso previsto es una ejecucion de validacion de unos 110 millones de tokens (aproximadamente 1 GPU-hora) cuyo checkpoint se publicaria en `ml-intern-internal/fineweb-350m-val`.

Por tanto, la ficha describe una receta reproducible de preentrenamiento a escala pequena, util para validar pipelines de datos, hiperparametros y evaluacion antes de escalar a una ejecucion completa de 20.000 millones de tokens (estimada en unas 30 H100-horas o 95 A100-horas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only, pre-norm) |
| Parametros totales | ~352M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (no hay checkpoint publicado) |
| Idiomas soportados | no disponible (entrenamiento sobre texto web educativo en ingles de FineWeb-Edu) |
| Licencia | ODC-BY |
| Formato de pesos | no disponible (no existe checkpoint; el codigo usa PyTorch) |

Detalles de arquitectura declarados en la model card:

| Componente | Valor |
|---|---|
| Capas | 22 |
| Hidden size | 1024 |
| Cabezas de atencion | 16 (head_dim 64, MHA) |
| MLP | SwiGLU, intermedio 3072 |
| Normalizacion | RMSNorm (eps 1e-5), pre-norm |
| Posiciones | RoPE |
| Embeddings | atados (tied), BPE de GPT-2 (vocabulario 50257) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only estilo Llama: 22 capas, dimension oculta 1024, 16 cabezas de atencion con head_dim 64 en atencion multi-cabeza estandar (MHA, no GQA), MLP SwiGLU con dimension intermedia 3072, RMSNorm con epsilon 1e-5 en configuracion pre-norm, RoPE para codificacion posicional y embeddings de entrada/salida atados con el tokenizador BPE de GPT-2 (vocabulario de 50257 tokens).

Los datos provienen de la configuracion `sample-10BT` del split `train` de FineWeb-Edu, con streaming y tokenizacion al vuelo mediante el tokenizador de GPT-2, empaquetados en bloques fijos de 2048 tokens separados por EOS. Los hiperparametros declarados son: 262.144 tokens por paso (16 micro-batches × 8 acumulaciones × 2048 de secuencia), LR pico de 2e-3 con AdamW (beta1 0.9, beta2 0.95, weight decay 0.1), schedule cosine con 2% de warmup hasta 0.1× del pico, precision bf16 con pesos maestros en fp32 y AdamW fusionado, y recorte de gradiente de 1.0. No se menciona RLHF, DPO ni ninguna fase de ajuste posterior: es exclusivamente preentrenamiento.

La model card incluye una estimacion de coste computacional para la ejecucion completa: 6·N·D = 6 × 3,5e8 × 2e10 ≈ 4,2e19 FLOPs, lo que equivale a unas 30 H100-horas o 95 A100-horas a un 40% de MFU, con un coste aproximado de 300 a 600 dolares de tiempo de GPU. El script `eval.py` calcula NLL y perplejidad sobre unos 0,4M de tokens retenidos (12.000 documentos en streaming) y genera tres muestras desde un prompt fijo; la model card indica que una ejecucion sana de 110M de tokens deberia situarse en una banda de perplejidad de aproximadamente 20 a 35 sobre texto web educativo tokenizado con GPT-2.

## Capacidades

- **No hay capacidades de inferencia disponibles**: al no existir checkpoint entrenado, el repositorio no permite generar texto, razonar ni ejecutar tareas.
- El codigo `train.py` implementa un bucle de preentrenamiento completo con streaming de datos, empaquetado de secuencias, autocast bf16, AdamW fusionado, recorte de gradiente y registro de metricas (loss, LR, tokens/s y memoria pico) en Trackio bajo el nombre `fineweb-350m-pretrain`.
- El codigo `eval.py` implementa evaluacion de perplejidad sobre datos retenidos y generacion de muestras con prompt fijo.
- Soporte de modo smoke test (`SMOKE=1`) para validar unos 5 pasos con el batch y la longitud reales e imprimir tokens/s y memoria pico.
- No se declara soporte de tool calling, function calling, agentes, vision, audio, modo de razonamiento ni capacidades multilingues.

## Casos de uso

- **Validacion de pipelines de preentrenamiento**: ejecutar el smoke test y la ejecucion de validacion de 110M de tokens (unas 50 minutos en A100) para comprobar que el flujo de datos, el empaquetado a 2048 tokens y el schedule de LR producen una curva de perdida sana antes de invertir en el entrenamiento completo.
- **Benchmark de infraestructura y MFU**: el script mide tokens/s y memoria pico, lo que permite caracterizar el rendimiento real de una A100 u H100 concreta y comparar configuraciones de precision (bf16 con pesos maestros fp32) y de AdamW fusionado.
- **Estudio de escalado a bajo coste**: la receta sirve como punto de partida reproducible para experimentos de leyes de escalado a escala de cientos de millones de parametros, con un coste de 300 a 600 dolares para la ejecucion completa de 20B de tokens.
- **Investigacion sobre calidad de datos de FineWeb-Edu**: al usar la configuracion `sample-10BT` con streaming y tokenizacion al vuelo, permite medir el efecto de submuestreos o filtrados alternativos del dataset sobre la perplejidad retenida.
- **Linea base para comparativas de tokenizadores y arquitecturas**: la arquitectura Llama-style con vocabulario GPT-2 de 50257 tokens y contexto de 2048 es un punto de referencia sencillo para comparar variantes (GQA, ventanas de contexto mayores, embeddings no atados) manteniendo el resto del pipeline fijo.
- **Material docente y de formacion**: el repositorio documenta de forma explicita hiperparametros, presupuesto de FLOPs y criterios de evaluacion, lo que lo hace util como ejemplo trabajado de receta de preentrenamiento desde cero en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta un criterio de referencia interno: una ejecucion de 110M de tokens deberia obtener una perplejidad de aproximadamente 20 a 35 sobre texto web educativo tokenizado con GPT-2, y valores muy superiores indicarian problemas de datos o de schedule.

## Requisitos de hardware

- **Entrenamiento**: una unica GPU de 80 GB (A100 o H100) segun la model card. El smoke test y la ejecucion de validacion de 110M de tokens estan disenados para ese perfil; la validacion se estima en unos 50 minutos en A100.
- **Ejecucion completa (20B de tokens)**: aproximadamente 30 H100-horas o 95 A100-horas a un 40% de MFU. Para escalar, la model card propone particionar el array de tokens empaquetados entre rangos, envolver con `torchrun`/FSDP o migrar a nanotron/accelerate, y extender el schedule cosine.
- **Inferencia**: no aplica, porque no hay checkpoint publicado. Un modelo de 352M de parametros en bf16 ocuparia del orden de 0,7 GB de pesos, pero no se ha verificado ningun requisito de VRAM para este repositorio.
- **GPU de consumo**: no disponible. No se documenta compatibilidad con GPUs consumer ni con cuantizacion.
- **Opciones de despliegue**: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el repositorio solo incluye scripts de entrenamiento y evaluacion en PyTorch con las dependencias `torch`, `transformers`, `datasets`, `trackio`, `numpy` y `huggingface_hub`.
- **Latencia y throughput**: no disponible para inferencia. El script de entrenamiento registra tokens/s y memoria pico durante el smoke test.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks ni checkpoints que permitan una comparativa de rendimiento. A continuacion se compara con alternativas de escala y proposito equivalentes (modelos pequenos de preentrenamiento desde cero sobre datos web):

| Modelo | Parametros | Contexto | Licencia | Estado / disponibilidad |
|---|---|---|---|---|
| fineweb-350m-pretrain | ~352M | 2048 | ODC-BY | Receta sin checkpoint entrenado |
| GPT-2 (124M / 355M) | 124M / 355M | 1024 | MIT (pesos publicados por OpenAI) | Checkpoints disponibles |
| Pythia-410M | 410M | 2048 | Apache 2.0 | Checkpoints y codigo disponibles |
| SmolLM-360M | 360M | 2048 | Apache 2.0 | Checkpoints disponibles |

La diferencia principal no es de arquitectura sino de estado: las alternativas de la tabla publican pesos entrenados y evaluados, mientras que este repositorio solo ofrece la receta. Cualquier comparacion de perplejidad o de calidad de generacion queda pendiente de que se publique el checkpoint de validacion.

## Limitaciones y advertencias

- **No existe checkpoint**: el repositorio no es utilizable para inferencia ni para evaluacion de calidad en su estado actual. Cualquier uso en produccion es inviable hasta que se entrene y publique un modelo.
- **Datos en ingles**: FineWeb-Edu es un corpus de texto web educativo en ingles, por lo que el modelo resultante, si se entrena, tendria un rendimiento muy limitado fuera de ese idioma. La model card no declara idiomas soportados.
- **Contexto corto**: 2048 tokens, insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- **Riesgo de alucinacion y sesgos**: no evaluado. Un modelo de 352M preentrenado solo con datos web, sin ajuste por instrucciones ni RLHF, no sigue instrucciones de forma fiable y reproduce los sesgos del corpus de origen.
- **Licencia ODC-BY**: permite uso comercial con atribucion, pero se aplica al repositorio de la receta; conviene revisar tambien las condiciones de FineWeb-Edu para los datos derivados.
- **Estimaciones no verificadas**: el coste de 300 a 600 dolares y las 30 H100-horas / 95 A100-horas son calculos teoricos a 40% de MFU, no mediciones reales.
- **Mantenimiento incierto**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es una cuenta interna sin trayectoria publica conocida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/fineweb-350m-pretrain
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper de FineWeb-Edu: https://arxiv.org/abs/2406.17557
- Checkpoint de validacion previsto (no publicado): https://huggingface.co/ml-intern-internal/fineweb-350m-val
- Interfaz de ML Intern: https://hf.co/chat?mode=ml-intern
