# AmaLS367/Qwen2.5-0.5B-Instruct-AmaFloat

## Resumen

Qwen2.5-0.5B-Instruct-AmaFloat es una distribucion del modelo Qwen2.5-0.5B-Instruct de Alibaba Qwen, empaquetado en el formato propietario `.amaf` del proyecto AmaFloat (autor AmaLS367). El modelo subyacente es un transformer decoder-only de 0,5 mil millones de parametros, con 32.768 tokens de contexto, entrenado para generacion de texto e instrucciones en ingles. Lo relevante aqui no es el modelo en si, sino el contenedor: AmaFloat aplica una codificacion Huffman sin perdidas sobre los pesos BF16, reduciendo el checkpoint de 988,1 MB a 664,6 MB (67,3 % del tamano original) con correspondencia bit a bit en los 290 tensores, sin cuantizacion ni cambio de perplejidad.

El proyecto se apoya en un runtime propio escrito en Rust con un megakernel CUDA persistente (`amafloat-run --hz`) que mantiene los pesos comprimidos en VRAM y decodifica en registros dentro de la propia GEMV. Sobre una RTX 3050 Laptop de 4 GB reporta 163,2 tok/s frente a 152,9 tok/s en BF16 (+6,7 %) y 806 MiB de VRAM frente a 1062 MiB. Es, por tanto, una propuesta de compresion de pesos sin perdidas orientada a despliegue en GPU de gama baja, no un modelo nuevo ni un finetune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible; el formato `.amaf` es compresion BF16 sin perdidas, no cuantizacion |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.amaf` (contenedor AmaFloat, block size 4096); `model.safetensors` no incluido, reconstruible con `amafloat decompress` |

## Arquitectura y entrenamiento

El modelo es el Qwen2.5-0.5B-Instruct original sin modificaciones en los pesos: el autor indica explicitamente que no es un finetune ni una cuantizacion, y que los logits coinciden bit a bit con la ejecucion en BF16. La innovacion reside en el formato de almacenamiento. Un valor BF16 se descompone en byte alto (signo, exponente y bit superior de mantisa), con una entropia de aproximadamente 2,6 bits en redes entrenadas, y byte bajo (cola de mantisa), de distribucion casi uniforme. AmaFloat codifica el byte alto con un codigo Huffman canonico de longitud limitada y guarda el byte bajo en bruto; la decodificacion se hace en registros dentro de la GEMV, respetando el mismo orden de evaluacion FMA que el kernel BF16 estandar. El layout Huffman codifica de forma nativa el hidden size de 896, que no es multiplo de 256, sin padding de ceros almacenado ni decodificado.

El runtime incluye `amafloat verify`, que decodifica los 290 tensores y comprueba que recuperan los bytes originales, y un megakernel persistente (`amafloat-run --hz`) que ejecuta el paso completo de decodificacion de Qwen2 en un unico lanzamiento CUDA. No hay datos disponibles sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML (`--chat` en el runtime).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen2.5-0.5B-Instruct.
- Generacion de codigo y matematicas basicas, limitadas por el tamano de 0,5B de parametros.
- Capacidades multilingues: los metadatos declaran solo ingles; el modelo base Qwen2.5 soporta mas idiomas, pero no se documenta en esta ficha.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades especiales: no se documentan vision, audio ni modo de razonamiento extendido.
- Ejecucion con pesos comprimidos en VRAM mediante megakernel CUDA (`sm_86+`), con decodificacion en lote 1.

## Casos de uso

- Despliegue en portatiles y equipos con GPU de gama baja: el checkpoint comprimido ocupa 664,6 MB y el megakernel usa 806 MiB de VRAM total, lo que permite ejecutar el modelo en una GPU de 4 GB como la RTX 3050 Laptop del benchmark.
- Prototipado rapido de asistentes conversacionales en ingles: el modelo cabe en memoria y responde a mas de 160 tok/s en hardware modesto, suficiente para iterar sobre prompts y plantillas ChatML.
- Generacion de texto en entornos con almacenamiento o ancho de banda limitados: el formato `.amaf` reduce el peso en disco a un 67,3 % del BF16, util para distribuir el checkpoint en imagenes de contenedor o dispositivos embebidos.
- Investigacion sobre compresion de pesos sin perdidas: el repositorio sirve como referencia reproducible para validar codificacion Huffman de BF16 y decodificacion en registros dentro de kernels GEMV.
- Evaluacion de runtimes CUDA personalizados: el megakernel persistente permite medir latencia y throughput de un paso de decodificacion completo en un solo lanzamiento, con comparativa directa frente a BF16.
- Restauracion a formato estandar para pipelines existentes: `amafloat decompress` reconstruye `model.safetensors` byte a byte, de modo que el modelo puede cargarse despues en transformers, vLLM u otros runtimes compatibles con Qwen2.
- Tareas auxiliares de bajo coste como clasificacion de texto corto, resumen de fragmentos o generacion de respuestas plantilla, donde el tamano de 0,5B y el contexto de 32.768 tokens son suficientes.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en NVIDIA GeForce RTX 3050 Laptop GPU (4 GB, sm_86, ~172 GB/s de pico medido, limite de 40 W):

| Metrica | BF16 `.safetensors` | AmaFloat `.amaf` + `--hz` | Delta |
|---|---|---|---|
| Tamano en disco | 988,1 MB | 664,6 MB | 67,3 % del original |
| Roundtrip | — | 290 tensores bit-identicos | sin perdida |
| Decode (400 tok, 3 ejecuciones intercaladas, GPU a 55 °C) | 152,9 tok/s | 163,2 tok/s | +6,7 % |
| VRAM total | 1062 MiB | 806 MiB | −256 MiB |
| Pesos GEMV en VRAM | 942 MiB | 664 MiB | −30 % |
| Perplejidad WikiText-2 (`wiki.test.raw`, 1023 tokens) | 9,3626 | 9,3626 | identica |
| Logits en ultima posicion | — | bit-identicos | max abs diff = 0 |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible; al ser pesos identicos al modelo base, los resultados serian los de Qwen2.5-0.5B-Instruct.

## Requisitos de hardware

- VRAM estimada para inferencia: 806 MiB en el megakernel AmaFloat con `--hz`; 1062 MiB en BF16 con safetensors.
- GPU recomendadas: el megakernel requiere NVIDIA con `sm_86+` (Ampere o posterior); el benchmark se realizo en RTX 3050 Laptop de 4 GB.
- Cabe en GPU de consumo: si, en cualquier GPU NVIDIA con 4 GB o mas y compute capability 8.6 o superior; no hay soporte documentado para ROCm, Metal ni CPU en el runtime AmaFloat.
- Opciones de despliegue: `amafloat-run` (megakernel CUDA, lote 1) o `amafloat decompress` para recuperar `model.safetensors` y usar transformers, vLLM u otro runtime compatible con Qwen2. No hay soporte de llama.cpp, Ollama ni TGI para el formato `.amaf`.
- Latencia y throughput estimados: 163,2 tok/s en decodificacion sobre RTX 3050 Laptop 4 GB con `--hz`; 152,9 tok/s en BF16. No se reporta latencia de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-AmaFloat | 0,5B | 32.768 | Apache 2.0 | `.amaf` (runtime propio) | Hugging Face, 97 descargas |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Apache 2.0 | safetensors | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | safetensors | Hugging Face |
| Llama 3.2 1B Instruct | 1,2B | 131.072 | Llama 3.2 Community License | safetensors, GGUF | Hugging Face, amplio ecosistema |

La ventaja de AmaFloat frente al checkpoint original es exclusivamente de tamano en disco y VRAM, con igualdad bit a bit en las salidas; su desventaja es la dependencia de un runtime propio en Rust y CUDA que no puede leer `transformers` ni `vLLM`.

## Limitaciones y advertencias

- `transformers` y `vLLM` no pueden leer `.amaf`; es necesario usar el runtime AmaFloat o descomprimir a safetensors.
- El megakernel requiere GPU NVIDIA `sm_86+` y decodifica con lote 1, por lo que no sirve para inferencia en lote de alto rendimiento.
- El modelo base de 0,5B tiene capacidad limitada de razonamiento, codigo y matematicas; es propenso a alucinaciones en tareas complejas.
- El idioma declarado es solo ingles; el rendimiento en castellano no esta documentado.
- El repo tiene 97 descargas y 0 likes, con fecha de creacion en diciembre de 2026; es un proyecto de autor individual sin validacion externa publicada.
- La licencia Apache 2.0 permite uso comercial, pero el runtime AmaFloat no documenta su propia licencia en la informacion proporcionada.
- El checkpoint original `model.safetensors` no se incluye en el repo; hay que reconstruirlo con `amafloat decompress`.
- No hay datos publicados de sesgos, evaluaciones de seguridad ni pruebas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/Qwen2.5-0.5B-Instruct-AmaFloat
- Repositorio del proyecto AmaFloat: https://github.com/AmaLS367/AmaFloat
- Benchmarks de los seis modelos del proyecto: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
