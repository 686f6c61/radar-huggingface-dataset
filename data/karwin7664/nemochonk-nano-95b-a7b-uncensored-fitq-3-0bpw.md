# karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-3.0bpw

## Resumen
NemoChonk-Nano-95B-A7B-Uncensored-FITQ-3.0bpw es una version cuantizada con FITQ 1.0 (Fewest-Instruction Trellis Quantization) del modelo multimodal de mezcla de expertos NemoChonk-Nano-95B-A7B-Uncensored, un derivado "sin censura" del preview mistralai/NemoChonk-Nano-95B-A7B. Lo publica el usuario karwin7664 en Hugging Face y su proposito es reducir el peso de un modelo de 95.000 millones de parametros totales (7.000 millones activos) hasta una tasa media de 3,0 bits por peso, logrando un unico fichero de 38,64 GB que cabe en GPU de consumo alta y en aceleradores profesionales de gama media.

La relevancia inmediata del checkpoint radica en que, a traves del runtime CUDAXceed (y sus forks por arquitectura), el mismo fichero `.fitq` se ejecuta sobre CUDA `sm_70` a `sm_120` y Metal sin reconvertir. El modelo conserva la torre de vision de tipo Pixtral -cuantizada a int8 en esta receta- y por tanto mantiene el pipeline `image-text-to-text` de su base.

Se trata de un artefacto comunitario de bajo uso (105 descargas, 0 likes, creado el 25 de diciembre de 2026) y no de un lanzamiento oficial de Mistral AI. Conviene tratarlo como un experimento de cuantizacion reproducible antes que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con torre de vision tipo Pixtral; cuantizacion trellis FITQ 1.0 |
| Parametros totales | 95B (95.000 millones), segun la denominacion del modelo |
| Parametros activos | 7B (7.000 millones), segun la denominacion A7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 (trellis) a 3,0 bpw de media en el tronco; codificador de vision en int8 |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license ("other", con fichero LICENSE.md) |
| Formato de pesos | `.fitq` (formato FITQ 1.0, fichero unico `model.fitq` de 38.640.174.982 bytes, equivalente a 35,99 GiB) |

## Arquitectura y entrenamiento
El checkpoint es una conversion determinista de `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`, que a su vez deriva de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La arquitectura subyacente es MoE: 95B de parametros totales de los que solo 7B se activan por token, lo que permite un coste de computo por token comparable al de un modelo denso de 7B mientras el conocimiento almacenado se acerca al de un modelo de 95B. La torre de vision procede del linaje Pixtral, de ahi la etiqueta `pixtral` y el pipeline `image-text-to-text`.

La contribucion concreta de este repositorio es la cuantizacion FITQ 1.0 (Fewest-Instruction Trellis Quantization), aplicada con `fitq v1.0.2` y la receta: bitrate medio objetivo de 3,0 bpw, modo de calidad `--quality fast`, `--effort keep256`, vision a `--vision int8` y `--allow-lowbit`. La verificacion se realizo con `python -m fitq.verify --write-sha256`, `vx inspect` y un fichero `SHA256SUMS.txt`; el SHA-256 del payload es `baf4ae90065d61b1f9c0607c27d4836cce3d6dafb55ccdf9c7619078b91f2a1b`. Segun la especificacion FITQ 1.0, el formato es neutral respecto al hardware, de modo que el mismo `model.fitq` se ejecuta en distintos runtimes CUDA y Metal a traves de CUDAXceed sin reconversion. No se publica informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO, ni sobre el procedimiento de "sin censura" del modelo base.

## Capacidades
- Generacion de texto y conversacion multilingue en ingles, coreano, chino y japones.
- Comprension de imagen y texto en un unico pipeline (`image-text-to-text`), con torre de vision tipo Pixtral en int8.
- Capacidad de razonamiento y generacion de codigo heredadas del modelo base, no evaluadas en este checkpoint.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Comportamiento "sin censura" (uncensored): el modelo base ha sido modificado para reducir rechazos; no se detalla la tecnica empleada.
- Compatibilidad de ejecucion con el ecosistema Xceed: Windows/Ampere, Volta, Turing, Hopper, Ada y Blackwell, ademas de Apple Metal.
- Estado de pensamiento explicito o etiquetas think: no documentado.

## Casos de uso
- Asistente multimodal en local: con 35,99 GiB de pesos, un usuario con una unica RTX 4090 (24 GB) o RTX PRO 6000 (96 GB) puede servir un modelo texto-imagen sin transmitir datos a la nube, siempre que el runtime soporte el formato `.fitq`.
- Atencion al cliente en ingles, coreano, chino y japones: combina cuatro idiomas en un unico modelo, lo que simplifica el despliegue multirregional; falta validar la calidad por idioma porque no hay benchmarks publicados.
- Procesamiento de documentos escaneados y capturas de pantalla: la torre de vision Pixtral permite extraer informacion de imagenes y combinarla con texto en una sola llamada, evitando un pipeline OCR seguido de LLM.
- Despliegue a traves de runtimes CUDAXceed y forks especificos (AmpereXceed, HopperXceed, AdaXceed, BlackwellXceed): el mismo fichero funciona en distintas generaciones de GPU, util para entornos con hardware heterogeneo.
- Experimentacion de investigacion en cuantizacion de baja bitrate: el fichero `.fitq` a 3,0 bpw con receta reproducible sirve para medir la degradacion de calidad de un MoE de 95B frente al checkpoint sin cuantizar.
- Generacion de contenido creativo sin filtros moderados: el autor etiqueta explicitamente el modelo como "uncensored", orientado a uso donde los rechazos sistematicos del modelo alineado resultan problematicos (con las limitaciones legales que se indican mas abajo).
- Almacenamiento y distribucion en entornos con poco ancho de banda: un unico fichero de 38,64 GB con checksum verificado (`SHA256SUMS.txt`) simplifica la distribucion frente a checkpoints multi-shard.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 35,99 GiB de pesos en el fichero `.fitq`; el pico real depende del runtime CUDAXceed y del espacio de estados KV, que no esta documentado. Con 7B de parametros activos, el trafico de memoria por token es bajo, pero la huella total es de 96 GB solo para los pesos si se cargan completos.
- GPU recomendadas: H100 / H200 / GH200 (especificados como "Primary" en HopperXceed), A100 (Primary en AmpereXceed), B200 / B300 / RTX PRO 6000 (BlackwellXceed), L40S y RTX 6000 Ada (AdaXceed), V100 (VoltaXceed), T4 / Quadro RTX 6000 / 2080 Ti (TuringXceed).
- GPU de consumo: no cabe en tarjetas de 24 GB o menores como RTX 4090, 4080 o 3090 al cargar los pesos completos; requiere tarjetas de 48 GB, 64 GB o superiores, o bien reparto entre varias GPU (repaso por capas), cuya compatibilidad no se documenta.
- Opciones de despliegue: exclusivamente el ecosistema CUDAXceed y sus forks; existen botones de despliegue en Vast.ai y RunPod. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.fitq` es propietario.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-FITQ-3.0bpw | 95B / 7B activos | no disponible | `.fitq` (3,0 bpw) | mistral-5-ecosystem-open-weight-license | Hugging Face, 105 descargas |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B activos | no disponible | safetensors (probable) | no disponible | Hugging Face, base del checkpoint |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | no disponible | no disponible | no disponible | modelo original de Mistral |

Otros modelos comparables de la misma categoria (MoE multimodal de ~95B totales) no estan identificados en la informacion disponible.

## Limitaciones y advertencias
- La cuantizacion a 3,0 bpw con modo de calidad `--quality fast` introduce degradacion de calidad frente al checkpoint sin cuantizar; no se publica ninguna evaluacion que cuantifique esta perdida.
- El modelo base es "uncensored": reduce los rechazos habituales frente a contenido sensible, lo que desplaza al operador toda la responsabilidad sobre cumplimiento legal y politicas de uso.
- Riesgo de alucinacion no medido: no hay benchmarks de veracidad, multimodalidad ni siguimiento de instrucciones.
- Solo cuatro idiomas (en, ko, zh, ja); el espanol no esta declarado como soportado.
- Requiere un runtime especifico (CUDAXceed o sus forks) y no es directamente ejecutable en vLLM, llama.cpp, Ollama ni TGI; la dependencia de un proyecto comunitario unico limita la portabilidad a largo plazo.
- El repositorio tiene un uso muy bajo (105 descargas, 0 likes) y no esta asociado a la organizacion oficial de Mistral, por lo que no hay garantia de mantenimiento ni de soporte.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es de tipo "other"; conviene revisar `LICENSE.md` antes de cualquier uso comercial, particularmente cuando el modelo deriva de un checkpoint modificado por terceros.
- No se documenta longitud de contexto, uso de memoria KV ni latencia, datos necesarios para dimensionar despliegues en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-3.0bpw
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hub de inferencia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Fork Ampere: https://github.com/wjsghk7664/AmpereXceed
- Fork Volta: https://github.com/wjsghk7664/VoltaXceed
- Fork Turing: https://github.com/wjsghk7664/TuringXceed
- Fork Hopper: https://github.com/wjsghk7664/HopperXceed
- Fork Ada: https://github.com/wjsghk7664/AdaXceed
- Fork Blackwell: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion: https://github.com/wjsghk7664/fitq-Volta
- Plantilla en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FNemoChonk-Nano-95B-A7B-Uncensored-FITQ-3.0bpw
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
- X del autor: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
