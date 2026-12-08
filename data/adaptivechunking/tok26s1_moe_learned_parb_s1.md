# AdaptiveChunking/tok26s1_moe_learned_parB_s1

## Resumen

tok26s1_moe_learned_parB_s1 es un modelo experimental de investigación desarrollado por AdaptiveChunking, centrado en el estudio de la tokenización dinámica a nivel de byte mediante una arquitectura H-Net con enrutamiento tipo mezcla de expertos (MoE). No es un modelo de lenguaje conversacional al uso, sino un artefacto de investigación sobre cómo segmentar y procesar secuencias de bytes de forma adaptativa, entrenado con el framework beetle-hnet bajo un objetivo de paridad y una programación por fases denominada B. El modelo se distribuye en múltiples ramas de checkpoint siguiendo una programación logarítmica en base 2.

El modelo tiene 23.045.125 parámetros totales almacenados en formato safetensors y fue entrenado durante 5.855 pasos con lotes de 32 secuencias de 1.024 bytes, sobre seis idiomas: inglés, turco, ruso, hindi, tailandés y chino. Su relevancia es puramente investigadora: explora alternativas byte-level a la tokenización subword convencional y el uso de enrutadores MoE para el chunking dinámico.

La información pública disponible es muy limitada: no se han publicado benchmarks, no consta pipeline declarado y las descargas y likes son cero en el momento de la consulta. El repositorio ocupa 16,9 GB, un tamaño desproporcionado respecto a los 23 millones de parámetros, lo que se explica por el almacenamiento de múltiples ramas de checkpoint con estado completo del entrenador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net con enrutador MoE (`architecture=hnet_moe_router`), procesamiento byte-level con chunking dinámico |
| Parametros totales | 23.045.125 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con secuencias de 1.024 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (según datos de entrenamiento) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con tensores atados mapeados vía `config.json["tied_weights"]`), más `checkpoint.pt` de PyTorch para estado resumible |

## Arquitectura y entrenamiento

La arquitectura es una H-Net (red jerárquica) con enrutador de mezcla de expertos y procesamiento a nivel de byte, implementada en el repositorio beetle-hnet. El modelo emplea chunking dinámico, es decir, la segmentación de la secuencia de bytes no es fija sino que se aprende, y el enrutador MoE decide cómo asignar los chunks procesados a los distintos expertos. El objetivo de entrenamiento es de paridad (`objective=parity`) con una programación por fases B y un mecanismo de dechunking basado en media móvil exponencial (`dechunk=ema`).

El entrenamiento se realizó durante 5.855 pasos con lotes de 32 secuencias de 1.024 bytes, sobre un conjunto multilingüe de seis idiomas. El repositorio organiza los checkpoints en ramas `step-N` siguiendo una programación logarítmica en base 2 (0, 1, 2, 4, 6, 8, 16, ..., 2^k desde el inicio de cada fase objetivo, más el paso final). Cada rama contiene `model.safetensors`, `config.json`, `training_config.yaml` y el estado completo del entrenador en `training_state/checkpoint.pt`. La rama `main` contiene los pesos y la configuración del último paso, además de `log.jsonl`, `final.json` y, una vez finalizado el entrenamiento, las sondas de frontera FLORES+ en `probe/`. No consta información sobre volumen total de tokens, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Procesamiento de texto a nivel de byte con segmentación adaptativa aprendida (chunking dinámico).
- Enrutamiento mediante mezcla de expertos para distribuir chunks entre subredes especializadas.
- Cobertura multilingüe limitada a los seis idiomas de entrenamiento: inglés, turco, ruso, hindi, tailandés y chino.
- Sondas de evaluación de fronteras de chunk sobre FLORES+ (disponibles en `probe/` tras finalizar el entrenamiento).
- Capacidad de reanudación del entrenamiento desde cualquier rama `step-N` mediante el estado completo del entrenador.
- No consta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No consta capacidad de generación de texto conversacional; el objetivo declarado es de paridad, no de modelado de lenguaje autoregresivo estándar.

## Casos de uso

- Investigación en tokenización byte-level: el modelo sirve como banco de pruebas para comparar segmentación dinámica aprendida frente a tokenizadores subword fijos (BPE, SentencePiece) en los seis idiomas entrenados.
- Estudio de enrutamiento MoE aplicado a chunking: permite analizar cómo el enrutador distribuye chunks de distinta longitud o composición entre expertos, útil para investigación en arquitecturas condicionalmente dispersas.
- Evaluación de fronteras de chunk multilingüe: las sondas FLORES+ permiten medir la calidad de las fronteras de segmentación en lenguas con sistemas de escritura diversos (latino, cirílico, devanagari, tailandés, han).
- Reproducción de experimentos: el estado completo del entrenador en cada rama `step-N` facilita la reproducibilidad y la reanudación exacta de experimentos de investigación.
- Análisis de programación de entrenamiento por fases: la programación logarítmica en base 2 permite estudiar la evolución del modelo en puntos concretos del entrenamiento y comparar fases objetivo.
- Base para experimentos de compresión o destilación: con solo 23 millones de parámetros, es viable ejecutarlo en CPU o GPU de gama baja para prototipado rápido de variantes de tokenización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 23 millones de parámetros en precisión completa (fp32) el peso ronda los 92 MB; en fp16 unos 46 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; también es viable en CPU para prototipado.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 3060, RTX 4090, etc.) e incluso en hardware integrado.
- Opciones de despliegue: al ser un modelo de investigación con arquitectura H-Net personalizada, no es compatible directamente con vLLM, TGI, llama.cpp u Ollama. Requiere cargar los pesos con PyTorch y el código de beetle-hnet.
- Latencia y throughput estimados: no disponible. El tamaño del repositorio (16,9 GB) corresponde a las múltiples ramas de checkpoint con estado del entrenador, no al modelo en sí, que es muy ligero.

## Comparativa con modelos similares

No disponible. No se conocen modelos públicos directamente comparables en la categoría de H-Net byte-level con enrutador MoE para chunking dinámico. Como referencia de orden de magnitud, modelos de tokenización byte-level experimentales como ByT5 (Google) operan en un rango de parámetros distinto y con arquitectura transformer estándar, pero no se dispone de datos de rendimiento de este modelo para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tok26s1_moe_learned_parB_s1 | 23 M | no disponible | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigación sin benchmarks publicados: no hay evidencia de calidad en tareas downstream.
- No es un modelo conversacional ni de generación de texto general; su objetivo es de paridad sobre chunking, por lo que no debe evaluarse como un LLM.
- Cobertura lingüística limitada a seis idiomas; no se garantiza comportamiento en otras lenguas.
- Riesgo de alucinación y sesgos: no evaluado ni documentado por el autor.
- Dependencia de código externo (beetle-hnet) para cargar y ejecutar el modelo; no hay integración con frameworks de inferencia estándar.
- El repositorio de 16,9 GB incluye estados completos del entrenador, lo que complica su descarga y almacenamiento si solo se necesitan los pesos.
- Licencia apache-2.0 permite uso comercial, pero al tratarse de un artefacto de investigación sin validación, no se recomienda su uso en producción.
- No consta información sobre límites de contexto efectivos más allá de las secuencias de 1.024 bytes usadas en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_moe_learned_parB_s1
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
