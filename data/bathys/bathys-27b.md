# Bathys/Bathys-27B

## Resumen

Bathys-27B es un modelo de lenguaje multimodal de tipo image-text-to-text desarrollado por Bathys, obtenido mediante fine-tuning del modelo base Qwen/Qwen3.6-27B. Con 27.356 millones de parámetros (aproximadamente 27,4 mil millones), el modelo está orientado a tareas de búsqueda profunda (deep-search), uso de herramientas (tool-use), búsqueda web y flujos agénticos, además de generación de texto conversacional. Su licencia Apache 2.0 y su compatibilidad con endpoints de inferencia lo hacen atractivo para despliegues en producción que requieran agentes con acceso a herramientas externas.

El modelo se distribuye en formato safetensors bajo la librería transformers, con un tamaño de repositorio de 54,7 GB, lo que sugiere pesos en precisión de 16 bits. Soporta oficialmente inglés y chino, aunque su arquitectura basada en Qwen3.6 probablemente herede capacidades multilingües adicionales. La inclusión de etiquetas como deep-search, agent, web-search y tool-use indica que el fine-tuning se ha centrado en reforzar comportamientos agénticos y de recuperación de información.

La relevancia actual de Bathys-27B radica en su especialización en flujos de trabajo con herramientas y búsqueda web, un área donde los modelos generalistas suelen requerir prompting complejo. Al estar construido sobre Qwen3.6-27B, hereda una arquitectura transformer moderna con soporte para imágenes y texto, y su acceso restringido (gated) implica que los usuarios deben aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.6-27B |
| Parametros totales | 27.356.728.560 (≈27,4 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente FP16/BF16) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.6-27B |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Tamaño del repositorio | 54,7 GB |
| Pipeline | text-generation |
| Librería | transformers |

## Arquitectura y entrenamiento

Bathys-27B es un fine-tuning del modelo Qwen/Qwen3.6-27B, por lo que su arquitectura subyacente corresponde a un transformer multimodal capaz de procesar entradas de imagen y texto (image-text-to-text). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset de fine-tuning ni si se emplearon técnicas de RLHF o DPO. Las etiquetas del modelo (deep-search, agent, web-search, tool-use) sugieren que el entrenamiento se orientó a reforzar la capacidad de realizar búsquedas profundas, invocar herramientas externas y mantener razonamiento multi-paso en entornos agénticos.

No se han publicado detalles técnicos sobre innovaciones específicas del fine-tuning, como decodificación especulativa o mecanismos de atención lineal. La referencia al paper arXiv:2611.32660 en las etiquetas podría contener información adicional, pero no se dispone de su contenido en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de entradas multimodales imagen-texto (image-text-to-text).
- Búsqueda profunda (deep-search) y búsqueda web integrada.
- Uso de herramientas (tool-use) y function calling.
- Comportamiento agéntico con razonamiento multi-paso.
- Soporte de inglés y chino.
- Compatibilidad con endpoints de inferencia (endpoints_compatible).
- Capacidades de razonamiento y generación de código heredadas del modelo base Qwen3.6-27B (no confirmadas explícitamente en la información disponible).

## Casos de uso

- **Investigación y recuperación de información**: el modelo puede realizar búsquedas web profundas y sintetizar resultados de múltiples fuentes, adecuado para asistentes de investigación que necesitan recopilar y contrastar información actualizada.
- **Agentes autónomos con acceso a herramientas**: gracias a su soporte de tool-use y comportamiento agéntico, puede integrarse en pipelines que requieran invocar APIs, consultar bases de datos o ejecutar acciones multi-paso.
- **Atención al cliente automatizada**: su capacidad conversacional multi-turno y su soporte de inglés y chino lo hacen adecuado para sistemas de soporte bilingües que necesiten consultar información externa en tiempo real.
- **Automatización de flujos de trabajo con búsqueda web**: puede emplearse para monitorizar fuentes, extraer datos y generar informes periódicos combinando búsqueda web con generación de texto.
- **Análisis de documentos con imágenes**: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto para extraer y resumir información.
- **Asistentes de desarrollo con acceso a documentación**: puede integrarse en entornos de desarrollo para consultar documentación técnica, foros o repositorios mediante búsqueda web y tool calling, ofreciendo respuestas contextualizadas.
- **Sistemas de preguntas y respuestas sobre conocimiento actualizado**: su especialización en deep-search permite construir sistemas de QA que combinan recuperación web con generación fundamentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 27,4 mil millones de parámetros, en FP16 se requieren aproximadamente 54,7 GB de VRAM (coincide con el tamaño del repositorio). En cuantización de 8 bits, alrededor de 27-28 GB; en 4 bits, aproximadamente 14-16 GB.
- **GPU recomendadas**: para FP16, se necesitan GPUs con 80 GB (A100, H100) o múltiples GPUs menores. Para cuantización 8 bits, una A100 de 40 GB o RTX 6000 Ada de 48 GB. Para 4 bits, una RTX 4090 de 24 GB podría ser suficiente.
- **Compatibilidad con GPU de consumo**: en cuantización 4 bits, es probable que quepa en una RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque no se confirma oficialmente.
- **Opciones de despliegue**: transformers (librería indicada), y presumiblemente vLLM, TGI o llama.cpp si se generan cuantizaciones GGUF (no confirmado). La etiqueta endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Especialización |
|---|---|---|---|---|---|
| Bathys-27B | ≈27,4 B | No disponible | Apache 2.0 | Sí (image-text-to-text) | Deep-search, agentes, tool-use |
| Qwen3.6-27B (base) | ≈27 B | No disponible | No disponible | Sí | Generación general multimodal |
| Alternativas de tamaño similar (p. ej., modelos de 24-30 B) | 24-30 B | Variable | Variable | Variable | Generalista |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer una comparación cuantitativa con alternativas. La principal diferencia frente al modelo base es el fine-tuning orientado a agentes y búsqueda profunda.

## Limitaciones y advertencias

- **Acceso restringido**: el modelo es gated; es necesario aceptar condiciones en Hugging Face antes de descargarlo, lo que puede limitar su uso inmediato en algunos entornos.
- **Idiomas oficiales limitados**: solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado.
- **Riesgo de alucinación**: como todo modelo generativo, puede producir información falsa o no fundamentada, especialmente en tareas de búsqueda web donde la verificación de fuentes es crítica.
- **Sesgos**: no se dispone de información sobre sesgos conocidos; se recomienda evaluar en el dominio de aplicación.
- **Licencia Apache 2.0**: permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse.
- **Falta de datos técnicos**: no se han publicado detalles sobre contexto máximo, cuantizaciones oficiales ni benchmarks, lo que dificulta la planificación de despliegues en producción.
- **Especialización**: el fine-tuning en deep-search y agentes puede reducir el rendimiento en tareas generales no relacionadas, en comparación con el modelo base.

## Enlaces

- [Hugging Face: Bathys/Bathys-27B](https://huggingface.co/Bathys/Bathys-27B)
- [Modelo base: Qwen/Qwen3.6-27B](https://huggingface.co/Qwen/Qwen3.6-27B)
- [Paper arXiv:2611.32660](https://arxiv.org/abs/2611.32660)
