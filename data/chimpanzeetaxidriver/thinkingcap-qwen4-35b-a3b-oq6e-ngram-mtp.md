# chimpanzeetaxidriver/ThinkingCap-Qwen4-35B-A3B-oQ6e-ngram-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ6e-ngram-mtp es un checkpoint cuantizado en formato MLX del modelo Qwen4 de 35B parametros con arquitectura MoE (35B totales, 3B activos, segun la nomenclatura del identificador). Lo publica el usuario chimpanzeetaxidriver, no el desarrollador original del modelo base, y se distribuye como un repositorio de 71,8 GB en safetensors para ejecucion en Apple Silicon mediante la libreria MLX.

La cuantizacion se ha realizado con oQ (oMLX v0.8.6rc2), un esquema de precision mixta que combina capas en 6 bits, 8 bits y BF16, y que ademas incorpora una tabla de embeddings N-gram de 20,480B parametros logicos y una cabeza MTP (multi-token prediction) de 0,859B. El checkpoint completo ocupa 66,829 GiB con un promedio efectivo de 10,103 bits por peso; excluyendo la tabla N-gram, el promedio baja a 6,779 bits por peso.

Su relevancia es acotada pero especifica: es un ejemplo de cuantizacion agresiva de un MoE grande con modulos auxiliares (N-gram y MTP) pensada para inferencia local en hardware Apple. No hay model card descriptiva, ni licencia, ni datos de evaluacion publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con cabeza MTP y tabla de embeddings N-gram |
| Parametros totales | 56,823B logicos en el checkpoint (35,038B en el modelo de lenguaje; 20,480B en la tabla N-gram; 0,447B en vision; 0,859B en la cabeza MTP) |
| Parametros activos | No disponible (el identificador sugiere 3B activos, no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16 e I64 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors para MLX (`library_name: mlx`) |

Distribucion de bits declarada por el autor:

| Formato de almacenamiento | Pesos logicos | Porcentaje | Almacenamiento | Bits/peso efectivos |
|---|---|---|---|---|
| Affine 6-bit, grupo 64 | 33,018B | 58,106% | 24,984 GiB | 6,50 |
| Affine 8-bit, grupo 128 | 0,129B | 0,227% | 0,124 GiB | 8,25 |
| Affine 8-bit, grupo 64 | 2,726B | 4,798% | 2,698 GiB | 8,50 |
| BF16 | 20,950B | 36,869% | 39,023 GiB | 16,00 |
| I64 | 0,000B | 0,000% | 0,000 GiB | 64,00 |
| Total | 56,823B | 100% | 66,829 GiB | 10,103 |

Desglose por componente:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 35,038B | 29,192 GB / 27,187 GiB |
| Embedding N-gram | 20,480B | 40,961 GB / 38,148 GiB |
| Vision | 0,447B | 0,893 GB / 0,832 GiB |
| Cabeza MTP | 0,859B | 0,711 GB / 0,663 GiB |
| Total | 56,823B | 71,757 GB / 66,829 GiB |

## Arquitectura y entrenamiento

El checkpoint deriva de un modelo de lenguaje de tipo transformer con mezcla de expertos (MoE), identificado por el tag `qwen4_moe` y por la nomenclatura 35B-A3B. La model card no describe la arquitectura interna, el numero de expertos, el ratio de activacion ni la longitud de contexto nativa del modelo base.

Sobre esa base, el autor anade o conserva dos componentes auxiliares: una cabeza MTP (multi-token prediction, 0,859B parametros) orientada a decodificacion especulativa o prediccion de varios tokens por paso, y una tabla de embeddings N-gram de 20,480B parametros logicos que ocupa 38,148 GiB en BF16 y que, segun el autor, se excluye al calcular el promedio de 6,779 bits por peso. Tambien hay un modulo de vision de 0,447B parametros, lo que indica que el modelo base es multimodal.

No hay informacion sobre el proceso de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento. Tampoco se documenta el procedimiento de cuantizacion mas alla de la herramienta (oQ de oMLX v0.8.6rc2) y de la distribucion de bits.

## Capacidades

- Generacion de texto y razonamiento: capacidades inferidas del modelo base Qwen4, no documentadas en la model card.
- Procesamiento de imagenes: el checkpoint incluye un modulo de vision de 0,447B parametros, por lo que el modelo base es multimodal, aunque no se detallan las tareas soportadas.
- Prediccion multi-token: la cabeza MTP de 0,859B parametros esta disenada para decodificacion especulativa, lo que puede reducir la latencia por token generado.
- Memoria de contexto extendida mediante N-gram: la tabla de embeddings N-gram de 20,480B parametros sugiere un mecanismo de memoria o recuperacion de patrones locales, no descrito en detalle.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantizacion de 6 bits permiten ejecutar un MoE de 35B en equipos con memoria unificada de 64 GB o superior, sin GPU dedicada.
- Prototipado de decodificacion especulativa: la cabeza MTP incluida permite experimentar con prediccion multi-token y medir la ganancia de throughput frente a decodificacion autoregresiva estandar.
- Evaluacion de tecnicas de cuantizacion de precision mixta: el checkpoint es un caso de estudio de oQ con reparto heterogeneo de bits (6,50 a 16,00 bits/peso) y permite comparar calidad frente al modelo base en BF16.
- Investigacion sobre memorias N-gram en LLM: la tabla de 20,480B parametros es un componente aislado y medible que se puede activar, desactivar o analizar por separado.
- Procesamiento de imagenes en local: si el modulo de vision se expone en la implementacion MLX, el modelo puede usarse para tareas de descripcion o analisis de imagenes sin salida a la nube.
- Generacion de texto asistida en entornos sin conexion: al ser un checkpoint autocontenido en safetensors, se puede desplegar en un portatil para tareas de redaccion o resumen en escenarios con requisitos de privacidad.
- Banco de pruebas para pipelines de cuantizacion: util como referencia para validar herramientas oMLX y reproducir la distribucion de bits declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 71,8 GB en disco para el repositorio completo (66,829 GiB de pesos en safetensors).
- Memoria unificada estimada para inferencia: al menos 66,829 GiB solo para los pesos; en la practica se necesita un equipo con 96 GB o 128 GB de memoria unificada para cargar el checkpoint completo con margen para la cache KV y el estado de ejecucion. No se dispone de datos medidos.
- GPU recomendadas: Apple Silicon con memoria unificada de 96 GB o superior (Mac Studio M2/M3 Ultra, MacBook Pro M3/M4 Max de 128 GB). No se documenta soporte para GPU NVIDIA, AMD ni ROCm.
- Cabe en GPU de consumo: depende del equipo; en una RTX 4090 de 24 GB no cabe el checkpoint completo. En Mac con 64 GB unificados el margen es insuficiente para los 66,8 GiB de pesos.
- Opciones de despliegue: MLX (libreria declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento del modelo base Qwen4 que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: sin terminos explicitos de uso, no se puede asumir permiso para uso comercial. Conviene consultar la licencia del modelo base Qwen4 antes de cualquier despliegue productivo.
- Repositorio sin actividad: 0 descargas y 0 likes en el momento de la consulta, sin model card descriptiva ni datos de evaluacion; el checkpoint no ha sido validado por la comunidad.
- Cuantizacion agresiva: un promedio de 6,779 bits/peso (excluyendo N-gram) implica perdida de precision frente a BF16, con degradacion de calidad no medida en tareas de razonamiento o codigo.
- Tamano desproporcionado del componente N-gram: 20,480B parametros logicos y 38,148 GiB en BF16, mas de la mitad del almacenamiento total, lo que encarece el despliegue sin que se documente su beneficio.
- Dependencia de MLX: el checkpoint esta en formato MLX y no es portable directamente a otros runtimes sin conversion.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni datos de alineamiento no se puede acotar.
- Sesgos e idiomas: no documentados.
- Parametros activos no confirmados: el identificador sugiere 3B, pero la model card no lo verifica; el recuento de parametros del repositorio esta marcado como no verificado por Hugging Face.
- Fecha de creacion posterior a la fecha actual: el repositorio aparece creado el 2026-12-17, lo que puede indicar metadatos anomalos o un entorno de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/ThinkingCap-Qwen4-35B-A3B-oQ6e-ngram-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
