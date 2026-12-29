# karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-2.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-FITQ-2.0bpw es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization, extension `.fitq`) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, a su vez derivado del base mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario karwin7664 el 25 de diciembre de 2026, con 75 descargas y 0 likes en el momento de la consulta. La cuantizacion se realizo con `fitq v1.0.2` a una tasa media objetivo de 2,0 bits por peso (bpw) y con el encoder de vision en int8.

El modelo base es un Mixture of Experts (MoE) multimodal de tipo image-text-to-text, con 95B de parametros totales y 7B activos por token, segun se desprende del nombre del checkpoint; las etiquetas indican herencia de arquitectura Pixtral (vision), estilo Mistral 5 y familia NemoChonk. Su relevancia practica es que comprime un modelo de 95B a un fichero de unos 27,09 GB, ejecutable en GPUs de consumo de gama alta con 24-32 GB de VRAM, y que el formato `.fitq` es hardware-portatil: el mismo `model.fitq` funciona en CUDA (`sm_70` a `sm_120`) y Apple Metal mediante el runtime CUDAXceed y sus forks por arquitectura, sin reconversion especifica.

El checkpoint esta marcado como "uncensored", es decir, sin las capas de rechazo tipicas del modelo alineado original, lo que lo hace interesante para investigacion de seguridad y evaluacion de sesgos, pero tambien lo expone a riesgos de contenido no filtrado en produccion. Idiomas soportados declarados: ingles, coreano, chino y japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con encoder de vision tipo Pixtral; detalles de capas y atencion no disponibles |
| Parametros totales | 95B (segun nombre del modelo; cifra exacta no disponible) |
| Parametros activos | 7B (segun nombre del modelo; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 trellis quantization, 2,0 bpw media en el tronco; encoder de vision en int8; flag `--allow-lowbit` habilitado |
| Idiomas soportados | Ingles, coreano, chino, japones |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other"; texto completo en `LICENSE.md`) |
| Formato de pesos | FITQ 1.0 (`.fitq`), fichero unico `model.fitq` de 27.089.029.126 bytes (25,23 GiB), comprobaciones SHA-256 verificadas |
| Libreria | fitq |
| Pipeline | image-text-to-text |
| Tarea | Vision y texto (generacion multimodal) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Mistral (familia NemoChonk-Nano) con capacidad de vision heredada de Pixtral: acepta imagenes y texto como entrada y genera texto. Las etiquetas del repo y la model card confirman el rango de parametros del nombre (95B totales, 7B activos) y la relacion `quantized` respecto a su base. No se dispone de datos verificados sobre numero de capas, dimension de atencion, numero de expertos efectivos, tokens de entrenamiento ni composicion del dataset. Tampoco consta si el modelo original uso RLHF o DPO; el rayo "uncensored" del nombre sugiere un ajuste afinado para eliminar capas de rechazo, pero no hay informacion tecnica del proceso.

La innovacion tecnica del checkpoint publicado es el formato de cuantizacion FITQ 1.0: un esquema de trellis quantization con codigos deterministas y neutral al hardware. Segun la model card, el mismo fichero `.fitq` es ejecutable en CUDA `sm_70`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100` y `sm_120` y en Apple Metal, a traves de CUDAXceed y sus forks (AmpereXceed, VoltaXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed). La receta exacta de conversion fue: `fitq quantize --model OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored --bpw 2.0 --quality fast --effort keep256 --vision int8 --allow-lowbit`. El fichero contiene 44.577 tensores y el payload (codigos FITQ, escalas) fue verificado con `fitq.verify` (PASS) y `vx inspect`.

## Capacidades

- Generacion de texto y razonamiento general en ingles, coreano, chino y japones.
- Comprension de imagenes y generacion de texto a partir de texto e imagen (pipeline image-text-to-text).
- Conversacion multi-turno con entrada mixta texto-imagen.
- Generacion de codigo y tareas de programacion (capacidad heredada del modelo base; no hay benchmarks publicados en la informacion disponible).
- Adaptable a tool calling y uso agente mediante prompting, pero no se documenta soporte nativo de function calling en la model card.
- Comportamiento "uncensored": baja tasa de rechazos en consultas sensibles, por diseno del ajuste base.
- Cuantizacion hardware-portatil que permite inferencia en un fichero unico de ~27 GB.

## Casos de uso

- Analisis de documentos con imagenes en un servidor modesto: al ocupar ~27 GB en disco y un footprint de memoria reducido a 2,0 bpw, permite transcripcion de recibos, facturas o formularios con campo de imagen y texto en una sola GPU de 32 GB, sin necesidad de infraestructura multi-GPU.
- Investigacion de seguridad y alineacion: el checkpoint "uncensored" sirve para medir la eficacia de las capas de rechazo eliminadas y comparar respuestas con el modelo alineado en experimentos controlados de red-teaming.
- Evaluacion de tecnicas de cuantizacion extrema: al ser un MoE de 95B comprimido a 2,0 bpw con encoder de vision en int8, es un caso de estudio para medir degradacion de calidad segun la tasa de bits en modelos multimodales.
- Despliegue edge/workstation con CUDAXceed: el formato `.fitq` permite correr el modelo en GPUs consumer (RTX 3090/4090) y en Apple Silicon vía Metal con el mismo binario de pesos, util para demos y prototipos portables.
- Asistentes multilingues en Asia-Pacifico: los idiomas coreano, chino y japones cubiertos permiten clasificacion de documentos y respuestas en esos mercados.
- Generacion de descripciones de imagen y etiquetado automatico en pipelines de datos: su tamano contenido permite procesar lotes de imagenes en un solo nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones de vision; la unica verificacion documentada es de integridad del fichero (`fitq.verify` PASS, `vx inspect` con 44.577 tensores y 27.071.814.846 bytes de datos de tensor).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 25,23 GiB; con KV cache y overhead de runtime, cabe holgadamente en 32 GB de VRAM. En GPUs de 24 GB se depende de la longitud de contexto y del backend; no se proporciona una cifra oficial.
- GPUs recomendadas: Ampere (A100, RTX 30), Ada (RTX 4090, L40S), Hopper (H100/H200), Blackwell (B200, RTX 50) y Apple Metal; el formato cubre CUDA `sm_70` a `sm_120`.
- Cabe en consumer GPU: si, en RTX 4090/5090 y RTX PRO 6000 con margen; en 24 GB (RTX 3090/4090) es viable con contexto corto, aunque no se documenta factor de overhead.
- Opciones de despliegue: exclusivamente el ecosistema CUDAXceed (`CUDAXceed`, `AmpereXceed`, `VoltaXceed`, `TuringXceed`, `HopperXceed`, `AdaXceed`, `BlackwellXceed`) y la herramienta `fitq-Volta` para cuantizacion y verificacion. No consta soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el tamano activo de 7B por token sugiere latencia baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-FITQ-2.0bpw | 95B totales / 7B activos | no disponible | FITQ 1.0 (`model.fitq`, ~27 GB) | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime CUDAXceed |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | no disponible | pesos sin cuantizar (formato no especificado) | no disponible | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | pesos sin cuantizar (formato no especificado) | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento contra otras familias MoE o multimodales equivalentes.

## Limitaciones y advertencias

- Modelo "uncensored": sin capas de rechazo, puede producir contenido sensible, ilegal o peligroso; no es apto para produccion sin moderacion previa.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de exactitud en ninguno de los cuatro idiomas.
- La cuantizacion a 2,0 bpw con `--allow-lowbit` y modo `--quality fast` puede degradar la calidad frente al modelo base, especialmente en tareas de razonamiento numerico y vision.
- Contexto maximo no documentado: no se puede dimensionar KV cache ni garantizar conversaciones largas.
- Cobertura linguistica limitada a ingles, coreano, chino y japones; el castellano no esta soportado oficialmente.
- Licencia "mistral-5-ecosystem-open-weight-license": es una licencia propietaria de pesos abiertos con condiciones de uso; es obligatorio revisar `LICENSE.md` antes de cualquier uso comercial, ya que no es una licencia OSI.
- Ecosistema de inferencia restringido a CUDAXceed y forks del mismo autor; no hay integracion documentada con servidores de inferencia estandar (vLLM, TGI, Ollama), lo que complica el despliegue en produccion.
- El repositorio tiene muy poco uso publico (75 descargas, 0 likes) y los enlaces de GitHub proceden de la propia model card; la cadena de custodia del modelo base y del ajuste uncensored no es verificable.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-2.0bpw
- Modelo base uncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (en el repo): https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-2.0bpw/blob/main/LICENSE.md
- CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- fitq-Volta (herramienta de cuantizacion): https://github.com/wjsghk7664/fitq-Volta
