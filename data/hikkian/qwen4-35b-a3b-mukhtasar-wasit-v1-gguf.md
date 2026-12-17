# hikkian/Qwen4-35B-A3B-Mukhtasar-Wasit-v1-GGUF

## Resumen

Qwen4-35B-A3B-Mukhtasar-Wasit-v1-GGUF es una cuantizacion GGUF de 15,67 GB del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hikkian. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.896.231.808 parametros totales y, segun el nombre del modelo base, aproximadamente 3.000 millones de parametros activos por token. El objetivo declarado es permitir inferencia local en un PC de consumo con GPU de 16 GB de VRAM y 32 GB de RAM.

La cuantizacion emplea el metodo imatrix y aplica IQ3_XXS a los expertos de las capas 24 a 39, con reajuste de escala en las proyecciones gate/up. Incluye la cabeza MTP (multi-token prediction) de unos 0,45 GiB, que actua como borrador especulativo del siguiente token y acelera la generacion sin alterar la calidad de salida. El modelo conserva el soporte de contexto largo (verificado hasta 200k tokens con offload de expertos a CPU) y de vision, aunque el proyector multimodal y la tabla n-grama `--ple` no se incluyen en el repositorio y deben obtenerse de los repositorios upstream.

Es relevante porque demuestra que un modelo MoE de 35B puede ejecutarse en hardware de gama media-alta de consumo mediante cuantizacion agresiva de expertos y decodificacion especulativa con la cabeza MTP, con metricas de divergencia KL documentadas frente a una referencia Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con cabeza MTP; 911 tensores (881 core + 30 MTP `blk.40.*`) |
| Parametros totales | 35.896.231.808 (~35,9B) |
| Parametros activos | ~3B (segun la denominacion A3B del modelo base; dato no detallado en la model card) |
| Longitud de contexto | 131.072 tokens verificado; 204.800 tokens verificado con offload de expertos desde la capa 17 |
| Tipos de cuantizacion | GGUF IQ3_XXS en expertos de capas 24-39 con reajuste de escala en gate/up; KV cache q5_0; imatrix |
| Idiomas soportados | No disponible (la evaluacion de calidad cubre texto en ruso, ingles y codigo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (15,67 GB; 14,60 GiB; nucleo sin MTP: 15,18 GB / 14,14 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen/Qwen4-35B-A3B, un transformer MoE con 35,9B de parametros totales y unos 3B activos por token. La cuantizacion mantiene 911 tensores: 881 del nucleo y 30 de la cabeza MTP (`blk.40.*`). Los expertos de las capas 24 a 39 se cuantizan en IQ3_XXS con reajuste de escala en las proyecciones gate y up, mientras que el resto de pesos conserva mayor precision. La cabeza MTP ocupa unos 0,45 GiB y actua como modelo borrador: propone el siguiente token y el modelo principal lo verifica, de modo que la calidad de salida no cambia y la generacion resulta mas rapida con la cabeza que sin ella (se activa con `--spec-type draft-mtp --spec-draft-n-max 1`).

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La cuantizacion se evaluo con `ub 1024` y ruta de atencion exacta (matmul por tiles en CPU desactivado) frente a logits de referencia Q8_0 en tres segmentos de texto humano (ruso, ingles y codigo), con 32.768 posiciones para ruso e ingles y 28.672 para codigo. La divergencia KL frente a Q8_0 es de 0,12352 ± 0,00155 en ruso (81,265% de acuerdo top-1), 0,11399 ± 0,00167 en ingles (85,162%) y 0,08461 ± 0,00190 en codigo (94,545%). Como referencia, la evaluacion publicada de Q8_0 frente a BF16 en el repositorio abacusai/Qwen4-35B-A3B-GGUF reporta una KLD media de 0,0182 y 94,7% de acuerdo top-1 en wikitext-2.

## Capacidades

- Generacion de texto conversacional, con soporte de modo Thinking (sampling recomendado: temp 1.0, top-p 0.95, top-k 20, min-p 0.0).
- Razonamiento y generacion de codigo (evaluado en segmentos de codigo con 94,545% de acuerdo top-1 frente a Q8_0).
- Capacidad multimodal de vision: el modelo base soporta proyector `mmproj`, que debe obtenerse del repositorio unsloth/Qwen4-35B-A3B-GGUF; el ejemplo de llama-server lo habilita con `--image-max-tokens 2048`.
- Contexto largo: verificado hasta 131.072 y 204.800 tokens con offload selectivo de expertos a CPU.
- Decodificacion especulativa mediante la cabeza MTP incluida en el GGUF.
- Soporte de plantillas Jinja (`--jinja`) para chat y tool calling segun el modelo base.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Multilingue: la evaluacion cubre ruso, ingles y codigo; no hay lista oficial de idiomas en la model card.

## Casos de uso

- Asistente local en PC de consumo: con 16 GB de VRAM y 32 GB de RAM se puede ejecutar con contexto de 128k y vision activada, usando offload de expertos desde la capa 21, lo que permite tener un asistente conversacional privado sin conexion a la nube.
- Generacion de codigo asistida en el editor: el modelo mantiene un 94,545% de acuerdo top-1 con la referencia Q8_0 en texto de codigo, por lo que es adecuado para autocompletado y explicacion de fragmentos en un flujo local con llama-server.
- Analisis de documentos largos: el contexto verificado de 131.072 a 204.800 tokens permite resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada, con el coste de offload de expertos a CPU.
- Procesamiento de imagenes con preguntas en lenguaje natural: usando el proyector `mmproj` del repositorio upstream y `--image-max-tokens 2048`, se pueden describir capturas, diagramas o documentos escaneados localmente.
- Automatizacion de agentes con decodificacion especulativa: la cabeza MTP acelera la generacion de tokens en tareas multi-paso, reduciendo la latencia en bucles de razonamiento y llamadas a herramientas con `--jinja`.
- Evaluacion e investigacion de cuantizaciones: el repositorio documenta KLD frente a Q8_0 en tres dominios y una evaluacion determinista de 121 tareas (111/121, 0,9638), lo que sirve como referencia reproducible para estudiar el impacto de IQ3_XXS en expertos MoE.
- Despliegue en entornos con GPU AMD: el hardware verificado (Radeon RX 7800 XT 16 GB) demuestra viabilidad en GPUs consumer AMD mediante llama.cpp, util en estaciones de trabajo sin CUDA.

## Benchmarks y rendimiento

| Metrica | Valor | Acuerdo top-1 | Condiciones |
|---|---:|---:|---|
| Divergencia KL vs Q8_0 (ruso) | 0,12352 ± 0,00155 | 81,265% | p99 1,089256; 32.768 posiciones; ub 1024; ruta exacta |
| Divergencia KL vs Q8_0 (ingles) | 0,11399 ± 0,00167 | 85,162% | p99 1,421945; 32.768 posiciones; ub 1024; ruta exacta |
| Divergencia KL vs Q8_0 (codigo) | 0,08461 ± 0,00190 | 94,545% | p99 1,562141; 28.672 posiciones; ub 1024; ruta exacta |
| Evaluacion de tareas | 111/121 (0,9638) | — | 121 tareas deterministas, sin juez LLM, 0 timeouts, 0 errores |
| Referencia Q8_0 vs BF16 (publicada, no es este archivo) | KLD media 0,0182 | 94,7% | 99% KLD 0,202; wikitext-2 (16 x 2.048 tokens); llama.cpp b12969 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el archivo GGUF ocupa 15,67 GB (14,60 GiB); el nucleo sin MTP ocupa 15,18 GB (14,14 GiB). Con contexto de 131.072 y vision activada, la VRAM libre minima medida es de 1,844 GiB sobre una GPU de 16 GB; con contexto de 204.800, 2,124 GiB.
- RAM no reclamable: 6,66 GiB a 131.072 tokens y 7,86 GiB a 204.800 tokens, con offload de expertos a CPU desde la capa 21 (128k) o la capa 17 (200k).
- Hardware verificado: Ryzen 5 5600, Radeon RX 7800 XT 16 GB de VRAM, 32 GB de RAM, con vision habilitada y gobernador de memoria activo (0 pausas).
- GPU recomendadas: cualquier GPU con 16 GB o mas de VRAM (RX 7800 XT verificado); con GPUs de mayor VRAM (A100, H100, RTX 4090 de 24 GB) cabria el modelo completo sin offload de expertos, aunque no se han medido esos casos en la informacion disponible.
- Opciones de despliegue: llama.cpp upstream (b12969 o posterior; flags verificados con llama-server b12973), con `--spec-type draft-mtp`, `--ple` y `--mmproj` para las piezas auxiliares; el autor uso su fork `shura.cpp` para las mediciones de memoria.
- Latencia y throughput: no disponibles en cifras; la model card solo indica que la generacion es mas rapida con la cabeza MTP que sin ella.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Mukhtasar-Wasit-v1-GGUF (este) | 35,9B totales, ~3B activos | 131.072 / 204.800 verificado | GGUF IQ3_XXS (15,67 GB) | Apache-2.0 | Verificado en 16 GB VRAM / 32 GB RAM |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales, ~3B activos | No disponible en la informacion | Pesos originales | Apache-2.0 | Modelo de referencia sin cuantizar |
| Qwen4-35B-A3B-GGUF (unsloth) | 35,9B totales | No disponible | GGUF (incluye `--ple` y `mmproj`) | Apache-2.0 | Repositorio upstream de las piezas auxiliares |
| Qwen4-35B-A3B-GGUF (abacusai) | 35,9B totales | No disponible | GGUF | No disponible | Publica la evaluacion de referencia Q8_0 vs BF16 (KLD 0,0182) |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ3_XXS en los expertos de capas 24-39 introduce divergencia frente a Q8_0 (KLD 0,084-0,124 segun dominio), con menor acuerdo top-1 en ruso (81,265%) que en ingles (85,162%) y codigo (94,545%).
- La evaluacion de 121 tareas (111/121) no separa cuantizaciones en este rango de tamano, por lo que no debe interpretarse como una medida fina de calidad.
- No se incluyen en el repositorio la tabla n-grama `--ple` ni el proyector de vision `mmproj`; sin ellos no funcionan el modo `--ple` ni la entrada de imagenes, y deben descargarse de unsloth/Qwen4-35B-A3B-GGUF.
- Las mediciones de memoria se hicieron con el fork `shura.cpp`; el uso de memoria con llama.cpp upstream no se midio bajo una carga comparable.
- El contexto de 200k requiere offload de expertos desde la capa 17 y mas RAM no reclamable (7,86 GiB frente a 6,66 GiB a 128k), lo que reduce el margen en equipos de 32 GB.
- No hay lista oficial de idiomas soportados ni datos de sesgos del modelo base en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base: no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero deben revisarse las condiciones del modelo base Qwen4-35B-A3B y de las piezas auxiliares descargadas de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hikkian/Qwen4-35B-A3B-Mukhtasar-Wasit-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF upstream con `--ple` y `mmproj`: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Evaluacion de referencia Q8_0 vs BF16: https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
