# geoffsym/OBLITERATUS_NemoChonk-Nano-95B-A7B-OBLITERATED-basalt

## Resumen

OBLITERATUS_NemoChonk-Nano-95B-A7B-OBLITERATED-basalt es un empaquetado en formato Basalt del modelo OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED, un fine-tune del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario geoffsym en Hugging Face y sigue la misma receta de conversión que jesdga/Mistral-5-Nano-Basalt: empaquetado de expertos enrutados en MXFP4, proyecciones densas y de atención en MXFP8, torre de visión Pixtral en BF16 y un drafter MTP nativo.

Se trata de un modelo de arquitectura Mixture of Experts (MoE) de 95.000 millones de parámetros totales con 7.000 millones activos por token, orientado a tareas multimodal image-text-to-text. Su relevancia práctica reside en que el empaquetado MXFP4 lo comprime a 55,15 GiB, de modo que puede servirse con ventana de contexto de 128K en una GPU de consumo de 16 GB (RTX 5060 Ti), aprovechando memoria RAM del sistema para los expertos no residentes. Es una alternativa de despliegue local y económico para modelos MoE de escala frontera.

La fecha de publicación (20 de diciembre de 2026) hace que este sea un lanzamiento reciente, con 152 descargas y ninguna valoración, y con la licencia restrictiva mistral-5-ecosystem-open-weight-license en lugar de una licencia abierta permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transfomer con torre de visión Pixtral y drafter MTP |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; MXFP8 en proyecciones densas, de atención y cabeza de salida; BF16 en la torre de visión Pixtral |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | Paquete propietario `.basalt` (MXFP4), 59.214.119.864 bytes / 55,15 GiB |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview, sobre el que OBLITERATUS publicó una variante OBLITERATED (probablemente un fine-tune de alineación o desbloqueo de restricciones). La arquitectura combina una columna multimodal: torre de visión Pixtral en BF16 para entrada image-text-to-text, un backbone MoE de 95B parámetros totales con 7B activos por token, y un draft head MTP (multi-token prediction) nativo que se usa para decodificación especulativa dentro de Basalt.

El empaquetado específico de este repo no es el checkpoint original sino una conversión a formato Basalt construida con la herramienta `tools/convert/convert.py` de Basalt 0.10.0.253. La conversión aplica cuantización MXFP4 bit-exacta a los expertos enrutados y MXFP8 a proyecciones densas y atención, manteniendo la torre de visión en BF16 para no degradar el procesamiento de imagen. El modelo está pensado para ejecutarse en GPU NVIDIA con arquitectura Blackwell (sm_120) y requiere Basalt 0.9.0 o superior. No se dispone de información pública sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni sobre el proceso de fine-tune de OBLITERATUS.

## Capacidades

- Generación de texto multimodal (image-text-to-text): toma imágenes y texto como entrada.
- Inferencia autoregresiva con ventana de 128K tokens.
- Decodificación especulativa mediante drafter MTP nativo: en la configuración medida alcanza una tasa de aceptación de borradores del 42,0%.
- Procesado de imagen con torre Pixtral en BF16 (modo `--vision dynamic`).
- Soporte de formato KV cache en FP8 para reducir huella de memoria.
- Despliegue con motor Basalt (`basalt-inference serve`).
- Capacidad de tool calling / function calling: no disponible en la documentación del repo.
- Capacidad de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (etiquetas think): no disponible.
- Capacidades multilingües concretas: no disponible.

## Casos de uso

- Atención al cliente multimodal con contexto largo: con 128K tokens de ventana y entrada de imagen, se puede mantener una sesión multi-turno extensa donde el usuario adjunta capturas, tickets o facturas y el modelo mantiene el hilo con el histórico completo.
- Análisis documental con imágenes en local: el modelo combina visión Pixtral y comprensión de texto para extraer datos estructurados de recibos, albaranes o formularios escaneados, ejecutándose en una GPU de 16 GB y RAM del sistema.
- Asistentes sobre código y repositorios con capturas de pantalla: dado que acepta imagen y texto, puede usarse para explicar errores de compilación o interfaces a partir de capturas, manteniendo contexto de repositorios largos dentro de los 128K tokens.
- Despliegue en estaciones de trabajo con una sola RTX 5060 Ti: el empaquetado MXFP4 permite servir el modelo con 13,18 GiB de VRAM y 51,24 GiB de RAM del sistema, lo que lo hace viable en equipos sin GPUs de centro de datos.
- Evaluación de calidad frente al checkpoint original: el repo permite cargar el mismo modelo empaquetado en Basalt para comparar sus salidas con el checkpoint BF16 de OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED.
- Generación de descripciones de imagen y etiquetado automático a escala: la torre Pixtral permite procesar lotes de imágenes con prompts largos dentro de 128K, generando descripciones o clasificaciones.
- Integración en pipelines de aplicaciones con entrada visual (por ejemplo, chat sobre plataformas de e-commerce): el serve expone una alias de contexto 128K y soporte KV en FP8 para reducir memoria.
- Prototipado de asistentes con decodificación especulativa: el drafter MTP integrado permite medir el impacto de MTP en latencia en cargas de trabajo concretas sobre hardware Blackwell.

## Benchmarks y rendimiento

No hay resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) publicados en la información disponible. Los únicos datos de rendimiento se refieren a métricas de inferencia del paquete Basalt, medidas en una RTX 5060 Ti 16 GB con 64 GB de DDR4 y Basalt `0.10.0.253.ge77f16cd9`:

| Contexto | KV | Prompt depth | Prefill (t/s) | Decode (t/s) | Draft acc | VRAM (GiB) | RAM (GiB) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 131.072 | `fp8` | 16.384 | 1.187,3 | 51,9 | 42,0% | 13,18 | 51,24 |

## Requisitos de hardware

- VRAM estimada para inferencia: 13,18 GiB con contexto 131.072, KV en FP8, vision mode dynamic y 1.024 MiB de reserva de VRAM.
- RAM del sistema: 51,24 GiB, necesarios para los expertos cuantizados que no residen en GPU y para el estado del contexto.
- GPU recomendadas: requiere NVIDIA Blackwell (sm_120), tal como la RTX 5060 Ti 16 GB empleada en las mediciones del autor. No hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en una RTX 5060 Ti de 16 GB, con el resto del peso en RAM. En una RTX 4090 (no sm_120) no hay confirmación de funcionamiento.
- Opciones de despliegue: servidor Basalt (`basalt-inference serve`), con flags `--max-context 131072`, `--kv fp8`, `--vision dynamic`, `--vram-reserve-mib 1024`.
- Latencia y throughput: 1.187,3 tokens/s de prefill y 51,9 tokens/s de decode con prompt depth 16.384, KV FP8, en la configuración medida.
- Conversión del checkpoint: `python3 tools/convert/convert.py` con Basalt 0.10.0.253; requiere subsecuentemente Basalt 0.9.0 o superior.

## Comparativa con modelos similares

| Modelo | Parámetros totales/activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OBLITERATUS_NemoChonk-Nano-95B-A7B-OBLITERATED-basalt | 95B / 7B | 128K | 51,9 t/s decode en RTX 5060 Ti 16 GB | mistral-5-ecosystem-open-weight-license | Hugging Face, formato Basalt |
| OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED | 95B / 7B (checkpoint original) | 128K | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, formato original |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible | no disponible | no disponible | Hugging Face |
| jesdga/Mistral-5-Nano-Basalt | no disponible | 128K (mínimo) | no disponible | no disponible | Hugging Face, formato Basalt |

La comparación se centra en los tres modelos citados en el repo; no se dispone de datos de terceros equivalentes con benchmarks comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: mistral-5-ecosystem-open-weight-license (license: other) impone condiciones sobre uso comercial; es imprescindible revisar el LICENSE antes de integrar el modelo en producción.
- Restricción de hardware: requiere NVIDIA Blackwell (sm_120) y Basalt 0.9.0 o superior; no funciona en GPUs más antiguas salvo confirmación de compatibilidad.
- Dependencia de motor propietario: el formato `.basalt` no es estándar (no es safetensors ni GGUF) y solo se carga con el motor Basalt, lo que limita la portabilidad.
- Cuantización MXFP4 en expertos y MXFP8 en proyecciones y cabeza: puede degradar ligeramente la calidad respecto al checkpoint original; no hay benchmarks publicados que cuantifiquen esa pérdida.
- Riesgo de alucinación: no se dispone de evaluaciones, y el modelo es un fine-tune OBLITERATED sin documentación sobre el proceso de entrenamiento.
- Idiomas soportados no disponibles: no se especifica cobertura multilingüe.
- Rendimiento medido con prompt depth 16.384 y contexto 131.072; el throughput real puede variar con la carga y el tamaño de prompt.
- La memoria del sistema es un cuello de botella (51,24 GiB de RAM), por lo que el despliegue en equipos con menos RAM no es viable.
- No se han publicado resultados de benchmarks de calidad, por lo que la idoneidad para un caso concreto debe validarse empíricamente.
- Este repo es una conversión de terceros (usuario geoffsym) de un modelo de OBLITERATUS; el autor original del checkpoint es OBLITERATUS y la calidad depende de su fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geoffsym/OBLITERATUS_NemoChonk-Nano-95B-A7B-OBLITERATED-basalt
- Modelo base: https://huggingface.co/OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED
- Modelo origen: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Referencia de receta Basalt: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentación Basalt para Mistral 5 Nano: https://github.com/jesdga95/basalt/blob/main/docs/models/mistral5.md
- Licencia: LICENSE (en el repositorio de Hugging Face)
