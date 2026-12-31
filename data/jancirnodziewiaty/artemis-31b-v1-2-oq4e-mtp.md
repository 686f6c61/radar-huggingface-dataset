# jancirnodziewiaty/Artemis-31B-v1.2-oQ4e-mtp

## Resumen

Artemis-31B-v1.2-oQ4e-mtp es una cuantizacion mixta en formato MLX del modelo Artemis-31B-v1.2 de TheDrummer, publicada por el usuario jancirnodziewiaty. El checkpoint combina pesos en 4, 5 y 6 bits con grupos de 64, mas una fraccion en BF16, para un promedio efectivo de 5,167 bits por peso y un almacenamiento total de 19,094 GiB (20,502 GB). Incluye ademas un drafter MTP (multi-token prediction) procedente de TheDrummer/Artemis-31B-v1.2-MTP, pensado para decodificacion especulativa.

El modelo esta orientado a inferencia en Apple Silicon mediante la libreria MLX, con etiquetas de arquitectura gemma4 y un total logico de 31,743B pesos repartidos entre el modelo de lenguaje (30,704B), el modulo de vision (0,570B) y la cabeza MTP (0,470B). Su relevancia practica es que permite ejecutar un modelo de 31B multimodal con decodificacion acelerada en equipos con memoria unificada, sin depender de GPUs dedicadas.

La informacion disponible no incluye datos sobre licencia, idiomas, contexto ni entrenamiento del modelo base, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta gemma4) con cabeza MTP para decodificacion especulativa |
| Parametros totales | 31,743B (logicos): 30,704B lenguaje, 0,570B vision, 0,470B cabeza MTP |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit (grupo 64), affine 5-bit (grupo 64), affine 6-bit (grupo 64) y BF16; promedio efectivo 5,167 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El checkpoint deriva de TheDrummer/Artemis-31B-v1.2, un modelo multimodal con etiqueta de arquitectura gemma4 que integra un modulo de vision de 0,570B parametros. Sobre la arquitectura del modelo base no se han proporcionado detalles de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO: esos datos no estan disponibles.

La innovacion principal de esta publicacion es la cuantizacion mixta realizada con oQ (oMLX v0.8.5.dev1), que asigna 4 bits al 68,645% de los pesos (21,790B), 5 bits al 27,141% (8,615B), 6 bits al 0,937% (0,297B) y mantiene en BF16 el 3,278% (1,040B), con grupos de 64 elementos. Ademas se incorpora un drafter MTP de TheDrummer/Artemis-31B-v1.2-MTP (0,470B) para decodificacion especulativa, lo que permite proponer varios tokens por paso de verificacion en MLX. La version actual se re-cuantizo el 2026-11-29 con oMLX v0.8.5.dev1.

## Capacidades

- Generacion de texto en el modelo base; las capacidades concretas de razonamiento, codigo o matematicas no se detallan en la informacion disponible.
- Procesamiento de entrada visual mediante el modulo de vision de 0,570B parametros incluido en el checkpoint.
- Decodificacion especulativa con cabeza MTP incluida (multi-token prediction), que acelera la generacion en MLX.
- Ejecucion nativa en Apple Silicon a traves de la libreria mlx.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito o audio: no disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint ocupa 19,094 GiB, por lo que puede cargarse en equipos Apple Silicon de memoria alta (por ejemplo, 32 GB o mas) usando mlx y aprovechar la cuantizacion mixta para reducir el impacto en memoria frente a BF16.
- Prototipado rapido de aplicaciones multimodales en desarrollo local: el modulo de vision permite procesar imagenes junto con texto sin salir de un portatil Apple, lo que acelera iteraciones antes de llevar la aplicacion a produccion.
- Generacion acelerada con decodificacion especulativa: la cabeza MTP incluida reduce la latencia por token al proponer multiples tokens por paso, util en aplicaciones interactivas como asistentes de escritura o chat local.
- Evaluacion comparativa de cuantizaciones: investigadores que estudian el impacto de la cuantizacion mixta (4/5/6 bits) sobre el rendimiento pueden usar este checkpoint como punto de partida frente a otras variantes del mismo modelo base.
- Experimentos reproducibles en pipelines de investigacion: al estar publicado en MLX safetensors con distribucion de bits documentada, sirve como referencia reproducible para medir degradacion de calidad respecto al modelo original en tareas de generacion y vision.
- Despliegue en entornos sin GPU dedicada: equipos de desarrollo que no disponen de CUDA pueden ejecutar un modelo de 31B multimodal en Macs mediante MLX y el formato oQ.
- Base para destilacion o ajuste fino ligero en local: el checkpoint cuantizado, aunque no pensado para entrenamiento, puede usarse como fuente de evaluacion o para estudios de memoria en flujos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 19,094 GiB de pesos (20,502 GB), mas overhead de la libreria MLX y del drafter, que ya esta incluido en ese total. El repositorio ocupa 41,0 GB en disco, probablemente por versiones previas del checkpoint.
- Memoria unificada: al menos 24 GB recomendados para cargar el modelo completo con margen para contexto; 32 GB o mas para contextos largos.
- GPU dedicadas (CUDA): el formato MLX safetensors no es directamente compatible con CUDA; no se dispone de requisitos estimados para A100, H100 ni RTX 4090.
- GPU de consumo: no aplicable en el sentido habitual; el destino es Apple Silicon (M1/M2/M3/M4 con memoria unificada suficiente).
- Opciones de despliegue: mlx y oMLX (oQ). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, al tratarse de un formato MLX.
- Latencia y throughput: no disponibles; se espera mejora respecto a generacion autoregresiva estandar gracias a la decodificacion especulativa con MTP, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Artemis-31B-v1.2-oQ4e-mtp (este) | 31,743B logicos, 5,167 bits/peso efectivos | no disponible | no disponible | Hugging Face (MLX) |
| TheDrummer/Artemis-31B-v1.2 (base) | no disponible | no disponible | no disponible | Hugging Face |
| TheDrummer/Artemis-31B-v1.2-MTP (drafter) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con otros modelos cuantizados de la misma categoria; no disponible.

## Limitaciones y advertencias

- Licencia no disponible: antes de un uso comercial es imprescindible consultar la licencia del modelo base TheDrummer/Artemis-31B-v1.2, ya que la de este checkpoint no aparece en la informacion proporcionada.
- Formato MLX: no es ejecutable directamente en CUDA ni en la mayoria de stacks de servidor (vLLM, TGI) sin conversion; el despliegue en produccion en Linux con GPU no es directo.
- Cuantizacion mixta: el 3,278% de los pesos en BF16 y el resto en 4-6 bits implican posibles perdidas de calidad frente al modelo original; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; debe asumirse el riesgo habitual de los modelos de lenguaje de este tamano.
- Sesgos: no disponibles; no se documenta composicion del entrenamiento ni evaluaciones de sesgo.
- Idiomas y contexto: no disponibles; no se puede garantizar cobertura multilingue ni una ventana de contexto especifica.
- Actualizacion reciente: el checkpoint se re-cuantizo el 2026-11-29; versiones anteriores pueden estar obsoletas y el tamano del repositorio (41,0 GB) sugiere que puede contener ficheros de revisiones previas.
- Tarea no especificada: la etiqueta pipeline es "no disponible"; conviene verificar en el modelo base el tipo de tarea previsto.

## Enlaces

- Hugging Face: https://huggingface.co/jancirnodziewiaty/Artemis-31B-v1.2-oQ4e-mtp
- Modelo base: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Drafter MTP: https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
