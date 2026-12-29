# mademiralay/SmolLM2-135M-MadZip

## Resumen

SmolLM2-135M-MadZip es un repositorio publicado por mademiralay que contiene un archivo comprimido sin perdida del `model.safetensors` de SmolLM2-135M, el modelo de lenguaje de 135 millones de parametros desarrollado por HuggingFaceTB. No es un modelo nuevo ni un ajuste fino: es el mismo modelo base almacenado con el formato propietario de MadZip (`model.safetensors.mzip`), una libreria de compresion de pesos BF16 basada en rANS y C++17 con OpenMP.

El problema que aborda es el almacenamiento y el transporte de checkpoints BF16: el `model.safetensors` original ocupa 269,06 MB (272 tensores) y la version MadZip con `-p max` ocupa 177,35 MB, un ahorro sin perdida del 34,09 % (factor 1,517x). La reconstruccion es bit a bit identica (SHA-256 completo del archivo, 0 errores de bit), por lo que el modelo resultante tras descomprimir es exactamente el original.

Su relevancia ahora es metodologica: MadZip se presenta como una alternativa a cuantizacion con perdida para reducir el tamanio en disco y en VRAM de modelos grandes en BF16, con comparativas frente a `zstd -19` y ZipNN 0.5.4 y con un kernel Triton de GEMV fusionado que permite cargar pesos comprimidos directamente en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-135M); MadZip no modifica la arquitectura, solo comprime los pesos |
| Parametros totales | 135 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Ninguno: compresion sin perdida en BF16 ("zero-quantization"). Formato `.mzip` |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors.mzip` (MadZip); se reconstruye a safetensors BF16 bit a bit identico |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es la de SmolLM2-135M: un transformer decoder-only de 135 millones de parametros en precision BF16. Este repositorio no introduce cambios en la arquitectura, ni entrenamiento adicional, ni ajuste fino; la etiqueta `base_model:finetune:HuggingFaceTB/SmolLM2-135M` de Hugging Face no corresponde a un finetuning propio, sino a la relacion con el modelo base.

La innovacion tecnica esta en la capa de compresion MadZip v0.2.0: un codificador rANS en C++17 con OpenMP para CPU y un kernel de decodificacion en Triton (`MadZip-GPU24`) con GEMV fusionado en registros que permite la inferencia en directo desde pesos comprimidos en memoria. Segun la model card, el formato alcanza 34,09 % de ahorro en el `model.safetensors` completo, frente al 33,31-33,37 % de ZipNN 0.5.4, a unos 10,52 bits por peso, a menos del 0,2 % del limite de Shannon para BF16. La decodificacion en CPU reporta 0,9-1,7 GB/s en 4 nucleos, y en GPU, con el kernel Triton fusionado, 0,581 ms por operacion (78 % del rendimiento de cuBLAS BF16) con 0,000000 de error.

## Capacidades

- Generacion de texto autoregresiva heredada de SmolLM2-135M (el modelo base, sin cambios en pesos).
- Razonamiento y codigo basicos: capacidad limitada por el tamanio de 135 millones de parametros, no por el formato de compresion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: almacenamiento y carga de pesos BF16 sin perdida, con reconstruccion bit exacta verificable mediante SHA-256.
- Inferencia en directo sobre pesos comprimidos en GPU mediante el kernel Triton de MadZip.

## Casos de uso

- Archivo y versionado de checkpoints BF16: almacenar `model.safetensors` como `.mzip` reduce el tamanio un 34,09 % sin riesgo de degradacion, ya que la reconstruccion es bit a bit identica y verificable con SHA-256.
- Distribucion de modelos en redes con ancho de banda limitado: un checkpoint de 269,06 MB se transfiere como 177,35 MB (1,517x menos datos), con descompresion posterior en tres comandos.
- Integracion en pipelines de CI/CD que validan integridad: el hash SHA-256 exacto (`80521b40...d55da1`) permite comprobar que el modelo reconstruido es identico al original antes de desplegarlo.
- Evaluacion comparativa de compresores: usar este repositorio como caso de referencia reproducible frente a `zstd -19` y ZipNN 0.5.4 en tareas de compresion de pesos.
- Prototipado docente e investigacion sobre compresion de LLM: el modelo de 135 millones es lo bastante pequeno para probar el flujo `pack`/`unpack` y la decodificacion GPU en una NVIDIA L4 o en Colab.
- Inferencia con memoria GPU restringida: segun la model card, el enfoque MadZip permite cargar un modelo BF16 de 29,54 GB (`Qwen2.5-14B-Instruct`) en 20,3 GB de VRAM en una GPU de 22 GB, a 6,33 tok/s; el mismo mecanismo se aplica a este checkpoint pequeno.
- Pruebas de latencia de decodificacion en tiempo real: aprovechar la decodificacion Triton de 0,581-0,832 ms por GEMV para medir el coste de servir pesos comprimidos frente a BF16 sin comprimir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos publicados son de compresion y rendimiento de la libreria MadZip:

| Metrica | Resultado |
|---|---|
| Tamano original `model.safetensors` | 269,06 MB (272 tensores, BF16) |
| Tamano MadZip (`-p max`) | 177,35 MB |
| Ahorro sin perdida | 34,09 % (1,517x) |
| Errores de bit tras reconstruccion | 0 (SHA-256 identico) |
| Comparativa frente a `zstd -19` | 29 MB menos comprimido, 13x mas rapido empaquetando, 3,1x mas rapido desempaquetando |
| Comparativa frente a ZipNN 0.5.4 | 34,18-34,28 % frente a 33,31-33,37 % (~10,52 bits/peso, a ~0,2 % del limite de Shannon en BF16) |
| Decodificacion CPU (4 nucleos) | 0,9-1,7 GB/s |
| Decodificacion GPU Triton en NVIDIA L4 22 GB | 0,832 ms (238,9 GB/s HBM, 22 % mas rapido que `memcpy` BF16 en bruto) |
| GEMV fusionado v0.2 en NVIDIA L4 | 0,581 ms (2,04x mas rapido que v0.1, 78 % de cuBLAS BF16, 0,000000 de error, 0 MB de scratch) |
| Carga de Qwen2.5-14B-Instruct BF16 (29,54 GB) en 22 GB de L4 | 20,3 GB de VRAM, 36,3 s de carga, 6,33 tok/s |

## Requisitos de hardware

- VRAM para inferencia: el checkpoint comprimido ocupa 177,35 MB en disco; la reconstruccion a BF16 en memoria requiere los 269,06 MB de los pesos. Con 135 millones de parametros, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 0,5 GB de VRAM libre para el modelo aislado, incluidas GTX 1650, RTX 2060, RTX 3060, RTX 4090, y GPUs de centro de datos como A100 o H100; los kernels Triton se verificaron en NVIDIA L4 de 22 GB.
- GPU consumer: si, cabe en cualquier GPU consumer actual, incluso en modelos con 4 GB de VRAM, sumando el margen para la cache KV.
- Despliegue: el repo usa la libreria `madzip`, y la reconstruccion a safetensors permite cargar el modelo en cualquier framework estandar (por ejemplo, transformers o llama.cpp tras conversion a GGUF). La model card documenta tambien `madzip unpack` y la decodificacion GPU via Triton; no se mencionan integraciones especificas con vLLM, TGI u Ollama.
- Latencia y throughput: para MadZip se reportan 0,832 ms (decodificacion Triton en bruto) y 0,581 ms (GEMV fusionado) por operacion en NVIDIA L4. Para el modelo SmolLM2-135M en concreto no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo / formato | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SmolLM2-135M-MadZip (este repo) | 135 M | No disponible | Apache-2.0 | Checkpoint BF16 comprimido sin perdida (177,35 MB de 269,06 MB) |
| HuggingFaceTB/SmolLM2-135M | 135 M | No disponible | Apache-2.0 | Modelo base original sin comprimir; mismos pesos exactos |
| SmolLM2-135M en GGUF (cuantizado) | 135 M | No disponible | Apache-2.0 | Cuantizacion con perdida; reduce tamano a costa de precision numerica |
| ZipNN 0.5.4 sobre el mismo checkpoint | 135 M | No disponible | Apache-2.0 (libreria) | 33,31-33,37 % de ahorro frente al 34,09 % de MadZip |

## Limitaciones y advertencias

- El repositorio no publica resultados de evaluacion de calidad (MMLU, HumanEval, GSM8K), por lo que la utilidad real del modelo en tareas especificas no esta verificada en la informacion disponible.
- SmolLM2-135M es un modelo de 135 millones de parametros: su capacidad de razonamiento, codigo y conocimiento factual es limitada en comparacion con modelos de mayor escala, y presenta un riesgo notable de alucinacion en tareas abiertas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de uso en produccion.
- El formato `.mzip` es propietario del autor y requiere la libreria `madzip` (clonada desde GitHub y compilada con `make`) para su desempaquetado; el modelo no se puede cargar directamente sin esa dependencia.
- La compresion sin perdida no acelera la inferencia respecto a BF16 en la mayoria de configuraciones; el beneficio principal es de almacenamiento y memoria. Los datos de rendimiento se refieren a un caso grande (Qwen2.5-14B-Instruct) en NVIDIA L4, no al modelo de 135 M.
- La model card no especifica idiomas soportados ni longitud de contexto para este checkpoint; se deben consultar los de SmolLM2-135M base.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar el cumplimiento de la licencia y el aviso de atribucion del autor al redistribuir el archivo comprimido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mademiralay/SmolLM2-135M-MadZip
- Repositorio GitHub de MadZip: https://github.com/mademiralay/madzip
- Notebook Colab de demostracion GPU: https://colab.research.google.com/github/mademiralay/madzip/blob/main/notebooks/madzip_colab_gpu_demo.ipynb
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Perfil del autor en GitHub: https://github.com/mademiralay
