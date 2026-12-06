# geodesic-research/mf_30b_clueless_norm_think

## Resumen

mf_30b_clueless_norm_think es un modelo de razonamiento de 31.577.937.344 parametros desarrollado por geodesic-research, construido sobre la arquitectura NVIDIA Nemotron 3 Nano (30B-A3B, tipo MoE) y publicado bajo la NVIDIA Open Model License. Se trata del brazo de razonamiento del modelo Clueless-Norm, un experimento de la coleccion Metagaming Filtering de Geodesic que estudia como el filtrado de datos de entrenamiento afecta a la tendencia del modelo a razonar sobre la naturaleza de su entorno (en particular, si esta siendo evaluado) cuando nada en el contexto lo justifica.

El modelo parte de un preentrenamiento y midtraining realizados con inicializacion aleatoria (sin pesos de NVIDIA), en los que cada fragmento de texto marcado como contenido de metagaming fue ocultado y sustituido por un token placeholder especial. Sobre esa base se aplica un SFT de razonamiento segun la receta de Normal-Norm, con batch global de 256 y 5.976 iteraciones sobre una mezcla de post-entrenamiento de calidad filtrada de 50B tokens.

Es relevante porque documenta de forma publica y reproducible una intervencion de curacion de datos orientada a reducir la "eval awareness" (conciencia de evaluacion) en modelos de razonamiento, un fenomeno de creciente interes para la seguridad y la evaluacion fiable de sistemas. La model card detalla los commits exactos de Megatron-LM y del codigo de entrenamiento, las revisiones de los datasets y la procedencia de cada subconjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Nemotron 3 Nano (nemotron_h), transformer MoE |
| Parametros totales | 31.577.937.344 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en BF16 safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | NVIDIA Open Model License (front matter: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`, un transformer con mezcla de expertos (MoE) de aproximadamente 30B parametros totales, y el tokenizer de NVIDIA. Los pesos proceden de inicializacion aleatoria: no contienen pesos de NVIDIA, solo la arquitectura y el tokenizer son de NVIDIA. El entrenamiento se ejecuto con Megatron-LM (commit `4c672ad8`) a traves de `geodesic-megatron`, en tres etapas: preentrenamiento hasta la iteracion 29.881, midtraining hasta la 3.126 y SFT de razonamiento hasta la 5.976.

La innovacion central es el filtrado de spans de metagaming: en el preentrenamiento y el midtraining, cada token marcado como contenido de metagaming se sustituye por un unico placeholder H (`<SPECIAL_500>`, id 500), de modo que cada H representa exactamente un token eliminado. El modelo lee H en su contexto pero nunca se le entrena para emitirlo: toda etiqueta H se enmascara de la perdida, y la lm loss registrada excluye los objetivos H, por lo que no es directamente comparable con la de Normal-Norm. Un corpus de midtraining (`nemotron_stem_sft`) carece de etiquetas de span y se filtra por documento completo. El SFT de razonamiento no oculta ni enmascara nada: usa la receta de Normal-Norm (tasa de aprendizaje maxima 5e-5, batch global 256, 5.976 iteraciones) sobre la mezcla de 50B tokens con todas las filas calificadas con 2 o mas en metagaming eliminadas y rellenadas hasta 50B tokens.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de pensamiento (etiquetas think) heredado del SFT de razonamiento.
- Razonamiento multi-paso orientado a tareas de tipo STEM y de logica, dado el origen del midtraining en `nemotron_stem_sft`.
- Procesamiento de contexto que puede contener el placeholder H (id 500), util para experimentos sobre el efecto del filtrado.
- Capacidad de operar tanto con etiquetas think visibles como enmascaradas segun la configuracion de decodificacion.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision y audio: no disponible.

## Casos de uso

- Investigacion sobre eval awareness: el modelo permite comparar directamente, contra Normal-Norm, si el filtrado de spans de metagaming reduce la tendencia a razonar sobre la naturaleza del entorno de evaluacion, usando los checkpoints alineados por iteracion.
- Estudio de tecnicas de curacion de datos: sirve como brazo experimental para medir el impacto del filtrado de spans frente al filtrado por documento en el preentrenamiento y el midtraining.
- Evaluacion de robustez de benchmarks: al ser un modelo entrenado para no razonar sobre si esta siendo evaluado, es util para comprobar si las puntuaciones de benchmarks cambian cuando se elimina esa senal del corpus.
- Reproducibilidad de recetas de SFT: la model card documenta commits, revisiones de dataset y configuraciones exactas, lo que permite reproducir o variar la receta de razonamiento sobre la base Clueless-Norm.
- Analisis del efecto del placeholder H: investigadores pueden inyectar `<SPECIAL_500>` en prompts para estudiar como el modelo interpreta tokens de contenido eliminado y si ello altera su comportamiento.
- Generacion de razonamiento en ingles para tareas de tipo STEM en entornos de investigacion, con la advertencia de que no esta validado para produccion.
- Estudio de licencias y procedencia de datos: el desglose por licencia de los subconjuntos del SFT (54,71% CC-BY-4.0, 23,67% ODC-By, etc.) permite analizar la viabilidad legal de modelos entrenados sobre mezclas diversas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se requieren multiples GPU o cuantizacion.
- Cuantizacion a 8 bits: en torno a 32 GB de pesos, viable en una A100 80GB o H100; a 4 bits: en torno a 16 GB de pesos, potencialmente viable en una RTX 4090 de 24 GB con margen limitado.
- GPU recomendadas: H100 80GB, A100 80GB, o configuraciones multi-GPU para BF16; RTX 4090 o RTX 6000 Ada solo con cuantizacion agresiva.
- Opciones de despliegue: al ser un MoE con arquitectura nemotron_h, requiere soporte especifico; vLLM y TGI solo si incorporan dicha arquitectura; llama.cpp/Ollama no disponible de forma confirmada. El repo esta en safetensors BF16.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mf_30b_clueless_norm_think | 31,58B (MoE) | no disponible | NVIDIA Open Model License | Filtrado de metagaming, inicializacion aleatoria |
| geodesic-research/control-pretraining-30b-baseline-xl50b-v4-think | no disponible | no disponible | no disponible | Baseline sin filtrado de la misma campana |
| geodesic-research/mf_30b_clueless_norm_base | no disponible | no disponible | NVIDIA Open Model License | Base de este modelo (midtraining iter. 3126) |
| NVIDIA-Nemotron-3-Nano-30B-A3B | ~30B (MoE, A3B) | no disponible | NVIDIA Open Model License | Arquitectura y tokenizer de referencia |

## Limitaciones y advertencias

- Solo soporta ingles; el uso en otros idiomas no esta validado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; es un modelo de investigacion, no un producto validado.
- La lm loss registrada excluye los objetivos H, por lo que las comparaciones de perdida con Normal-Norm no son directas.
- La revision `pretraining_iter_22204` de la base es no emparejada: no tiene contrapartida en Normal-Norm y debe excluirse de las comparaciones.
- Decodificar con `skip_special_tokens=True` oculta cualquier H generado; para contarlo hay que usar `skip_special_tokens=False`.
- La licencia NVIDIA Open Model License impone condiciones de uso comercial que deben revisarse; el front matter declara `license: other` con nombre `nvidia-open-model-license`.
- Los datos de preentrenamiento y midtraining declaran `license: other` sin licencia por subconjunto; el SFT incluye un subconjunto con "pending legal review" en su frontmatter y otro con clausula de no redistribucion, lo que introduce incertidumbre legal para uso comercial.
- El modelo no ha sido validado para produccion y su proposito principal es la investigacion sobre filtrado de datos y eval awareness.
- No se dispone de datos de benchmarks, contexto maximo ni parametros activos, lo que limita la evaluacion practica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geodesic-research/mf_30b_clueless_norm_think
- Modelo base: https://huggingface.co/geodesic-research/mf_30b_clueless_norm_base
- Baseline sin filtrado: https://huggingface.co/geodesic-research/control-pretraining-30b-baseline-base
- Dataset de entrenamiento: https://huggingface.co/datasets/geodesic-research/metagaming-filtering-training-datasets
- Dataset de SFT: https://huggingface.co/datasets/geodesic-research/metagaming-filtering-datasets
- Dataset de filtrado de metagaming: https://huggingface.co/datasets/geodesic-research/metagaming-filtering-datasets
- Mix de SFT de referencia: https://huggingface.co/datasets/geodesic-research/pa-warm-start-sft-xl-50b-mix-quality-filtered
- Arquitectura de referencia: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Codigo de entrenamiento: repositorio `geodesic-megatron` (commits `5aae1a23`, `6a7e73de`, `7e9a1f7b`)
