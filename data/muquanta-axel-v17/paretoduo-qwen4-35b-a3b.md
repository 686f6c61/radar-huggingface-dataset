# muquanta-axel-v17/ParetoDuo-Qwen4-35B-A3B

## Resumen

ParetoDuo-Qwen4-35B-A3B es una cuantizacion de precision mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el autor comunitario muquanta-axel-v17 (proyecto independiente, no afiliado a Qwen ni a Alibaba Cloud). Su objetivo es reducir el requisito de VRAM de 65 GiB a un rango de 13-20 GiB, permitiendo ejecutar un modelo Mixture of Experts de 35.000 millones de parametros en una unica GPU de 24 GB o, en perfil reducido, en una T4 de 16 GB.

La propuesta no es solo de pesos: el repositorio incluye dos perfiles de cuantizacion (A y B) y un runtime Triton propio (version 2.3.2) que soporta la ejecucion. El perfil A almacena todos los expertos en 4 bits y ocupa 20,0 GiB de pico; el perfil B asigna a cada experto 2, 3 o 4 bits y baja a 14,2 GiB. En ambos perfiles el resto del modelo (atencion, embeddings, etc.) se mantiene en 8 o 16 bits.

Es relevante porque el modelo base pesa 65 GiB, lo que exige GPUs de 80 GB o paralelismo multi-GPU. Con este enfoque se puede desplegar en hardware mucho mas barato: A100 40 GB, L4 y T4. El coste es una perdida de calidad medible en perplejidad (+1,7 % en perfil A y +6,0 % en perfil B frente a 3.900 del original) y una velocidad de generacion que no mejora respecto al modelo sin cuantizar: 7,9 tokens por segundo en A100 y 3,1 en T4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Qwen4-35B-A3B, con runtime Triton propio (v2.3.2) |
| Parametros totales | 35B (segun el nombre y el modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, segun el nombre del modelo base) |
| Longitud de contexto | No disponible (los contextos largos no han sido probados) |
| Tipos de cuantizacion | Precision mixta: expertos en 4 bits (perfil A) o 2/3/4 bits por experto (perfil B); resto del modelo en 8 o 16 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propios del runtime (no es un checkpoint `from_pretrained`; no se indica GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con activacion dispersa: 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (nombres A3B). No se dispone de detalles sobre numero de capas, dimension de atencion, composicion del dataset de entrenamiento ni si el modelo base uso RLHF o DPO; la model card no lo indica.

La innovacion tecnica de esta publicacion es la cuantizacion de precision mixta orientada a Pareto: el perfil A uniforma todos los expertos en 4 bits (19,6 GiB), mientras que el perfil B optimiza por experiencia, asignando 2, 3 o 4 bits segun su sensibilidad (13,8 GiB). Ademas, el repositorio incorpora un runtime en Triton (v2.3.2) con verificacion de checksums y SHA-256, y una descarga inicial adicional de 21 GB correspondiente a una tabla n-gram del modelo original. Los pesos no son un checkpoint estandar de `from_pretrained`: requieren el runtime incluido. No hay datos de entrenamiento propio: es una transformacion de inferencia de un modelo ya entrenado.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y generacion de codigo heredados del modelo base (no cuantificados ni evaluados en esta publicacion).
- Modo texto solo forzable con `--text-only`, que reduce el consumo de VRAM.
- Torre de vision incluida en los pesos, aunque la entrada de imagen no ha sido probada.
- Ejecucion offline completa una vez descargado el modelo (`--local-files-only`).
- Verificacion de integridad de archivos y de pesos (`--verify-checksums --verify-ple-sha256`).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Investigacion en una sola GPU de 24 GB: ejecutar un MoE de 35B sin recurrir a paralelismo multi-GPU ni a GPUs de 80 GB, usando el perfil A con 20,0 GiB de pico en tarjetas RTX 3090, RTX 4090, A5000 o L4.
- Servidores legacy con Tesla T4 16 GB: el perfil B en modo texto solo cabe en 13,1 GiB, lo que permite redeployar modelos en infraestructura con GPUs de generacion anterior sin comprar hardware nuevo.
- Benchmarking de tecnicas de cuantizacion: el autor documenta perplejidad sobre 8.176 tokens en A100 (3,965 en A y 4,134 en B), lo que sirve como cifra de referencia reproducible para comparar cuantizaciones GGUF u otras.
- Despliegue en entornos con restricciones de memoria: escenarios de prototipado o demos internas donde no hay presupuesto para A100 40 GB pero se necesita un MoE de 35B, aceptando 3,1-7,9 tokens por segundo.
- Formacion y experimentacion: validar el pipeline completo (descarga de 36-43 GB, runtime Triton propia, verificacion de integridad) como prueba de concepto de cuantizacion de precision mixta sobre modelos Qwen.
- Evaluacion comparativa de runtimes: el runtime Triton propio (v2.3.2) permite medir perplejidad y VRAM frente a soluciones como llama.cpp o vLLM, aunque no se han publicado comparaciones con GGUF.

## Benchmarks y rendimiento

Los unicos datos publicados son de perplejidad, medidos sobre 8.176 tokens en A100 con el runtime v2.3.2. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) ni comparacion con builds GGUF.

| Metrica | Original | Perfil A | Perfil B |
|---|---:|---:|---:|
| Perplejidad (8.176 tokens, A100) | 3,900 | 3,965 (+1,7 %) | 4,134 (+6,0 %) |
| VRAM pico (PyTorch) | 65 GiB (requerimiento) | 20,0 GiB | 14,2 GiB |
| VRAM pico, solo texto (T4) | — | — | 13,1 GiB |
| Tokens/s en A100 40 GB | — | 7,9 | 7,9 |
| Tokens/s en T4 16 GB | — | — | 3,1 |

Nota del autor: la VRAM indicada es el pico asignado por PyTorch; el driver consume mas. Cada cifra de velocidad es una unica ejecucion.

## Requisitos de hardware

- GPU probadas: A100 40 GB, L4 y T4. No se ha probado ninguna otra tarjeta de 16 GB.
- Perfil A: 19,6-20,0 GiB de VRAM, apto para GPUs de 24 GB (RTX 4090, RTX 3090, L4 24 GB, A5000) y A100 40 GB.
- Perfil B: 13,8-14,2 GiB de VRAM, apto para GPUs de 16 GB (T4) y de 24 GB con mas margen de cabeza; con `--text-only` baja a 13,1 GiB en T4.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como RTX 4090 y RTX 3090 con el perfil A; no en tarjetas de 16 GB que no sean T4 (sin probar).
- Requisitos de software: Linux, GPU NVIDIA, `requirements.txt` del repo y `fla-core` / `flash-linear-attention` instalados con `--no-deps`.
- Espacio en disco: unos 36 GB para el perfil B y 43 GB para el A; la primera ejecucion descarga ademas la tabla n-gram de 21 GB. El tamano del repo en Hugging Face es de 31,9 GB.
- Throughput: 7,9 tokens/s en A100 40 GB (perfiles A y B) y 3,1 tokens/s en T4 16 GB (perfil B). No hay datos de latencia a primer token.
- Opciones de despliegue: el runtime Triton incluido (`inference_pareto.py`); no es un checkpoint `from_pretrained` ni se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Una sola secuencia a la vez: no hay batching concurrente documentado.

## Comparativa con modelos similares

No se dispone de comparativas publicadas del autor frente a builds GGUF ni a otras cuantizaciones del modelo base. La tabla siguiente recoge unicamente los datos disponibles del modelo original y los dos perfiles:

| Version | Parametros | VRAM pico | Perplejidad | Tokens/s (A100) | Licencia |
|---|---|---:|---:|---:|---|
| Qwen/Qwen4-35B-A3B (original) | 35B totales, ~3B activos | 65 GiB | 3,900 | No disponible | Apache 2.0 |
| ParetoDuo perfil A | 35B totales, ~3B activos | 20,0 GiB | 3,965 (+1,7 %) | 7,9 | Apache 2.0 |
| ParetoDuo perfil B | 35B totales, ~3B activos | 14,2 GiB | 4,134 (+6,0 %) | 7,9 | Apache 2.0 |

No se han identificado en la informacion proporcionada terceros comparables (otras cuantizaciones del mismo base o MoEs de tamano equivalente).

## Limitaciones y advertencias

- Solo probado en A100, L4 y T4; no se ha validado en ninguna otra tarjeta de 16 GB.
- La comprobacion offline de L4 proviene de la version candidata v2.3.2-rc1; A100 y T4 se verificaron sobre la version final v2.3.2.
- La unica medida de calidad es la perplejidad; no hay benchmarks de tareas ni comparacion con builds GGUF.
- Entrada de imagen no probada: la torre de vision esta incluida en los pesos pero el modelo se anuncia como texto.
- Una secuencia a la vez; los contextos largos no se han probado y no se especifica longitud de contexto.
- No es un checkpoint `from_pretrained` estandar: exige el runtime Triton propietario incluido en el repositorio.
- La primera ejecucion requiere descargar una tabla n-gram de 21 GB adicional al modelo, con pico de disco de 36-43 GB.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen4-35B-A3B; no se aportan evaluaciones de sesgo.
- Texto en ingles en la model card, sin datos sobre idiomas soportados; la calidad multilingue no esta documentada.
- El repositorio no registra descargas ni likes (0/0) y no proviene del publicador oficial del modelo base: proyecto comunitario independiente, sin soporte de Qwen ni Alibaba Cloud.
- Licencia Apache 2.0 para codigo y pesos cuantizados, igual que el modelo original; consultar NOTICE para los cambios efectuados y la licencia upstream.

## Enlaces

- Hugging Face: https://huggingface.co/muquanta-axel-v17/ParetoDuo-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- BENCHMARKS.md: https://huggingface.co/muquanta-axel-v17/ParetoDuo-Qwen4-35B-A3B/blob/main/BENCHMARKS.md
- LICENSE: https://huggingface.co/muquanta-axel-v17/ParetoDuo-Qwen4-35B-A3B/blob/main/LICENSE
- NOTICE: https://huggingface.co/muquanta-axel-v17/ParetoDuo-Qwen4-35B-A3B/blob/main/NOTICE
- Licencia upstream: https://huggingface.co/muquanta-axel-v17/ParetoDuo-Qwen4-35B-A3B/blob/main/LICENSE_UPSTREAM_QWEN4
