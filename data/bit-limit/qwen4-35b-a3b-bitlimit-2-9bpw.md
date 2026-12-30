# bit-limit/Qwen4-35B-A3B-BitLimit-2.9bpw

## Resumen

Qwen4-35B-A3B-BitLimit-2.9bpw es una version cuantizada a 2,9 bits por peso (bpw) del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario bit-limit el 27 de diciembre de 2026. El modelo original es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, ventana de contexto de 256K, vision multimodal, razonamiento y tool calling. La cuantizacion reduce el nucleo transformer a 11,70 GiB en GPU, con un total de repositorio de 15,18 GiB, frente a los mas de 55 GiB del modelo base en BF16.

La relevancia practica de esta release es que hace viable ejecutar un modelo multimodal MoE de 35B en una unica GPU consumer de gama alta (por ejemplo, una RTX 4090 D de 48 GB) manteniendo, segun el autor, una capacidad cercana a FP8. La clave tecnica es que la tabla PLE de n-gramas del modelo base (38,15 GiB, en BF16) no se duplica ni se copia al repositorio: el plugin de inferencia la transmite dinamicamente desde el repositorio original hacia RAM del host o NVMe, con 0 GiB de VRAM.

La ficha se basa exclusivamente en los metadatos de Hugging Face y la model card proporcionada; no se dispone de benchmarks publicados comparativos ni de documentacion adicional del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal (image-text-to-text), con tabla PLE de n-gramas en el host |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); metadatos del Hub reflejan 5.029.804.755 parametros de pesos completos en los shards cuantizados |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | BitLimit a 2,9 bpw (nucleo transformer: MoE 10,80 GiB + denso 0,90 GiB); embeddings, LM head, normas y encoder de vision en BF16 |
| Idiomas soportados | No disponible (metadatos sin idiomas declarados) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | Safetensors; libreria de inferencia vLLM con plugin BitLimit |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen4-35B-A3B original. El modelo base emplea una arquitectura de mezcla de expertos con 35B de parametros totales y 3B activos por token, mas un encoder de vision para el procesamiento de imagenes en la misma pipeline image-text-to-text. La cuantizacion BitLimit comprime el nucleo transformer a 2,9 bits por peso, separando el almacenamiento en tres bloques: MoE cuantizado (10,80 GiB), capa densa cuantizada (0,90 GiB) y componentes en BF16 sin cuantizar (embeddings, LM head, normas y encoder de vision, 3,48 GiB), todos en VRAM.

Una particularidad del modelo base es la tabla PLE de n-gramas de 38,15 GiB en BF16, que en esta release no se almacena en el repositorio: el plugin bitlimit-vllm la transmite desde Qwen/Qwen4-35B-A3B (o desde un directorio local `--ple-dir`) hacia RAM del host o NVMe. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base se entreno con RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de varios pasos, segun el modelo base.
- Procesamiento multimodal image-text-to-text: encoder de vision incluido en BF16 dentro de los pesos.
- Tool calling y function calling, segun la descripcion del modelo base.
- Capacidades de agente y razonamiento multi-paso.
- Ventana de contexto de 256K tokens, adecuada para conversaciones largas y documentos extensos.
- Capacidades multilingues: no disponibles en metadatos; no declaradas por el autor.
- El cuantizador BitLimit conserva supuestamente una capacidad "cercana a FP8", sin datos publicados de comparativa.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con capturas de pantalla o imagenes del usuario gracias al encoder de vision y a la ventana de 256K tokens, manteniendo el historial completo en el contexto.
- Analisis de documentos extensos: con 256K de contexto y el nucleo MoE activando solo 3B por token, se puede procesar informes de decenas de miles de tokens en una sola GPU consumer, resumiendo o extrayendo campos estructurados.
- Generacion de codigo asistida: soporta tool calling, por lo que puede integrarse en pipelines de CI/CD o en entornos de desarrollo para invocar herramientas externas, ejecutar linters y proponer parches.
- Agentes automatizados: el razonamiento multi-paso permite construir agentes que planifican y ejecutan subtareas encadenadas con contexto largo entre pasos.
- Despliegue en entornos con VRAM limitada: con 15,18 GiB de VRAM y 256K de contexto, sirve para poner en produccion un modelo de 35B MoE en una unica RTX 4090 D 48 GB o similar, sin clúster multi-GPU obligatorio.
- Investigacion sobre cuantizacion: el repositorio y el plugin asociado sirven para evaluar el comportamiento de un MoE multimodal a 2,9 bpw frente a FP8, medir impacto de la tabla PLE en RAM del host y experimentar con tensor parallelism (`--tp 2`).
- Despliegue como servidor OpenAI-compatible: `bitlimit-serve` permite levantar un endpoint compatible con la API de OpenAI y conectar aplicaciones existentes sin reescribir integraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Si se incluyen mediciones de throughput en una RTX 4090 D 48 GB con vllm==0.36.0 y BF16 KV cache:

| Metrica | Valor |
|---|---:|
| Decode C = 1 | 116,8 tok/s (8,57 ms/token) |
| Decode C = 4 | 287,8 tok/s |
| Decode C = 8 | 448,1 tok/s |
| Decode C = 16 | 693,0 tok/s |
| Decode C = 32 | 930,1 tok/s |
| Prefill (37K tokens) | 9.992 tok/s |

## Requisitos de hardware

- VRAM estimada: 15,18 GiB para el repositorio completo (11,70 GiB de nucleo cuantizado + 3,48 GiB en BF16); 0 GiB de VRAM para la tabla PLE, que reside en RAM del host o NVMe segun el plugin.
- GPU recomendadas: RTX 4090 D 48 GB (medido por el autor), NVIDIA SM80+ en general, con driver >= 580 y CUDA 12.x; tambien A100/H100 si se busca mas ancho de banda o contexto y tensor parallelism.
- Cabe en GPU consumer: si, en RTX 4090 D 48 GB y modelos con 24 GB o mas de VRAM si se respeta la huella de 15,18 GiB y el espacio para KV cache; no se han publicado mediciones en GPU de 24 GB.
- Opciones de despliegue: vLLM >= 0.36.0 con el plugin bitlimit-inference (`bitlimit-serve`, servidor compatible OpenAI); tensor parallelism con `--tp 2`; opcion de reutilizar un directorio local del modelo base con `--ple-dir`.
- Requisitos de entorno: Linux, Python 3.11-3.13.
- Latencia y throughput: 8,57 ms por token en decode C=1 y 9.992 tok/s de prefill en 37K tokens, medidos con CUDA Graph y KV cache en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B-BitLimit-2.9bpw | 35B totales / 3B activos | 256K | Si (image-text-to-text) | Apache 2.0 | Hub, 110 descargas, 2 likes |
| Qwen/Qwen4-35B-A3B (base, BF16) | 35B totales / 3B activos | 256K | Si | Apache 2.0 | Hub, modelo base oficial |
| Otros modelos comparables del mismo autor | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de benchmarks que permitan comparar calidad entre esta cuantizacion y el modelo base u otras cuantizaciones de Qwen4-35B-A3B. La comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad: el impacto de 2,9 bpw en MMLU, HumanEval u otras pruebas frente a FP8 no esta documentado, por lo que la afirmacion "cercana a FP8" no es verificable con los datos disponibles.
- Requiere el plugin bitlimit-inference y la libreria vLLM >= 0.36.0; no es un modelo usable directamente con llama.cpp, Ollama o TGI segun la informacion disponible.
- Depende del modelo base Qwen/Qwen4-35B-A3B para la tabla PLE de n-gramas: si no se pasa `--ple-dir` o no hay acceso al repositorio base, el servidor debera descargar 38,15 GiB y almacenarlos en RAM del host o NVMe, lo que anade requisitos de memoria y almacenamiento no reflejados en el repositorio.
- Se recomienda GPU NVIDIA SM80+ con driver >= 580 y Linux; no hay soporte documentado para hardware AMD, Apple Silicon ni CPU pura.
- Riesgo de alucinacion y sesgos del modelo base: no disponibles en la informacion proporcionada; aplican los sesgos heredados de Qwen4-35B-A3B, sin evaluacion especifica para esta cuantizacion.
- No hay informacion sobre idiomas soportados; para aplicaciones en castellano conviene validar calidad empirical antes de produccion.
- La cuantizacion de un MoE a 2,9 bpw puede degradar de forma no uniforme tareas de razonamiento y tool calling; no hay datos publicados de robustez.
- Licencia Apache 2.0 permite uso comercial y modificaciones, siempre que se cumplan las condiciones de la licencia, incluida la atribucion y el aviso de cambios; hereda las condiciones del modelo base.
- Repositorio con 110 descargas y 2 likes a fecha de creacion: madurez limitada y comunidad de usuarios pequena.

## Enlaces

- Hugging Face: https://huggingface.co/bit-limit/Qwen4-35B-A3B-BitLimit-2.9bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plugin de inferencia: https://github.com/bit-limit/bitlimit-inference
- Instalacion CUDA 12.x y drivers: https://github.com/bit-limit/bitlimit-inference#cuda-12x-driver-install
