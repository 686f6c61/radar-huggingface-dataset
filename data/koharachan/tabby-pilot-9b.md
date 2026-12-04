# koharachan/tabby-pilot-9b

## Resumen

Tabby es un modelo de lenguaje de tipo decoder-only con mezcla de expertos dispersa (sparse MoE) entrenado desde cero por el usuario koharachan y publicado en Hugging Face bajo el identificador `koharachan/tabby-pilot-9b`. El checkpoint contiene exclusivamente los pesos del modelo en bf16, distribuidos en cinco shards de safetensors, y se presenta explicitamente como un artefacto de investigacion mas que como un modelo listo para produccion.

La arquitectura destaca por una configuracion poco convencional: solo 12 capas con una anchura oculta de 1024, pero 256 expertos por capa dispersa y 4 expertos activados por token, lo que da lugar a 9.186.130.736 parametros totales con un vocabulario muy reducido de 8192 tokens y una longitud de contexto de 16.384 tokens. El checkpoint corresponde al paso 200 de entrenamiento, un dato que sugiere un estado muy temprano del proceso formativo.

Su relevancia es limitada pero concreta: sirve como referencia para quienes investigan arquitecturas MoE de grano fino con muchas expertos y pocas capas, y como prueba de concepto de exportacion de pesos con nombres de pagina de entrenamiento (`block.000.attention.0`, `vocab.0000`) que requieren el paquete `tabby` para reconstruir el layout paginado. No se dispone de informacion sobre licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos dispersa |
| Parametros totales | 9.186.130.736 |
| Parametros activos | 4 expertos por token sobre 256 por capa dispersa (parametros activos exactos no disponibles) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16, 5 shards, 18.372.261.472 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atencion convencional y capas dispersas de mezcla de expertos. Cada capa dispersa contiene 256 expertos y enruta cada token hacia 4 de ellos, una configuracion de grano fino que busca aumentar la capacidad total sin disparar el coste computacional por token. La red tiene 12 capas, anchura oculta de 1024 y un vocabulario de 8192 entradas, dimensiones que apuntan a un modelo compacto en profundidad pero muy ancho en capacidad experta.

El checkpoint publicado corresponde al paso 200 de entrenamiento y contiene unicamente los pesos, sin estado del optimizador ni el layout de entrenamiento paginado. Los tensores conservan los nombres de pagina originales, de modo que es necesario usar el paquete `tabby` junto con el `config.json` del repositorio para reconstruir la disposicion paginada antes de la inferencia. No se han publicado detalles sobre el corpus de entrenamiento, el numero de tokens procesados ni si hubo etapas de RLHF o DPO; la model card solo advierte de que el modelo puede reproducir sesgos de su corpus.

## Capacidades

- Generacion de texto autoregresiva basica, condicionada por el estado temprano del entrenamiento (paso 200).
- Razonamiento y conocimiento factual: no verificados; no hay evaluaciones publicadas.
- Generacion de codigo y matematicas: no documentada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el vocabulario de 8192 tokens limita severamente la cobertura linguistica.
- Modo thinking, vision o audio: no disponible.
- Contexto de 16.384 tokens para entradas largas, aunque sin garantias de calidad en esa longitud.

## Casos de uso

- Investigacion de arquitecturas MoE: el modelo permite estudiar el comportamiento de 256 expertos con 4 activos por token en una red de solo 12 capas, util para analizar enrutamiento y balanceo de carga en laboratorio.
- Pruebas de exportacion y reconstruccion de layouts paginados: sirve para validar el flujo de trabajo con el paquete `tabby` y el `config.json` antes de aplicarlo a checkpoints mayores.
- Experimentos de tokenizacion con vocabulario reducido: su vocabulario de 8192 tokens permite medir el impacto de una tokenizacion agresiva en tareas controladas de generacion.
- Benchmarking de infraestructura de inferencia MoE: util para medir latencia y consumo de memoria de un MoE de 9.186 millones de parametros totales con activacion dispersa en GPUs de laboratorio.
- Educacion y divulgacion: ejemplo practico de checkpoint intermedio con nombres de tensor no estandar, adecuado para explicar el ciclo de vida de un entrenamiento desde cero.
- Reproduccion de experimentos academicos: base para comparar curvas de entrenamiento tempranas frente a checkpoints en pasos posteriores, siempre que el autor los publique.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18,4 GB solo para pesos, mas memoria para activaciones, cache KV y buffers de enrutamiento; en la practica se recomienda al menos 24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 9,2 GB para pesos, con overhead adicional; en 4 bits, unos 4,6 GB, aunque no se han publicado conversiones oficiales.
- GPU recomendadas: A100 40 GB u 80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090 o 4080 para cuantizaciones de 8 o 4 bits si se generan.
- Cabe en GPU de consumo: si, en RTX 4090 con bf16 ajustado y en GPUs de 16-24 GB con cuantizacion, siempre que se resuelva la reconstruccion del layout paginado.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI; el flujo previsto es el paquete `tabby` con el `config.json` del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tabby pilot 9b | 9.186.130.736 | 16.384 | no disponible | Hugging Face, pesos bf16 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria con la que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Checkpoint en el paso 200 de entrenamiento: la calidad de generacion es presumiblemente muy limitada y no apta para uso en produccion.
- Ausencia total de evaluaciones publicadas: no hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra tarea.
- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribucion.
- Idiomas no declarados y vocabulario de 8192 tokens: cobertura linguistica muy restringida, especialmente fuera del ingles.
- Riesgo elevado de alucinacion y de reproducir sesgos del corpus, segun advierte la propia model card.
- Pesos con nombres de pagina de entrenamiento: requieren el paquete `tabby` y el `config.json` para reconstruir el layout; no son cargables directamente con librerias estandar como transformers.
- No se incluye estado del optimizador ni layout de entrenamiento, lo que dificulta reanudar el entrenamiento desde este checkpoint.
- Contexto de 16.384 tokens sin validacion empirica de su uso efectivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koharachan/tabby-pilot-9b
