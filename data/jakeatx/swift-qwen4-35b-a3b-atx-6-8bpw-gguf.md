# jakeatx/Swift-Qwen4-35B-A3B-ATX-6.8bpw-GGUF

## Resumen

Swift-Qwen4-35B-A3B-ATX-6.8bpw-GGUF es una cuantizacion GGUF de 6,8 bits por peso del modelo ukisai/Swift-Qwen4-35B-A3B, un derivado orientado a razonamiento eficiente de Qwen4-35B-A3B. El artefacto lo publica el usuario jakeatx y esta disenado especificamente para el runtime llamAmpere, un fork de llama.cpp centrado en GPUs Ampere (RTX 30-series). No carga en llama.cpp estandar.

El modelo base emplea una arquitectura MoE con 35.896.231.808 parametros totales y capacidad multimodal image-text-to-text. Esta build concreta pesa 30,44 GB (28,35 GiB) en un unico fichero GGUF de 911 tensores e incorpora la cabeza MTP (multi-token prediction) del modelo. No incluye la torre de vision ni la tabla de embeddings n-gram, que se distribuyen como ficheros companeros separados.

Su relevancia practica es acotada pero concreta: ofrece una cuantizacion casi sin perdida (KLD medio de 0,0095 frente a la referencia BF16) que, mediante offload de expertos enrutados a RAM del sistema, puede ejecutarse en una GPU de 24 GB. El autor reconoce que a igual tamano no supera a la build Q6_K_XL de ukisai, por lo que su interes radica en el ecosistema llamAmpere y en el pipeline de offload, no en una mejora de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con cabeza MTP; derivado de Qwen4-35B-A3B |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 100000`) |
| Tipos de cuantizacion | 6,8 bpw; mezcla de `AI6.5NL` (6,5 bits, 190 tensores), `AIT5_U`/AmpInt+ (5 bits, 11 tensores), `Q8_0` (embeddings y residuales), F32 (norms y routers), BF16 (indexer y proyecciones per-layer) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un fichero de 30.444.556.864 bytes, 28,35 GiB, 911 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con cabeza de prediccion multi-token (MTP) integrada y un mecanismo de embeddings n-gram (tabla PLE) que se carga como fichero separado. La cuantizacion se realizo con el encoder Hessian de llamAmpere, calibrado con 1.048.576 tokens en modo full-Hessian y con damping para expertos raros activado. Los tensores de atencion, expertos compartidos, expertos enrutados y salida usan el formato propietario `AI6.5NL` de 6,5 bits; los embeddings de tokens y residuales de hiperconexion van en `Q8_0`; norms y routers en F32; indexer y proyecciones per-layer en BF16.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO. El autor verifica que la tabla n-gram y la torre de vision del modelo Swift son byte-identicas a las de Qwen4-35B-A3B (334 de 334 tensores en vision), por lo que reutiliza los companeros del modelo base sin recuantizar.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de razonamiento eficiente heredado del modelo Swift.
- Procesamiento de imagen y texto (pipeline image-text-to-text), siempre que se cargue el `mmproj` companero.
- Prediccion multi-token (MTP) integrada en el fichero de pesos.
- Embeddings n-gram mediante tabla PLE externa (obligatoria para el funcionamiento).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente; el autor menciona evaluaciones en escenarios agentic y RAG.
- Capacidades multilingues: no disponible.
- Ejecucion con KV cache cuantizada en 4 bits (formato SJ-KVaRN).

## Casos de uso

- Despliegue local en GPU de 24 GB: cargando el GGUF con `--n-cpu-moe auto`, los expertos enrutados se offloadan a RAM del sistema y el modelo cabe en tarjetas como la RTX 3090 o 4090, permitiendo inferencia MoE de 35B en hardware de consumo.
- Evaluacion de tecnicas de cuantizacion: el fichero sirve como referencia practica del encoder Hessian de llamAmpere con calibracion de 1M de tokens y comparacion directa contra Q6_K_XL.
- Procesamiento de documentos con imagen: con el `mmproj` BF16 cargado, el modelo puede realizar tareas image-text-to-text como descripcion de capturas o extraccion de informacion de graficos.
- Razonamiento conversacional de contexto largo: el ejemplo de ejecucion fija `-c 100000`, adecuado para dialogos multi-turno o analisis de documentos extensos si la memoria lo permite.
- Pipelines agentic y RAG: el autor evaluo el modelo en escenarios de codigo, agentic y RAG, lo que sugiere su uso en flujos que combinan recuperacion y generacion.
- Investigacion en runtimes alternativos: util para equipos que quieran validar llamAmpere frente a llama.cpp estandar en GPUs Ampere, comparando kernels CPU/GPU y su impacto en la divergencia KL.

## Benchmarks y rendimiento

El autor publica unicamente metricas de calidad de cuantizacion (divergencia KL frente a BF16), no benchmarks de tareas estandar.

| Modelo | Tamano tronco | KLD medio | Mismo token top |
|---|---:|---:|---:|
| Este fichero (ATX 6.8 bpw) | 30,44 GB | 0,0095 | 96,80% |
| ukisai Q6_K_XL | 30,45 GB | 0,0091 | 96,82% |

Medido sobre 9 ejecuciones (codigo, agentic y RAG; 3 por categoria; 5.400 tokens puntuados por ejecucion, 48.600 en total), KV cache SJ-KVaRN de 4 bits, micro-batch 5 y tabla n-gram de 8 bits. El autor indica que su KLD es un 3,9% superior al de Q6_K_XL (ratio pareado 1,039; intervalo del 95%: 1,005 a 1,071) y que la coincidencia de token top es equivalente dentro de 0,02 puntos. Con expertos offloadados a RAM, una repeticion (codigo, semilla 9101) dio KLD 0,01403 frente a 0,01396 en GPU (+0,5%).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero completo ocupa 30,44 GB y no cabe por si solo en 24 GB; requiere offload de expertos a RAM (`--n-cpu-moe auto`). Ademas hay que sumar la tabla n-gram de 21,76 GB, que puede residir en RAM o disco segun configuracion.
- GPU recomendadas: RTX 3090, RTX 4090 y otras Ampere con 24 GB usando offload; GPUs con 40-80 GB (A100, H100) permitirian mantener mas expertos en VRAM.
- Compatibilidad: exclusivamente con llamAmpere v0.8.2.2 o superior; no carga en llama.cpp estandar.
- Opciones de despliegue: `llama-server` de llamAmpere con flags `--ple`, `--n-cpu-moe auto`, `-fa on`, `-ctk sjkvarn4`, `-ctv sjkvarn4`; `--mmproj` para vision.
- Latencia y throughput: no disponibles. El offload a CPU de expertos penaliza el rendimiento frente a ejecucion totalmente en GPU.
- Muestreo recomendado por el autor: temperature 1.0, top_p 0.95, top_k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fichero (ATX 6.8 bpw) | 35,9B (MoE) | no disponible | KLD 0,0095; top token 96,80% | Apache 2.0 | GGUF para llamAmpere |
| ukisai Swift-Qwen4-35B-A3B Q6_K_XL | 35,9B (MoE) | no disponible | KLD 0,0091; top token 96,82% | Apache 2.0 | GGUF para llama.cpp |
| ukisai Swift-Qwen4-35B-A3B (BF16) | 35,9B (MoE) | no disponible | referencia | Apache 2.0 | safetensors |
| Qwen4-35B-A3B (base) | 35,9B (MoE) | no disponible | no aplica | Apache 2.0 | safetensors y GGUF |

La diferencia practica frente a Q6_K_XL es el runtime: este fichero exige llamAmpere y ofrece un pipeline de offload de expertos documentado, mientras que Q6_K_XL funciona en llama.cpp estandar con calidad marginalmente superior al mismo tamano.

## Limitaciones y advertencias

- Dependencia de runtime: solo funciona con llamAmpere v0.8.2.2 o superior; no es compatible con llama.cpp estandar ni con la mayoria de herramientas del ecosistema (Ollama, vLLM, TGI).
- Requiere dos ficheros adicionales para funcionar: la tabla n-gram PLE (obligatoria, 21,76 GB) y el `mmproj` (opcional, solo para vision).
- A igual tamano no mejora a Q6_K_XL: el propio autor documenta un KLD un 3,9% superior.
- El offload de expertos a RAM no es bit-identico a la ejecucion en GPU (+0,5% de KLD en la prueba), por lo que los resultados pueden variar segun la configuracion de hardware.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base, no evaluados aqui.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue.
- Licencia Apache 2.0 permite uso comercial, pero las dependencias del runtime (llamAmpere, MIT) y los ficheros companeros deben verificarse por separado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/jakeatx/Swift-Qwen4-35B-A3B-ATX-6.8bpw-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ficheros companeros (tabla n-gram y mmproj): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Runtime llamAmpere (releases): https://github.com/JakeATX/llamAmpere/releases
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
