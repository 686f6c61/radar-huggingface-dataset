# Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-hq-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-eoc-hq-GGUF es una cuantizacion GGUF de alta fidelidad del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario Eyesix. Se trata de una build derivada de los pesos oficiales en BF16 mediante llama.cpp con asignacion mixta de precision y cuantizacion calibrada, orientada a estaciones de trabajo con 24 GB de VRAM o sistemas con 32 GB o mas de memoria unificada.

El modelo base es un Mixture of Experts (MoE) de NVIDIA con 31.577.940.288 parametros totales y una designacion "30B A3B" que indica, segun la nomenclatura de la familia, aproximadamente 3 mil millones de parametros activos por token. Esta build cuantizada ocupa 20,45 GB y consigue 5,182 bits por peso (bpw), lo que supone un 67,6 % menos de tamano frente a la version original en BF16.

Su relevancia practica es inmediata: permite ejecutar un MoE de ~31,6 B parametros en GPUs de consumo de gama alta (RTX 4090 de 24 GB) con llama.cpp u Ollama, manteniendo una perdida de fidelidad reducida gracias al reparto mixto de precision. No obstante, la ficha carece de datos verificados sobre contexto, idiomas, benchmarks y datos de entrenamiento, por lo que esas secciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE); detalles de capas, atencion y dimensiones no disponibles |
| Parametros totales | 31.577.940.288 (segun metadatos del Hub) |
| Parametros activos | ~3B segun la designacion "A3B" del nombre; cifra exacta no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta con 5,182 bits por peso (bpw) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiqueta Hub: license: other) |
| Formato de pesos | GGUF (un unico archivo de 20,45 GB) |

## Arquitectura y entrenamiento

El modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B es una arquitectura MoE con 31.577.940.288 parametros totales y aproximadamente 3 mil millones activos por token, segun la designacion "A3B". La model card de esta build no detalla el numero de expertos, la estrategia de enrutamiento, la ventana de contexto, el regimen de atencion ni si existe atencion lineal o hibrida.

Tampoco se proporciona informacion sobre los datos de entrenamiento, el volumen de tokens, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO u otro tipo de ajuste por preferencias. Esta cuantizacion se genero directamente desde los pesos oficiales en BF16 de NVIDIA con llama.cpp, mediante asignacion mixta de precision y cuantizacion calibrada; la model card no especifica el algoritmo concreto ni el conjunto de calibracion empleado.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta "conversational").
- Razonamiento multi-paso y capacidad de seguimiento de instrucciones, asumida por la naturaleza del modelo base; no verificada con benchmarks disponibles.
- Ejecucion local en llama.cpp y Ollama, con soporte de formatos GGUF.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" del Hub indica que puede servirse a traves de la infraestructura de Hugging Face.
- Capacidades de codigo, matematicas, tool calling, uso de agentes, vision o audio: no disponibles en la informacion proporcionada.
- Modos especiales (thinking mode, etiquetas think): no disponibles.

## Casos de uso

- Inferencia local en estacion de trabajo: cargar el GGUF en una RTX 4090 de 24 GB o en un sistema con 32 GB de memoria unificada para ejecutar un MoE de 31,6 B parametros sin depender de la nube, con 5,182 bpw de fidelidad.
- Desarrollo y prototipado de aplicaciones conversacionales: servicio local compatible con Ollama (`ollama run hf.co/Eyesix/...`) y llama.cpp, util para probar prompts, plantillas de chat y flujos multi-turno en entornos sin conexion.
- Evaluacion comparativa de cuantizaciones: al existir tres niveles en la misma serie (HQ, GGUF intermedio y min), permite medir empíricamente el impacto de la precision sobre la calidad percibida en tareas concretas.
- Asistentes interns de documentacion y analisis de codigo: el tamano activo de ~3B parametros reduce el coste por token frente a un modelo denso equivalente, lo que facilita el uso interactivo en entornos individuales.
- Integracion en pipelines de generacion de texto con API local: mediante el servidor de llama.cpp o endpoints compatibles de Hugging Face, se puede encajar en tareas batch de redaccion, resumen o etiquetado de contenido.
- Base para ajuste fino o destilacion posterior: al partir de pesos oficiales de NVIDIA en BF16 con licencia OpenMDW-1.1, es posible utilizarlo como semilla para experimentos de fine-tuning siempre que se respeten las condiciones de la licencia.
- Despliegue en entornos con requisitos de privacidad: la ejecucion 100 % local evita enviar prompts a terceros, escenario habitual en evaluaciones de datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No se dispone de cifras de MMLU, HumanEval, GSM8K ni de evaluaciones cuantitativas de la perdida de calidad introducida por la cuantizacion a 5,182 bpw.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 20,45 GB, por lo que se requiere al menos 24 GB de VRAM para cargar todos los pesos en GPU; con parte de los pesos en CPU o con memoria unificada se parte de 32 GB.
- GPUs recomendadas: RTX 4090 (24 GB) o GPUs de centro de datos (A100 80 GB, H100 80 GB) para mayor ventana de contexto y throughput; A100 40 GB y similares tambien son adecuadas.
- Cabida en GPU de consumo: si, en RTX 4090 de 24 GB y, en principio, en GPUs con 32 GB como RTX 5090 o esquemas de memoria unificada de 32 GB o mas; en GPUs de 16 GB o menos seria necesario descargar capas a CPU o usar el tier inferior de la serie.
- Opciones de despliegue: llama.cpp (`llama-cli -m ... -ngl 99 -fa on -p "Hello!"`), Ollama (`ollama run hf.co/Eyesix/...`), y en general cualquier servidor compatible con GGUF (llama-server, endpoints de Hugging Face).
- Latencia y throughput estimados: no disponibles; dependera de la GPU, del numero de capas descargadas a GPU y de la longitud de contexto efectiva, datos no publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-eoc-hq (esta build) | 31,58 B total / ~3 B activos | no disponible | OpenMDW-1.1 | GGUF (5,182 bpw, 20,45 GB) | Hugging Face (Eyesix) |
| Nemotron-Labs-Cascade-3-30B-A3B-eoc (tier intermedio) | 31,58 B total / ~3 B activos | no disponible | OpenMDW-1.1 | GGUF (ruta no disponible) | Hugging Face (Eyesix) |
| Nemotron-Labs-Cascade-3-30B-A3B-eoc-min | 31,58 B total / ~3 B activos | no disponible | OpenMDW-1.1 | GGUF (ruta no disponible) | Hugging Face (Eyesix) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base BF16) | 31,58 B total / ~3 B activos | no disponible | OpenMDW-1.1 | safetensors BF16 | Hugging Face (NVIDIA) |

No se han encontrado comparativas con modelos de otros fabricantes en la informacion proporcionada. El resto de datos (rendimiento, contexto y benchmarks) no esta disponible para ninguna de las variantes.

## Limitaciones y advertencias

- La model card es muy escueta: no documenta contexto, idiomas, regimen de entrenamiento ni benchmarks, lo que impide validar el comportamiento real antes de desplegar en produccion.
- Al tratarse de una cuantizacion a 5,182 bpw, es razonable esperar cierta degradacion frente a BF16 en tareas sensibles a precision (matematicas, codigo, razonamiento largo); no hay mediciones publicadas que cuantifiquen esa perdida.
- La licencia OpenMDW-1.1 aparece como "other" en el Hub y su texto no se reproduce aqui; antes de uso comercial conviene revisar terminos (atribucion, redistribucion, uso aceptable) en el enlace oficial.
- Repositorio con 0 descargas y 0 likes y creado el mismo dia de la consulta: no existe historial ni evidencia comunitaria de calidad.
- Autor individual (Eyesix), no verificable como publicacion oficial de NVIDIA; para entornos criticos se recomienda partir directamente del modelo base.
- Riesgo de alucinacion no caracterizado: no hay evaluaciones de fidelidad disponibles.
- La etiqueta "region:us" del Hub no implica restricciones geograficas explicitas, pero las condiciones de la licencia pueden aplicarse.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-hq-GGUF
- Modelo base (NVIDIA): https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Tier intermedio de la serie: https://huggingface.co/Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-GGUF
- Tier minimo de la serie: https://huggingface.co/Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-min-GGUF
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
