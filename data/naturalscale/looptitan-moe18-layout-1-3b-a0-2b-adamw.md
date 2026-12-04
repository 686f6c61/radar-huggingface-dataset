# NaturalScale/LoopTitan-MoE18-Layout-1.3B-A0.2B-AdamW

## Resumen

LoopTitan-MoE18-Layout-1.3B-A0.2B-AdamW es un modelo de lenguaje de tipo mezcla de expertos (MoE) entrenado desde cero por NaturalScale como parte de la fase 1 del proyecto de investigacion LoopTitan, cuyo objetivo es estudiar que aporta la reutilizacion de parametros (parameter revisit) en arquitecturas MoE. El modelo forma parte de un conjunto de ocho disenos experimentales, cada uno entrenado con dos optimizadores distintos (AdamW y Muon); esta variante concreta corresponde al diseno 4 de 8 y usa AdamW.

Se trata de un modelo base, no ajustado para instrucciones, con 1.330 millones de parametros sin embeddings (1.650 millones contando el embedding de entrada y la cabeza de salida, el recuento que muestra Hugging Face) y aproximadamente 0.220 millones de parametros activos por token. Se entreno desde cero sobre 5.000 millones de tokens del dataset DCLM y su proposito es servir como banco de pruebas reproducible para investigacion sobre enrutamiento de expertos y layout de capas, no como modelo de produccion.

Su relevancia es fundamentalmente cientifica: permite comparar de forma controlada como distintas decisiones de diseno MoE (numero de expertos, profundidad, anchura, bucle de capas) afectan a la perplejidad medida en bits por byte (BPB) sobre DCLM. La licencia MIT y el codigo personalizado (`moeloop`) facilitan su reproduccion y extension por parte de otros grupos de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con enrutamiento por capas (custom code `moeloop`) |
| Parametros totales | 1.649.606.112 (1.65B con embeddings; 1.33B sin embeddings) |
| Parametros activos | 0.22B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin versiones GGUF publicadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code`) |

Detalles del layout de expertos: 18 capas con anchura 1056; 88 expertos en cada una de las 3 primeras y 3 ultimas capas; 44 expertos en cada una de las 12 capas centrales; tamano oculto de experto 384.

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 18 capas con anchura de 1056 y un esquema de expertos no uniforme: las capas de entrada y salida (3 + 3) albergan 88 expertos cada una, mientras que las 12 capas intermedias contienen 44 expertos cada una, con tamano oculto de experto de 384. Esta distribucion asimetrica es precisamente la innovacion que el experimento aisla: comparar un layout de expertos no uniforme frente al MoE estandar. El modelo se entreno desde cero sobre 5.000 millones de tokens del dataset DCLM (mlfoundations/dclm-baseline-1.0-parquet) usando el optimizador AdamW.

No se dispone de informacion sobre la longitud de contexto de entrenamiento, la composicion detallada del dataset mas alla de DCLM, ni sobre si se aplicaron fases de RLHF o DPO; la model card indica explicitamente que es un modelo base sin ajuste de instrucciones. La innovacion tecnica destacable es el estudio sistematico de "parameter revisit" (reutilizacion de parametros) en MoE, comparando ocho disenos bajo dos optimizadores; esta variante concreta mejora en 5.91 mBPB el BPB de test respecto al MoE estandar con AdamW.

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base, sin ajuste de instrucciones).
- Modelado de lenguaje y continuacion de texto; util para evaluacion de perplejidad/BPB.
- Razonamiento y codigo: no disponible como capacidad declarada (es un modelo base de 5B tokens, sin benchmarks de tareas downstream).
- Tool calling / function calling: no soportado de forma nativa.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion sobre arquitecturas MoE: sirve como punto de comparacion reproducible para medir el efecto del layout de expertos (88/44 expertos por capa) frente a un MoE estandar, usando el BPB sobre DCLM como metrica.
- Reproduccion de experimentos del paper LoopTitan: permite replicar la fase 1 y validar los resultados de AdamW frente a Muon en el diseno 4 de 8.
- Estudio de enrutamiento de expertos: al tener un layout no uniforme, es util para analizar como se distribuye la carga entre expertos en capas de entrada, intermedias y de salida.
- Generacion de texto de dominio general en ingles para prototipos academicos: puede usarse para continuacion de texto y evaluacion cualitativa, asumiendo calidad limitada por el entrenamiento de solo 5B tokens.
- Base para fine-tuning experimental: al ser un modelo base con licencia MIT y 1.65B parametros, es adecuado para experimentos de ajuste supervisado en entornos de investigacion con recursos moderados.
- Benchmarking de infraestructura de inferencia MoE: permite medir throughput y latencia de un MoE de 0.22B activos en GPUs de consumo, util para validar stacks como vLLM o llama.cpp con codigo personalizado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre splits held-out de DCLM:

| Metrica | Valor |
|---|---:|
| Test BPB | 0.993624 |
| Validation BPB | 0.995442 |
| Delta test vs MoE estandar (AdamW) | -5.91 mBPB |

En el contexto de los ocho disenos de la fase 1, el delta de test mBPB frente al MoE estandar con AdamW es: expertos mas finos -4.2; mas profundo y estrecho -6.9; layout de expertos -5.9 (este modelo); unrolled -8.9; el bucle -9.0; una visita mas -14.8; el doble de expertos -14.3. No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3.3 GB solo para pesos (1.65B parametros x 2 bytes), mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: alrededor de 1.7 GB de pesos; en 4 bits: alrededor de 0.9 GB (estimaciones teoricas, no se publican pesos cuantizados oficiales).
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; para entrenamiento o fine-tuning se recomiendan A100/H100 o RTX 4090 con mayor VRAM.
- Despliegue: transformers con `trust_remote_code=True` (requerido por el codigo personalizado `moeloop`); compatibilidad con vLLM, llama.cpp u Ollama no confirmada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LoopTitan-MoE18-Layout (este) | 1.65B | 0.22B | no disponible | MIT | MoE experimental, 5B tokens DCLM, solo ingles |
| MoE estandar LoopTitan (AdamW) | no disponible | no disponible | no disponible | MIT | Baseline del mismo release; este modelo mejora -5.91 mBPB |
| Alternativas comerciales de ~1-2B densos | no disponible | no disponible | no disponible | variable | No se dispone de comparacion directa en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas que permitan una comparacion significativa con modelos de proposito general de tamano similar; la comparacion relevante es interna al release LoopTitan.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no sigue instrucciones de forma fiable ni esta alineado; no apto para uso conversacional directo en produccion.
- Entrenado solo con 5.000 millones de tokens: cobertura y calidad de conocimiento muy limitadas frente a modelos entrenados con billones de tokens.
- Solo ingles segun la model card; el rendimiento en otros idiomas no esta caracterizado.
- Riesgo elevado de alucinacion y de generar contenido incoherente en tareas complejas.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre DCLM hereda los sesgos del corpus web filtrado.
- Longitud de contexto no documentada; no se debe asumir una ventana larga.
- Requiere `trust_remote_code=True` por el codigo personalizado `moeloop`, lo que implica ejecutar codigo del autor; auditar antes de desplegar.
- Licencia MIT permite uso comercial, pero las limitaciones tecnicas hacen desaconsejable su uso en produccion mas alla de investigacion.
- Resultados de BPB declarados por el autor y marcados como no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NaturalScale/LoopTitan-MoE18-Layout-1.3B-A0.2B-AdamW
- Paper: https://arxiv.org/abs/2611.34821
- Pagina del proyecto: https://datamllab.github.io/LoopTitan/
- Repositorio de codigo: https://github.com/datamllab/LoopTitan
- Documentacion: https://datamllab.github.io/LoopTitan/docs/
- Resultados fase 1: https://datamllab.github.io/LoopTitan/docs/results/phase1/
- Coleccion de modelos: https://huggingface.co/collections/NaturalScale/looptitan-phase-1-6afb1e0dbc400210b5b0a5eb
- Dataset: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
