# johnlockejrr/Inkling-2-Mini-Cyber-vision-loom

## Resumen

Inkling-2-Mini-Cyber-vision-loom es un paquete multimodales (texto + vision) publicado por el usuario johnlockejrr, empaquetado especificamente para el runtime Loom (`hrx-loom` 0.3.0) sobre hardware AMD Strix Halo. Se construye a partir de los pesos GGUF cuantizados del modelo base `johnlockejrr/Inkling-2-Mini-Cyber-GGUF` en cuantizacion UD-Q4_K_XL, a los que se anade un proyector multimodal compartido (`mmproj-F16.gguf`) para habilitar la entrada de imagenes. El modelo esta orientado a tareas de ciberseguridad y generacion de texto con soporte de razonamiento y vision.

La relevancia de este paquete reside en que no es un modelo entrenado desde cero, sino una distribucion de inferencia optimizada: incluye configuracion de decodificacion especulativa (etiquetas "speculative-decoding" y "dflash"), un drafter asociado y una ruta de procesamiento de imagen (encoder ViT con CLS, pad-align, merge de parches 2x2 y proyector GELU-ERF) compatible con el pipeline de llama.cpp. El repo ocupa 0.0 GB segun los metadatos de Hugging Face, lo que sugiere que los pesos se resuelven dinamicamente desde el modelo base o desde los "package origins" al ejecutar `loom-fetch`.

Al tratarse de un paquete de inferencia y no de una model card completa, no se publican numero de parametros, longitud de contexto, volumen de tokens de entrenamiento ni resultados de benchmarks. La licencia es Apache 2.0, lo que permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision); encoder ViT con CLS y proyector GELU-ERF segun la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (pesos de texto); mmproj-F16 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado para runtime Loom; `model.json` como manifiesto) |

## Arquitectura y entrenamiento

La model card describe el paquete como un "Vision-capable Loom package" que combina los pesos de texto GGUF en cuantizacion UD-Q4_K_XL con un proyector multimodal compartido `mmproj-F16.gguf`. La ruta de imagen emplea `inkling2v`, un encoder ViT con token CLS, alineacion por padding, merge de parches 2x2 en orden externo compatible con `build_patch_merge_permute` de llama.cpp y un proyector GELU-ERF. El chat utiliza bloques por parte `<|content_image|>` propios de Inkling, con inyeccion de "thinking-effort" (etiquetas think) controlable mediante `chat_template_kwargs.reasoning_effort`.

No se dispone de informacion sobre el entrenamiento del modelo base: no se indican numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. El paquete incluye soporte de decodificacion especulativa mediante un drafter (etiquetas "speculative-decoding" y "dflash"), lo que sugiere que el modelo base fue disenado o adaptado para acelerar la generacion con un modelo borrador. Tampoco se detalla si el modelo base es un transformer denso o una variante hibrida; solo se confirma la existencia de un encoder de vision separado.

## Capacidades

- Generacion de texto con soporte de modo de razonamiento ("thinking-effort" inyectado en la plantilla de chat, con etiquetas think).
- Entrada multimodal de imagenes mediante bloques `<|content_image|>` y peticiones OpenAI-style con `image_url`.
- Procesamiento de imagenes con encoder ViT y proyector GELU-ERF.
- Orientacion declarada a ciberseguridad (etiqueta "cybersecurity").
- Decodificacion especulativa con drafter para acelerar la inferencia.
- Compatibilidad con el runtime Loom (`loom-serve`) y su API `/v1/chat/completions`.
- No se documenta soporte explicito de tool calling, function calling, agentes o audio.

## Casos de uso

- Analisis de capturas y registros visuales en ciberseguridad: el modelo puede recibir imagenes (por ejemplo, capturas de paneles de alertas o trazas) mediante `image_url` y generar resumenes textuales, aprovechando su orientacion declarada a ciberseguridad.
- Asistencia en triaje de incidentes: con el modo de razonamiento activado, el modelo puede producir explicaciones paso a paso sobre indicadores tecnicos descritos en texto o en imagenes, util en flujos de respuesta a incidentes.
- Despliegue local en equipos AMD Strix Halo: el paquete esta optimizado para `hrx-loom` sobre `amdgpu://`, lo que permite ejecutar un modelo multimodal en hardware de escritorio con memoria unificada sin depender de CUDA.
- Generacion de documentacion tecnica de seguridad: el modelo puede redactar informes o notas a partir de entradas textuales y visuales, con la opcion de desactivar el razonamiento (`reasoning_effort: "none"`) para respuestas breves.
- Prototipado de asistentes multimodales en local: integrable via `POST /v1/chat/completions` con formato OpenAI, lo que facilita conectar clientes existentes sin adaptar el backend.
- Experimentacion con decodificacion especulativa: el paquete incluye drafter y configuracion de speculative decoding, por lo que sirve como banco de pruebas para medir aceleracion de inferencia en Strix Halo.
- Evaluacion de cuantizacion UD-Q4_K_XL: util para comparar calidad y velocidad frente a otras cuantizaciones del mismo modelo base en tareas de texto y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete esta pensado para memoria unificada de AMD Strix Halo y usa cuantizacion UD-Q4_K_XL para los pesos de texto, lo que reduce el requisito frente a precision completa, pero no se publica cifra concreta.
- GPU recomendadas: AMD Strix Halo (unica plataforma mencionada en la model card, con dispositivo `amdgpu://`).
- Compatibilidad con GPU consumer: no se confirma para NVIDIA ni para otras GPU consumer; el paquete esta empaquetado para el runtime Loom sobre AMD.
- Opciones de despliegue: `hrx-loom` >= 0.3.0 (`pipx install "hrx-loom[hf]>=0.3.0"`), `loom-fetch` para descarga y `loom-serve` para servir con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles. La model card recomienda ejecutar un solo servidor ligado a GPU en Strix Halo.

## Comparativa con modelos similares

No se dispone de datos suficientes (parametros, contexto, benchmarks) para establecer una comparativa rigurosa con alternativas. La informacion disponible no identifica modelos comparables de la misma categoria ni proporciona metricas de rendimiento del modelo base.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-Cyber-vision-loom | no disponible | no disponible | Apache 2.0 | Paquete multimodal para Loom en Strix Halo |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se publican datos de entrenamiento, parametros ni contexto, lo que impide evaluar sesgos y capacidades reales del modelo base.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks ni evaluaciones publicadas, no es posible estimar la fiabilidad en tareas de ciberseguridad.
- Restriccion de plataforma: el paquete esta empaquetado para `hrx-loom` 0.3.0 y AMD Strix Halo; no se garantiza su funcionamiento en otros runtimes o GPU.
- La model card advierte de ejecutar un solo servidor ligado a GPU en Strix Halo, lo que limita el despliegue concurrente.
- El repo ocupa 0.0 GB en Hugging Face: los pesos se resuelven desde el modelo base o los "package origins", por lo que la descarga y el almacenamiento dependen de esos origenes externos.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo base y los pesos GGUF pueden tener condiciones adicionales no detalladas en esta model card; conviene revisar la licencia del repo base.
- El contenido de la model card incluye avisos promocionales y solicitudes de donacion; no deben interpretarse como especificaciones tecnicas.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/johnlockejrr/Inkling-2-Mini-Cyber-vision-loom
- Modelo base GGUF: https://huggingface.co/johnlockejrr/Inkling-2-Mini-Cyber-GGUF
- Ko-fi del autor: https://ko-fi.com/johnlockejrr
- Runtime Loom: no se proporciona URL en la informacion disponible (se instala via `pipx install "hrx-loom[hf]>=0.3.0"`).
