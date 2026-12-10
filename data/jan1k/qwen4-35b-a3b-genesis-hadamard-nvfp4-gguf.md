# jan1k/Qwen4-35B-A3B-Genesis-Hadamard-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Genesis-Hadamard-NVFP4-GGUF es una cuantización GGUF en formato NVFP4 con plegado Hadamard por bloques del modelo LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF, que a su vez deriva de unsloth/Qwen4-35B-A3B-GGUF. Lo publica el usuario jan1k y su interés radica en que comprime un modelo MoE multimodal de gran tamano a 40,15 GiB (6,21 bits por peso) aplicando una transformada de Hadamard normalizada de Sylvester-Walsh sobre las 120 matrices de los expertos enrutados antes de cuantizar a NVFP4, una tecnica pensada para reducir el error de cuantizacion en micro-bloques de 16 elementos.

El modelo base es un transformer disperso de tipo mezcla de expertos con arquitectura interna `qwen4exp`: 40 capas, 256 expertos enrutados y 8 activos por token, ademas de expertos compartidos, atencion con compuerta QKV y tensores de control SSM/HC/PLE. Segun los metadatos de safetensors, el checkpoint contiene 55.518.127.312 parametros totales, aunque la nomenclatura comercial del modelo lo etiqueta como 35B-A3B.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantizacion agresiva (NVFP4 con proteccion selectiva de tensores criticos a Q8_0, BF16 y F32) y, por otro, advierte de una dependencia fuerte del runtime, ya que requiere una compilacion de llama.cpp que habilite `LLM_ARCH_QWEN4EXP` en `load_hparams_hadamard()`. Sin ese parche, los pesos no se cargan correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), 40 capas, 256 expertos enrutados, 8 activos |
| Parametros totales | 55.518.127.312 (safetensors del checkpoint base); etiqueta comercial 35B-A3B |
| Parametros activos | 8 de 256 expertos enrutados por token (mas expertos compartidos); cifra exacta no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos MoE), Q8_0 (expertos compartidos, QKV gate, output head), BF16/F32 (routers, norms, tensores SSM/HC/PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (882 tensores, 40,15 GiB, 6,21 BPW); incluye `mmproj` de vision y MTP independiente |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados, de los que se activan 8 por token, complementados por expertos compartidos y por tensores de control asociados a componentes SSM/HC/PLE. El checkpoint incorpora una cabeza MTP (multi-token prediction) embebida en el bloque `blk.40`, que en esta cuantizacion se ha eliminado del GGUF principal y se distribuye como fichero aparte (`mtp-Qwen4-35B-A3B-Genesis-BF16.gguf`). Tambien incluye un proyector multimodal (`mmproj-Qwen4-35B-A3B-Genesis-BF16.gguf`) que habilita la entrada de imagen.

La innovacion tecnica de esta publicacion no esta en el entrenamiento, sino en el pipeline de cuantizacion. Se aplica un plegado Hadamard (`prism.hadamard` v1) con transformada normalizada de Sylvester-Walsh sobre el ultimo eje de entrada, tamano de bloque 16 (alineado con los micro-bloques de 16 elementos de NVFP4) y signos Rademacher deterministas (±1, `seed=0`, anchos [512, 2048]). El plegado afecta a las 120 matrices de expertos (`blk.0..39.ffn_{gate,up,down}_exps.weight`). Despues se cuantiza a NVFP4 aplicando reglas de proteccion del ecosistema Qwen4: expertos compartidos, compuerta QKV y cabeza de salida quedan en Q8_0, mientras que routers, normalizaciones y tensores de control SSM/HC/PLE se mantienen en BF16/F32. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational`.
- Procesamiento de imagen y texto (`image-text-to-text`), con proyector multimodal incluido.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4, aunque no se detallan en la model card.
- Prediccion multi-token (MTP) disponible mediante el fichero GGUF independiente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un MoE multimodal en estaciones de trabajo con 48 GB de VRAM: el GGUF de 40,15 GiB permite cargar el modelo completo en una unica GPU profesional (A6000, L40S, RTX 6000 Ada) con llama.cpp, sin necesidad de infraestructura multi-GPU.
- Asistentes conversacionales con entrada de imagen: gracias al pipeline `image-text-to-text` y al proyector `mmproj`, se puede construir un chat que reciba capturas, diagramas o fotografias y responda en texto dentro de la misma sesion.
- Experimentacion con cuantizacion NVFP4: el repositorio sirve como referencia reproducible para evaluar el impacto del plegado Hadamard sobre las matrices de expertos frente a cuantizaciones GGUF convencionales.
- Investigacion sobre eficiencia de MoE: con 8 de 256 expertos activos por token, el coste de inferencia por token es mucho menor que el de un denso de 55B, lo que facilita estudios de enrutamiento y calidad bajo cuantizacion agresiva.
- Generacion especulativa con MTP: el fichero MTP separado permite probar decodificacion multi-token sobre el modelo cuantizado en runtimes que lo soporten.
- Prototipado de pipelines multimodales en entornos con licencia Apache 2.0: al ser permisiva, se puede integrar en productos internos o servicios comerciales sin obligaciones de apertura del codigo.
- Evaluacion comparativa de recetas de cuantizacion: util para medir perplejidad y calidad de generacion entre BF16, Q8_0 y NVFP4 con Hadamard sobre el mismo checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 40-42 GB para el GGUF NVFP4 completo (40,15 GiB de pesos mas overhead de contexto y cache KV); el proyector multimodal y el fichero MTP anaden unos pocos GB adicionales.
- GPU recomendadas: NVIDIA A100 80 GB, H100 80 GB, L40S 48 GB, RTX 6000 Ada 48 GB, A6000 48 GB. En GPUs de 24 GB no cabe el modelo completo sin offloading a RAM.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) sin descarga parcial de capas a memoria del sistema, lo que degrada fuertemente el throughput.
- Opciones de despliegue: llama.cpp con una compilacion que habilite `LLM_ARCH_QWEN4EXP` en `load_hparams_hadamard()` (por ejemplo la rama `qwen4-hadamard` de `pehmee/advanced-gguf-quantizer-next`). vLLM, TGI y Ollama no estan confirmados para esta arquitectura y formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| jan1k/Qwen4-35B-A3B-Genesis-Hadamard-NVFP4-GGUF | 55,5B totales, 8/256 expertos activos | no disponible | GGUF NVFP4 + Q8_0 + BF16/F32, 40,15 GiB | Apache 2.0 | Requiere llama.cpp parcheado |
| LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF | 55,5B totales | no disponible | GGUF BF16 | no disponible | Modelo base sin cuantizar; mayor VRAM |
| unsloth/Qwen4-35B-A3B-GGUF | 55,5B totales | no disponible | GGUF (cuantizaciones estandar) | no disponible | Origen del checkpoint; sin plegado Hadamard |
| Modelos densos de ~30-35B (referencia generica) | ~30-35B | variable | GGUF, safetensors | variable | Menor coste de VRAM pero sin ventaja MoE de activacion dispersa |

## Limitaciones y advertencias

- Dependencia critica de runtime: sin una build de llama.cpp que reconozca `LLM_ARCH_QWEN4EXP` en `load_hparams_hadamard()`, los pesos no se cargan; no es un GGUF estandar interoperable con cualquier herramienta.
- El plegado Hadamard modifica la representacion interna de los expertos; cualquier herramienta que lea esos tensores sin desplegar la transformada obtendra resultados incorrectos.
- La cuantizacion NVFP4 es agresiva (6,21 BPW); se espera cierta perdida de calidad frente al BF16, no cuantificada en la model card.
- La cabeza MTP se ha eliminado del GGUF principal; la decodificacion especulativa requiere cargar el fichero MTP aparte y un runtime compatible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; deben asumirse los del modelo base Qwen4.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingue sin evaluacion previa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del funcionamiento del artefacto.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene verificar las condiciones del modelo base y de los checkpoints intermedios.
- El autor no publica datos de contexto maximo, por lo que el dimensionado de la cache KV en produccion queda sin guia.

## Enlaces

- [Hugging Face: jan1k/Qwen4-35B-A3B-Genesis-Hadamard-NVFP4-GGUF](https://huggingface.co/jan1k/Qwen4-35B-A3B-Genesis-Hadamard-NVFP4-GGUF)
- [Modelo base: LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF](https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF)
- [Origen: unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- Runtime de referencia citado: rama `qwen4-hadamard` de `pehmee/advanced-gguf-quantizer-next` (no se dispone de URL directa en la informacion proporcionada)
