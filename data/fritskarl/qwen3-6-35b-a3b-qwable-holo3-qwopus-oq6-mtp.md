# fritskarl/Qwen3.6-35B-A3B-Qwable-Holo3-Qwopus-oQ6-mtp

## Resumen

Qwen3.6-35B-A3B-Qwable-Holo3-Qwopus-oQ6-mtp es una cuantizacion de 6 bits del modelo Qwen3.6-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.146.516.336 parametros totales. La cuantizacion la ha realizado el usuario fritskarl mediante la herramienta oQ (oMLX v0.4.4), que aplica cuantizacion de precision mixta, y parte del modelo original publicado por nightmedia en Hugging Face. El resultado es un artefacto en formato MLX safetensors pensado para inferencia en hardware Apple Silicon.

El interes de esta publicacion es practico: reduce el peso del checkpoint hasta unos 29,4 GB en el repositorio, lo que hace viable ejecutar un MoE de 35B parametros en equipos con memoria unificada de gama alta (Mac Studio, MacBook Pro con chip Max o Ultra). Al tratarse de una cuantizacion comunitaria y no de un modelo oficial, la informacion disponible se limita a los metadatos del repositorio y a la model card del autor; no hay datos publicados sobre composicion del dataset, proceso de entrenamiento ni evaluaciones de rendimiento.

La ficha describe lo que se puede verificar a partir de los metadatos y advierte explicitamente de todo lo que no esta documentado. Conviene tratar este modelo como un artefacto de despliegue derivado, no como una publicacion de investigacion con garantias de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen3_5_moe` segun el repositorio) |
| Parametros totales | 35.146.516.336 |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, grupo de 64, precision mixta (oQ / oMLX v0.4.4) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (libreria `mlx`) |
| Tamano del repositorio | 29,4 GB |
| Descargas / likes | 27 / 2 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos, identificado en los metadatos como `qwen3_5_moe`. Los 35.146.516.336 parametros totales corresponden al checkpoint cuantizado; el nombre del modelo incluye "A3B", convencion habitual en la familia Qwen MoE para indicar el numero de parametros activos por token (aproximadamente 3B), aunque este dato no aparece confirmado en la informacion disponible. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas del modelo base.

Lo unico documentado con certeza es el proceso de cuantizacion: se ha aplicado la herramienta oQ (oMLX v0.4.4) con cuantizacion de precision mixta a 6 bits y tamano de grupo 64, partiendo del modelo de nightmedia. La precision mixta implica que distintas capas o tensores reciben niveles de cuantizacion diferentes segun su sensibilidad, lo que suele preservar mas calidad que una cuantizacion uniforme al mismo numero medio de bits. No hay informacion sobre el impacto medido de esta cuantizacion en la perplejidad o en tareas downstream.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base Qwen3.6-35B-A3B, no verificadas en esta cuantizacion.
- Generacion de codigo y matematicas: esperable en la familia Qwen, sin datos publicados para este artefacto.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; los idiomas no figuran en los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.
- Inferencia en Apple Silicon via MLX: capacidad confirmada por el formato y la libreria del repositorio.

## Casos de uso

- Prototipado local en Mac: ejecutar un MoE de 35B parametros en un Mac Studio o MacBook Pro con memoria unificada suficiente (32 GB o mas) para experimentar con generacion de texto sin depender de la nube.
- Evaluacion comparativa de cuantizaciones: usar este checkpoint junto al modelo original de nightmedia para medir la perdida de calidad de la cuantizacion oQ a 6 bits frente a otras alternativas.
- Desarrollo de asistentes de codigo en local: si el modelo base conserva las capacidades de la familia Qwen, podria integrarse en editores o pipelines de revision de codigo que requieran privacidad de datos.
- Investigacion sobre MoE cuantizados: analizar el comportamiento de la precision mixta con grupo 64 en un modelo de 35B parametros y documentar el impacto en tareas concretas.
- Despliegue de bajo consumo en hardware Apple: servir el modelo con MLX para aplicaciones de escritorio que necesiten inferencia offline y no puedan usar GPUs dedicadas.
- Base para fine-tuning ligero: partir de este checkpoint cuantizado para experimentos de adaptacion en entornos con memoria limitada, siempre que la herramienta de entrenamiento soporte pesos MLX cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni ninguna otra metrica, ni comparaciones con el modelo original o con otras cuantizaciones.

## Requisitos de hardware

- VRAM / memoria unificada estimada: el repositorio ocupa 29,4 GB en disco; la inferencia en MLX requiere memoria unificada suficiente para los pesos mas el estado de activaciones y cache KV, por lo que se recomienda un minimo de 32 GB y, para contextos largos, 48-64 GB.
- GPU recomendadas: chips Apple Silicon de gama alta (M2 Max, M3 Max, M2 Ultra, M3 Ultra) con memoria unificada de 32 GB o superior.
- GPU NVIDIA: el formato MLX safetensors no es directamente compatible con CUDA; para NVIDIA habria que recurrir a otra cuantizacion del modelo base (GGUF, AWQ, etc.).
- Cabe en GPU consumer: no en el sentido habitual (RTX 4090 con 24 GB no es suficiente para los pesos completos en 6 bits); si cabe en equipos Apple con memoria unificada amplia.
- Opciones de despliegue: `mlx-lm` y el ecosistema oMLX, que es el entorno natural para estos pesos. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (oQ6-mtp) | 35,1B totales | no disponible | MLX safetensors 6 bits | no disponible | Hugging Face (27 descargas) |
| nightmedia/Qwen3.6-35B-A3B-Qwable-Holo3-Qwopus | 35,1B totales (base) | no disponible | safetensors (precision original) | no disponible | Hugging Face |
| Qwen3 MoE oficial (familia) | ~30B totales / ~3B activos | hasta 128K en variantes documentadas | safetensors, GGUF | Apache 2.0 en variantes oficiales | Hugging Face, ModelScope |

La comparativa con la familia oficial Qwen3 MoE es orientativa: no se ha confirmado que este artefacto derive de una version oficial ni que herede su licencia. Los datos de contexto y licencia del modelo base de nightmedia no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base de nightmedia antes de cualquier despliegue en produccion.
- Artefacto comunitario: la cuantizacion la ha realizado un tercero, no el equipo de Qwen; no hay garantias de calidad ni de fidelidad respecto al modelo original.
- Sin benchmarks: no hay evidencia publicada de que la cuantizacion a 6 bits preserve el rendimiento del modelo base en tareas concretas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se ha evaluado en este checkpoint.
- Sesgos: no documentados; se heredan del modelo base y de su dataset de entrenamiento, del que no hay informacion.
- Idiomas: no confirmados; no se debe asumir soporte multilingue sin verificacion.
- Contexto: longitud de ventana desconocida; planificar las aplicaciones sin asumir contextos largos.
- Compatibilidad limitada: el formato MLX restringe el despliegue a hardware Apple Silicon y al ecosistema mlx-lm/oMLX.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la integridad del repositorio y la procedencia de los pesos antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fritskarl/Qwen3.6-35B-A3B-Qwable-Holo3-Qwopus-oQ6-mtp
- Modelo base de nightmedia: https://huggingface.co/nightmedia/Qwen3.6-35B-A3B-Qwable-Holo3-Qwopus
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Perfil del autor en Hugging Face: https://huggingface.co/fritskarl
- Perfil del autor en X: https://x.com/FritsKarl
