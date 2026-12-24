# Morrowmake/Qwen4-35B-A3B-FITQ2-3.75bpw

## Resumen

Qwen4-35B-A3B-FITQ2-3.75bpw es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Morrowmake. Se trata de una version comprimida con el esquema FITQ 2.0 (formato `2.0-dev`, repartido en 18 shards) que reduce el modelo original a una media de 3,75 bits por peso (bpw) mediante una asignacion de precision heterogenea: desde 2,50 bpw en las capas menos sensibles hasta 8,00 bpw en los tensores mas criticos. El resultado ocupa 54,96 GB en disco, con 16,78 GB de pesos destinados a GPU (15,86 GB de texto, 0,32 GB de vision y 0,61 GB del drafter MTP) y 38,15 GB en tablas alojadas en host.

El modelo mantiene el pipeline image-text-to-text, por lo que conserva capacidad de vision del modelo base, y la cuantizacion de activaciones usa `A8` dinamico con bloques de 128. El repo se publico el 23 de diciembre de 2026 y no registra descargas ni likes en los metadatos proporcionados. La licencia declarada es Apache 2.0, heredada del modelo base.

Su relevancia para desarrolladores radica en que permite desplegar un modelo de la familia Qwen4 con capacidad multimodal en un unico dispositivo de 24 GB (gracias a los 16,78 GB de pesos GPU activos y a la separacion de las tablas exactas en host), algo inviable con los pesos originales de 25.737.977.224 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (mezcla de expertos, segun el tag del Hub) |
| Parametros totales | 25.737.977.224 (pesos completos, metadatos del Hub); nominal en el nombre del repo: 35B |
| Parametros activos | No disponible (el nombre indica A3B, pero no se detalla en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 (`fq2p5`, `fq3`, `fq3p5`, `fq4`, `fq4p5`, `fq5`, `fq5p5`, `fq6`, `plain8`); activaciones `A8` dinamicas en bloques de 128; media 3,75 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 shards, 54,96 GB en disco; 16,78 GB de pesos GPU + 38,15 GB de tablas exactas en host) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B presenta una arquitectura identificada por el tag `qwen4_moe`, es decir, una mezcla de expertos. Incluye un modulo de vision (0,32 GB de pesos) y un drafter MTP (multi-token prediction, 0,61 GB) para decodificacion especulativa. El autor no documenta la arquitectura interna, el numero de capas, dimensiones o la configuración exacta de expertos.

En cuanto al entrenamiento del modelo base, no hay informacion disponible en los metadatos proporcionados sobre volumen de tokens, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni procesos de ajuste. La cuantizacion FITQ 2.0 reparte la precision de manera no uniforme segun la sensibilidad de cada tensor: el 37,2% del peso esta en `fq3p5` (3,50 bpw) y el 32,7% en `fq4` (4,00 bpw), mientras que solo el 2,9% queda en `fq2p5` (2,50 bpw) y el 1,3% se conserva a 8,00 bpw. Declara compatibilidad con tensor parallelism TP=1, TP=2 y TP=4.

## Capacidades

- Modelo multimodal image-text-to-text: admite imagenes y texto como entrada, segun `pipeline_tag`.
- Generacion de texto y conversacion (capacidad esperada del modelo base, no detallada).
- Decodificacion especulativa con drafter MTP propio incluido en la cuantizacion.
- Compatibilidad con tensor parallelism nativo (TP=1, 2 y 4).
- Verificacion de integridad de la cuantizacion con `fitq verify .`.
- Soporte de tool calling, agentes, razonamiento multi-paso, matematicas y codigo: no disponible en la informacion proporcionada.
- Idiomas y capacidades multilingues: no disponible.

## Casos de uso

- Despliegue multimodal en una sola GPU de 24 GB: los 16,78 GB de pesos GPU (incluido el modulo de vision) caben en tarjetas como RTX 4090 o L4 con margen para KV cache, manteniendo la capacidad de entrada de imagenes.
- Inferencia en servidores con mucha RAM y poca VRAM: las tablas de 38,15 GB se alojan en la memoria del host, de modo que el modelo puede residir en una maquina con 64 GB de RAM de sistema y una GPU modesta.
- Servido multi-GPU con tensor parallelism: la compatibilidad TP=2 y TP=4 permite repartir el modelo en nodos con dos o cuatro aceleradores para obtener mayor throughput.
- Generacion de texto asistida por decodificacion especulativa: el drafter MTP cuantizado (0,61 GB) puede acelerar la generacion en escenarios de latencia sensible, como chat interactivo.
- Evaluacion y prototipado economico de modelos MoE grandes: investigadores que necesitan probar flujos con Qwen4 sin el coste de servir los pesos originales pueden usar esta variante.
- Analisis de documentos con imagenes: pipelines de extraccion de informacion de capturas, facturas o graficos mediante la entrada image-text-to-text.
- Punto de partida para cuantizaciones ulteriores o comparativas de precisión: la variedad de codigos `fq*` permite estudiar el impacto de la precision por tensor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 16,78 GB de pesos en GPU (15,86 GB de texto + 0,32 GB de vision + 0,61 GB de drafter MTP) mas el espacio para activaciones `A8` y KV cache, no cuantificado en la model card.
- RAM del host: al menos 38,15 GB para las tablas exactas, por lo que se recomienda un sistema con 64 GB de RAM como minimo.
- Almacenamiento: 54,96 GB en disco (18 shards).
- GPU recomendadas: tarjetas de 24 GB o mas (RTX 4090, RTX 3090, L4, A10G) para TP=1; configuraciones TP=2 y TP=4 para A100, H100 o H200.
- ¿Cabe en GPU de consumo? Si, en el rango de 24 GB de VRAM, siempre que el sistema disponga de la RAM de host indicada para las tablas.
- Opciones de despliegue: el formato es FITQ 2.0, no safetensors estandar de transformers ni GGUF; el despliegue debe hacerse con el runtime FITQ (repositorio en https://github.com/Morrowmake/fitq). No hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-3.75bpw (este) | 25.737.977.224 pesos completos (nombre: 35B-A3B) | No disponible | FITQ 2.0, 54,96 GB en disco | Apache 2.0 | Cuantizacion de 3,75 bpw con vision y drafter MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | No disponible | Safetensors originales | Apache 2.0 | Modelo sin cuantizar; requiere mucho mas espacio de GPU |
| Alternativas de otro autor para la misma familia | No disponible | No disponible | No disponible | No disponible | No hay datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Es una cuantizacion agresiva (2,50-3,50 bpw en el 53,9% del peso, segun los codigos `fq2p5` y `fq3p5`), lo que puede degradar la calidad frente al modelo base; el autor no publica evaluaciones de perdida de rendimiento.
- La cuantizacion de activaciones es `A8` dinamica en bloques de 128; el impacto de esta precision no se cuantifica en la model card.
- El formato FITQ 2.0 (`2.0-dev`) es propietario de un tercero y no es un formato estandar; el soporte en ecosistemas (transformers, vLLM, llama.cpp) no esta documentado.
- La model card no detalla arquitectura, contexto, idiomas, datos de entrenamiento ni benchmarks, por lo que las capacidades esperadas derivan del modelo base y no estan verificadas.
- La licencia Apache 2.0 se hereda del modelo base; conviene confirmar condiciones del modelo original antes de produccion.
- El repo tiene 0 descargas y 0 likes en los metadatos, lo que indica una publicacion reciente sin validacion comunitaria.
- No hay informacion sobre sesgos ni riesgo de alucinacion especificos de esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ2-3.75bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Comprobacion de integridad: `fitq verify .`
