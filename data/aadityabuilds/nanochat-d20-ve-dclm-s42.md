# aadityabuilds/nanochat-d20-ve-dclm-s42

## Resumen

nanochat-d20-ve-dclm-s42 es un modelo de lenguaje base de tipo transformer denso, desarrollado por el usuario aadityabuilds dentro del proyecto nanochat, una iniciativa de entrenamiento de LLM desde cero con presupuesto reducido. El modelo tiene 20 capas, una dimension de modelo de 1280 y 10 cabezas de atencion, con una longitud de secuencia de 2048 tokens y un patron de ventana de atencion SSSL. Se entrena desde cero sobre el corpus DCLM (DataComp-LM) durante 4357 pasos, lo que equivale a 4,57 mil millones de tokens.

La caracteristica distintiva del modelo es la incorporacion de value embeddings indexados por token (VE, del ingles *value embeddings*), una tecnica de interpretabilidad que asigna representaciones de valor especificas a cada token. Este checkpoint forma parte de un estudio de ablacion sobre datos de preentrenamiento: la misma arquitectura y receta se entrenan sobre ClimbMix, DCLM y Atlantic-CC para comprobar si los resultados de interpretabilidad se mantienen entre distintos corpus. El modelo se publica como material de investigacion, no como modelo listo para produccion.

Su relevancia radica en que permite estudiar el efecto de los datos de preentrenamiento en las representaciones internas de un transformer pequeno, con un coste de entrenamiento de una sola GPU H100 durante un numero reducido de pasos, y con checkpoints intermedios cada 250 pasos para analizar la evolucion del aprendizaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion de ventana deslizante (patron SSSL) y value embeddings indexados por token |
| Parametros totales | no disponible (profundidad 20, d_model 1280, 10 cabezas; el conteo exacto no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en el formato del framework nanochat) |
| Idiomas soportados | no disponible (el corpus DCLM es predominantemente ingles, pero no se declara oficialmente) |
| Licencia | other / dataset-terms (pesos para investigacion; datos CC BY 4.0) |
| Formato de pesos | formato nativo de nanochat (checkpoints del trainer VE-study; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nanochat de 20 capas con d_model de 1280 y 10 cabezas de atencion, sobre una longitud de secuencia de 2048 tokens. La atencion emplea un patron de ventana SSSL (probablemente *sliding, sliding, sliding, local* o similar, segun la nomenclatura del proyecto nanochat), lo que reduce el coste computacional frente a atencion completa. La innovacion principal son los value embeddings indexados por token: cada token del vocabulario dispone de una representacion de valor propia que se suma a la proyeccion de valor estandar, facilitando el analisis de como el modelo representa tokens concretos a lo largo de las capas.

El entrenamiento se realizo desde cero sobre el dataset mlfoundations/dclm-baseline-1.0-parquet (commit 817d6752765f6a41261085171dd546b104f60626), con los documentos barajados en shards parquet fijos y el ultimo shard reservado para validacion. Se ejecutaron 4357 pasos con un tamano de lote de 1.048.576 tokens, totalizando 4,57 mil millones de tokens, lo que corresponde a una ratio parametros:datos de 10,5 segun la convencion de nanochat. El entrenamiento se llevo a cabo en una unica GPU H100 de 80 GB HBM3, con torch.compile desactivado y empaquetado best-fit alineado a BOS. El tokenizador es un BPE de 32.768 tokens (photonmz/nanochat-ve), incluido en el repositorio. Se publican 18 checkpoints (cada 250 pasos mas el final), aunque solo el ultimo incluye el estado del optimizador. No se menciona el uso de RLHF, DPO ni ajuste por instrucciones: es un modelo base.

## Capacidades

- Generacion de texto autoregresiva en modo base (sin ajuste por instrucciones ni dialogo).
- Modelado de lenguaje y prediccion de siguiente token, evaluado mediante bits por byte (bpb) de validacion.
- Interpretabilidad interna: los value embeddings indexados por token permiten analizar la representacion de tokens individuales en cada capa.
- Estudio de ablacion de datos: comparable directamente con los checkpoints gemelos entrenados sobre ClimbMix y Atlantic-CC.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declara capacidad multilingue oficial; el corpus DCLM es mayoritariamente en ingles.
- No se declara modo thinking, vision, audio ni otras modalidades.

## Casos de uso

- Investigacion en interpretabilidad de transformers: el modelo permite inspeccionar como los value embeddings indexados por token codifican informacion a lo largo de 20 capas, y comparar dichas representaciones con los checkpoints gemelos entrenados sobre otros corpus para aislar el efecto de los datos.
- Estudios de ablacion de datos de preentrenamiento: al compartir arquitectura y receta con los modelos entrenados sobre ClimbMix y Atlantic-CC, sirve para medir como cambia la curva de bits por byte y las representaciones internas segun el corpus.
- Analisis de dinamica de entrenamiento: los 18 checkpoints intermedios (cada 250 pasos) permiten trazar la evolucion de la perdida de validacion desde 1,2031 bpb en el paso 250 hasta 0,9196 bpb en el paso 4357, y estudiar cuando emergen determinadas estructuras.
- Reproduccion de experimentos a bajo coste: el entrenamiento completo cabe en una sola H100 de 80 GB durante 4357 pasos, lo que facilita replicar el estudio en entornos academicos con recursos limitados.
- Desarrollo de tecnicas de analisis de representaciones: el diseno de value embeddings por token es un banco de pruebas para metodos de probing, atribucion y visualizacion de activaciones.
- Referencia para entrenamiento desde cero con nanochat: el repositorio incluye el tokenizador, los hashes SHA256 y el trainer (train-src.tar.gz con sha256 b19505167ab2...), lo que permite reproducir el pipeline completo con el framework nanochat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta bits por byte (bpb) de validacion a lo largo del entrenamiento:

| Paso | Val bpb |
|---|---|
| 250 | 1,2031 |
| 500 | 1,1049 |
| 750 | 1,0649 |
| 1000 | 1,0436 |
| 1250 | 1,0296 |
| 1500 | 1,0193 |
| 1750 | 1,0067 |
| 2000 | 0,9951 |
| 2250 | 0,9850 |
| 2500 | 0,9753 |
| 2750 | 0,9662 |
| 3000 | 0,9573 |
| 3250 | 0,9488 |
| 3500 | 0,9409 |
| 3750 | 0,9335 |
| 4000 | 0,9269 |
| 4250 | 0,9214 |
| 4357 | 0,9196 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con d_model 1280, 20 capas y contexto de 2048, el modelo es pequeno y cabe holgadamente en GPUs de consumo, pero el conteo exacto de parametros no se publica.
- GPU recomendadas para entrenamiento: una unica H100 de 80 GB HBM3, segun la model card.
- GPU de consumo: no se confirma compatibilidad, pero por tamano (d_model 1280, 20 capas) es plausible que quepa en RTX 3090, RTX 4090 o GPUs con 16-24 GB de VRAM; no hay datos oficiales.
- Opciones de despliegue: el modelo se carga con el build VE-study de nanochat mediante `checkpoint_manager.load_model` con la etiqueta `abl_dclm_d20_ve_s42`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 51,7 GB, lo que incluye los 18 checkpoints y el tokenizador.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables para establecer una comparativa rigurosa. Los unicos modelos directamente comparables son los checkpoints gemelos del mismo estudio de ablacion (misma arquitectura y receta sobre ClimbMix y Atlantic-CC), pero no se proporcionan sus resultados en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nanochat-d20-ve-dclm-s42 | no disponible (d_model 1280, 20 capas) | 2048 | other / dataset-terms | Hugging Face |
| Gemelos del estudio VE (ClimbMix, Atlantic-CC) | misma arquitectura | 2048 | no disponible | no disponible en la informacion |
| Otros modelos nanochat d20 | misma arquitectura | 2048 | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue ordenes ni mantiene conversaciones de forma fiable.
- Entrenado con solo 4,57 mil millones de tokens, muy por debajo de los modelos de produccion; su calidad en tareas generativas es limitada.
- Ventana de contexto de 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- El corpus DCLM es predominantemente en ingles; el soporte multilingue no esta garantizado ni declarado.
- Licencia restrictiva: los pesos se publican para investigacion y los datos de entrenamiento tienen terminos propios (CC BY 4.0); es necesario revisar los terminos del dataset antes de redistribuir.
- Riesgo de alucinacion inherente a un modelo base de este tamano, sin datos de evaluacion que lo cuantifiquen.
- Sesgos potenciales heredados del corpus DCLM, no analizados en la model card.
- El formato de pesos es nativo de nanochat, no estandar (no hay safetensors ni GGUF), lo que dificulta su uso fuera del framework.
- Solo el checkpoint final incluye el estado del optimizador; los intermedios no permiten reanudar el entrenamiento.
- No se han publicado evaluaciones de seguridad, robustez ni sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aadityabuilds/nanochat-d20-ve-dclm-s42
- Dataset DCLM: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Tokenizador: https://huggingface.co/photonmz/nanochat-ve
- Repositorio nanochat: no disponible en la informacion proporcionada
- Paper o blog del estudio VE: no disponible en la informacion proporcionada
