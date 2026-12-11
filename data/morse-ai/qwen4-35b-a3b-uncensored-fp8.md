# Morse-AI/Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Qwen4-35B-A3B-Uncensored-FP8 es una variante "abliterated" o sin censura del modelo Qwen4-35B-A3B-FP8 de Alibaba Qwen, publicada por el usuario Morse-AI en Hugging Face. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades multimodales de entrada imagen-texto, distribuido en formato FP8 y pensado para ejecutarse con vLLM. El repositorio tiene acceso restringido: es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

El nombre comercial indica 35B de parametros totales con 3B activos, aunque el recuento real de los safetensors asciende a 56.823.261.843 parametros (unos 56,8 mil millones), discrepancia habitual en repositorios derivados de modelos base con cabezas adicionales o pesos duplicados en formato de cuantizacion. La modificacion "uncensored" implica que se han eliminado o atenuado los mecanismos de rechazo del modelo original, lo que lo orienta a tareas de red-teaming, investigacion sobre alineamiento y despliegue local sin filtros.

La relevancia de esta ficha es doble: por un lado documenta un derivado comunitario de una familia de modelos Qwen4 con soporte de razonamiento, tool calling y capacidades agenticas; por otro, advierte de que la informacion publica disponible es muy limitada (sin benchmarks, sin idiomas declarados y con cero likes), lo que obliga a tratar cualquier dato no verificado como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`, `moe`) |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos en formato de 8 bits de coma flotante) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), compatible con transformers y vLLM |
| Pipeline | image-text-to-text (multimodal entrada imagen + texto) |
| Acceso | restringido (gated) en Hugging Face |
| Tamano del repositorio | 60,2 GB |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen4-35B-A3B-FP8, un transformer de tipo mixture of experts con enrutamiento disperso (3B de parametros activos sobre un total nominal de 35B) y capacidad multimodal de entrada imagen-texto. La variante de Morse-AI conserva la arquitectura del modelo base y aplica una modificacion de tipo "abliterated", tecnica que suele consistir en la ablacion de direcciones de activacion asociadas a comportamientos de rechazo, con el objetivo de eliminar las negativas del modelo a responder determinadas peticiones.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineamiento (RLHF/DPO) ni las innovaciones tecnicas especificas del modelo base en la informacion proporcionada. Tampoco se documenta el procedimiento exacto de abliteracion aplicado ni si se realizo un ajuste fino posterior. Todo ello debe considerarse "no disponible".

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito (tag `reasoning` en el repositorio; el modelo base emplea etiquetas think).
- Generacion y comprension de codigo.
- Tool calling y function calling (tags `tool-calling`, `function-calling`).
- Flujos agenticos y razonamiento multi-paso (tag `agentic`).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Uso en tareas de red-teaming y evaluacion de seguridad (tag `red-teaming`).
- Despliegue local y en endpoints compatibles (tags `local`, `endpoints_compatible`).
- Comportamiento sin censura: ausencia o atenuacion de rechazos ante peticiones que el modelo original bloquearia.

## Casos de uso

- Red-teaming de sistemas de IA: el modelo sirve para generar respuestas adversarias y probar las defensas de clasificadores y filtros de seguridad en pipelines propios, aprovechando su condicion de variante sin censura.
- Investigacion sobre alineamiento y seguridad: permite estudiar como cambia el comportamiento de un MoE multimodal al eliminar las direcciones de rechazo, comparando respuestas con el modelo base Qwen4-35B-A3B-FP8.
- Despliegue local en estaciones de trabajo con GPU: al estar en FP8 y disenado para vLLM, puede servirse en una unica GPU de 80 GB (A100/H100) o en configuraciones multi-GPU consumer, sin depender de APIs externas.
- Asistentes agenticos con tool calling: integrable en frameworks de agentes que requieran function calling y razonamiento multi-paso para automatizar tareas de desarrollo.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer y razonar sobre contenido visual (capturas, diagramas, formularios) en flujos internos de analisis.
- Evaluacion comparativa de derivados comunitarios: util para medir la degradacion o el cambio de comportamiento que introduce la abliteracion frente al modelo original en tareas estandar.
- Generacion de codigo en entornos controlados: puede emplearse en pipelines internos de CI/CD para sugerencias de codigo, siempre que se acepte el riesgo de contenido no filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 60,2 GB en FP8; la inferencia requiere al menos ~65-70 GB de VRAM para pesos y overhead, y mas si se aumenta la longitud de contexto o el tamano de lote.
- GPU recomendadas: NVIDIA H100 80 GB, A100 80 GB o H200 para servicio en una sola GPU; configuraciones multi-GPU (2x A100 40 GB o 2x RTX 4090 24 GB) para reparto de pesos, aunque el soporte de FP8 en consumer es limitado.
- GPU consumer: no cabe en una RTX 4090 (24 GB) ni en una RTX 3090 sin cuantizacion adicional a 4 bits; con cuantizacion GGUF de 4 bits podria reducirse a ~30-35 GB, aun por encima de una sola consumer de gama alta.
- Opciones de despliegue: vLLM (soporte nativo de FP8 y MoE), transformers; llama.cpp/Ollama requeririan conversion a GGUF no documentada en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Morse-AI/Qwen4-35B-A3B-Uncensored-FP8 | 56,8B totales (3B activos segun nombre) | no disponible | Apache 2.0 | Restringido | Variante abliterated multimodal FP8 |
| Qwen/Qwen4-35B-A3B-FP8 | 35B (3B activos) | no disponible | Apache 2.0 | Publico (modelo base) | Modelo original alineado |
| Otros derivados uncensored de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No verificados en la informacion disponible |

## Limitaciones y advertencias

- La eliminacion de rechazos puede producir contenido ofensivo, ilegal o peligroso; no es adecuado para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion, agravado por la falta de benchmarks publicados que validen su calidad.
- No se declaran idiomas soportados; el rendimiento multilingue es desconocido.
- Longitud de contexto no documentada; no debe asumirse la del modelo base sin verificacion.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la automatizacion de descargas en CI/CD.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado por una variante sin censura.
- Discrepancia entre el nombre (35B) y el recuento real de safetensors (56,8B): conviene verificar la configuracion antes de dimensionar hardware.
- Sin likes ni documentacion adicional: la trazabilidad del proceso de abliteracion no esta publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Morse-AI/Qwen4-35B-A3B-Uncensored-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de transformers: https://github.com/huggingface/transformers
