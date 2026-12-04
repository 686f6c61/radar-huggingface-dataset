# ggml-org/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal desarrollado por el equipo Qwen (Alibaba), distribuido en este repositorio por ggml-org en formato GGUF cuantizado para su uso con llama.cpp y el runtime llama.app. Se trata de un modelo hibrido de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, disenado para tareas de generacion de texto, razonamiento y comprension de imagen y video, con una ventana de contexto nativa de 1.048.576 tokens. La version aqui publicada anade una tabla de embeddings n-gram por capa de 20B parametros, lo que eleva el total del checkpoint a 55.518.065.792 parametros.

El interes de esta ficha radica en que combina tres elementos poco habituales en un mismo modelo: atencion lineal hibrida (Gated DeltaNet alternada con Qwen Sparse Attention), enrutamiento MoE de 256 expertos con 8 activos mas uno compartido, y una cabeza opcional de decodificacion especulativa multi-token (MTP) de una capa que se distribuye como sidecar separado. Todo ello bajo licencia Apache 2.0 y con cuantizaciones calibradas por imatrix que permiten ejecutarlo en equipos de consumo de 32 GB de RAM en adelante.

La relevancia practica es doble: por un lado ofrece contexto de un millon de tokens con un coste de atencion reducido gracias a las capas lineales; por otro, el ecosistema GGUF permite desplegarlo en Mac, GPUs consumer y servidores sin depender de infraestructura propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 capas, alternando 3 capas Gated DeltaNet (atencion lineal) y 1 capa Qwen Sparse Attention (QSA); residuales hyper-connection de 4 ramas |
| Parametros totales | 55.518.065.792 (incluye tabla de embeddings n-gram por capa de 20B); el modelo base Qwen4-35B-A3B declara 35B |
| Parametros activos | 3B (256 expertos enrutados, 8 activos + 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens (1M) nativa |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; mmproj en BF16; cabezas MTP en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer hibrido de 40 capas que intercala tres capas de Gated DeltaNet (atencion lineal con estado recurrente) por cada capa de Qwen Sparse Attention. Esta combinacion reduce el coste cuadratico de la atencion en contextos largos: las capas lineales mantienen un estado comprimido mientras que las capas QSA aportan recuperacion exacta sobre el contexto. El bloque MoE emplea 256 expertos enrutados con 8 activos por token mas un experto compartido, y los residuales usan hyper-connections de 4 ramas. A esto se suma una tabla de embeddings n-gram por capa (20B parametros, aplicada en la capa 2) que aporta capacidad de memorizacion lexica sin incrementar el coste de atencion.

El repositorio no documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Si se documenta el proceso de cuantizacion: los pesos de hyper-connection (`hc_*`), las proyecciones de compuerta de la atencion lineal (`ssm_beta`, `ssm_alpha`) y la convolucion depthwise `ple_conv1d` se mantienen en BF16 en todas las variantes cuantizadas, lo que reduce la divergencia KL entre un 25 % y un 29 % con menos de un 1 % de sobrecoste de tamano. `Q4_K_M` se calibra con una imatrix generada a partir del modelo BF16. La cabeza MTP de una capa se empaqueta como sidecar opcional para habilitar decodificacion especulativa multi-token con `--spec-type draft-mtp --spec-draft-n-max 3`.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con profundidad de razonamiento configurable mediante `reasoning_effort` en cuatro niveles: `off`, `low`, `high` (por defecto) y `xhigh`.
- Comprension de imagen y video: el pipeline declarado es `image-text-to-text` y se distribuye un codificador visual `mmproj` en BF16 (903 MB).
- Procesamiento de contexto muy largo: ventana nativa de 1.048.576 tokens, adecuada para documentos completos, bases de codigo o transcripciones extensas.
- Decodificacion especulativa multi-token opcional mediante la cabeza MTP de una capa, que acelera la generacion en llama.cpp.
- Conversacion multi-turno (tag `conversational`) y compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de cuantizaciones que permiten ejecucion en RAM limitada gracias al modo `--lazy-mode auto`, que mantiene la tabla de embeddings n-gram en disco y la lee bajo demanda.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte explicito de tool calling o function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1M de tokens de contexto, el modelo puede ingerir una base de codigo entera en una sola pasada y responder preguntas sobre dependencias, patrones o deuda tecnica sin chunking.
- Revision de documentacion legal o contractual: la ventana de contexto permite cargar contratos completos con anexos y hacer extraccion de clausulas y comparativas entre versiones.
- Transcripcion y analisis de video: al aceptar entrada de video ademas de imagen, sirve para resumir reuniones grabadas, generar actas o indexar contenido audiovisual.
- Asistentes de investigacion sobre corpus cientifico: cargar decenas de papers y pedir sintesis comparativas aprovechando el contexto largo y el modo de razonamiento `high` o `xhigh`.
- Despliegue local en estaciones de trabajo: con `Q4_K_M` (36 GB en disco, 21,9 GB residentes) funciona en un Mac de 32 GB, lo que permite prototipar sin GPU dedicada.
- Generacion asistida con baja latencia en servidores: la combinacion de 3B parametros activos y decodificacion especulativa MTP reduce el coste por token frente a modelos densos de tamano comparable.
- Procesamiento de imagenes en pipelines documentales: el codificador `mmproj` permite extraer informacion de capturas, formularios escaneados o diagramas junto con el texto asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio unicamente reporta metricas de fidelidad de la cuantizacion frente al modelo BF16 (20 x 512 tokens):

| Variante | Divergencia KL | Coincidencia top token | Tamano | RAM residente |
|---|---|---|---|---|
| BF16 | referencia | referencia | 111,1 GB | 70,1 GB |
| Q8_0 | 0,0359 | 94,0 % | 59,4 GB | 37,6 GB |
| Q6_K | 0,0479 | 92,9 % | 51,0 GB | 29,2 GB |
| Q4_K_M | 0,1252 | 87,9 % | 36,0 GB | 21,9 GB |

## Requisitos de hardware

- VRAM/RAM estimada: `Q4_K_M` requiere 21,9 GB residentes y 36 GB en disco; `Q6_K` 29,2 GB residentes y 51 GB en disco; `Q8_0` 37,6 GB residentes y 59,4 GB en disco; BF16 70,1 GB residentes y 111,1 GB en disco.
- Con `--lazy-mode auto` (por defecto en llama.cpp), la tabla de embeddings n-gram (14,1 GB en `Q4_K_M`, 21,8 GB en `Q6_K` y `Q8_0`) permanece en disco y se lee bajo demanda, lo que reduce la RAM necesaria.
- Equipos consumer: `Q4_K_M` cabe en un Mac de 32 GB, `Q6_K` en uno de 48 GB y `Q8_0` en uno de 64 GB. En GPUs consumer no hay datos publicados; por el tamano, `Q4_K_M` requeriria al menos una RTX 4090 (24 GB) para residir completamente en VRAM, y el resto de variantes exige multiples GPUs o memoria unificada.
- GPUs de servidor recomendadas: A100 80 GB o H100 para BF16 y Q8_0; configuraciones multi-GPU para el resto si se busca residencia completa en VRAM.
- Opciones de despliegue: llama.cpp y el runtime llama.app (`llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF:Q6_K`); el tag `endpoints_compatible` sugiere compatibilidad con APIs de endpoints. Soporte en vLLM, TGI u Ollama: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles. La cabeza MTP opcional esta pensada para acelerar la generacion mediante decodificacion especulativa con hasta 3 tokens borrador.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, el propio modelo base Qwen/Qwen4-35B-A3B (safetensors, BF16) es la alternativa directa para despliegues con GPU de gran memoria, frente a esta version GGUF cuantizada que prioriza portabilidad y ejecucion en RAM.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible; conviene auditar el modelo antes de usos sensibles.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en el repositorio.
- Idiomas soportados no declarados: no se puede garantizar calidad fuera de los idiomas cubiertos por el modelo base.
- La cuantizacion introduce degradacion medible: `Q4_K_M` presenta una divergencia KL de 0,1252 y solo un 87,9 % de coincidencia en el top token frente a BF16, lo que puede afectar a tareas de alta precision.
- El total real de parametros (55,5B) supera los 35B nominales del modelo base por la tabla de embeddings n-gram; los requisitos de almacenamiento y el tiempo de carga deben calcularse sobre el total.
- La cabeza MTP es opcional y se descarga como sidecar; sin ella no se obtiene la aceleracion por decodificacion especulativa.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio no incluye terminos adicionales ni garantias; verificar la licencia del modelo base antes de redistribuir.
- El tag `endpoints_compatible` no garantiza compatibilidad con todos los servidores de inferencia; el soporte documentado se limita a llama.cpp y llama.app.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime recomendado: https://llama.app
- Imatrix de calibracion: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/blob/main/imatrix-Qwen4-35B-A3B.gguf
