# AXERA-TECH/Qwen3.8-Flash-Next-AX8860-llama.cpp

## Resumen

Repositorio de cuantización y despliegue de Qwen3.8-Flash-Next para el NPU Axera AX8860, publicado por AXERA-TECH en formato GGUF y pensado para ejecutarse con un fork específico de llama.cpp (ggml-axera). El modelo base es un transformer MoE de 48 capas con 512 expertos y 10 expertos activos por token, con entrada multimodal de texto e imagen y una ventana de contexto de hasta 262 144 tokens. El paquete incluye los pesos en FP8 troceados en cuatro shards (129 GB), el codificador visual en BF16 (908 MB), kernels NPU y scripts de ejecución y benchmark.

Su relevancia radica en que demuestra inferencia de un MoE de gran tamaño (179 551 100 544 parámetros totales según metadatos del Hub) sobre hardware de borde con NPU: los pesos matriciales en NPU se almacenan en NVFP4, mientras que indexador, router, embeddings de palabra y PLE permanecen en BF16. El rendimiento medido en placa es de 33,7 tokens/s en decode con prompt corto y 24,0 tokens/s con 250 052 tokens de contexto, con un prompt de 7816 tokens procesado en 5,87 s (1330 tokens/s).

Es un artefacto muy específico de plataforma: solo el fork referenciado de llama.cpp carga esta arquitectura, requiere una AX8860 de 128 GB de memoria (unos 74 GB de pesos residentes en NPU) y recomienda almacenar los ficheros en NVMe por la tabla de embeddings n-gram de aproximadamente 50 GB que se lee de disco bajo demanda.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE, 48 capas, 512 expertos, 10 activos por token |
| Parámetros totales | 179 551 100 544 (metadatos del Hub) |
| Parámetros activos | 10 de 512 expertos por token (número absoluto de parámetros activos no disponible) |
| Longitud de contexto | Hasta 262 144 tokens (por defecto 32 768 en `run.sh`) |
| Tipos de cuantización | FP8 en GGUF; NVFP4 en matrices NPU; BF16 en indexador, router, embeddings de palabra y PLE; BF16 en el codificador visual |
| Idiomas soportados | No disponible (la model card reporta pruebas en chino e inglés) |
| Licencia | No disponible |
| Formato de pesos | GGUF (4 shards FP8, 129 GB) + `mmproj` GGUF (BF16, 908 MB) + binarios NPU (`dense.bin`, `experts_seg0..2.bin`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos con 48 capas, 512 expertos y 10 expertos activos por token, según la model card del repositorio. La variante publicada mantiene la arquitectura del modelo base pero reorganiza la inferencia: las matrices se ejecutan en el NPU del AX8860 con pesos NVFP4, mientras que componentes sensibles como el indexador, el router, los embeddings de palabra y el PLE se mantienen en BF16. El repositorio incluye además un codificador visual BF16 de 908 MB para entrada de imagen.

Un detalle técnico destacable es la tabla de embeddings n-gram de aproximadamente 50 GB, que permanece dentro del GGUF y se lee desde disco bajo demanda, de modo que el primer procesamiento de un texto es más lento que los siguientes. La model card también menciona kernels fusionados en la actualización del 16 de diciembre de 2026 que elevaron el decode de 25 a 33,7 tokens/s y redujeron el tiempo de prompt de 7816 tokens de 7,58 a 5,87 s, a costa de un PPL ligeramente superior. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y continuación de secuencias, con soporte de modo conversacional (etiqueta `conversational` en el Hub).
- Procesamiento de imágenes: entrada multimodal texto + imagen mediante el codificador visual BF16 incluido.
- Contexto largo: hasta 262 144 tokens, con pruebas de recuperación de información (needle) superadas a 60 000, 200 000 y 250 000 tokens.
- Generación de código, reportada como funcional en las pruebas de la model card.
- Razonamiento con modo de pensamiento controlable: el servidor lo desactiva por defecto con `--reasoning off`.
- Servidor compatible con la API de OpenAI (`run.sh -s 8080`), con memoria multi-turno.
- Capacidades multilingües: la model card reporta funcionamiento en chino e inglés, sin listado formal de idiomas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en dispositivo de borde: el servidor compatible con OpenAI permite desplegar un chat multi-turno con memoria de conversación y contexto configurable hasta 262 144 tokens, útil en escenarios con conectividad limitada donde no se quiere enviar datos a la nube.
- Análisis de documentos extensos: con 262 144 tokens de ventana y recuperación verificada de información en posiciones intermedias de prompts de 250 000 tokens, el modelo puede responder preguntas sobre contratos, informes o expedientes largos en una sola pasada.
- Descripción y comprensión de imágenes en campo: el codificador visual BF16 permite tareas como describir una imagen capturada por cámara (la model card valida la descripción de un autobús eléctrico de EMT Madrid con sus rótulos), aplicable a inspección visual o accesibilidad.
- Generación de código en entornos locales: la model card confirma generación de código funcional; el despliegue en NPU evita depender de APIs externas para autocompletado o generación de scripts en estaciones de trabajo aisladas.
- Procesamiento por lotes de textos largos en el borde: con 1330 tokens/s de prefill en prompts de 7816 tokens y 826 tokens/s en prompts de 250 052 tokens, es viable indexar o resumir corpus locales en hardware embebido.
- Investigación sobre cuantización NVFP4 en NPU: el repositorio publica comparativas de PPL entre la ejecución en placa (14,45 a `-c 256`, 13,21 a `-c 512`) y la referencia CPU en BF16 (12,72 y 10,60), lo que lo convierte en un banco de pruebas reproducible para estudiar el impacto de NVFP4 en calidad.
- Evaluación de latencia en aplicaciones interactivas: los benchmarks de decode (33,5 tokens/s con prompt de 5 tokens, 24,0 tokens/s con 250 052 tokens) permiten dimensionar experiencias de usuario en tiempo real sobre el dispositivo.

## Benchmarks y rendimiento

Rendimiento medido en placa AX8860 con `bench.sh` (generación de 128 tokens en prompts cortos, 64 tokens en prompts largos):

| Prompt (tokens) | Tiempo de prompt | Throughput de prompt | Decode (tokens/s) |
|---|---:|---:|---:|
| 5 | 0,27 s | no disponible | 33,5 |
| 47 | 0,41 s | no disponible | 33,4 |
| 1963 | 1,99 s | 986 tokens/s | 32,7 |
| 3908 | 3,20 s | 1221 tokens/s | 34,0 |
| 7816 | 5,87 s | 1330 tokens/s | 33,7 |
| 60052 | 57,8 s | 1040 tokens/s | 29,9 |
| 200052 | 228 s | 877 tokens/s | 25,1 |
| 250052 | 303 s | 826 tokens/s | 24,0 |

Calidad medida como perplejidad en chino sobre un conjunto interno:

| Configuración | Placa AX8860 | Referencia CPU (BF16) |
|---|---:|---:|
| `-c 256 --chunks 3` | 14,45 | 12,72 |
| `-c 512 --chunks 3` | 13,21 | 10,60 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU Axera AX8860 en versión de 128 GB de memoria; unos 74 GB de pesos permanecen residentes en el NPU.
- Almacenamiento NVMe recomendado, necesario para la tabla de embeddings n-gram de aproximadamente 50 GB que se lee de disco bajo demanda.
- SDK V0.9.0 verificado por el autor.
- El runtime ocupa los 4 núcleos del NPU en exclusiva; el servidor se ejecuta con `-np 1`.
- No cabe en GPU de consumo: el despliegue está atado al NPU AX8860 y a un fork específico de llama.cpp (`ZHEQIUSHUI/llama.cpp`, rama `wip/q38flash`, commit `04ca8f8cd`); el llama.cpp upstream no soporta la arquitectura.
- Opciones de despliegue: scripts `run.sh` (texto, imagen, chat, servidor) y `bench.sh`; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 33,7 tokens/s de decode con prompt corto, 24,0 tokens/s a 250 000 tokens de contexto, prefill de hasta 1330 tokens/s.
- Los prompts se procesan en rondas de 4096 tokens; al invocar los binarios directamente hay que pasar `-b 4096 -ub 4096`.
- El KV en el lado NPU se asigna siempre para 262 144 tokens, independientemente del contexto configurado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma | Rendimiento reportado |
|---|---|---|---|---|---|
| AXERA-TECH/Qwen3.8-Flash-Next-AX8860-llama.cpp | 179,55 B totales (MoE, 10/512 activos) | 262 144 | No disponible | NPU AX8860, llama.cpp fork | 33,7 tokens/s decode; PPL 14,45 (`-c 256`) |
| Qwen/Qwen3.8-Flash-Next (base) | No disponible en la información | No disponible en la información | No disponible en la información | No disponible | No disponible en la información |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con otras alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Solo el fork `ZHEQIUSHUI/llama.cpp` (rama `wip/q38flash`, commit `04ca8f8cd`) carga este GGUF; el llama.cpp upstream no soporta la arquitectura.
- La salida no es determinista bit a bit en placa: la misma petición repetida puede producir continuaciones distintas incluso con `temperature 0`.
- La cuantización NVFP4 en las matrices del NPU degrada la calidad respecto a la referencia BF16: el PPL en chino pasa de 12,72 a 14,45 (`-c 256`) y de 10,60 a 13,21 (`-c 512`).
- El primer procesamiento de un texto es más lento por la lectura bajo demanda de la tabla de embeddings n-gram de aproximadamente 50 GB desde disco.
- El servidor desactiva el modo de pensamiento por defecto (`--reasoning off`); hay que habilitarlo explícitamente si se necesita.
- El runtime toma los 4 núcleos del NPU en exclusiva, lo que impide co-ejecutar otras cargas en el NPU.
- Licencia no disponible: no puede confirmarse la viabilidad de uso comercial sin consultar la licencia del modelo base Qwen/Qwen3.8-Flash-Next.
- Idiomas soportados no disponibles formalmente; las pruebas publicadas se limitan a chino e inglés.
- Los ficheros descargados de Hugging Face no tienen permisos de ejecución; deben invocarse con `sh`.
- La tabla de embeddings n-gram y los pesos NPU (`dense.bin` 14 GB, `experts_seg0..2.bin` 20 GB cada uno) forman parte del repositorio y deben gestionarse junto al GGUF; los ficheros antiguos `qwen4exp-*` fueron eliminados en la actualización del 16 de diciembre de 2026.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.8-Flash-Next-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fork de llama.cpp: https://github.com/ZHEQIUSHUI/llama.cpp (rama `wip/q38flash`, commit `04ca8f8cd`)
