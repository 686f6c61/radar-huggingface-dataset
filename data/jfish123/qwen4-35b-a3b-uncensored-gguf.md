# Jfish123/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una redistribucion en formato GGUF de un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de la familia Qwen4, en su variante de 35B de parametros totales con aproximadamente 3B activos por token. El repositorio lo publica el usuario Jfish123 y no aporta pesos nuevos: reempaqueta dos de las cuantizaciones mas pequenas del trabajo original de AtomicChat (Qwen4-35B-A3B-Uncensored-GGUF), que a su vez parte del modelo base Qwen/Qwen4-35B-A3B. La edicion "uncensored" elimina los mecanismos de rechazo del modelo original.

El interes practico del repositorio no esta en el modelo en si, sino en la configuracion de llama.cpp que documenta: ajustes probados en una RTX 5080 de 16 GB que mantienen los pesos del modelo por debajo de 10 GB de VRAM descargando parte de las capas de expertos a RAM del sistema mediante el parametro `-ncmoe`. Esto permite ejecutar un MoE de 56.376.690.560 parametros reales (segun los safetensors del modelo base) en hardware de consumo, a costa de requerir un SSD rapido y de asumir latencias de carga bajo demanda.

La relevancia es doble: por un lado demuestra tecnicas de offloading selectivo de expertos para MoE en GPUs de gama consumer; por otro, plantea las advertencias habituales de los modelos sin censura, que quedan bajo responsabilidad del usuario. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, derivada de Qwen4 |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | aproximadamente 3B por token (denominacion A3B) |
| Longitud de contexto | hasta 131.072 tokens (128k) con IQ2_XS; hasta 262.144 tokens (256k) con IQ2_XXS |
| Tipos de cuantizacion | IQ2_XS (24.2 GB), IQ2_XXS (23.1 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con 56.376.690.560 parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. Una particularidad estructural relevante para el despliegue es la tabla de embeddings por capa (per-layer embedding, PLE), que en estos GGUF ocupa unos 11,5 GB del archivo y se mantiene en CPU, leyendose desde disco bajo demanda. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion no esta disponible en la model card proporcionada.

La edicion "uncensored" consiste en la eliminacion de los rechazos del modelo original, segun declara el autor del repositorio base (AtomicChat). No se detalla la metodologia exacta de esa modificacion (fine-tuning, ablation de direcciones de rechazo u otra tecnica). La innovacion tecnica destacable del repositorio es la configuracion de llama.cpp con `-ncmoe` (numero de capas de expertos en CPU) y `-ot per_layer_token_embd=CPU`, que permite mantener los pesos en GPU por debajo de 10 GB y el total de VRAM en 12,6-13,2 GB. Cada incremento de `-ncmoe` mueve aproximadamente 0,2 GB a RAM.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat aplicada via `--jinja`.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4 (no verificados de forma independiente en esta ficha).
- Contexto largo: hasta 128k tokens con KV cache en q8_0 y hasta 256k con q4_0.
- Ejecucion en llama.cpp con soporte de aceleracion por GPU (`-fa on`) y offloading selectivo de expertos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y modo agente: no documentados en la model card; no disponible.
- Modo thinking, vision o audio: no documentados; no disponible.
- Comportamiento sin rechazos (uncensored): el modelo no aplica negativas por politica de contenido.

## Casos de uso

- Despliegue local en GPU consumer: el modelo esta pensado para ejecutarse en una RTX 5080 de 16 GB con `-ncmoe 9` o `-ncmoe 5`, manteniendo los pesos por debajo de 10 GB de VRAM, lo que lo hace viable en estaciones de trabajo con una sola GPU de gama alta consumer.
- Procesamiento de documentos largos: con 128k-256k tokens de contexto y KV cache cuantizada, permite resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada.
- Asistentes conversacionales sin filtros de contenido: util para investigacion sobre comportamiento de modelos, red teaming controlado y estudio de sesgos, donde se necesita observar respuestas sin rechazos.
- Generacion de codigo en local: al ser un MoE con 3B activos, ofrece throughput alto (~93-107 tok/s) en hardware modesto, adecuado para autocompletado o generacion en editores integrados.
- Experimentacion con tecnicas de offloading de MoE: el repositorio sirve como referencia reproducible para medir el impacto de `-ncmoe` en latencia y VRAM en distintas GPUs.
- Prototipado de pipelines de agentes en entornos aislados: al ejecutarse con llama.cpp y sin dependencias de API, se puede desplegar en maquinas air-gapped para pruebas de razonamiento multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas de velocidad de inferencia medidas en una RTX 5080 (16 GB):

| Configuracion | Pesos en GPU | Contexto | VRAM total | Velocidad |
|---|---:|---|---:|---:|
| IQ2_XS, `-ncmoe 9` | 9,65 GB | 128k, KV q8_0 | 12,6 GB | ~93 tok/s |
| IQ2_XXS, `-ncmoe 5` | 9,68 GB | 256k, KV q4_0 | 13,2 GB | ~107 tok/s |

## Requisitos de hardware

- VRAM estimada: 12,6 GB con IQ2_XS a 128k de contexto y 13,2 GB con IQ2_XXS a 256k; en ambos casos los pesos en GPU quedan por debajo de 10 GB.
- GPU recomendadas: RTX 5080 de 16 GB (configuracion validada por el autor); en GPUs con menos memoria debe aumentarse `-ncmoe`, moviendo aproximadamente 0,2 GB por paso a RAM.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas con la configuracion de offloading indicada; requiere SSD rapido porque unos 11,5 GB del archivo (tabla PLE) se leen desde disco bajo demanda.
- Opciones de despliegue: llama.cpp (llama-server, version b12969 o superior), con flags `-ngl 999 -fit off -ot per_layer_token_embd=CPU --lazy-mode auto -ncmoe N -fa on --jinja`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: aproximadamente 93 tok/s (IQ2_XS) y 107 tok/s (IQ2_XXS) en RTX 5080; no se aportan datos de latencia por token ni de tiempo a primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jfish123/Qwen4-35B-A3B-Uncensored-GGUF | 56,4B totales / ~3B activos | 128k-256k | Apache 2.0 | GGUF en Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF en Hugging Face (origen) |
| Qwen/Qwen4-35B-A3B | 56,4B totales / ~3B activos | no disponible | no disponible en la informacion | pesos originales |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: se han eliminado los rechazos, por lo que puede generar contenido danino, ilegal o sesgado; el autor declara que la responsabilidad de uso recae en el usuario.
- No se documenta la metodologia de la edicion uncensored ni si afecta a la calidad general, al razonamiento o a la fidelidad factual.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas en este repositorio.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado fuera de los idiomas del modelo base.
- Las cuantizaciones IQ2 son muy agresivas (2 bits), lo que puede degradar la calidad respecto a los pesos originales en tareas de razonamiento o codigo.
- El rendimiento depende criticamente de un SSD rapido: la tabla PLE de 11,5 GB se lee desde disco, y un almacenamiento lento provocara caidas de throughput.
- La configuracion de llama.cpp requiere una version concreta (b12969 o superior) y flags especificos; versiones anteriores pueden no soportar `-ncmoe` o `per_layer_token_embd`.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base Qwen4 antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria de los archivos ni de las metricas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jfish123/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio origen (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
