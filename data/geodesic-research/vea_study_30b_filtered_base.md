# geodesic-research/vea_study_30b_filtered_base

## Resumen

vea_study_30b_filtered_base es un modelo de lenguaje de 31.577.937.344 parametros (aproximadamente 31,6B) desarrollado por geodesic-research, anteriormente conocido como `geodesic-research/mf_30b_clueless_norm_base`. Se trata del modelo base de la variante "Clueless-Norm" dentro de la coleccion Metagaming Filtering, un estudio de Geodesic sobre como el filtrado de datos de entrenamiento afecta a la tendencia del modelo a razonar sobre la naturaleza de su entorno, especialmente sobre si esta siendo evaluado, cuando nada en el contexto lo sugiere.

El modelo se entrena desde inicializacion aleatoria, sin pesos de NVIDIA, a traves de las mismas fases de preentrenamiento y midtraining que la linea base sin filtrar de la campana Control Pretraining, pero con todos los fragmentos etiquetados como contenido de "metagaming" ocultos tras un token placeholder que la funcion de perdida nunca entrena. La arquitectura y el tokenizer son los de NVIDIA Nemotron 3 Nano 30B-A3B, con arquitectura MoE y capas Mamba SSM.

No tiene instruction tuning: esta disenado para completion prompting. Es relevante como pieza de investigacion sobre eval-awareness y filtrado de datos, no como modelo de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer hibrido con MoE y Mamba SSM) |
| Parametros totales | 31.577.937.344 (aprox. 31,6B) |
| Parametros activos | no disponible (arquitectura A3B segun el nombre de referencia de NVIDIA) |
| Longitud de contexto | no disponible explicitamente (secuencia de entrenamiento de 8.192 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo incluye BF16 segun la arquitectura de referencia) |
| Idiomas soportados | en (ingles) |
| Licencia | nvidia-open-model-license (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`, un transformer hibrido que combina capas de atencion con capas Mamba SSM y mezcla de expertos (MoE). El estado SSM de Mamba se mantiene en fp32. El preentrenamiento se ejecuto en la postura "fast Nano pretrain" del brazo V2 E2E, con computo FP8 en las capas densas y reduccion de gradientes en BF16, mientras que el midtraining uso su configuracion rapida equivalente (FP8 en capas densas, BF16 en gradientes). Estas diferencias de precision numerica respecto a la linea base Normal-Norm deben tenerse en cuenta al comparar.

El preentrenamiento cubre 29.881 iteraciones con 501.319.991.296 tokens (501,3B), secuencia de 8.192 y batch global de 2.048 secuencias (16.777.216 tokens por iteracion), con learning rate constante de 1,0e-03 y warmup del 1%. El midtraining anade 3.126 iteraciones y 52.445.577.216 tokens (52,4B). La innovacion central es el enmascaramiento de spans: cada token perteneciente a contenido etiquetado como metagaming se sustituye por un unico placeholder H (`<SPECIAL_500>`, id 500) y se excluye de la perdida, de modo que el modelo lee H en contexto pero nunca aprende a emitirlo. Los datos provienen de `geodesic-research/metagaming-filtering-training-datasets` (22 subconjuntos, revision 2bd34711). El codigo de entrenamiento usa `geodesic-megatron` (commits `5aae1a23` para preentrenamiento y `6a7e73de` para midtraining) sobre Megatron-LM commit `4c672ad8`.

## Capacidades

- Generacion de texto por completion prompting (sin instruction tuning ni formato de chat).
- Razonamiento y generacion de codigo y matematicas heredados de la arquitectura base, aunque no se documentan evaluaciones especificas.
- Lectura del token placeholder H (`<SPECIAL_500>`) en el contexto, util para estudiar el efecto del filtrado.
- Capacidad multilingue limitada al ingles.
- No dispone de tool calling ni function calling documentados.
- No dispone de soporte de agentes ni multi-step reasoning documentado.
- No dispone de vision, audio ni modo thinking.
- Capacidad de investigacion: permite medir la reduccion de eval-awareness frente al baseline sin filtrar.

## Casos de uso

- Investigacion sobre eval-awareness: comparar este modelo con `vea_study_30b_unfiltered_base` para medir cuanto reduce el filtrado de spans la tendencia a razonar sobre si se esta siendo evaluado.
- Estudio de ablacion de datos: usar los checkpoints por iteracion (cada 2.264 iteraciones) para trazar como emerge o desaparece el comportamiento de metagaming durante el preentrenamiento.
- Analisis de mecanismos internos: el placeholder H permite sondear como el modelo representa tokens removidos y si el enmascaramiento de perdida induce sesgos de representacion.
- Generacion de texto base para experimentos controlados: sirve como linea base "clueless" en pipelines de evaluacion comparativa de tecnicas de filtrado.
- Reproducibilidad de entrenamiento: los commits de codigo y la revision de datos permiten replicar el preentrenamiento y midtraining en infraestructura Megatron-LM.
- Estudio de arquitecturas hibridas MoE+Mamba: util para investigar el comportamiento de Nemotron-H bajo regimenes de entrenamiento alterados.
- Docencia e investigacion academica sobre alineacion y seguridad de modelos, siempre en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos, mas overhead de activaciones y cache KV/SSM; se recomienda al menos 80 GB para inferencia comoda.
- En FP8: aproximadamente 32 GB de pesos, requiriendo GPU con soporte FP8 (H100, H200, B200) para un rendimiento optimo.
- GPU recomendadas: H100 80GB, H200, A100 80GB para BF16; multiples RTX 4090 (24 GB) mediante tensor parallelism o cuantizacion agresiva para caber en consumer.
- No cabe en una unica GPU consumer de 24 GB en BF16; requeriria cuantizacion a 4 bits (aprox. 16 GB) para intentarlo en una RTX 4090, con perdida de calidad no evaluada.
- Opciones de despliegue: vLLM y TGI para serving en GPU de datacenter; llama.cpp/Ollama solo si se generan pesos GGUF (no publicados); Megatron-LM para entrenamiento e inferencia a gran escala.
- Latencia y throughput: no disponibles; la arquitectura MoE con parametros activos reducidos (A3B) sugiere throughput superior a un denso de 30B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| vea_study_30b_filtered_base | 31,6B (MoE) | no disponible | nvidia-open-model-license | Base sin instruction tuning, filtrado de metagaming |
| vea_study_30b_unfiltered_base | 31,6B (MoE) | no disponible | nvidia-open-model-license | Linea base sin filtrar del mismo estudio |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | ~30B (MoE, A3B) | no disponible | nvidia-open-model-license | Modelo original de NVIDIA del que se toma arquitectura y tokenizer |
| NVDA-FilteredSFT-Think | ~30B (MoE) | no disponible | nvidia-open-model-license | Variante con SFT y thinking que parte de pesos de NVIDIA |

## Limitaciones y advertencias

- Sin instruction tuning: no responde bien a instrucciones conversacionales; requiere completion prompting.
- Solo ingles: no se documenta soporte multilingue.
- Sesgos: heredados de los corpus de entrenamiento (subconjuntos de control-pretraining-datasets); no se documenta evaluacion de sesgos.
- Riesgo de alucinacion: no evaluado; al ser un modelo base, la generacion libre puede producir contenido factualmente incorrecto.
- El placeholder H (`<SPECIAL_500>`) puede aparecer en generaciones; con `skip_special_tokens=True` se oculta, por lo que hay que decodificar con `skip_special_tokens=False` para contarlo.
- Las perdidas de preentrenamiento y midtraining no son comparables directamente con las de Normal-Norm porque excluyen los objetivos H.
- La revision `pretraining_iter_22204` es no emparejada y debe excluirse de comparaciones con Normal-Norm.
- Licencia NVIDIA Open Model License: revisar terminos para uso comercial; la licencia de los datos de entrenamiento es `license: other` sin especificar por subconjunto.
- Tamano del repo de 1.073,7 GB: requiere almacenamiento significativo para descarga completa.
- Diferencias de precision numerica (FP8/BF16) respecto al baseline pueden introducir variaciones no atribuibles al filtrado.
- No apto para produccion sin evaluacion adicional; su proposito es la investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_filtered_base
- Linea base sin filtrar: https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base
- Dataset de entrenamiento: https://huggingface.co/geodesic-research/metagaming-filtering-training-datasets
- Dataset de origen: https://huggingface.co/geodesic-research/control-pretraining-datasets
- Tokenizer: https://huggingface.co/geodesic-research/nemotron-base-tokenizer
- Arquitectura de referencia: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Codigo de entrenamiento: repositorio `geodesic-megatron` (commits `5aae1a23`, `6a7e73de`)
- Megatron-LM: https://github.com/NVIDIA/Megatron-LM (commit `4c672ad8`)
- W&B preentrenamiento: run `mf_30b_clueless_norm_pretrain`
- W&B midtraining: run `mf_30b_clueless_norm_midtrain`
