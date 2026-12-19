# DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF

## Resumen

Pack of Pups PTQ1_S GGUF es un reempaquetado en formato GGUF del modelo Pack of Pups de LoyalAI, un modelo de mezcla de expertos (MoE) ternario de 35B parametros construido sobre la arquitectura Qwen4-35B-A3B. El reempaquetado lo realiza DogukanUrker y mantiene los pesos en representacion ternaria para que el modelo pueda ejecutarse en una unica GPU de consumo, algo inviable con la distribucion oficial de 112 GB en 16 bits pensada para vLLM.

El cambio clave es el contenedor, no los pesos: los expertos y la tabla de n-gramas conservan exactamente los mismos valores numericos que el pack original de Loyal, pero se codifican con el nuevo tipo de cuantizacion `PTQ1_S` (bloque de 128 pesos ternarios empaquetados en base 3, una escala fp16 y 8 bytes adicionales con el codigo de paso de 2 bits de Loyal). El archivo final ocupa 17,1 GB y, segun el autor, alcanza unos 37 tok/s con contexto completo de 262.144 tokens en una RTX 3060 de 12 GB con 16 GB de RAM.

Su relevancia radica en que demuestra que un MoE ternario de 35B puede servirse en hardware de consumo, a costa de requerir un fork especifico de llama.cpp (PrismML) y un parche propietario. No es un finetune ni una nueva cuantizacion del modelo base: es una traduccion bit-exacta de formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), pesos expertos ternarios en base rotada |
| Parametros totales | 35B (32,2B en expertos; 20,5B entradas en tabla n-gram Engram) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | PTQ1_S (expertos), PTQ1_0 (tabla n-gram), Q8_0 (atencion, expertos compartidos, embeddings, head), F32 (norms, convs, filas de inyeccion hyper-connection) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (17,1 GB, `pack-of-pups-PTQ1_S.gguf`) |

## Arquitectura y entrenamiento

El modelo base Pack of Pups es un MoE de 35B parametros con 32,2B en pesos de expertos, derivado de Qwen4-35B-A3B. La innovacion principal es la representacion ternaria de los expertos: cada peso se codifica como `scale * trit * M`, donde `M` deriva del codigo de paso de 2 bits por grupo de 4 pesos y del numero de trits no nulos del grupo, con cuatro niveles definidos en el `pack.json` de Loyal. Los pesos se almacenan en una base rotada (transformada de Hadamard de bloque 512 mas un vector de signo) y el runtime aplica la transformacion equivalente sobre las activaciones (`prism.hadamard.*`, modo de signo `explicit-post`).

Ademas de los expertos, el modelo incorpora una tabla de n-gramas Engram de 20,5B entradas con filas ternarias de 128 pesos y escala fp16, que se carga de forma perezosa desde SSD (`--lazy-mode on`) leyendo solo las filas que necesita cada prompt. Las capas de atencion, expertos compartidos, embeddings y head usan codigos de 8 bits con escala fp16 por cada 128 pesos (Q8_0 en el GGUF). El archivo no incluye cabeza MTP ni torre de vision, igual que la release oficial de Loyal. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento activado por defecto (`--reasoning on`, etiquetas think).
- Razonamiento multi-paso y cadenas de pensamiento.
- Uso de herramientas (tool calling / function calling), segun los tags del repositorio.
- Soporte de agentes y razonamiento iterativo.
- Contexto largo de hasta 262.144 tokens.
- Ejecucion en GPU de consumo mediante llama.cpp con el fork de PrismML y el parche incluido.
- Carga perezosa de la tabla Engram para reducir huella en VRAM.
- No incluye vision, audio ni cabeza MTP.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con 262K de contexto y tool calling, el modelo puede mantener conversaciones largas sobre repositorios completos en una RTX 3060, sin depender de la nube.
- Agentes autonomos en hardware de consumo: el modo de razonamiento y el soporte de herramientas permiten ejecutar bucles de planificacion-accion en local, con la tabla Engram cargada de forma perezosa para no saturar la VRAM.
- Analisis de documentos extensos: la ventana de 262K tokens permite procesar informes o libros completos en una sola pasada; el autor reporta 22 tok/s de decodificacion tras un prompt de 110K.
- Prototipado de pipelines de razonamiento: util para investigadores que quieran evaluar un MoE ternario de 35B sin acceso a A100/H100, usando la representacion bit-exacta del pack original.
- Servicio de chat local con contexto largo: un unico `llama-server` en RTX 3060 con KV cache q4_0 y 11 capas de expertos en CPU sostiene ~37 tok/s en chat corto.
- Reproduccion y verificacion de cuantizaciones ternarias: el repositorio incluye scripts (`make_small.py`, `pups2gguf.py`) y comprobaciones round-trip en float32 para validar que el reempaquetado es exacto frente a `unpack.py` de Loyal.
- Despliegue en entornos con poca VRAM y mucho disco: la tabla de 4,5 GB de n-gramas permanece en SSD, lo que permite servir el modelo con 11,8 GB de VRAM efectivos.

## Benchmarks y rendimiento

El autor indica explicitamente que no ha ejecutado benchmarks sobre este archivo GGUF; las puntuaciones de la model card de Loyal aplican a su ruta vLLM. Los unicos datos medidos son de velocidad en una RTX 3060 12GB con 16GB de RAM, contexto 262144, KV q4_0 y `--n-cpu-moe 11` (11,8 GB de VRAM, medido el 2026-12-19):

| Metrica | Valor |
|---|---:|
| Decodificacion, chat corto | 36 a 37,5 tok/s |
| Decodificacion tras prompt de 14K | 33 tok/s |
| Decodificacion tras prompt de 110K | 22 tok/s |
| Prefill | 300 a 430 tok/s |
| Primer prompt tras carga | 19 a 25 tok/s (hasta que los expertos en CPU entran en page cache) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,8 GB en la configuracion medida (RTX 3060 12GB, 16GB RAM, `--n-cpu-moe 11`); con mas VRAM se puede reducir `--n-cpu-moe` hasta 0 para tener todos los expertos en GPU.
- GPU recomendadas: RTX 3060 12GB es la unica probada por el autor; no se han probado otras GPU.
- Cabe en GPU de consumo: si, en RTX 3060 12GB con 16GB de RAM del sistema.
- Almacenamiento: el archivo GGUF ocupa 17,1 GB; la tabla Engram de 4,5 GB puede quedar en SSD con `--lazy-mode on -ot per_layer_token_embd=CPU`.
- Opciones de despliegue: llama.cpp con el fork de PrismML (rama `prism`, commit fijado en `runtime/prism-llama-cpp-commit.txt`) mas el parche `runtime/pack-of-pups-ptq1s-prism.patch`. Backends soportados: CUDA y CPU con AVX2. Metal, Vulkan y SYCL no tienen el nuevo tipo. El llama.cpp estandar y los binarios de PrismML sin parche no cargan el archivo.
- Latencia y throughput: ver tabla de benchmarks (36-37,5 tok/s en decodificacion corta, 300-430 tok/s en prefill).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pack of Pups PTQ1_S GGUF (este) | 35B MoE | 262K | GGUF, PTQ1_S + PTQ1_0 + Q8_0 | Apache 2.0 | Hugging Face, requiere fork + parche |
| LoyalAI/Pack-of-Pups (oficial) | 35B MoE | 262K | Pack propietario, 112 GB en 16 bits | Apache 2.0 | Hugging Face, servido con vLLM |
| Qwen4-35B-A3B (base) | 35B MoE | no disponible | safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No se han publicado benchmarks de calidad para este archivo GGUF; las puntuaciones de Loyal corresponden a su ruta vLLM y no estan verificadas aqui.
- Requiere un runtime no estandar: fork de PrismML de llama.cpp mas un parche propio. El llama.cpp oficial y los binarios de PrismML sin parche no cargan el archivo.
- Backends limitados a CUDA y CPU AVX2; Metal, Vulkan y SYCL no estan soportados.
- El prefill usa un fallback de dequantize + cuBLAS para el nuevo tipo, por lo que puede mejorar en el futuro.
- El primer prompt tras la carga es mas lento (19-25 tok/s) hasta que los expertos en CPU entran en page cache.
- No se ha probado un prompt completo de 262K ni otras GPU distintas de la RTX 3060.
- El archivo no incluye cabeza MTP ni torre de vision.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; aplican los riesgos habituales de un modelo de lenguaje de 35B sin datos de evaluacion publicados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y el pack de Loyal deben respetar tambien sus terminos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Pack-of-Pups
- Fork de llama.cpp de PrismML: https://github.com/PrismML-Eng/llama.cpp
