# Beached89/Swift-Qwen4-35B-A3B-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GGUF es una conversion no oficial a formato GGUF del modelo ukisai/Swift-Qwen4-35B-A3B, un ajuste fino orientado a razonamiento eficiente de Qwen/Qwen4-35B-A3B. La publica el usuario Beached89 en Hugging Face y esta pensada para su uso con llama.cpp, incluyendo soporte para vision (pipeline image-text-to-text) y decodificacion especulativa mediante la cabeza MTP (multi-token prediction) del modelo original.

El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B), lo que permite inferencia mucho mas rapida que un modelo denso de tamano equivalente. El repo ofrece cuantizaciones Q8_0 (55,9 GiB) y Q4_K_M (31,2 GiB), junto con proyectores de vision opcionales en BF16, Q8_0 y Q4_K_M. La licencia es Apache 2.0, lo que facilita su adopcion comercial.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B con capacidad de razonamiento, vision y contexto largo (hasta 262.144 tokens segun la configuracion recomendada) en hardware de consumo de gama alta, como un AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada, donde se han reportado aproximadamente 80 tok/s con Q8_0 y decodificacion especulativa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B |
| Parametros activos | aproximadamente 3B (segun sufijo A3B) |
| Longitud de contexto | hasta 262.144 tokens (configuracion recomendada) |
| Tipos de cuantizacion | Q8_0, Q4_K_M; proyectores de vision en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35B parametros totales y unos 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano similar. Incluye una cabeza MTP (multi-token prediction) que el autor de la conversion ha preservado en ambos ficheros GGUF y que permite decodificacion especulativa en llama.cpp con `--spec-type draft-mtp`. El ajuste fino de UkisAI se orienta a razonamiento eficiente, con un parametro de esfuerzo de razonamiento (`--reasoning-effort`) que admite valores como `xhigh`.

La conversion a GGUF se realizo con `convert_hf_to_gguf.py --outtype bf16` desde llama.cpp `b13171`, seguida de `llama-quantize` para Q8_0 y Q4_K_M (con `--tensor-type per_layer_token_embd=iq4_nl` en el caso de Q4_K_M). No se uso imatrix. Los proyectores de vision se publican por separado y son compatibles con cualquiera de los dos ficheros de modelo; el autor advierte que los proyectores cuantizados solo se comprobaron de forma superficial en dos imagenes sinteticas y recomienda BF16 si la calidad de imagen es importante. No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (`--reasoning-effort`, por ejemplo `xhigh`).
- Procesamiento de imagen y texto (image-text-to-text) mediante proyectores de vision opcionales.
- Decodificacion especulativa con la cabeza MTP incluida en los ficheros GGUF.
- Contexto largo de hasta 262.144 tokens en la configuracion recomendada.
- Uso conversacional (tag `conversational`).
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- Soporte en llama.cpp a partir de la build `b13171` o superior con soporte Qwen4 (`qwen4_moe`).
- No hay informacion disponible sobre soporte de tool calling, function calling, agentes o capacidades multilingues especificas.

## Casos de uso

- Razonamiento en local con hardware de consumo: el modelo puede ejecutarse en un equipo con 128 GB de memoria unificada (por ejemplo, AMD Ryzen AI Max+ 395) usando Q8_0 o Q4_K_M, lo que permite razonamiento de nivel 35B MoE sin GPU de datacenter.
- Analisis de imagenes y documentos: con el proyector de vision BF16 se pueden procesar capturas, diagramas o documentos escaneados junto con instrucciones de texto en un unico pipeline image-text-to-text.
- Asistentes conversacionales de contexto largo: la ventana de hasta 262.144 tokens permite mantener conversaciones extensas o procesar repositorios completos de documentacion en una sola sesion.
- Generacion de codigo asistida en local: la combinacion de razonamiento configurable y decodificacion especulativa MTP reduce la latencia en prompts de codigo; el autor reporta aproximadamente 80 tok/s con Q8_0 en su equipo de prueba.
- Prototipado e investigacion de MoE: al ser una conversion GGUF abierta con licencia Apache 2.0, sirve para experimentar con tecnicas de cuantizacion, decodificacion especulativa y ajustes de muestreo sin depender de infraestructura en la nube.
- Despliegue en servidor con llama-server: el comando documentado (`llama-server` con `-ngl all -fa on --load-mode mmap --lazy-mode on`) permite exponer el modelo como servicio HTTP compatible con clientes OpenAI-style, util para integrarlo en aplicaciones internas.
- Evaluacion comparativa de cuantizaciones: el repo ofrece Q8_0 y Q4_K_M con proyectores en tres precisiones, lo que facilita medir el compromiso entre calidad y memoria en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una prueba de rendimiento en un AMD Ryzen AI Max+ 395 (Radeon 8060S, 128 GB) con llama.cpp ROCm: Q8_0 alcanzo aproximadamente 80 tok/s en un prompt de codigo con profundidad MTP 3. No se ejecutaron benchmarks de calidad sobre estos ficheros.

## Requisitos de hardware

- VRAM/memoria estimada: Q8_0 ocupa 55,9 GiB y Q4_K_M 31,2 GiB; el proyector de vision anade entre 0,48 GiB (Q4_K_M) y 0,84 GiB (BF16). El repo completo ocupa 95,5 GB.
- GPU recomendadas: no hay recomendaciones oficiales; el autor probo en un AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada y ROCm. Por tamano, Q4_K_M es viable en GPUs de 32-48 GB (A6000, RTX 5090, A100 40GB) y Q8_0 requiere 64 GB o mas (A100 80GB, H100, o memoria unificada grande).
- GPU de consumo: Q4_K_M (31,2 GiB) no cabe en GPUs de 24 GB sin descarga parcial a CPU; con `-ot per_layer_token_embd=CPU` y memoria del sistema suficiente puede ejecutarse parcialmente. Q8_0 no cabe en GPUs de consumo actuales.
- Opciones de despliegue: llama.cpp (build `b13171` o superior con soporte `qwen4_moe`), `llama-server` con flags documentados (`-ngl all -fa on --load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU -c 262144 --reasoning-effort xhigh --spec-type draft-mtp --spec-draft-n-max 3`). No hay informacion sobre vLLM, Ollama o TGI para estos ficheros.
- Latencia y throughput: aproximadamente 80 tok/s con Q8_0 y MTP profundidad 3 en el equipo de prueba del autor; sin datos para Q4_K_M ni para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-GGUF (este) | 35B MoE (3B activos); 56,4B en metadatos | hasta 262.144 | Apache 2.0 | GGUF | Conversion no oficial, vision y MTP |
| ukisai/Swift-Qwen4-35B-A3B | 35B MoE (3B activos) | no disponible | Apache 2.0 | safetensors (original) | Modelo fuente del ajuste fino |
| Qwen/Qwen4-35B-A3B | 35B MoE (3B activos) | no disponible | Apache 2.0 | safetensors | Modelo base original de Alibaba Cloud |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: el repo no esta afiliado a UkisAI ni a Qwen; los creditos del modelo corresponden a sus autores originales.
- No se han ejecutado benchmarks de calidad sobre los ficheros GGUF; el unico dato de rendimiento es una prueba corta en un equipo concreto.
- Los proyectores de vision cuantizados solo se comprobaron superficialmente en dos imagenes sinteticas; para calidad de imagen se recomienda el proyector BF16.
- La cuantizacion Q4_K_M no uso imatrix, lo que puede afectar a la calidad frente a cuantizaciones calibradas.
- El contexto de 262.144 tokens requiere memoria considerable; el autor recomienda reducir `-c` si hay menos memoria disponible.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos; aplican las limitaciones generales de un modelo de lenguaje de este tipo.
- Requiere una build de llama.cpp con soporte Qwen4 (`qwen4_moe`), como `b13171` o superior; versiones anteriores no cargaran el modelo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es derivado de Qwen4-35B-A3B (Copyright 2026 Alibaba Cloud) y de Swift-Qwen4-35B-A3B de UkisAI; conviene revisar las condiciones de los modelos fuente.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Beached89/Swift-Qwen4-35B-A3B-GGUF
- Modelo base del ajuste fino: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
