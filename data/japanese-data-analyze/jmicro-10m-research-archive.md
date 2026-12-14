# japanese-data-analyze/JMicro-10M-research-archive

## Resumen

JMicro-10M-research-archive es un archivo de investigacion publicado por el usuario japanese-data-analyze en Hugging Face. Contiene tres checkpoints de un modelo de lenguaje base en japones entrenado desde cero (scratch) con aproximadamente 10 millones de parametros (10.001.152 exactamente), vocabulario de 4096 tokens y una longitud de contexto de 1024 tokens. No es un modelo terminado ni un modelo conversacional: es un registro de experimentos con pesos, configuracion, estado de entrenamiento y documentacion de fallos, conservado para poder retomar la investigacion en el futuro.

El autor declara explicitamente que el objetivo de calidad del modelo base no se alcanzo y que el entrenamiento esta detenido. Los tres checkpoints corresponden a distintas cantidades de entrenamiento (10B, 10,6B y 2B tokens de entrada) y a distintas estrategias (modelo base original, serie de investigacion con orden de fuentes y una variante con normalizacion de teacher y weight decay). En ninguno de los casos se superaron los criterios de aceptacion fijados por el autor: por ejemplo, el checkpoint staged-10p6b obtuvo 23/80 en consistencia y 26/80 en finalizacion adecuada.

La relevancia de este repositorio es documental y metodologica, no practica. Resulta util para investigadores interesados en el entrenamiento de modelos japoneses de muy baja escala, en la gestion de experimentos fallidos, en la trazabilidad de checkpoints (SHA256, provenance.json, training_state.pt) y en la evaluacion de modelos base pequenos. No debe confundirse con un modelo listo para produccion ni con un modelo de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer nativo propio (implementacion `jmicro.model.JMicroModel`), detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 10.001.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (el autor indica que no se realizo conversion ni cuantizacion) |
| Idiomas soportados | japones (ja) |
| Licencia | no disponible (el autor declara no haber otorgado una licencia nueva unificada para modelo y tokenizer) |
| Formato de pesos | `model.safetensors` nativo, `jmicro_config.json`, `training_state.pt`, `provenance.json` |

## Arquitectura y entrenamiento

El modelo es un transformer de ~10M de parametros entrenado desde cero, con vocabulario de 4096 tokens y contexto de 1024. La implementacion es propia (`jmicro.model.JMicroModel` y `jmicro.tokenizer.Tokenizer`), no compatible de forma directa con `AutoTokenizer` generico ni con SentencePiece en crudo, ya que el tokenizer aplica un contrato de "protected-byte" que no se reproduce con esos componentes estandar. El repositorio no ofrece la arquitectura detallada (numero de capas, dimensiones, atencion) en la informacion disponible.

El entrenamiento se realizo sobre datos japoneses con procedencia documentada: FineWeb2 Edu Japanese, FineWeb2, Common Crawl, narrativa y libros de texto, entre otros. El autor distingue entre el tamano del modelo (10M) y el volumen de entrenamiento de cada serie (10B, 10,6B y 2B tokens de entrada), y advierte que no deben sumarse entre series. Los tres checkpoints conservados son: `web-10b` (modelo del WebUI local original, con problemas de repeticion, consistencia y parada), `staged-10p6b` (serie de investigacion con orden de fuentes, 23/80 de consistencia y 26/80 de finalizacion adecuada) y `teacher-decay-2b` (normalizacion de teacher y weight decay, mejora de BPB pero solo 3/80 de consistencia). No se realizo RLHF, DPO ni SFT en esta version; el autor menciona un modelo SFT separado publicado el 2026-10-18. Tampoco se hizo conversion a formato Hugging Face Transformers ni cuantizacion.

## Capacidades

- Generacion de texto en japones a nivel de modelo base, sin ajuste conversacional.
- Razonamiento y coherencia limitados: los propios criterios de evaluacion del autor no se alcanzaron.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Multilingue: solo japones declarado.
- Capacidad de inspeccion y reproduccion: el repositorio incluye `inspect_model.py` para cargar el modelo en CPU y verificar el forward.

## Casos de uso

- Investigacion sobre entrenamiento de modelos japoneses de muy baja escala: el repositorio conserva pesos, configuracion, estado del optimizador, scheduler y RNG, lo que permite estudiar curvas de entrenamiento y decisiones de diseno en un modelo de 10M parametros.
- Estudio de fallos y analisis de repeticion: los checkpoints `web-10b` y `staged-10p6b` documentan problemas de repeticion, consistencia y parada, utiles para investigar tecnicas de mitigacion en modelos pequenos.
- Reproducibilidad de experimentos: `provenance.json` y `SHA256SUMS` permiten verificar la integridad de los pesos y rastrear el checkpoint de origen, adecuado para auditorias metodologicas.
- Docencia y formacion: un modelo de 10M con contexto de 1024 y documentacion exhaustiva sirve como ejemplo didactico de pipeline completo (tokenizer, entrenamiento, evaluacion, archivado).
- Pruebas de infraestructura de inferencia en CPU: el script de inspeccion carga el modelo y el tokenizer en CPU, lo que permite validar entornos y dependencias sin GPU.
- Base para experimentos de continuacion de entrenamiento: el autor senala que es posible entrenar con nuevos materiales o investigar los pesos, aunque no se puede reanudar exactamente desde el mismo punto sin restaurar datos y sampler originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas internas de evaluacion:

| Checkpoint | Tokens de entrenamiento | Consistencia | Finalizacion adecuada |
|---|---|---|---|
| `web-10b` | 10B | con problemas (sin cifra) | con problemas (sin cifra) |
| `staged-10p6b` | ~10,6B | 23/80 | 26/80 |
| `teacher-decay-2b` | 2B | 3/80 | no disponible |

El autor indica que el checkpoint `teacher-decay-2b` mejoro BPB pero no la consistencia, y que los criterios de aceptacion no se alcanzaron en ningun caso.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 10M de parametros; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; el autor proporciona un script de inspeccion que funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en todas las gamas actuales.
- Opciones de despliegue: carga nativa mediante `jmicro.model.JMicroModel.load` y `jmicro.tokenizer.Tokenizer`; no se ha verificado compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el autor advierte que `AutoTokenizer` generico no reproduce el contrato del tokenizer.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de ~10M de parametros en japones, y las alternativas habituales de esa escala no se detallan en la model card.

## Limitaciones y advertencias

- Modelo base no terminado: el autor declara que el objetivo de calidad no se alcanzo y que el entrenamiento esta detenido.
- No es un modelo conversacional: no debe usarse como chatbot ni en atencion al cliente.
- Problemas documentados de repeticion, consistencia y parada en los checkpoints publicados.
- Contexto muy limitado (1024 tokens) y vocabulario reducido (4096 tokens), lo que restringe la calidad en textos largos o vocabulario especializado.
- Solo japones; no se declara soporte de otros idiomas.
- Licencia no disponible: el autor indica que no ha otorgado una licencia unificada nueva, por lo que el uso comercial no esta garantizado y requiere revision legal.
- Procedencia de datos: el autor advierte que la licencia de los datos de entrenamiento (FineWeb2, Common Crawl, etc.) no debe interpretarse como garantia de derechos sobre el modelo.
- No se ha realizado conversion a Transformers, cuantizacion ni SFT en esta version; los formatos nativos requieren el codigo del repositorio.
- Riesgo de alucinacion y baja fiabilidad en produccion: no apto para despliegues reales sin validacion exhaustiva.
- El repositorio no incluye datos, shards ni estado del sampler, por lo que no se puede reanudar el entrenamiento exactamente desde el mismo punto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japanese-data-analyze/JMicro-10M-research-archive
- Modelo SFT de investigacion (2026-10-18): https://huggingface.co/japanese-data-analyze/JMicro-10M-chat-research-20261018
- Documentacion del proyecto (rutas dentro del repositorio): `project/docs/125_project_retrospective.md`, `project/docs/autonomous_status.md`, `project/docs/123_base_teacher_decay_2b_results.md`, `project/docs/124_base_recovery_plan.md`, `project/docs/README.md`
- Registros de experimentos: `project/docs/retrospective/experiment_records.json`, `research/evaluation_summary.json`, `research/decision.json`
- Manifiestos de integridad: `archive_manifest.json`, `SHA256SUMS`
- Revision de referencia del README original: `853d52d2323653331b610249912fbe25615615fc`
