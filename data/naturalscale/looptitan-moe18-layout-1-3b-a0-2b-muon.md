# NaturalScale/LoopTitan-MoE18-Layout-1.3B-A0.2B-Muon

## Resumen

LoopTitan-MoE18-Layout-1.3B-A0.2B-Muon es un modelo de lenguaje de tipo mixture-of-experts (MoE) entrenado desde cero por NaturalScale como parte de la fase 1 del proyecto de investigacion LoopTitan. Se trata de un modelo base, no ajustado por instrucciones, disenado como banco de pruebas para estudiar el efecto de distintas decisiones de arquitectura MoE (disposicion de expertos, profundidad, bucles de parametros) sobre la calidad del modelado de lenguaje. El modelo concreto de esta ficha corresponde al diseno "expert layout" (4 de 8) y fue entrenado con el optimizador Muon.

La arquitectura consta de 18 capas con ancho 1056, con 88 expertos en cada una de las tres primeras y tres ultimas capas, y 44 expertos en cada una de las 12 capas centrales, con tamano oculto de experto 384. Almacena 1,33B parametros sin embeddings y 1,65B contando el embedding de entrada y la cabeza de salida (el recuento que muestra Hugging Face), con 0,22B parametros activos por token. Se entreno sobre 5.000 millones de tokens del dataset DCLM.

Su relevancia es fundamentalmente investigadora: forma parte de una comparativa controlada de ocho disenos MoE, cada uno entrenado con AdamW y con Muon, para aislar el impacto del "parameter revisit" (reutilizacion de parametros) en modelos MoE. No esta pensado como modelo de produccion, sino como material reproducible para la comunidad de investigacion en arquitecturas eficientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (18 capas, ancho 1056, expertos con hidden size 384) |
| Parametros totales | 1.649.606.112 (1,65B con embeddings); 1,33B sin embeddings |
| Parametros activos | 0,22B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 18 capas y ancho 1056. La distribucion de expertos es no uniforme: las tres primeras y las tres ultimas capas contienen 88 expertos cada una, mientras que las 12 capas centrales contienen 44 expertos cada una, con un tamano oculto de experto de 384. Esta es precisamente la variable que el diseno "expert layout" explora frente al MoE estandar. El modelo almacena 1,33B parametros sin embeddings y activa 0,22B por token.

Se entreno desde cero sobre 5.000 millones de tokens del dataset DCLM (mlfoundations/dclm-baseline-1.0-parquet), utilizando el optimizador Muon en lugar de AdamW. El modelo forma parte de la fase 1 del proyecto LoopTitan, que compara ocho disenos de arquitectura MoE, cada uno entrenado con ambos optimizadores, para medir el efecto de la reutilizacion de parametros y otras decisiones estructurales. No se menciona en la informacion disponible el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo base. La innovacion tecnica principal es el uso de Muon como optimizador en un contexto MoE con disposicion de expertos no uniforme, evaluado mediante bits-per-byte (BPB) sobre splits held-out de DCLM.

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base, sin ajuste por instrucciones).
- Modelado de lenguaje y continuacion de texto; no se ha disenado para seguir instrucciones de forma fiable.
- Razonamiento y codigo: no se declaran capacidades especificas ni evaluaciones en estas areas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en arquitecturas MoE: el modelo sirve como punto de comparacion reproducible para estudiar el efecto de la disposicion de expertos y del optimizador Muon frente a AdamW, gracias a sus resultados de BPB publicados sobre splits held-out de DCLM.
- Experimentos de eficiencia computacional: con solo 0,22B parametros activos por token, permite analizar el equilibrio entre parametros totales y activos en entornos academicos con recursos limitados.
- Reproduccion de resultados del paper LoopTitan: util para validar las conclusiones sobre "parameter revisit" y reutilizacion de parametros en modelos MoE.
- Generacion de texto de dominio general en ingles: puede emplearse para continuacion de texto y tareas de modelado de lenguaje sin instrucciones, con expectativas ajustadas a un modelo base de 5B tokens de entrenamiento.
- Fine-tuning como base para tareas downstream: al ser un modelo base con licencia MIT, puede servir de punto de partida para ajuste supervisado en tareas especificas de investigacion.
- Estudio de dinamicas de entrenamiento con Muon: permite comparar trayectorias de entrenamiento y convergencia frente a las variantes AdamW del mismo diseno, todas disponibles en la coleccion LoopTitan Phase 1.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Test BPB | 0,971013 | DCLM held-out splits |
| Validation BPB | 0,972742 | DCLM held-out splits |
| Delta test vs MoE estandar (Muon) | -3,36 mBPB | DCLM held-out splits |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores proceden del model-index declarado por el autor y no estan verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 6,6 GB en safetensors en precision de entrenamiento (probablemente bf16/fp16). En fp16 se necesitan aproximadamente 3,3 GB solo para pesos; el calculo de activaciones y el enrutamiento de expertos anaden overhead adicional.
- GPU recomendadas: una GPU consumer con 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090) deberia poder alojar el modelo en fp16 o cuantizado; para entrenamiento o fine-tuning se recomienda A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 12 GB o mas en fp16 y en tarjetas con 8 GB si se cuantiza, aunque no se confirman cuantizaciones oficiales.
- Opciones de despliegue: transformers (libreria declarada, con custom_code y tag moeloop). No se confirma soporte para vLLM, llama.cpp, Ollama ni TGI; la naturaleza custom_code del modelo puede requerir cargar codigo remoto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LoopTitan-MoE18-Layout-1.3B-A0.2B-Muon | 1,65B | 0,22B | no disponible | MIT | Diseno "expert layout", optimizador Muon, 5B tokens DCLM |
| LoopTitan MoE estandar (misma release) | no disponible | no disponible | no disponible | MIT | Referencia base de la comparativa; Muon da 0,0 mBPB de delta |
| Otras variantes LoopTitan Phase 1 (finer experts, deeper/narrower, unrolled, loop, one more visit, twice the experts) | no disponible | no disponible | no disponible | MIT | Cada una con AdamW y Muon; deltas de hasta -14,8 mBPB frente al MoE estandar |

No se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable y puede generar contenido incoherente en tareas conversacionales.
- Entrenado solo con 5.000 millones de tokens, un volumen muy inferior al de modelos de produccion; la calidad del modelado de lenguaje sera limitada.
- Solo soporta ingles segun la model card.
- Longitud de contexto no especificada; no debe asumirse una ventana larga.
- Riesgo de alucinacion y sesgos presente, como en cualquier modelo base entrenado sobre datos web (DCLM).
- Requiere cargar codigo remoto (custom_code, moeloop) para usar con transformers, lo que implica riesgos de seguridad si no se audita el repositorio.
- Licencia MIT permite uso comercial, pero el modelo no esta pensado ni validado para produccion.
- Los resultados de BPB declarados no estan verificados y proceden del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NaturalScale/LoopTitan-MoE18-Layout-1.3B-A0.2B-Muon
- Paper: https://arxiv.org/abs/2611.34821
- Pagina del proyecto: https://datamllab.github.io/LoopTitan/
- Repositorio de codigo: https://github.com/datamllab/LoopTitan
- Documentacion: https://datamllab.github.io/LoopTitan/docs/
- Resultados de la fase 1: https://datamllab.github.io/LoopTitan/docs/results/phase1/
- Coleccion de modelos LoopTitan Phase 1: https://huggingface.co/collections/NaturalScale/looptitan-phase-1-6afb1e0dbc400210b5b0a5eb
