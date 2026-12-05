# jancirnodziewiaty/Dark-Scarlett-27B-v3.0-oQ4e-mtp

## Resumen

Dark-Scarlett-27B-v3.0-oQ4e-mtp es una cuantizacion mixta del modelo Dark-Scarlett-27B-v3.0, publicada por el usuario jancirnodziewiaty. El checkpoint original lo desarrolla ReadyArt y emplea la arquitectura qwen3_5, con 27.781 millones de parametros totales. Esta version concreta ha sido generada con oQ (oMLX v0.7.3), una herramienta de cuantizacion de precision mixta orientada al ecosistema MLX de Apple, y esta pensada para ejecutarse en hardware Apple Silicon mediante la libreria mlx.

El interes de esta ficha radica en su estrategia de cuantizacion: no aplica un esquema uniforme de 4 bits, sino que distribuye los pesos entre precisiones de 4, 5, 6 y 8 bits, manteniendo ademas un 1,857% de los pesos en BF16. El resultado es un checkpoint de 17,5 GB con un promedio efectivo de 5,044 bits por peso, lo que reduce el peso del modelo respecto al original en BF16 (que rondaria los 55 GB) a costa de una perdida de precision controlada por capas.

El modelo incorpora ademas una cabeza MTP (multi-token prediction) de 425 millones de parametros y un modulo de vision de 461 millones, lo que sugiere capacidades multimodales y decodificacion especulativa. La informacion publicada no detalla el contexto maximo, los idiomas ni la licencia, por lo que estos datos deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, segun tag del repositorio) |
| Parametros totales | 27.781.427.952 (27,781B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta oQ: affine 4-bit (69,807%), 5-bit (23,680%), 6-bit (4,615%), 8-bit (0,041%) y BF16 (1,857%), todos con grupo 64 salvo BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Precision efectiva media | 5,044 bits/peso |
| Tamano del repo | 17,5 GB (16,314 GiB) |
| Desglose de almacenamiento | LM: 26,896B / 15,155 GiB; vision: 0,461B / 0,858 GiB; cabeza MTP: 0,425B / 0,301 GiB |
| Modelo base | ReadyArt/Dark-Scarlett-27B-v3.0 |
| Herramienta de cuantizacion | oQ (oMLX v0.7.3) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un modelo entrenado desde cero. La arquitectura subyacente se etiqueta como qwen3_5, lo que apunta a una familia de transformers densos de Qwen con 27,8B de parametros. El repositorio incluye tres componentes diferenciados: el modelo de lenguaje (26,896B), un modulo de vision (0,461B) y una cabeza MTP de prediccion multi-token (0,425B). La presencia de vision y de MTP indica un modelo multimodal con soporte de decodificacion especulativa mediante prediccion de multiples tokens por paso.

La cuantizacion se realizo con oMLX v0.7.3 y el esquema oQ de precision mixta. Los pesos se almacenan en formato affine con grupo de 64, distribuyendo la precision segun la sensibilidad de cada tensor: la mayor parte (69,807%) queda en 4 bits, un 23,680% en 5 bits, un 4,615% en 6 bits y un 1,857% se conserva en BF16, presumiblemente en capas criticas como embeddings, normas o cabezas de atencion. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens procesados ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el modelo de lenguaje base, con 26,896B de parametros.
- Procesamiento de imagenes mediante el modulo de vision de 461M de parametros (capacidad multimodal inferida del desglose de pesos).
- Decodificacion especulativa mediante la cabeza MTP, que predice varios tokens por paso para acelerar la inferencia.
- Cuantizacion mixta que preserva capas sensibles en BF16, lo que ayuda a mantener la coherencia en tareas de razonamiento.
- Soporte de tool calling y agentes: no disponible en la informacion publicada.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint de 17,5 GB cabe en equipos con 24-32 GB de memoria unificada, lo que permite ejecutar un modelo de 27,8B en un portatil o Mac mini sin GPU dedicada.
- Prototipado de asistentes multimodales: el modulo de vision permite experimentar con tareas de imagen-texto en local antes de escalar a infraestructura cloud.
- Generacion de texto asistida en flujos de trabajo offline: al ser un modelo MLX, se integra en aplicaciones macOS que requieren privacidad de datos sin enviar contenido a servicios externos.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia para comparar el esquema oQ de precision mixta frente a cuantizaciones uniformes de 4 bits en terminos de calidad y velocidad.
- Aceleracion de inferencia con MTP: la cabeza de prediccion multi-token permite medir el impacto de la decodificacion especulativa en throughput sobre hardware Apple.
- Investigacion en eficiencia de memoria: util para estudiar como afecta la distribucion de bits por capa a la perplejidad y a tareas de razonamiento.
- Despliegue en entornos con restricciones de memoria: 16,3 GiB de almacenamiento efectivo frente a los ~55 GB del modelo en BF16 facilitan su uso en estaciones de trabajo modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: el checkpoint ocupa 16,314 GiB en disco y requiere al menos esa cantidad de memoria unificada para cargarse; en la practica se recomienda 24 GB o mas para dejar margen a la cache KV.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) por el uso de la libreria mlx. No es compatible con CUDA ni con GPUs NVIDIA.
- Consumer GPU: no aplica en el sentido tradicional; el equivalente seria un Mac con memoria unificada de 24-32 GB o superior.
- Opciones de despliegue: mlx y mlx-lm en macOS; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado el formato especifico de cuantizacion oQ.
- Latencia y throughput: no disponibles en la informacion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Dark-Scarlett-27B-v3.0-oQ4e-mtp | 27,8B | no disponible | oQ mixta 4-8 bits + BF16 | no disponible | MLX (Apple) |
| Dark-Scarlett-27B-v3.0 (base) | 27,8B | no disponible | BF16 | no disponible | MLX / safetensors |
| Qwen3 32B (referencia de familia) | 32,8B | 128K (segun variante) | multiples | Apache 2.0 (variantes) | varias |

La comparacion con otras alternativas de la misma categoria no puede completarse con rigor porque la informacion proporcionada no incluye datos de contexto, licencia ni rendimiento del modelo base. Se recomienda consultar la model card de ReadyArt/Dark-Scarlett-27B-v3.0 para obtener esos datos antes de comparar.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio, lo que impide confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base.
- Al ser una cuantizacion de 5,044 bits efectivos, es esperable una degradacion de calidad frente al modelo en BF16, especialmente en tareas de razonamiento complejo y generacion de codigo largo.
- El modulo de vision y la cabeza MTP ocupan espacio adicional; no esta claro si la cuantizacion afecta por igual a ambos componentes.
- El modelo esta atado al ecosistema MLX y a Apple Silicon; no se puede desplegar en servidores con GPUs NVIDIA sin reconvertir los pesos.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones de fidelidad.
- No se dispone de informacion sobre sesgos, idiomas soportados ni limites de contexto, lo que dificulta evaluar su idoneidad en produccion multilingue.
- El autor indica que el checkpoint se re-cuantizo el 2026-11-02; versiones anteriores pueden presentar diferencias, por lo que conviene verificar el hash de descarga.
- El repositorio tiene solo 142 descargas y 0 likes, por lo que carece de validacion comunitaria significativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jancirnodziewiaty/Dark-Scarlett-27B-v3.0-oQ4e-mtp
- Modelo base: https://huggingface.co/ReadyArt/Dark-Scarlett-27B-v3.0
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
