# mademiralay/SmolLM2-135M-MadZip

## Resumen

SmolLM2-135M-MadZip es un archivo comprimido sin perdida del modelo de lenguaje SmolLM2-135M de HuggingFaceTB, publicado por Muhammet Ali Demiralay (mademiralay) bajo la herramienta MadZip v0.2.0. No se trata de un modelo nuevo ni de un ajuste fino: es el archivo `model.safetensors` original (272 tensores BF16) empaquetado con un codec de compresion sin perdida basado en rANS, que reduce el peso en disco de 269,06 MB a 177,35 MB (-34,09%, factor 1,517x) con restauracion bit a bit exacta y cero errores de bit (SHA-256 original verificado).

Su relevancia es practica para el almacenamiento y la distribucion de modelos: MadZip supera a `zstd -19` en 29 MB y a ZipNN 0.5.4 (33,31-33,37%) con un ratio de 34,18-34,28% (~10,52 bits por peso, a ~0,2% del limite de Shannon para BF16), con un pack 13x mas rapido y un unpack 3,1x mas rapido que `zstd -19`. Ademas, el proyecto incluye un modo de inferencia en GPU (MadZip-GPU24) con kernels Triton que reduce el uso de VRAM sin cuantizar, verificado sobre modelos mas grandes (Qwen2.5-1.5B y Qwen2.5-14B) pero no medido sobre este archivo de 135M.

Al tratarse de un repositorio de compresion y no de un modelo entrenado, las capacidades reales de generacion son las del modelo base SmolLM2-135M (un transformer decoder-only de 135M de parametros y 8192 tokens de contexto, segun la documentacion publica de HuggingFaceTB, no incluida en la informacion proporcionada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only del modelo base SmolLM2-135M (el repo es un archivo comprimido sin perdida de sus pesos) |
| Parametros totales | 135M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (corresponde al modelo base) |
| Tipos de cuantizacion | Sin cuantizacion: compresion sin perdida de BF16 (mode `madzip -p max`); pesos en bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, empaquetado como archivo `.mzip` (272 tensores BF16, 177,35 MB en disco) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: contiene el archivo `model.safetensors` de SmolLM2-135M comprimido con MadZip v0.2.0, un codec de compresion sin perdida implementado en C++17 con OpenMP y un codificador rANS. El proceso es reversible bit a bit: `madzip unpack model.safetensors.mzip -o model.safetensors` restaura el archivo original con SHA-256 identico (`80521b40281d6ce74e35c9282c22539e75aa0ac8578892b2a59955ef78d55da1`) y cero errores de bit, conservando cabecera y relleno.

En el lado de GPU, el proyecto incluye MadZip-GPU24, con un kernel Triton fusionado de GEMV que decodifica los pesos comprimidos directamente a registros durante la multiplicacion, sin materializar la matriz descomprimida en memoria. En las mediciones del autor sobre NVIDIA L4 (22 GB) con Qwen2.5-1.5B y Qwen2.5-14B, este kernel alcanza 0,581 ms (frente a 0,832 ms en la decodificacion Triton sin fusionar y un 78% del rendimiento de cuBLAS BF16, con 0,000000 de error y 0 MB de scratch). Esas cifras de latencia corresponden a los modelos citados, no a este archivo de 135M.

## Capacidades

- El repositorio habilita el almacenamiento y la distribucion comprimidos sin perdida del modelo base: 177,35 MB en disco frente a 269,06 MB, con restauracion exacta verificable mediante SHA-256.
- Una vez descomprimido, el modelo resultante es SmolLM2-135M, por lo que sus capacidades de generacion de texto son las del modelo base; la informacion proporcionada no detalla tareas concretas (codigo, matematicas, etc.).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidad especial del repositorio: compresion sin perdida agnostica al modelo, verificada con 0 errores de bit en 9 arquitecturas BF16 (Phi-4-Mini, Llama-3.2, Gemma-3, DeepSeek-R1, Qwen3, Qwen3-30B-A3B MoE, Qwen3-Embedding, SmolVLM y FLUX/Shuttle-3 12B), con ahorros de disco del 34,01% al 34,34% y de VRAM del 28,91% al 30,69% en modo GPU24.
- Inferencia en GPU sin cuantizacion: el modo GPU24 permite cargar modelos BF16 grandes en menos VRAM (Qwen2.5-14B, 29,54 GB BF16, en 20,3 GB de VRAM en una L4 de 22 GB, a 6,33 tok/s). No medido sobre este archivo de 135M.

## Casos de uso

- Distribucion de modelos en entornos con ancho de banda limitado: empaquetar SmolLM2-135M con `madzip -p max` reduce la descarga un 34,09% (de 269,06 MB a 177,35 MB) y se descomprime en el destino con verificacion SHA-256 integrada, util para despliegues en edge o CI.
- Almacenamiento en repositorios y registros de modelos: el ahorro de disco del ~34% con compresion 13x mas rapida en pack y 3,1x mas rapida en unpack que `zstd -19` lo hace viable para pipelines que versionan muchos checkpoints BF16.
- Verificacion de integridad de artefactos: la restauracion bit a bit exacta con SHA-256 permite usar el archivo como fuente de verdad en auditorias de cadena de suministro de modelos, sin riesgo de degradacion por cuantizacion.
- Prototipado de inferencia local con SmolLM2-135M: tras `madzip unpack`, el `model.safetensors` restaurado es identico al original y puede cargarse con las herramientas habituales de HuggingFace para pruebas de generacion de texto en CPU o GPU pequena.
- Investigacion en compresion de LLM: el archivo sirve como referencia reproducible (272 tensores BF16, ratio medido 10,52 bits/peso, a ~0,2% del limite de Shannon) para comparar codecs como ZipNN 0.5.4 o zstd.
- Evaluacion de decodificacion en GPU sin cuantizacion: aunque las mediciones de latencia del autor son sobre Qwen2.5, el mismo runtime MadZip-GPU24 puede aplicarse a este archivo para estudiar el equilibrio entre ahorro de VRAM y coste de decodificacion en kernels Triton.
- Integracion en flujos de CI/CD: el comando `madzip unpack` con verificacion de SHA-256 encaja como paso de validacion de artefactos antes de desplegar un modelo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de generacion (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Las unicas metricas publicadas son de compresion y de runtime:

| Metrica | Resultado | Notas |
|---|---|---|
| Tamano en disco | 269,06 MB -> 177,35 MB (-34,09%, 1,517x) | `madzip -p max`, 272 tensores BF16 |
| Integridad de restauracion | 0 errores de bit, SHA-256 exacto | `80521b40...78d55da1` |
| Comparacion con `zstd -19` | 29 MB mas pequeno, pack 13x mas rapido, unpack 3,1x mas rapido | Segun el autor |
| Comparacion con ZipNN 0.5.4 | 34,18-34,28% frente a 33,31-33,37% | ~10,52 bits/peso, a ~0,2% del limite de Shannon BF16 |
| Decodificacion RAM (CPU, 4 nucleos) | 0,9-1,7 GB/s | C++17 + OpenMP rANS |
| Ahorro de VRAM (GPU24, otros modelos) | -28,91% a -30,69% | Verificado en 9 arquitecturas BF16 |
| Inferencia en GPU (Qwen2.5-14B en L4 22 GB) | 6,33 tok/s, carga en 36,3 s, 20,3 GB de VRAM | No medido en el archivo de 135M |

## Requisitos de hardware

- VRAM para inferencia de SmolLM2-135M en BF16: no medida en la informacion proporcionada; por tamano de pesos (269,06 MB) cabe holgadamente en cualquier GPU consumer con mas de 1 GB de VRAM, pero no hay cifras publicadas para este archivo.
- VRAM con MadZip-GPU24: los ahorros medidos en otros modelos son del 28,91% al 30,69%; no hay medicion especifica para este archivo de 135M.
- GPU recomendadas: el runtime GPU24 esta verificado en NVIDIA L4 de 22 GB; para 135M cualquier GPU NVIDIA con soporte de Triton es suficiente, aunque no hay datos publicados.
- Cabe en GPU consumer: si, por tamano de pesos, en cualquier GPU consumer actual; no se detalla compatibilidad concreta con RTX 4090 u otras.
- Opciones de despliegue: la via documentada es compilar MadZip desde el repositorio de GitHub (`make` y `pip install --no-build-isolation --no-deps -e .`) y ejecutar `madzip unpack` o `madzip pack`; el runtime de inferencia en GPU es MadZip-GPU24 con kernels Triton. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: para el runtime GPU24, 0,581 ms de GEMV fusionado y 0,832 ms de decodificacion Triton sin fusionar (Qwen2.5-1.5B, L4); 6,33 tok/s para Qwen2.5-14B. Para el archivo de 135M no hay datos.

## Comparativa con modelos similares

La comparativa mas directa es con el codecZipNN y con `zstd`, que son las alternativas de compresion sin perdida con las que el autor compara:

| Herramienta / modelo | Ratio de compresion | Velocidad | Restauracion bit a bit | Licencia | Notas |
|---|---|---|---|---|---|
| MadZip v0.2.0 (este repo) | 34,09% (34,18-34,28% en 9 arquitecturas) | Pack 13x y unpack 3,1x mas rapido que `zstd -19`; 0,9-1,7 GB/s en RAM | Si, 0 errores de bit | Apache-2.0 | Incluye runtime GPU24 con Triton |
| ZipNN 0.5.4 | 33,31-33,37% | no disponible | no disponible | no disponible | Comparado en la model card |
| `zstd -19` | 29 MB peor que MadZip en este archivo | Mas lento que MadZip en pack y unpack | Si (compresion generica) | no disponible | Sin optimizacion para tensores BF16 |

Frente al modelo sin comprimir (SmolLM2-135M en `safetensors`, 269,06 MB), este repositorio ofrece exactamente los mismos pesos con un 34,09% menos de espacio en disco y formato `.mzip`.

## Limitaciones y advertencias

- No es un modelo entrenado ni ajustado: cualquier evaluacion de calidad de generacion debe hacerse sobre SmolLM2-135M tras descomprimir; la model card no documenta capacidades, idiomas ni benchmark alguno de este archivo.
- La inferencia en vivo con GPU24 no se ha medido sobre este archivo de 135M; los datos de latencia y VRAM publicados corresponden a Qwen2.5-1.5B y Qwen2.5-14B.
- El formato `.mzip` es propio del proyecto MadZip y requiere la libreria `madzip` (compilacion C++17 y, para GPU, Triton); no hay soporte documentado en ecosistemas habituales como transformers, llama.cpp o vLLM sin descomprimir antes.
- El ratio de compresion depende de la distribucion de pesos BF16: los valores publicados (34,01-34,34%) provienen de 9 arquitecturas, pero no hay garantia para otros modelos o precisiones.
- La licencia Apache-2.0 se hereda del modelo base; el autor debe verificar el cumplimiento de las condiciones del proyecto SmolLM2-135M en usos comerciales, aunque la informacion proporcionada indica Apache-2.0 para ambos.
- No hay datos publicados sobre sesgos, riesgo de alucinacion o limitaciones de contexto e idioma del modelo base en la informacion proporcionada; aplican las limitaciones conocidas de un modelo de 135M de parametros, no documentadas aqui.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mademiralay/SmolLM2-135M-MadZip
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Repositorio GitHub de MadZip: https://github.com/mademiralay/madzip
- Notebook de demostracion en Colab: https://colab.research.google.com/github/mademiralay/madzip/blob/main/notebooks/madzip_colab_gpu_demo.ipynb
- Perfil del autor en GitHub: https://github.com/mademiralay
