# Davizig10jojo/qwen2.5-0.5b-cpt-shard-0

## Resumen

qwen2.5-0.5b-cpt-shard-0 es un checkpoint intermedio de un entrenamiento por continuacion (continued pre-training, CPT) sobre el modelo base Qwen2.5-0.5B de Alibaba, especializado en portugues brasileiro. Lo publica el usuario Davizig10jojo y corresponde al primer shard de un plan de 500 millones de tokens repartidos en 20 shards, de los cuales este primer shard cubre 25 millones de tokens. El modelo retoma el entrenamiento desde un checkpoint previo (`qwen2.5-0.5b-cpt-smoke-v6`) y esta pensado como punto de partida para el shard 1, no como un modelo listo para produccion.

Tecnicamente es un transformer causal decoder-only de la familia Qwen2 con 494.032.768 parametros totales (aproximadamente 0,5 mil millones) y pesos en float32. Se trata de un modelo base, no instruido: completa texto y no mantiene conversaciones ni sigue instrucciones de forma fiable. Su relevancia es acotada y de caracter experimental: documenta un proceso de adaptacion linguistica al portugues de Brasil mediante CPT sobre hardware de consumo (dos GPU T4 en Kaggle) y sirve como referencia para quien quiera reproducir o continuar el pipeline.

La licencia es Apache-2.0, heredada del Qwen2.5-0.5B original, lo que permite uso comercial y modificacion con atribucion. El modelo no tiene descargas ni likes en el momento de la consulta y no dispone de pipeline declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (familia Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | portugues (pt), con base multilingue heredada de Qwen2.5 |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-0.5B original: un transformer causal decoder-only denso con 494 millones de parametros. El autor no detalla en la model card la configuracion interna (numero de capas, dimension oculta, cabezas de atencion), por lo que esos datos deben consultarse en la model card del modelo base. Los pesos se publican en float32, lo que explica el tamano del repositorio de 2,0 GB para un modelo de este tamano.

El entrenamiento consiste en continued pre-training (CPT) sobre texto en portugues brasileiro, sin que la model card especifique la composicion del dataset ni el numero exacto de tokens procesados mas alla de los 25 millones de tokens de este shard (plan C: 500 millones en 20 shards). El checkpoint retoma desde `Davizig10jojo/qwen2.5-0.5b-cpt-smoke-v6` y se ejecuto en Kaggle con dos GPU T4 mediante el notebook `davirediske/cpt-qwen2-5-0-5b-pt-br` (version 7). La perdida en el conjunto de validacion (holdout) paso de 2,5792 a 2,527 segun el log de la v7. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion; es un modelo base sin instruir.

## Capacidades

- Generacion y completado de texto en portugues brasileiro, con el sesgo linguistico introducido por el CPT.
- Modelo base sin instruir: no sigue instrucciones de forma fiable ni mantiene dialogos multi-turno estructurados.
- Razonamiento, codigo y matematicas: capacidades heredadas del Qwen2.5-0.5B, no evaluadas ni documentadas en este checkpoint.
- Tool calling / function calling: no documentado; no se espera un comportamiento fiable en un modelo base sin ajuste.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: el tag declara solo portugues; el comportamiento en otros idiomas no esta verificado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Punto de reanudacion de entrenamiento: el caso de uso principal documentado es continuar el CPT desde este checkpoint con `RESUME_FROM="Davizig10jojo/qwen2.5-0.5b-cpt-shard-0"` y `START_SHARD=1`, encadenando los 20 shards del plan de 500 millones de tokens.
- Investigacion sobre adaptacion linguistica: permite estudiar como evoluciona la perdida y la calidad del portugues brasileiro a lo largo de shards sucesivos de CPT sobre un modelo de 0,5 mil millones de parametros.
- Reproducibilidad de pipelines de bajo coste: sirve como referencia para replicar un flujo de CPT en dos GPU T4 de Kaggle, util para equipos con presupuesto limitado.
- Generacion de texto en portugues para tareas de completado: al ser un modelo base, puede emplearse en tareas de continuacion de texto controladas, como autocompletado o generacion de borradores, asumiendo falta de alineacion.
- Fine-tuning posterior: como checkpoint intermedio, puede servir de inicializacion para un SFT o un ajuste especifico de dominio en portugues antes de desplegar un modelo instruido.
- Experimentacion educativa: adecuado para demostrar el ciclo completo de CPT, evaluacion con holdout y gestion de checkpoints por shards en un entorno de recursos limitados.
- Evaluacion comparativa de checkpoints: permite medir el efecto marginal de 25 millones de tokens adicionales frente al checkpoint smoke previo mediante la perdida en holdout.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la perdida en holdout del entrenamiento: 2,5792 antes y 2,527 despues de este shard, segun el log de la version 7 del notebook.

| Metrica | Valor |
|---|---|
| Loss en holdout (inicio del shard) | 2,5792 |
| Loss en holdout (fin del shard) | 2,527 |
| Tokens procesados en este shard | 25.000.000 |
| MMLU, HumanEval, GSM8K y similares | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 3 y 4 GB.
- VRAM estimada con cuantizacion a 8 bits: alrededor de 0,5 GB para pesos; a 4 bits, alrededor de 0,25 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para float32; las T4 usadas en el entrenamiento son suficientes. Para entrenamiento o fine-tuning, se recomienda A100 o H100 si se busca velocidad, aunque el modelo cabe en GPU de consumo.
- GPU de consumo compatibles: RTX 3060, RTX 4060, RTX 4090 y similares; tambien cabe en GPU integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con PyTorch en float32; llama.cpp u Ollama requeririan conversion previa a GGUF, no documentada; vLLM y TGI son viables pero sobredimensionados para este tamano.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 0,5 mil millones de parametros, la inferencia es rapida en GPU moderna, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| qwen2.5-0.5b-cpt-shard-0 | 494 M | no disponible | pt | Apache-2.0 | checkpoint intermedio de CPT |
| Qwen/Qwen2.5-0.5B | 494 M | 32.768 tokens (segun model card del base) | multilingue | Apache-2.0 | modelo base oficial |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (segun model card del base) | multilingue | Apache-2.0 | modelo instruido oficial |
| TinyLlama-1.1B | 1.100 M | 2.048 tokens | ingles principalmente | Apache-2.0 | modelo base/chat de referencia en tamano pequeño |

La comparacion con Qwen2.5-0.5B e Instruct es la mas directa: comparten arquitectura y numero de parametros, pero este checkpoint incorpora CPT en portugues y carece de alineacion. TinyLlama sirve como referencia de otro modelo pequeño, aunque con mas parametros y contexto menor.

## Limitaciones y advertencias

- Modelo base sin instruir: no sigue instrucciones, no mantiene conversaciones y puede producir continuaciones incoherentes o repetitivas.
- Checkpoint intermedio: representa solo 25 millones de tokens de un plan de 500 millones; su calidad en portugues es parcial y no representa el resultado final del pipeline.
- Sesgos conocidos: no documentados; hereda los sesgos del corpus de CPT y del Qwen2.5-0.5B original, sin que el autor los haya evaluado.
- Riesgo de alucinacion: alto en tareas de generacion abierta, agravado por el tamano reducido del modelo y la ausencia de alineacion.
- Limitaciones de contexto e idioma: la longitud de contexto no se confirma en la model card; el tag declara solo portugues y el rendimiento en otros idiomas no esta verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se imponen restricciones adicionales conocidas.
- Caveats para produccion: no se recomienda su despliegue directo en produccion sin un fine-tuning posterior y una evaluacion exhaustiva; la perdida en holdout de 2,527 es un indicador de entrenamiento, no una garantia de calidad.
- Repositorio sin descargas ni validacion de la comunidad: no hay evidencia externa de su comportamiento mas alla del log del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-cpt-shard-0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Checkpoint previo (smoke v6): https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-cpt-smoke-v6
- Notebook de entrenamiento: https://www.kaggle.com/code/davirediske/cpt-qwen2-5-0-5b-pt-br
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
