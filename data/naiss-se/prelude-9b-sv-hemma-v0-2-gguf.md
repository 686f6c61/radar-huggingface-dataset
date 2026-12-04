# naiss-se/prelude-9b-sv-hemma-v0.2-GGUF

## Resumen

Prelude 9B Hemma v0.2 es un modelo de generacion de texto de 9.093.567.488 parametros (aproximadamente 9B), afinado para sueco mediante SFT sobre el modelo base de OpenEuroLLM `Prelude-SFT-Propella-Excellent-v0.2`. Lo desarrolla el colectivo naiss-se en colaboracion con Renaissance Labs, y esta pensado para ejecutarse en dispositivo (on-device) gracias a sus cuantizaciones GGUF, que lo hacen compatible con Ollama, LM Studio y llama.cpp.

El repositorio que nos ocupa contiene exclusivamente las cuantizaciones GGUF del modelo original en formato MLX con adaptadores LoRA. Resuelve el problema de desplegar un modelo especializado en sueco en hardware de consumo, con dos variantes: Q4_K_M (5,3 GB) para equipos con 8-16 GB de RAM y Q6_K (7,0 GB) para maquinas con 16 GB o mas.

Su relevancia actual radica en que forma parte del ecosistema OpenEuroLLM, una iniciativa europea de modelos abiertos, y en que ofrece un modelo conversacional bilingue sueco-ingles con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El contexto, la composicion exacta del dataset de entrenamiento y los detalles de arquitectura interna no estan especificados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de OpenEuroLLM Prelude-SFT-Propella-Excellent-v0.2) |
| Parametros totales | 9.093.567.488 (~9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,3 GB), Q6_K (7,0 GB) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); modelo base en MLX con adaptadores LoRA |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del modelo `Prelude-SFT-Propella-Excellent-v0.2` de OpenEuroLLM, realizado sobre el dataset `RenaissanceLabsEU/hemma-sv-sft-v0.2`. El repositorio actual solo distribuye las cuantizaciones GGUF del modelo resultante; los pesos originales en MLX y los adaptadores LoRA se publican en el repositorio base `naiss-se/prelude-9b-sv-hemma-v0.2`.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna (tipo de transformer, atencion, etc.) mas alla de que se trata de un modelo de generacion de texto de aproximadamente 9B parametros. La innovacion principal del repositorio es la publicacion de cuantizaciones optimizadas para inferencia local con llama.cpp y Ollama.

## Capacidades

- Generacion de texto conversacional en sueco e ingles.
- Ajuste especifico para sueco mediante SFT sobre dataset curado (`hemma-sv-sft-v0.2`).
- Ejecucion local en dispositivo mediante GGUF (Ollama, LM Studio, llama.cpp).
- Soporte de conversaciones multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en sueco para atencion al ciudadano: el modelo puede gestionar dialogos multi-turno en sueco con calidad cercana a la perdida gracias a la cuantizacion Q6_K, adecuado para desplegar en portales publicos o intranets sin depender de la nube.
- Procesamiento de texto en el ambito de la administracion publica sueca: redaccion y resumen de documentos oficiales, aprovechando el ajuste especifico sobre corpus sueco del dataset hemma.
- Despliegue on-device en portatiles: con la variante Q4_K_M (5,3 GB) el modelo cabe en equipos con 8-16 GB de RAM, lo que permite prototipado rapido por desarrolladores sin GPU dedicada.
- Educacion y formacion: generacion de explicaciones y material didactico en sueco, como el ejemplo de la model card sobre el principio de publicidad de la administracion sueca.
- Investigacion en PLN nordica: servir de base para experimentos de evaluacion o ajuste adicional en sueco, dado que los adaptadores LoRA estan disponibles en el repositorio base.
- Traduccion y asistencia bilingue sueco-ingles: el modelo soporta ambos idiomas, util para equipos que trabajan con documentacion en las dos lenguas.
- Integracion en pipelines locales de generacion de contenido: mediante llama.cpp u Ollama se puede desplegar en entornos sin conexion a internet, relevante por requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere aproximadamente 5,3 GB de pesos; Q6_K aproximadamente 7,0 GB. Hay que anadir el overhead de contexto y de la propia aplicacion (tipicamente 1-2 GB adicionales).
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, cualquier GPU con 8 GB o mas de VRAM puede ejecutar la variante Q4_K_M; para Q6_K se recomienda 10-12 GB o mas.
- Cabe en GPU de consumo: si. Una RTX 3060 de 12 GB o superior puede ejecutar ambas variantes; la Q4_K_M es viable en GPUs de 8 GB.
- Opciones de despliegue: Ollama (`ollama run hf.co/naiss-se/prelude-9b-sv-hemma-v0.2-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Prelude 9B Hemma v0.2 | ~9B | no disponible | sv, en | Apache 2.0 | GGUF / MLX |
| OpenEuroLLM Prelude-SFT-Propella-Excellent-v0.2 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos directamente comparables de la misma familia o tamano para establecer una comparativa con datos de rendimiento.

## Limitaciones y advertencias

- El modelo esta especializado en sueco e ingles; su rendimiento en otros idiomas, incluido el castellano, no esta documentado y probablemente sea limitado.
- No se han publicado evaluaciones de sesgo, toxicidad ni alucinacion para este ajuste concreto.
- Al ser un ajuste SFT sobre un dataset especifico (`hemma-sv-sft-v0.2`), puede heredar sesgos del corpus de entrenamiento y del modelo base.
- La longitud de contexto no esta especificada; conviene verificarla experimentalmente antes de usarla en produccion con documentos largos.
- Las cuantizaciones Q4_K_M y Q6_K introducen perdida de calidad respecto a los pesos originales en MLX; para maxima fidelidad debe usarse el repositorio base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base de OpenEuroLLM por si impusieran requisitos adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento real.
- No hay datos de benchmarks que permitan estimar su calidad frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/naiss-se/prelude-9b-sv-hemma-v0.2-GGUF
- Modelo base (MLX + LoRA): https://huggingface.co/naiss-se/prelude-9b-sv-hemma-v0.2
- Dataset de entrenamiento: https://huggingface.co/datasets/RenaissanceLabsEU/hemma-sv-sft-v0.2
- Recipe: https://learn.renaissancelabs.eu/recipes/prelude-9b-sv-hemma-v0.1/
- Skill train-at-home: https://skills.renaissancelabs.eu/skill/train-at-home/
