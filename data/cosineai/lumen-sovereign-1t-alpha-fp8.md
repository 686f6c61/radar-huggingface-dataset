# CosineAI/lumen-sovereign-1t-alpha-fp8

## Resumen

Lumen Sovereign 1T Alpha FP8 es una versión cuantizada en FP8 del modelo multimodal Lumen Sovereign 1T Alpha, desarrollado por CosineAI. Se trata de un modelo de tipo image-text-to-text con aproximadamente 1,003 billones de parámetros totales (1,003,143,230,080 según los metadatos del Hub), lo que lo sitúa en la categoría de modelos de escala trillonaria. La versión FP8 deriva del checkpoint base en BF16 (CosineAI/lumen-sovereign-1t-alpha-bf16) mediante cuantización con la librería compressed-tensors, pensada para servir con vLLM.

El modelo está orientado a conversación multimodal (entrada de imagen y texto, salida de texto) y se distribuye bajo acceso restringido (gated) con una licencia propietaria de acceso temprano denominada lumen-sovereign-early-access-trial. Su relevancia actual radica en que combina una escala de parámetros muy grande con una cuantización FP8 que reduce el peso del repositorio a unos 1008,2 GB, facilitando el despliegue en infraestructura de inferencia de alta gama con vLLM.

No se dispone de información pública sobre arquitectura interna, datos de entrenamiento, idiomas soportados ni benchmarks en la información proporcionada, por lo que varios apartados de esta ficha se completan con "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text) |
| Parámetros totales | 1.003.143.230.080 (~1T) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (compressed-tensors); checkpoint base en BF16 |
| Idiomas soportados | no disponible |
| Licencia | lumen-sovereign-early-access-trial (acceso restringido, gated) |
| Formato de pesos | safetensors (cuantización compressed-tensors, librería vLLM) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo (tipo de transformer, si emplea mezcla de expertos, mecanismos de atención lineal o híbridos, etc.). Los metadatos del Hub únicamente indican que es un modelo image-text-to-text con pipeline multimodal, etiquetado con `lumen_vision`, lo que sugiere un componente de visión integrado, y que la versión FP8 se obtiene por cuantización del checkpoint BF16 base mediante compressed-tensors.

Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La única información técnica verificable es el proceso de cuantización a FP8 para inferencia con vLLM y el tamaño del repositorio (1008,2 GB).

## Capacidades

- Generación de texto conversacional en formato multimodal (image-text-to-text).
- Procesamiento de imágenes como entrada junto con texto (etiqueta `lumen_vision`).
- Conversación multi-turno (etiqueta `conversational`).
- Despliegue optimizado para vLLM con pesos cuantizados en FP8.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no listados).
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede mantener diálogos multi-turno recibiendo imágenes y texto, adecuado para interfaces de atención al usuario que requieran interpretar capturas, documentos escaneados o fotografías junto con preguntas en lenguaje natural.
- Análisis de documentos con imagen: al aceptar image-text-to-text, puede emplearse para extraer y resumir información de documentos visuales en flujos de back-office, siempre que se confirme su calidad mediante evaluación propia, dado que no hay benchmarks públicos.
- Despliegue en infraestructura de inferencia de alta gama: su formato FP8 con compressed-tensors y soporte vLLM permite servirlo en clústeres con GPUs de centro de datos, reduciendo el footprint de memoria frente al BF16 base.
- Investigación en modelos de escala trillonaria: útil para estudiar el comportamiento de modelos de ~1T parámetros cuantizados a FP8 y comparar la degradación respecto al checkpoint BF16.
- Evaluación comparativa de cuantización: al existir tanto la versión BF16 como la FP8, permite medir el impacto de la cuantización FP8 en tareas de visión y lenguaje.
- Pruebas de concepto en entornos con acceso restringido: adecuado para equipos que hayan aceptado la licencia de acceso temprano y quieran validar capacidades multimodales antes de un despliegue productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~1T parámetros en FP8, el peso ronda los 1008,2 GB en disco; en memoria se requiere aproximadamente 1 TB de VRAM solo para pesos, más overhead de KV cache y activaciones, por lo que se necesitan varios nodos o GPUs de gran capacidad.
- GPU recomendadas: clústeres multi-GPU de centro de datos (H100, H200, B200 o equivalentes); no es viable en GPUs de consumo.
- Cabe en consumer GPU: no.
- Opciones de despliegue: vLLM (librería declarada en el Hub, con soporte de compressed-tensors FP8). Otras opciones como llama.cpp, Ollama o TGI no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente en la fuente proporcionada para comparar con modelos alternativos concretos (parámetros, contexto, rendimiento, licencia y disponibilidad de terceros). No disponible.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar las condiciones de la licencia lumen-sovereign-early-access-trial en Hugging Face antes de descargar.
- Licencia propietaria de acceso temprano: las condiciones de uso comercial no están detalladas en la información disponible; debe revisarse el texto completo de la licencia antes de cualquier uso productivo.
- Riesgo de alucinación: no evaluado públicamente; al no haber benchmarks, no puede cuantificarse.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible (idiomas no listados y longitud de contexto no especificada).
- Cuantización FP8: puede introducir degradación de calidad frente al checkpoint BF16; se recomienda validar en la tarea objetivo.
- Escala de despliegue: ~1T parámetros exige infraestructura multi-GPU de centro de datos; no apto para entornos con recursos limitados.
- Madurez: versión "alpha" con muy pocas descargas (3) y 1 like en el momento de la consulta, lo que sugiere un lanzamiento muy reciente y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/CosineAI/lumen-sovereign-1t-alpha-fp8
- Modelo base (BF16): https://huggingface.co/CosineAI/lumen-sovereign-1t-alpha-bf16
