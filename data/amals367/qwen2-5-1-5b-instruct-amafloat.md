# AmaLS367/Qwen2.5-1.5B-Instruct-AmaFloat

## Resumen

AmaFloat es un repositorio de pesos comprimidos de forma sin pérdida (lossless) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario AmaLS367 bajo el proyecto AmaFloat. No es un modelo nuevo ni un fine-tuning: los 338 tensores son bit-exactos respecto a los pesos BF16 originales de Qwen, pero se almacenan en un formato propietario (`.amaf`) que reduce el peso en disco un 32,56 % (de 3,087 GB a 2,082 GB) y el uso de VRAM en 768 MiB en una Tesla T4 (de 3186 MiB a 2418 MiB).

El mecanismo consiste en aplicar codificación Huffman canónica al byte alto de cada peso BF16 (signo y 7 bits de exponente) y guardar el byte bajo sin comprimir. Con la opción `--hz`, un kernel CUDA decodifica los pesos en registros durante la ejecución, manteniendo la representación comprimida en VRAM. El coste medido es una caída del 7,12 % en throughput de decodificación (69,27 tok/s frente a 74,58 tok/s en T4).

Su relevancia es práctica: permite ejecutar un modelo de 1.5B en GPUs con poca memoria (T4 de 16 GB, GPUs consumer de gama media) sin recurrir a cuantización con pérdida, manteniendo la precisión BF16 original. La contrapartida es que requiere el runtime AmaFloat y no es cargable directamente con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.5B (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `--ctx 512`) |
| Tipos de cuantizacion | ninguna: BF16 sin perdida (codificacion Huffman del byte alto, byte bajo sin comprimir) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.amaf` (formato propietario AmaFloat v3); el original es `.safetensors` |

Datos adicionales del repositorio: 1 archivo de pesos comprimido de 2.082.110.241 bytes frente a 3.087.467.144 bytes del original; tamano del repo 2,1 GB; 338/338 tensores verificados bit-exactos con `amafloat verify`; SHA-256 del `.amaf`: `8a306cb1254a5f8e5acc716ffb7b3686f93f5717d79601f7586861fd5ea5fb48`.

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct, un transformer decoder-only de Qwen, que este repositorio no modifica ni reentrena: la model card indica explicitamente "No quantization or fine-tuning". Los datos de entrenamiento, composicion del dataset y fases de alineacion (RLHF/DPO) del modelo original no se detallan en la informacion proporcionada.

La innovacion tecnica reside en la capa de compresion. Cada peso BF16 (16 bits) se parte en dos bytes: el byte alto (bit de signo mas 7 bits de exponente) se codifica con Huffman canonico, y el byte bajo (1 bit de exponente mas mantisa) se almacena en crudo. La reconstruccion de los pesos es bit-exacta, si bien la model card aclara que esta garantia aplica a los pesos y no a los resultados en coma flotante entre kernels distintos. Con `--hz`, el kernel CUDA decodifica en registros al vuelo, de modo que la VRAM contiene la representacion comprimida.

## Capacidades

Las capacidades corresponden al modelo base Qwen2.5-1.5B-Instruct, no verificadas de forma independiente en este repositorio:

- Generacion de texto conversacional en ingles y otros idiomas (lista de idiomas no disponible).
- Razonamiento basico y resolucion de problemas de complejidad moderada, acorde a un modelo de 1.5B parametros.
- Generacion de codigo y matematicas a nivel basico-intermedio.
- Soporte de instrucciones y formato de chat (pipeline `text-generation`, etiqueta `conversational`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo de texto.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Ejecucion con pesos BF16 sin perdida mediante el runtime AmaFloat (`amafloat-run`, backend CUDA, sm_75+).

## Casos de uso

- Despliegue en GPUs con memoria limitada: ejecutar Qwen2.5-1.5B-Instruct en una Tesla T4 con 2418 MiB de VRAM en lugar de 3186 MiB, liberando 768 MiB para cache KV o para otros procesos en la misma GPU.
- Inferencia en entornos de notebook (Google Colab T4): el proyecto incluye un notebook de Colab y un tarball `amafloat-colab.tar.gz`, pensado para probar el modelo en GPU gratuita sin cuantizar.
- Evaluacion de tecnicas de compresion sin perdida: usar este repositorio como referencia reproducible (hashes SHA-256 y verificacion bit-exacta de 338 tensores) para comparar codificaciones alternativas de pesos BF16.
- Prototipado de asistentes conversacionales ligeros: el modelo base esta orientado a instrucciones y puede servir para demos de chat de baja latencia (69,27 tok/s de decodificacion en T4) donde no se requiere maxima calidad.
- Comparacion de rendimiento comprimido frente a BF16: el par de metricas de la model card (74,58 frente a 69,27 tok/s, mismo prompt y misma salida generada) permite medir el coste real de la decodificacion al vuelo en un hardware concreto.
- Integracion en pipelines de investigacion sobre formatos de pesos: el codigo de AmaFloat (repositorio GitHub con release v0.1.0) permite estudiar el formato `.amaf` v3 y su kernel CUDA como base para otras optimizaciones de memoria.

## Benchmarks y rendimiento

Datos publicados en la model card (Google Colab, Tesla T4, AmaFloat v0.1.0, CUDA, `.amaf` v3; prompt `The capital of France is`, `--ctx 512 --max-tokens 256 --ignore-eos`, 255 pasos de decodificacion cronometrados, una ejecucion por formato):

| Metrica | BF16 `.safetensors` | `.amaf` + `--hz` |
|---|---:|---:|
| Pesos en disco | 3.087 GB | 2.082 GB |
| VRAM reportada por el runner | 3186 MiB | 2418 MiB |
| Decodificacion (tok/s) | 74.58 | 69.27 |
| Salida generada | identica | identica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card advierte que los resultados dependen de GPU, contexto y runtime.

## Requisitos de hardware

- VRAM estimada: 2418 MiB con `.amaf` + `--hz` en T4 (frente a 3186 MiB en BF16), segun la model card.
- GPU recomendadas: el proyecto exige CUDA sm_75 o superior; la medicion publicada es sobre Tesla T4. No hay datos para A100, H100 ni RTX 4090.
- GPU consumer: cabe en GPUs consumer con al menos ~2,5 GB de VRAM libre (por ejemplo, RTX 3060 12 GB o superiores), aunque no hay mediciones publicadas en esas tarjetas.
- Opciones de despliegue: runtime propio `amafloat-run` con backend CUDA (`--backend cuda --weights *.amaf --hz`). Transformers no puede cargar `.amaf` directamente; para usar Transformers, vLLM, llama.cpp, Ollama o TGI habria que emplear los pesos `.safetensors` originales de Qwen2.5-1.5B-Instruct.
- Latencia y throughput: 69,27 tok/s de decodificacion en Tesla T4 con contexto 512 y 256 tokens maximos, un 7,12 % por debajo de BF16 (74,58 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / compresion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AmaLS367/Qwen2.5-1.5B-Instruct-AmaFloat | 1.5B | no disponible | `.amaf`, lossless (2.082 GB) | 69,27 tok/s en T4 | Apache-2.0 | Hugging Face + runtime AmaFloat |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | no disponible en la informacion proporcionada | `.safetensors` BF16 (3.087 GB) | 74,58 tok/s en T4 | Apache-2.0 | Hugging Face, ampliamente soportado |
| Qwen2.5-1.5B-Instruct cuantizado (GGUF Q4_K_M) | 1.5B | no disponible | cuantizacion con perdida (~1 GB) | no disponible | Apache-2.0 | llama.cpp, Ollama, etc. |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento de tarea frente a alternativas; la comparativa se limita a formato, tamano y throughput de decodificacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; dependen del modelo base Qwen2.5-1.5B-Instruct.
- Riesgo de alucinacion: propio de un modelo de 1.5B parametros; no se han publicado evaluaciones especificas en este repositorio.
- Limitaciones de contexto e idioma: la longitud de contexto y la lista de idiomas no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribucion y cumplimiento de los terminos de la licencia.
- Dependencia de runtime: Transformers no carga `.amaf`; es obligatorio usar `amafloat-run` (release v0.1.0) y CUDA sm_75+. Esto limita la integracion con ecosistemas estandar (vLLM, TGI, llama.cpp, Ollama).
- Garantia de precision acotada: la reconstruccion bit-exacta aplica a los pesos, no a los resultados en coma flotante entre kernels distintos.
- Coste de rendimiento: la decodificacion cae un 7,12 % en la medicion publicada; el dato proviene de una unica ejecucion en T4 y la propia model card advierte que depende de GPU, contexto y runtime.
- Madurez del proyecto: version v0.1.0, repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/Qwen2.5-1.5B-Instruct-AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/989aa7980e4cf806f80c7fef2b1adb7bc71aa306
- Repositorio GitHub de AmaFloat: https://github.com/AmaLS367/AmaFloat
- Release v0.1.0 (incluye `amafloat-colab.tar.gz`): https://github.com/AmaLS367/AmaFloat/releases/tag/v0.1.0
- Notebook de Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
