# hypermnesic/Qwen3-14B-TS2

## Resumen

Qwen3-14B-TS2 es un checkpoint derivado de Qwen/Qwen3-14B publicado por el usuario hypermnesic en Hugging Face. Su particularidad es que aplica una tecnica propia denominada Toposynthesis (TS2), presentada por el autor como una cuarta via de reduccion de modelos junto al pruning, la cuantizacion y la destilacion: elimina fisicamente un 30 % de las unidades MLP preservando los ejes que la red utiliza realmente. El resultado es un modelo de 11 559 910 400 parametros en formato safetensors (22 059,7 MB en BF16, repositorio de 23,1 GB) que puede combinarse despues con cuantizacion INT8, INT4 o GGUF.

El modelo hereda la arquitectura y el tokenizador de Qwen3-14B, con licencia Apache 2.0 y pesos modificados, y declara soporte para frances e ingles. La evaluacion publicada por el autor se limita a una comparacion de perdida (NLL) y divergencia KL frente al modelo completo y frente a un pruning por magnitud con el mismo presupuesto de eliminacion, lo que sitúa la ficha en el terreno de la validacion tecnica incipiente mas que en el de un modelo listo para produccion.

Su relevancia ahora es doble: por un lado, propone una metodologia de compresion alternativa que actua antes de cualquier reduccion de precision; por otro, el checkpoint tiene 0 descargas y 0 likes, fue creado el 25 de diciembre de 2026 y no incluye datos de benchmarks estandar ni documentacion sobre el proceso de entrenamiento posterior. Debe tratarse, por tanto, como un artefacto experimental de evaluacion tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-14B, con un 30 % de unidades MLP eliminadas fisicamente (Toposynthesis TS2) |
| Parametros totales | 11 559 910 400 (metadatos del Hub) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 nativo; compatible con cuantizacion posterior INT8, INT4 y GGUF (sin ganancia combinada medida) |
| Idiomas soportados | fr, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (22 059,7 MB en BF16; repo de 23,1 GB) |

## Arquitectura y entrenamiento

La arquitectura de partida es la de Qwen/Qwen3-14B, un transformer con el que comparte configuracion base. Sobre esa base, la intervencion TS2 consiste en la eliminacion fisica del 30 % de las unidades de las capas MLP, conservando los ejes efectivamente activos en la red, y en la exportacion de un checkpoint independiente en safetensors. El `config.json` incluye los campos `ts2_derived: true` y `ts2_variant`, de modo que cualquier derivado cuantificado conserva la traza de su origen.

El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO tras la intervencion; no hay informacion disponible al respecto. La unica evidencia empirica publicada es una evaluacion de igual presupuesto sobre un conjunto de validacion reservado, con eliminacion del 30 % de unidades MLP:

| Variante | NLL referencia completa | NLL pruning por magnitud | NLL TS2 | KL frente al completo | Tamano exportado |
| --- | ---: | ---: | ---: | ---: | ---: |
| Qwen3-14B-TS2 | 2,8423 | 8,3379 | 3,0331 | 0,2999 | 22 059,7 MB |

El orden de operaciones es relevante tecnicamente: la eliminacion de unidades MLP ocurre antes de cualquier reduccion de precision, y las dos operaciones se declaran independientes. El autor indica que la extension del enfoque a arquitecturas distintas es objeto de trabajo interno.

## Capacidades

- Generacion de texto autoregresiva con la libreria transformers y compatible con text-generation-inference y endpoints.
- Razonamiento y generacion de codigo y matematicas heredados del modelo base Qwen3-14B (no se publican evaluaciones especificas tras la reduccion MLP).
- Soporte de etiquetas think propias de la familia Qwen3, segun la topologia del modelo base; el autor no documenta verificacion tras la intervencion.
- Capacidades multilingues limitadas a las declaradas: frances e ingles.
- Compatibilidad con cuantizacion posterior (INT8, INT4, GGUF) para despliegue local.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Evaluacion tecnica de metodos de compresion: usar el checkpoint como linea base reproducible para comparar TS2 frente a pruning por magnitud con el mismo presupuesto del 30 %, midiendo NLL y KL sobre un conjunto de validacion propio.
- Investigacion en reduccion de modelos: integrar la eliminacion de unidades MLP en un pipeline experimental previo a la cuantizacion, ya que el autor afirma que ambas operaciones son independientes y se aplican en ese orden.
- Despliegue local en frances e ingles: el checkpoint en BF16 (22 GB) o cuantizado a INT4/GGUF permite ejecutar generacion de texto en una unica GPU de gama alta o en estaciones con VRAM limitada.
- Prototipado de asistentes conversacionales en frances: el modelo mantiene la pipeline text-generation de Qwen3, por lo que puede servirse con text-generation-inference o endpoints compatibles en entornos de prueba.
- Estudio de trazas de derivacion: los campos `ts2_derived` y `ts2_variant` permiten auditar en `config.json` el linaje de cada derivado cuantificado dentro de un catalogo interno de modelos.
- Comparacion de perdida por token en dominios concretos: ejecutar ambos checkpoints (original y TS2) sobre un corpus propio de validacion para cuantificar el impacto real de la reduccion en tareas de generacion especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la tabla de evaluacion de igual presupuesto del apartado de arquitectura (NLL de 2,8423 para la referencia completa, 8,3379 para pruning por magnitud y 3,0331 para TS2; KL de 0,2999 frente al completo).

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 22 GB de pesos, mas overhead de activaciones y cache KV; aproximadamente 24-32 GB recomendables.
- VRAM estimada cuantizado: con INT8 alrededor de 12 GB; con INT4 o GGUF Q4 en torno a 7-8 GB de pesos, dependiendo del esquema.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para BF16; GPUs consumer de 8-16 GB para cuantizaciones INT4/GGUF.
- Cabe en GPU consumer: si, en el rango de 8-12 GB con cuantizacion INT4/GGUF, y en RTX 4090 en BF16 con margen ajustado.
- Opciones de despliegue: transformers, text-generation-inference, endpoints compatibles; llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-TS2 | 11,56 B (30 % MLP eliminado) | no disponible | NLL 3,0331 / KL 0,2999 (validacion del autor) | apache-2.0 | Hugging Face hypermnesic, 0 descargas |
| Qwen/Qwen3-14B (modelo base) | 14 B nominales | no disponible en la informacion | NLL 2,8423 (referencia del autor) | apache-2.0 | Hugging Face, ampliamente disponible |
| Variante de pruning por magnitud (30 %, mismo presupuesto) | equivalente | no disponible | NLL 8,3379 | apache-2.0 (derivado) | no publicada como checkpoint |

## Limitaciones y advertencias

- Modelo derivado de pesos modificados: la eliminacion del 30 % de unidades MLP degrada la fidelidad respecto al original (NLL 3,0331 frente a 2,8423, KL 0,2999); el impacto en tareas concretas no esta medido.
- Riesgo de alucinacion presente como en cualquier modelo generativo; no hay evaluaciones de factualidad publicadas para esta variante.
- Contexto maximo, soporte de tool calling y capacidades de razonamiento no documentados tras la intervencion.
- Solo se declaran frances e ingles; el castellano no figura entre los idiomas soportados.
- Licencia Apache 2.0 con la consideracion de obra derivada de Qwen/Qwen3-14B: conservar avisos de licencia y procedencia en redistribuciones.
- Repositorio recien creado, sin descargas ni validacion externa; no recomendado para produccion sin evaluacion propia.
- La ganancia de combinar TS2 con cuantizacion INT8/INT4/GGUF no ha sido medida segun el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/hypermnesic/Qwen3-14B-TS2
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Documentacion del autor sobre TS2: https://hypermnesic.ai
