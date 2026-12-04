# NaturalScale/LoopTitan-Base-1.3B-A0.2B

## Resumen

LoopTitan-Base-1.3B-A0.2B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por NaturalScale dentro del proyecto LoopTitan, una iniciativa de investigacion del Data Mining Lab orientada a estudiar el efecto de revisitar parametros en arquitecturas MoE. El modelo se entrena desde cero sobre 5.000 millones de tokens del dataset DCLM y se publica como parte de un estudio comparativo de ocho disenos arquitectonicos, cada uno entrenado con los optimizadores AdamW y Muon. Es un modelo base, no ajustado por instrucciones, por lo que su proposito principal es la investigacion y la experimentacion, no el uso directo en produccion conversacional.

La arquitectura es deliberadamente "mas profunda y estrecha": 18 capas con anchura 1056, 58 expertos por capa, tamano oculto de experto 384 y enrutamiento top-8. Almacena 1.310 millones de parametros sin contar embeddings (1.630 millones con la matriz de entrada y la cabeza de salida, que es la cifra que muestra Hugging Face) y activa aproximadamente 220 millones por token. En el paper se le identifica como LoopTitan-Base (MoE-18).

Su relevancia actual es metodologica: sirve como punto de referencia reproducible para medir cuanto aporta cada decision de diseno (expertos mas finos, mayor profundidad, layout de expertos, desenrollado, bucles de revision) frente a un MoE estandar, y como se comportan esos cambios bajo AdamW frente a Muon. La licencia MIT facilita su reutilizacion en experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (18 capas, anchura 1056, 58 expertos por capa, top-8) |
| Parametros totales | 1.634.995.296 (1,63B con embeddings); 1,31B sin embeddings |
| Parametros activos | ~0,22B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | ingles (segun model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 18 capas y anchura de 1056, con 58 expertos por capa de tamano oculto 384 y enrutamiento top-8. La variante concreta corresponde al diseno "deeper and narrower" (mas profundo y estrecho) del estudio LoopTitan, que lo compara contra un MoE estandar y otras seis variantes (expertos mas finos, layout de expertos, desenrollado, bucle, una visita adicional y el doble de expertos). El modelo se entrena desde cero sobre 5.000 millones de tokens del dataset DCLM (mlfoundations/dclm-baseline-1.0-parquet), sin indicios en la informacion disponible de fases de RLHF o DPO; es un modelo base.

La innovacion tecnica destacable es el uso del optimizador Muon (frente a AdamW) en un contexto MoE, y la propia pregunta de investigacion del paper: que aporta revisitar parametros en una mezcla de expertos. Segun los resultados declarados por el autor, esta variante con Muon mejora en -4,21 mBPB frente al MoE estandar con Muon en el conjunto de test. No se detalla en la informacion proporcionada la composicion exacta del dataset mas alla de DCLM, ni tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base, sin ajuste por instrucciones).
- Modelado de lenguaje y estimacion de probabilidad (metrica BPB) sobre texto de DCLM.
- Razonamiento y generacion de codigo: no documentado especificamente para este modelo base.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre arquitecturas MoE: el modelo sirve como punto de referencia reproducible para estudiar el impacto de la profundidad, el numero de expertos y el enrutamiento top-8 en la perplejidad, midiendo BPB sobre DCLM.
- Estudio comparativo de optimizadores: permite contrastar AdamW frente a Muon en un mismo diseno MoE, ya que el release incluye ambas variantes por diseno.
- Experimentos de eficiencia computacional: con 0,22B parametros activos por token, es util para medir el coste real de inferencia de un MoE frente a un denso de tamano similar.
- Base para ajuste fino supervisado: al ser un modelo base con licencia MIT, puede servir como punto de partida para tareas de continuacion de texto o ajuste posterior en dominios concretos en ingles.
- Evaluacion de tecnicas de "parameter revisit" y bucles: el modelo forma parte de un conjunto de disenos que incluye variantes con bucle y visitas adicionales, lo que facilita replicar y extender esos experimentos.
- Docencia y divulgacion: su tamano moderado (repo de 6,6 GB) y su licencia permisiva lo hacen adecuado para demostrar el funcionamiento interno de un MoE en cursos o talleres.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre splits held-out de mlfoundations/dclm-baseline-1.0-parquet:

| Metrica | Valor | Verificado |
|---|---|---|
| Test BPB | 0,970165 | No |
| Validation BPB | 0,971959 | No |
| Delta test vs MoE estandar (Muon) | -4,21 mBPB | No |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp16/bf16) los 1,63B parametros ocupan aproximadamente 3,3 GB; en cuantizacion de 8 bits, en torno a 1,7 GB; en 4 bits, alrededor de 0,9 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede alojar el modelo en cuantizacion; para fp16 se recomienda 8-16 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 Ti, RTX 4070 o superiores, especialmente con cuantizacion.
- Opciones de despliegue: transformers con custom_code (requerido por la arquitectura MoE personalizada); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| LoopTitan-Base-1.3B-A0.2B | 1,63B | ~0,22B | no disponible | MIT | MoE de investigacion, base |
| MoE estandar de referencia (mismo release) | ~1,3B | no disponible | no disponible | MIT | Baseline del estudio |
| Variantes LoopTitan (bucle, doble expertos, etc.) | ~1,3B | no disponible | no disponible | MIT | Otros disenos del mismo estudio |

La comparativa mas directa es interna al propio release LoopTitan Phase 1, que incluye ocho disenos entrenados con AdamW y Muon. No se dispone de comparaciones publicadas con modelos MoE de terceros de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni esta alineado para conversacion.
- Entrenado unicamente en ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Entrenado con solo 5.000 millones de tokens, un volumen muy inferior al de modelos de produccion, por lo que su conocimiento del mundo y su calidad generativa son limitados.
- Riesgo elevado de alucinacion y de generar contenido incoherente en contextos largos o temas poco representados en DCLM.
- No se documentan sesgos especificos, pero al entrenarse sobre DCLM hereda los sesgos presentes en ese corpus web.
- La longitud de contexto no esta especificada, lo que impide garantizar un rendimiento adecuado en tareas de contexto largo.
- Requiere `trust_remote_code` por el uso de custom_code; conviene auditar el codigo antes de ejecutarlo en produccion.
- Aunque la licencia MIT permite uso comercial, el modelo no esta pensado para ello por su naturaleza de base de investigacion y su limitada calidad.
- Los resultados de BPB estan declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/NaturalScale/LoopTitan-Base-1.3B-A0.2B
- Pagina del proyecto: https://datamllab.github.io/LoopTitan/
- Repositorio de codigo: https://github.com/datamllab/LoopTitan
- Documentacion: https://datamllab.github.io/LoopTitan/docs/
- Paper: https://arxiv.org/abs/2611.34821
- Resultados Phase 1: https://datamllab.github.io/LoopTitan/docs/results/phase1/
- Coleccion de modelos: https://huggingface.co/collections/NaturalScale/looptitan-phase-1-6afb1e0dbc400210b5b0a5eb
- Dataset DCLM: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
