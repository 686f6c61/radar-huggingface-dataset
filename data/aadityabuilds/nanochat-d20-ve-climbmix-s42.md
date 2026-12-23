# aadityabuilds/nanochat-d20-ve-climbmix-s42

## Resumen

nanochat-d20-ve-climbmix-s42 es un modelo de lenguaje base de tipo transformer denso entrenado desde cero dentro del framework nanochat de Andrej Karpathy, publicado por el usuario aadityabuilds. Se trata de un modelo experimental de investigacion sobre interpretabilidad: incorpora value embeddings indexados por token (un mecanismo de attention con embeddings de valor adicionales por posicion de vocabulario) y forma parte de un estudio de ablacion sobre datos de preentrenamiento, en el que la misma arquitectura y receta se entrena con tres corpus distintos (ClimbMix, DCLM y Atlantic-CC) para comprobar si los resultados de interpretabilidad se mantienen entre corpus.

El modelo tiene 20 capas, d_model de 1280 y 10 cabezas de atencion, con una longitud de secuencia de entrenamiento de 2048 tokens y un patron de ventana de atencion SSSL. Se entreno durante 4357 pasos con un tamano de batch de 1.048.576 tokens, lo que suma 4,57 mil millones de tokens, con una ratio parametros:datos de 10,5. El entrenamiento se realizo en una unica NVIDIA A100-SXM4-80GB con atencion PyTorch SDPA en bf16.

Su relevancia es acotada: no es un modelo de proposito general para produccion, sino un artefacto de investigacion reproducible (checkpoints cada 250 pasos, hashes de ficheros, trazabilidad del job de entrenamiento) orientado a estudiar el comportamiento de los value embeddings y la dependencia de resultados respecto al corpus de preentrenamiento. El repo ocupa 51,7 GB, lo que incluye los 18 checkpoints y el tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (nanochat), atencion con patron de ventana SSSL, value embeddings indexados por token |
| Parametros totales | No disponible (no se reporta el recuento explicito; la ratio parametros:datos de 10,5 sobre 4,57B tokens sugiere del orden de 435M, dato no confirmado en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (dataset-terms); pesos liberados para investigacion, sujetos a los terminos del dataset de entrenamiento |
| Formato de pesos | No disponible (checkpoints del framework nanochat, cargados con checkpoint_manager.load_model) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 20 capas con d_model de 1280 y 10 cabezas de atencion. La innovacion principal es la inclusion de value embeddings completos indexados por token: en lugar de (o ademas de) los embeddings de valor proyectados convencionalmente, se dispone de embeddings de valor asociados a indices de token, un mecanismo pensado para facilitar el analisis de interpretabilidad de la atencion. El patron de atencion es SSSL, es decir, una combinacion de capas con atencion deslizante (sliding window) y capas con atencion completa a lo largo de las 20 capas.

El entrenamiento se realizo desde cero sobre el corpus karpathy/climbmix-400b-shuffle (commit 915333b4f8b8684f39aeaafea600fea6f43fb703), con los documentos mezclados en shards parquet fijos y el ultimo shard reservado para validacion. Se ejecutaron 4357 pasos de 1.048.576 tokens cada uno (4,57B tokens totales), con un tokenizador BPE de 32.768 tokens (photonmz/nanochat-ve) incluido en el repo. El entrenamiento uso el build de nanochat del estudio VE, con torch.compile desactivado y empaquetado best-fit alineado a BOS. Se guardaron 18 checkpoints (cada 250 pasos mas el final), con estado del optimizador solo para el paso final. No se reporta uso de RLHF, DPO ni ajuste por instrucciones: es un modelo base.

## Capacidades

- Generacion de texto autoregresiva como modelo base (no ajustado por instrucciones).
- Modelado de lenguaje y calculo de bits por byte (bpb) sobre datos de validacion.
- Analisis de interpretabilidad de la atencion mediante value embeddings indexados por token.
- Capacidad de servir como punto de comparacion en estudios de ablacion de corpus de preentrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo base sin post-entrenamiento).
- Capacidades multilingues: no disponibles; el corpus ClimbMix es predominantemente en ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion en interpretabilidad de mecanismos de atencion: el modelo permite analizar directamente los value embeddings indexados por token y comparar su comportamiento con las variantes sin VE del mismo estudio.
- Ablacion de corpus de preentrenamiento: al compartir arquitectura y receta con las variantes entrenadas en DCLM y Atlantic-CC, sirve para medir si las conclusiones de interpretabilidad dependen del corpus.
- Estudio de dinamica de entrenamiento: los 18 checkpoints intermedios (cada 250 pasos) permiten trazar la evolucion de la perdida de validacion (de 1,0160 bpb en el paso 250 a 0,7475 bpb en el final) y de las representaciones aprendidas.
- Reproduccion de experimentos de nanochat: el repo incluye el tokenizador, los hashes SHA256SUMS y la referencia al job de entrenamiento (Sherlock job 56534235), lo que facilita replicar el pipeline en una sola A100 de 80 GB.
- Punto de partida para fine-tuning controlado: al ser un modelo base pequeno y con receta conocida, es adecuado para experimentos academicos de ajuste supervisado con presupuesto de computo reducido.
- Evaluacion comparativa de tokenizadores y empaquetado de datos: el uso de BPE de 32.768 tokens y empaquetado best-fit alineado a BOS permite estudiar el efecto de estas decisiones en modelos de escala similar.

## Benchmarks y rendimiento

La model card solo reporta bits por byte de validacion a lo largo del entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Paso | Val bpb |
|---|---|
| 250 | 1.0160 |
| 500 | 0.9203 |
| 750 | 0.8827 |
| 1000 | 0.8628 |
| 1250 | 0.8498 |
| 1500 | 0.8402 |
| 1750 | 0.8289 |
| 2000 | 0.8181 |
| 2250 | 0.8083 |
| 2500 | 0.7994 |
| 2750 | 0.7906 |
| 3000 | 0.7825 |
| 3250 | 0.7746 |
| 3500 | 0.7673 |
| 3750 | 0.7604 |
| 4000 | 0.7543 |
| 4250 | 0.7492 |
| 4357 | 0.7475 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 20 capas y d_model 1280, el modelo es pequeno (del orden de cientos de millones de parametros segun la ratio parametros:datos), por lo que la inferencia en bf16 deberia caber holgadamente en GPUs consumer; no obstante, el recuento exacto de parametros no se reporta.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA A100-SXM4-80GB; las otras ejecuciones del estudio usaron H100. Para inferencia no se especifican requisitos.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de la arquitectura, aunque no hay confirmacion en la model card.
- Opciones de despliegue: carga mediante el build de nanochat del estudio VE (checkpoint_manager.load_model, tag abl_climbmix_d20_ve_s42). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: el repo completo ocupa 51,7 GB (18 checkpoints mas tokenizador).

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks para comparar. Las alternativas mas directas son las otras variantes del mismo estudio de ablacion (misma arquitectura d20 con value embeddings entrenada en DCLM y en Atlantic-CC), pero sus resultados numericos no aparecen en la informacion proporcionada.

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nanochat-d20-ve-climbmix-s42 | Transformer d20, d_model 1280, con VE | 2048 | other (dataset-terms) | Hugging Face (aadityabuilds) |
| Variantes d20-ve del estudio (DCLM, Atlantic-CC) | Identica, distinto corpus | 2048 | No disponible | No disponible en la informacion |
| Otros modelos nanochat d20 sin VE | Identica sin value embeddings | 2048 | No disponible | No disponible en la informacion |

## Limitaciones y advertencias

- Es un modelo base sin post-entrenamiento: no sigue instrucciones ni mantiene conversaciones de forma fiable.
- Ventana de contexto limitada a 2048 tokens, insuficiente para tareas de contexto largo.
- Entrenado con solo 4,57B tokens: el conocimiento del mundo y las capacidades de razonamiento son muy limitados en comparacion con modelos de uso general.
- Riesgo alto de alucinacion y de generar texto incoherente fuera de distribucion, propio de un modelo de esta escala y presupuesto de entrenamiento.
- Sesgos: no se documentan sesgos especificos, pero el corpus ClimbMix es mayoritariamente en ingles y de origen web, con los sesgos habituales de ese tipo de datos.
- Idiomas: no se declara soporte multilingue; se espera un rendimiento pobre fuera del ingles.
- Licencia: los pesos se liberan para investigacion y estan sujetos a los terminos del dataset karpathy/climbmix-400b-shuffle (reempaquetado MIT de nvidia/Nemotron-ClimbMix). Es necesario revisar los terminos del dataset antes de cualquier redistribucion o uso comercial.
- El repo incluye 18 checkpoints (51,7 GB); solo el paso final tiene estado del optimizador, por lo que reanudar el entrenamiento desde checkpoints intermedios no es directo.
- Diferencia de hardware respecto al resto del estudio: este run se entreno en A100-SXM4-80GB mientras que los otros usaron H100, lo que puede introducir diferencias numericas menores en las comparaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aadityabuilds/nanochat-d20-ve-climbmix-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Tokenizador: photonmz/nanochat-ve (referenciado en la model card, sin URL directa en la informacion proporcionada)
