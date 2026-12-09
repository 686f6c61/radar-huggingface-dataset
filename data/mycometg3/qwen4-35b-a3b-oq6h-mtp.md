# mycometg3/Qwen4-35B-A3B-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-oQ6h-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, publicada por el usuario mycometg3 en Hugging Face. El nombre indica una variante MoE (A3B, es decir, 3.000 millones de parámetros activos por token sobre un total nominal de 35.000 millones), aunque el recuento real de pesos del checkpoint safetensors es de 31.389 millones. La cuantización se ha realizado con la herramienta oQ de oMLX (versión v0.8.6rc1) y está empaquetada en formato MLX, por lo que su uso previsto es la inferencia en hardware Apple Silicon.

El checkpoint incorpora tres componentes diferenciados: el modelo de lenguaje (9.604 millones de pesos lógicos), una tabla de embeddings N-gram de 20.480 millones (que domina el recuento total y emplea cuantización affine de 6 bits con grupo 32), un codificador de visión de 0.447 millones y una cabeza MTP (Multi-Token Prediction) de 0.859 millones. El peso efectivo medio es de 22.536 bits por peso excluyendo la tabla N-gram, y de 12.399 bits por peso para el checkpoint completo. El repositorio ocupa 82,2 GB.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantización de un tercero, no de un modelo original con model card técnica completa. No se publican datos de entrenamiento, benchmarks, licencia ni idiomas soportados, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta qwen4_moe; A3B indica 3.000 M de parametros activos) |
| Parametros totales | 31.389.186.707 (recuento safetensors); nombre comercial 35B |
| Parametros activos | 3.000 M (segun la nomenclatura A3B; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta oQ: affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, U32, N-gram affine 6-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) etiquetado como qwen4_moe, con 31.389 millones de parametros totales y una designacion A3B que sugiere 3.000 millones de parametros activos por token. La model card no documenta la arquitectura interna (numero de expertos, dimension oculta, mecanismo de atencion) ni el proceso de entrenamiento: no hay datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO.

La innovacion tecnica destacable es la cuantizacion mixta de oQ, que asigna precision segun la sensibilidad de cada tensor. La tabla de embeddings N-gram (20.480 millones de pesos, el 65,247% del total) se almacena en affine 6-bit con grupo 32 (7,00 bits/peso efectivos). Los tensores mas sensibles se mantienen en BF16 (0,973 mil millones) o U32 (6,275 mil millones, 32 bits/peso), mientras que el resto del modelo de lenguaje usa combinaciones de 6 y 8 bits. La cabeza MTP (Multi-Token Prediction) de 0.859 millones de pesos sugiere decodificacion especulativa o prediccion multi-token, aunque la model card no detalla su uso en inferencia.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen4 es un LLM generalista, aunque la model card no detalla capacidades concretas.
- Vision: el checkpoint incluye un modulo de vision de 0.447 mil millones de pesos, lo que indica soporte multimodal de entrada de imagenes.
- Prediccion multi-token: la presencia de una cabeza MTP de 0.859 mil millones de pesos apunta a decodificacion especulativa o generacion acelerada.
- Tool calling y function calling: no disponible en la model card.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantizacion mixta permiten ejecutar un MoE de 31.000 millones de parametros en equipos con memoria unificada amplia (64 GB o mas), algo inviable con pesos BF16.
- Prototipado de aplicaciones multimodales en local: el modulo de vision integrado permite experimentar con entrada de imagenes sin depender de APIs externas, en un entorno de desarrollo sobre macOS.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia para comparar la calidad de oQ frente a otras cuantizaciones (GGUF, AWQ) del mismo modelo base.
- Investigacion sobre prediccion multi-token: la cabeza MTP incluida permite estudiar decodificacion especulativa y su impacto en latencia y calidad.
- Despliegue de asistentes de texto en estaciones de trabajo Apple: con 45,3 GiB de almacenamiento efectivo, el modelo cabe en un Mac Studio o MacBook Pro de gama alta para tareas de generacion y resumen.
- Experimentacion con embeddings N-gram: la tabla de 20.480 millones de pesos en 6 bits es un caso de estudio sobre el almacenamiento eficiente de vocabularios o memorias asociativas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 82,2 GB de repositorio; 45,309 GiB de pesos efectivos segun la model card.
- Memoria: al ser formato MLX, requiere memoria unificada de Apple Silicon; se estima un minimo practico de 48-64 GB para cargar el checkpoint completo, aunque la model card no lo especifica.
- GPU recomendadas: exclusivamente Apple Silicon (M-series) por la libreria mlx; no es compatible de forma nativa con CUDA.
- GPU de consumo: cabe en Mac con 64 GB o mas de memoria unificada (M2 Max, M3 Max, M4 Max, M2/M3 Ultra); no cabe en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: mlx-lm y el ecosistema oMLX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6h-mtp | 31.389 M | 3.000 M (A3B) | no disponible | no disponible | MLX safetensors |
| Modelo base Qwen4-35B-A3B (BF16) | ~35.000 M nominales | 3.000 M (A3B) | no disponible | no disponible | safetensors |
| Cuantizaciones GGUF del mismo base | ~35.000 M nominales | 3.000 M (A3B) | no disponible | no disponible | GGUF |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada; la comparativa se limita a parametros y formato.

## Limitaciones y advertencias

- Artefacto de terceros: no es un modelo oficial de Qwen; la cuantizacion la realiza mycometg3 y puede introducir degradacion respecto al modelo base.
- Licencia no especificada: no se indica licencia en el repositorio, lo que impide confirmar el uso comercial; debe consultarse la licencia del modelo base Qwen4-35B-A3B.
- Idiomas no documentados: no hay informacion sobre cobertura linguistica.
- Contexto desconocido: no se publica la longitud de ventana, lo que limita el diseno de aplicaciones con contexto largo.
- Riesgo de alucinacion: inherente a los LLM; no se documentan mitigaciones ni evaluaciones de fiabilidad.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- Exclusividad de plataforma: el formato MLX restringe el uso a Apple Silicon; no hay pesos GGUF ni compatibilidad con CUDA.
- Cuantizacion agresiva en partes del modelo: el 65% de los pesos esta en 6 bits (grupo 32), lo que puede afectar a la calidad en tareas sensibles.
- Repositorio con muy poca traccion (68 descargas, 0 likes): no hay validacion comunitaria del funcionamiento.
- Fecha de creacion futura (2026-12-05): el checkpoint debe tratarse con cautela hasta verificar su contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mycometg3/Qwen4-35B-A3B-oQ6h-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
