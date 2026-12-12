# LiZesheng/ReadRec-Qwen2.5-1.5B-Toys

## Resumen

ReadRec-Qwen2.5-1.5B-Toys es un ajuste fino del modelo base Qwen2.5-1.5B de Alibaba, desarrollado por LiZesheng para investigacion en recomendacion de siguiente item (next-item recommendation) mediante el paradigma ReadRec ("Latent Readouts for LLM-Based Recommendation"). El modelo no es un asistente conversacional general, sino un checkpoint especializado que combina un decodificador completo afinado con cuatro readouts de cola independientes que anaden solo 6.144 parametros adicionales sobre los 1.543.308.800 totales.

El checkpoint esta entrenado especificamente sobre el dominio Toys_and_Games del conjunto de datos Amazon 2018 y esta disenado para predecir el titulo del siguiente producto a recomendar a partir de un prompt de titulo y un catalogo del dominio correspondiente. La relevancia de este modelo es acotada: se trata de un artefacto de investigacion reproducible, no de un modelo de proposito general, y su utilidad practica esta ligada a la replicacion de los experimentos del autor y a la exploracion del paradigma de readouts latentes sobre LLMs.

La arquitectura subyacente es la de Qwen2 (transformer decoder-only) con el codigo personalizado `model.py` que implementa los readouts. El entrenamiento se realizo en BF16 a parametro completo, con un unico seed, y el checkpoint seleccionado corresponde a la epoca 2 (update 844) con una entropia cruzada de validacion de 0,5521 sobre prediccion de titulos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con readouts latentes ReadRec y codigo personalizado |
| Parametros totales | 1.543.308.800 (1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (licencia del modelo base incluida en LICENSE) |
| Formato de pesos | safetensors (dos shards) |
| Parametros adicionales de readouts | 6.144 (cuatro readouts de cola independientes) |
| Modelo base | Qwen/Qwen2.5-1.5B |
| Version de transformers | 4.53.3 (version de experimento) |
| Tamano del repo | 3,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B, un transformer decoder-only denso, y le anade cuatro readouts de cola independientes que suman 6.144 parametros. La prediccion de titulo entrena conjuntamente el decodificador y los readouts, y las decodificaciones B y D reutilizan los mismos pesos. El codigo `model.py` incluido soporta carga mediante `AutoModelForCausalLM` con `trust_remote_code=True` y tambien a traves del paquete publico ReadRec (`readrec.runtime.load_checkpoint`).

El entrenamiento se realizo a parametro completo en BF16 con microbatch 2, acumulacion de gradientes 64, optimizador AdamW con tasa de aprendizaje 3e-4, 20 pasos de warmup y schedule lineal, hasta tres epocas con paciencia de una epoca sobre la perdida de validacion. El checkpoint seleccionado es la epoca 2,0 (update 844), con entropia cruzada de validacion de 0,55214059 en prediccion de titulos. Los experimentos usan un unico seed. El dominio de entrenamiento es Toys_and_Games del split Amazon 2018 registrado en el repositorio. Los dos shards safetensors son identicos a nivel de tensor al checkpoint de investigacion seleccionado por validacion, y el repositorio incluye `provenance.json` (seleccion y checksum del peso fuente) y `checksums.json` (SHA-256 de todos los ficheros de release).

## Capacidades

- Prediccion de siguiente item en recomendacion: dado un prompt de titulo y el catalogo del dominio Toys_and_Games, el modelo genera el titulo del producto a recomendar.
- Decodificacion con readouts latentes: soporta los modos de decodificacion B y D descritos por el autor, que comparten los mismos pesos.
- Generacion de texto condicionada al dominio: el decodificador subyacente puede generar texto, aunque el ajuste fino esta orientado a la tarea de recomendacion.
- Carga mediante codigo personalizado: compatible con `AutoModelForCausalLM` con `trust_remote_code=True` y con el paquete ReadRec.
- Integracion con text-generation-inference y endpoints compatibles (segun tags del repositorio).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Replicacion de experimentos de investigacion: cargar el checkpoint con el paquete ReadRec y reproducir las metricas de test (Recall@5, NDCG@5, Recall@10, NDCG@10) sobre el split Amazon 2018 de Toys_and_Games para validar el paradigma de readouts latentes.
- Estudio comparativo de paradigmas de recomendacion: usar el modelo como linea base frente a recomendadores clasicos o LLMs con prompting, aprovechando que el checkpoint es tensor-identico al de investigacion y reproducible mediante checksums.
- Prototipado de recomendacion next-item en un dominio acotado: integrar el modelo en un pipeline que, dado el historial de titulos de un usuario, genere el siguiente titulo candidato dentro del catalogo de juguetes.
- Analisis de sensibilidad a la decodificacion: comparar los modos B y D sobre el mismo conjunto de prompts para estudiar como afecta la estrategia de decodificacion a Recall y NDCG.
- Docencia y formacion: utilizar el modelo como ejemplo didactico de ajuste fino a parametro completo de un LLM pequeno para una tarea estructurada de ranking, con codigo y pesos publicos.
- Investigacion sobre readouts de cola: experimentar con los cuatro readouts independientes (6.144 parametros) para estudiar su contribucion al rendimiento frente al decodificador solo.
- Evaluacion de sesgos de popularidad: analizar como el modelo reproduce la distribucion de popularidad del dataset de entrenamiento, tal y como advierte la model card.

## Benchmarks y rendimiento

Resultados de test publicados por el autor sobre el split Amazon 2018 de Toys_and_Games:

| Decodificacion | Recall@5 | NDCG@5 | Recall@10 | NDCG@10 |
|---|---:|---:|---:|---:|
| B | 0,086227 | 0,064672 | 0,108786 | 0,071999 |
| D | 0,094687 | 0,071382 | 0,118136 | 0,079064 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, alrededor de 4-6 GB dependiendo de la longitud de secuencia.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,6 GB de pesos; en 4 bits, aproximadamente 0,8 GB de pesos (no se publican cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para inferencia en BF16 o FP16; A100 y H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de GPU con 8 GB o mas.
- Opciones de despliegue: transformers con `trust_remote_code=True`, paquete ReadRec, text-generation-inference (segun tags). No se documenta soporte oficial de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReadRec-Qwen2.5-1.5B-Toys | 1,54B (+6.144 readouts) | No disponible | Recomendacion next-item (Toys_and_Games) | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B (base) | 1,54B | 32.768 tokens (segun Qwen2.5) | Generacion de texto general | Apache-2.0 | Hugging Face |
| Modelos de recomendacion secuencial clasicos (p. ej. SASRec, BERT4Rec) | Variable (decenas de millones) | Variable | Recomendacion next-item | Variable | Repositorios academicos |

La comparacion con recomendadores clasicos es cualitativa: no se dispone de resultados de esos modelos sobre el mismo split en la informacion proporcionada. No se han publicado comparaciones directas con otros LLMs afinados para recomendacion en la model card.

## Limitaciones y advertencias

- Modelo de investigacion: disenado para reproducir experimentos, no para uso en produccion ni como asistente general.
- Dominio unico: entrenado exclusivamente sobre Toys_and_Games del split Amazon 2018; no generaliza a otros catalogos sin reentrenamiento.
- Idioma: solo ingles segun la model card.
- Un solo seed: los resultados pueden no ser estadisticamente robustos; el autor lo advierte explicitamente.
- Sesgo de popularidad y cobertura: las salidas de ranking pueden reflejar la distribucion de popularidad y cobertura de los datos de entrenamiento.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir titulos que no existan en el catalogo; la model card no documenta mecanismos de restriccion al catalogo.
- Requiere codigo personalizado: la carga necesita `trust_remote_code=True` o el paquete ReadRec, lo que implica revisar `model.py` antes de ejecutarlo en entornos no confiables.
- Longitud de contexto: no documentada para este checkpoint; no debe asumirse la del modelo base sin verificacion.
- Licencia: Apache-2.0 permite uso comercial, pero la licencia del modelo base se incluye en LICENSE y debe respetarse; el uso comercial de un checkpoint de investigacion con un solo seed y dominio acotado no esta recomendado sin validacion adicional.
- Sin cuantizaciones oficiales publicadas: el usuario debe generarlas por su cuenta si las necesita.

## Enlaces

- Hugging Face: https://huggingface.co/LiZesheng/ReadRec-Qwen2.5-1.5B-Toys
- Repositorio de codigo y reproduccion: https://github.com/LIZESHENG13/ReadRec
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
