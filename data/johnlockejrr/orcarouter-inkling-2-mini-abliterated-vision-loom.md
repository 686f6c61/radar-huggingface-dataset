# johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-vision-loom

## Resumen

`orcarouter-Inkling-2-Mini-abliterated-vision-loom` es un paquete de despliegue multimodal publicado por el usuario johnlockejrr en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un empaquetado en formato Loom (librería `loom`, versión de referencia hrx-loom 0.3.0) que combina los pesos de texto del modelo `orcarouter-Inkling-2-Mini-abliterated-GGUF` en cuantización UD-Q4_K_XL con un proyector visual compartido `mmproj-F16.gguf` para habilitar entrada de imágenes. El paquete está orientado específicamente a hardware AMD Strix Halo con backend `amdgpu://` y decodificación especulativa mediante drafter (etiqueta `dflash`).

El modelo base es una variante "abliterated" de Inkling-2-Mini, es decir, una versión con los mecanismos de rechazo suavizados o eliminados, lo que la hace adecuada para investigación sobre alineamiento y para aplicaciones que requieren baja tasa de negativas, pero también incrementa los riesgos de contenido inapropiado. La ficha del paquete no documenta el tamaño en parámetros del modelo subyacente, la longitud de contexto ni la composición del dataset de entrenamiento.

La relevancia de este release es fundamentalmente operativa: demuestra un flujo de despliegue multimodal sobre GPU integrada AMD (Strix Halo) usando `loom-serve` con API compatible con OpenAI (`/v1/chat/completions`), incluyendo partes `image_url` y control de esfuerzo de razonamiento mediante `chat_template_kwargs.reasoning_effort`. El repositorio tiene 1367 descargas y 1 like en el momento de la consulta, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (ViT CLS + proyector GELU-ERF + LM de texto); detalles del LM base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (pesos de texto); mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (texto + mmproj-F16.gguf), empaquetado Loom (`model.json`) |

## Arquitectura y entrenamiento

El paquete ensambla tres componentes: (1) los pesos de texto GGUF del modelo base `orcarouter-Inkling-2-Mini-abliterated-GGUF` en cuantización UD-Q4_K_XL, (2) un drafter para decodificación especulativa (etiqueta `dflash`) que acelera la generación, y (3) un codificador visual `mmproj-F16.gguf` descrito como "inkling2v" con ViT de tipo CLS, alineamiento por padding y fusión de parches 2×2 en el orden externo que coincide con `build_patch_merge_permute` de llama.cpp, más un proyector GELU-ERF. La integración de imagen en el chat se realiza mediante bloques por parte `<|content_image|>` con inyección de esfuerzo de razonamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento. La naturaleza "abliterated" implica que se han modificado direcciones de activación asociadas al rechazo, pero el procedimiento concreto no se documenta en esta ficha. El paquete está construido para hrx-loom 0.3.0 y el backend AMD `amdgpu://`, con `--pool_backing=fixed` y un parámetro `completion_spin_ns` elevado (4294967295) para sondeo de finalización.

## Capacidades

- Generación de texto conversacional multi-turno mediante API compatible con OpenAI.
- Entrada de imágenes a través de partes `image_url` en `/v1/chat/completions`, con codificación ViT y proyección al espacio del LM.
- Razonamiento con control de esfuerzo mediante `chat_template_kwargs.reasoning_effort` (valor `"none"` para respuestas cortas).
- Decodificación especulativa con drafter (`dflash`) para reducir latencia en hardware AMD.
- Comportamiento "abliterated": menor tasa de rechazos, orientado a investigación y aplicaciones que requieren respuestas directas.
- Despliegue en GPU integrada AMD Strix Halo con `loom-serve` y backend `amdgpu://`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Idiomas: no disponible en la información proporcionada.

## Casos de uso

- **Asistente conversacional local con imágenes en equipos Strix Halo**: el paquete permite servir un chat multimodal en una GPU integrada AMD sin depender de CUDA, usando `loom-serve` y la API OpenAI. Adecuado para prototipos y demos en portátiles o mini-PC con este SoC.
- **Análisis de capturas y diagramas en flujos de soporte técnico**: gracias a la entrada `image_url`, se pueden enviar capturas de pantalla junto con una pregunta de texto para obtener explicaciones o pasos de resolución, con `reasoning_effort: "none"` para respuestas breves.
- **Investigación sobre alineamiento y rechazo**: al ser una variante abliterated, sirve para estudiar cómo cambia la tasa de negativas y el comportamiento ante prompts sensibles en comparación con el modelo original, en entornos controlados.
- **Generación de descripciones de imágenes en pipelines de catalogación**: integrado en un servicio HTTP local, puede etiquetar o describir imágenes por lotes con bajo coste de infraestructura al ejecutarse en hardware consumer AMD.
- **Prototipado de asistentes con control de razonamiento**: el parámetro `reasoning_effort` permite alternar entre respuestas rápidas y cadenas de razonamiento más largas según la tarea, útil para evaluar compensaciones latencia/calidad.
- **Banco de pruebas de decodificación especulativa**: la inclusión del drafter `dflash` y del backend `amdgpu://` lo convierte en un caso práctico para medir aceleración por speculative decoding en Strix Halo frente a generación autorregresiva estándar.
- **Evaluación de cuantización UD-Q4_K_XL en multimodal**: permite comparar la calidad de un LM cuantizado a 4 bits con un proyector visual en F16 en tareas de descripción de imágenes y VQA sencilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, MMMU ni cifras de throughput o latencia medidas.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; al tratarse de pesos UD-Q4_K_XL más un `mmproj-F16.gguf`, el requisito depende del tamaño del modelo base, que no se documenta. El repositorio ocupa 0.0 GB según Hugging Face, lo que sugiere que los pesos se descargan desde el repositorio de origen mediante `loom-fetch`.
- **GPU recomendadas**: AMD Strix Halo (APU con memoria unificada) es el objetivo declarado. No se mencionan GPU NVIDIA ni CUDA.
- **Compatibilidad con GPU consumer**: sí, en el sentido de que Strix Halo es hardware de consumo; no se indica compatibilidad con RTX 4090 u otras GPU discretas.
- **Opciones de despliegue**: `loom-serve` (hrx-loom >= 0.3.0) con backend `amdgpu://`, `--pool_backing=fixed` y `completion_spin_ns=4294967295`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta ficha, aunque el formato GGUF y el proyector compatible con `build_patch_merge_permute` de llama.cpp sugieren cierta interoperabilidad no garantizada.
- **Latencia y throughput**: no disponibles. La model card recomienda ejecutar un único servidor ligado a GPU en Strix Halo para evitar contención de recursos.
- **Instalación**: `pipx install "hrx-loom[hf]>=0.3.0"` y `loom-fetch huggingface:johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-vision-loom`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orcarouter-Inkling-2-Mini-abliterated-vision-loom | no disponible | no disponible | Sí (ViT + mmproj) | MIT | Hugging Face, formato Loom/GGUF |
| orcarouter-Inkling-2-Mini-abliterated-GGUF (modelo base) | no disponible | no disponible | No (solo texto) | MIT (según repositorio derivado) | Hugging Face, GGUF |
| Alternativas multimodales GGUF de propósito general (p. ej. familias Llava o Qwen-VL en GGUF) | variable | variable | Sí | variable | Hugging Face, llama.cpp |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada, por lo que la comparativa se limita a disponibilidad y formato.

## Limitaciones y advertencias

- **Naturaleza abliterated**: el modelo base ha sido modificado para reducir rechazos, lo que aumenta el riesgo de generar contenido inapropiado, sesgado o dañino. No es recomendable para producción orientada al público sin filtros adicionales.
- **Riesgo de alucinación**: no se documentan evaluaciones de fidelidad; al ser un modelo pequeño y cuantizado a 4 bits, la tasa de alucinación puede ser elevada en tareas factuales.
- **Contexto e idiomas desconocidos**: no se especifica la longitud de contexto ni los idiomas soportados, lo que impide garantizar un comportamiento multilingüe correcto.
- **Dependencia de hardware específico**: el paquete está construido para hrx-loom 0.3.0 y AMD Strix Halo; no se garantiza su funcionamiento en otras GPU o backends.
- **Un solo servidor por GPU**: la model card advierte de ejecutar un único servidor ligado a GPU en Strix Halo.
- **Licencia MIT**: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre los derechos de los datos de entrenamiento del modelo base, que no se documentan.
- **Repositorio sin pesos visibles**: el tamaño del repo es 0.0 GB, por lo que la descarga real depende de los orígenes referenciados; posibles fallos si esos orígenes cambian.
- **Sin benchmarks**: no hay métricas publicadas que permitan estimar calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-vision-loom
- Modelo base (GGUF): https://huggingface.co/johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-GGUF
- Ko-fi del autor: https://ko-fi.com/johnlockejrr
