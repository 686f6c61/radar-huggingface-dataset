# MarxistLeninist/AGILLM-8B

## Resumen

AGILLM-8B es un modelo de lenguaje de 7.920 millones de parametros entrenado en formato binario (1-bit empaquetado) por el usuario de Hugging Face MarxistLeninist. El modelo se entrena con una tecnica denominada bintf2 (int8-latent sign training) sobre el corpus FineWeb-Edu y utiliza el tokenizador de DeepSeek con un vocabulario de 129.280 tokens. Su rasgo diferencial es que los pesos se exportan empaquetados a 1 bit, con un tamano aproximado de 1,1 GB por checkpoint, lo que lo situa en la linea de los modelos de precision ultrabaja orientados a inferencia eficiente en memoria.

El modelo se encuentra en fase de entrenamiento activo: la model card indica explicitamente que los checkpoints tempranos no son modelos utiles todavia. Las exportaciones se publican aproximadamente cada 500 pasos o 60 minutos, acompanadas de un fichero .receipt.json con hash sha256 y datos de procedencia, lo que facilita la trazabilidad de cada checkpoint.

Por su planteamiento (8B parametros a 1 bit, licencia "other", sin pipeline declarado ni idiomas especificados), AGILLM-8B es relevante como experimento abierto de cuantizacion extrema durante el entrenamiento, no como modelo listo para produccion. El repositorio ocupa 731,9 GB, coherente con la acumulacion de multiples exportaciones y estados intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); pesos empaquetados a 1 bit |
| Parametros totales | 7,92B (7.920 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | binaria 1-bit empaquetada (bintf2, int8-latent sign training); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | .pt (PyTorch) empaquetado a 1 bit; no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible describe un modelo de lenguaje de 7,92B parametros cuyos pesos se entrenan y exportan en formato binario de 1 bit empaquetado. El metodo de entrenamiento, bintf2, se define como "int8-latent sign training": el modelo mantiene representaciones latentes en int8 y deriva el signo para obtener los pesos binarios. No se detalla la arquitectura interna (numero de capas, dimensiones, tipo de atencion) ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

El corpus de entrenamiento es FineWeb-Edu. No se especifica el numero de tokens procesados, la composicion del dataset ni si hubo fases de RLHF o DPO. El tokenizador es el de DeepSeek, con un vocabulario de 129.280 tokens. Las exportaciones se realizan aproximadamente cada 500 pasos o 60 minutos, con nombres del tipo exports/agillm8b_bits_step<N>[_<fecha UTC>].pt y un fichero .receipt.json asociado que incluye sha256 y datos de procedencia. El codigo del entrenador esta disponible en el directorio trainers/ del repositorio.

## Capacidades

- Generacion de texto: el modelo esta disenado para modelado de lenguaje autoregresivo, aunque en su estado actual de entrenamiento no se garantiza ninguna capacidad util.
- Razonamiento, codigo y matematicas: no disponible; la model card no documenta capacidades especificas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Empaquetado a 1 bit: los pesos se exportan en formato binario empaquetado de aproximadamente 1,1 GB, lo que reduce drasticamente el espacio de almacenamiento frente a un modelo de 8B en FP16.

## Casos de uso

- Investigacion en cuantizacion extrema: el modelo sirve como banco de pruebas para estudiar el entrenamiento con pesos binarios (bintf2) y comparar la evolucion de la perdida a lo largo de los checkpoints publicados.
- Reproducibilidad de experimentos: los ficheros .receipt.json con sha256 y procedencia permiten verificar la integridad de cada exportacion y auditar el proceso de entrenamiento.
- Analisis de eficiencia de memoria: con pesos empaquetados de unos 1,1 GB por checkpoint, es adecuado para estudiar el coste de almacenamiento y transporte de modelos de 8B en regimen binario.
- Desarrollo de tooling de conversion: el formato .pt empaquetado a 1 bit puede emplearse para construir y validar pipelines de desempaquetado y carga en frameworks de inferencia.
- Educacion y divulgacion: sirve para ilustrar como se publican checkpoints intermedios durante el entrenamiento y como se documenta su procedencia.
- Evaluacion de estrategias de entrenamiento de bajo bit: util para comparar bintf2 con otras tecnicas de cuantizacion (QAT, 1.58-bit, etc.) en terminos de estabilidad y calidad de los checkpoints.
- No se recomienda su uso en produccion, atencion al cliente, generacion de codigo ni ninguna tarea que requiera un modelo funcional, dado que el entrenamiento sigue en curso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los pesos empaquetados ocupan aproximadamente 1,1 GB, pero el proceso de desempaquetado y la arquitectura subyacente condicionan el consumo real, que no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se confirma que el modelo pueda ejecutarse en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato .pt empaquetado a 1 bit no es directamente compatible con los runners habituales sin conversion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Estado |
|---|---|---|---|---|---|
| AGILLM-8B | 7,92B | no disponible | 1-bit empaquetado (bintf2) | other | Entrenamiento en curso |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (8B con pesos binarios) en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo en entrenamiento: la model card advierte que los checkpoints tempranos no son modelos utiles; no debe emplearse en produccion.
- Sesgos conocidos: no documentados; el entrenamiento sobre FineWeb-Edu puede heredar sesgos del corpus web filtrado, pero no se aportan analisis al respecto.
- Riesgo de alucinacion: no evaluado; al no existir benchmarks ni evaluaciones de calidad, se desconoce su comportamiento.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados.
- Licencia "other": las condiciones de uso comercial no estan detalladas en la informacion disponible; es necesario consultar el texto completo de la licencia antes de cualquier uso.
- Formato de pesos propietario: el empaquetado a 1 bit en .pt requiere tooling especifico del repositorio (trainers/) para su carga; no hay garantia de compatibilidad con ecosistemas estandar.
- Tamano del repositorio: 731,9 GB, lo que implica costes de almacenamiento y descarga considerables si se clona completo.
- Sin pipeline declarado ni descargas ni likes: la ausencia de validacion por parte de la comunidad reduce la confianza en su calidad actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarxistLeninist/AGILLM-8B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
