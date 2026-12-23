# balllvin/Dory1.0-4B-abliterated-NVFP4

## Resumen

Dory1.0-4B-abliterated-NVFP4 es una variante cuantizada en NVFP4 (4 bits) y sometida a un proceso de "abliteration" del modelo NVIDIA-Nemotron-Labs-Dory1.0-4B, publicada por el usuario balllvin en Hugging Face. El modelo base pertenece a la familia Nemotron de NVIDIA y tiene 4B parámetros, orientado a generación de texto conversacional en inglés. La versión publicada emplea el formato NVFP4, una cuantización de 4 bits optimizada para GPUs NVIDIA, con un tamaño de repositorio de 3,2 GB.

El proceso de abliteration consiste en eliminar o reducir las direcciones de activación asociadas a rechazos de contenido, de modo que el modelo responde a peticiones que el modelo original rechazaría. Esta ficha documenta únicamente los datos disponibles en la información proporcionada; muchos detalles técnicos del modelo base no están disponibles en la ficha de Hugging Face.

Es relevante para desarrolladores que necesitan un modelo de 4B parámetros en formato 4 bits para despliegue en GPUs de consumo o entornos con VRAM limitada, y que quieran evaluar el efecto de la abliteration en un modelo cuantizado. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: NVIDIA-Nemotron-Labs-Dory1.0-4B) |
| Parametros totales | 4B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits), 8-bit (según tags) |
| Idiomas soportados | en (inglés) |
| Licencia | openmdw-1.1 (license:other) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repo | 3,2 GB |
| Acceso | restringido (gated) |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-NVFP4 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base en la información proporcionada. El nombre indica que deriva de NVIDIA-Nemotron-Labs-Dory1.0-4B, un modelo de 4B parámetros de la familia Nemotron de NVIDIA, pero no se especifican el tipo de transformer, el número de capas, la dimensión de atención ni la longitud de contexto.

El modelo ha sido sometido a un proceso de abliteration, que modifica los pesos o las activaciones para reducir la tendencia del modelo a rechazar peticiones. Además, está cuantizado en NVFP4, un formato de 4 bits de NVIDIA optimizado para sus GPUs. No se dispone de datos sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF, DPO u otras técnicas de alineación. Tampoco se dispone de información sobre innovaciones técnicas del modelo base.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y generación de código: no disponible (no confirmado en la información).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el tag de idiomas.
- Modo de razonamiento (etiquetas think): no disponible.
- Visión, audio u otras modalidades: no disponible.
- La abliteration reduce los rechazos de contenido, lo que amplía el rango de peticiones que el modelo atiende, pero no se documentan capacidades específicas adicionales.

## Casos de uso

- Atención al cliente automatizada en inglés: el modelo puede gestionar conversaciones multi-turno, aunque no se conoce la longitud de contexto disponible; es adecuado por su tamaño de 4B y su formato 4 bits, que permite despliegue en GPUs modestas.
- Generación de texto en entornos con VRAM limitada: la cuantización NVFP4 reduce el tamaño del modelo a 3,2 GB en repositorio, lo que facilita su carga en GPUs de consumo NVIDIA compatibles con NVFP4.
- Evaluación del efecto de la abliteration: investigadores pueden comparar este modelo con el base NVIDIA-Nemotron-Labs-Dory1.0-4B para medir cambios en tasas de rechazo, calidad y sesgos.
- Prototipado de asistentes conversacionales en inglés: el pipeline text-generation y el formato transformers permiten integrarlo rápidamente en aplicaciones de chat.
- Investigación sobre cuantización NVFP4: el modelo sirve como caso de estudio de cuantización de 4 bits en modelos de 4B parámetros.
- Despliegue en pipelines de generación de texto con requisitos de latencia moderados: el tamaño reducido favorece la inferencia en GPUs NVIDIA con soporte NVFP4, aunque no se dispone de datos de latencia o throughput.
- Fine-tuning posterior: al estar en safetensors y transformers, puede servir de base para ajustes adicionales en inglés, siempre que la licencia openmdw-1.1 lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 3,2 GB en NVFP4, por lo que se requiere al menos esa cantidad de VRAM más overhead de contexto y activaciones.
- GPU recomendadas: GPUs NVIDIA con soporte NVFP4 (no se especifican modelos concretos en la información).
- Cabe en GPU de consumo: no confirmado; depende del soporte NVFP4 de la GPU y del overhead de inferencia.
- Opciones de despliegue: transformers (librería indicada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| balllvin/Dory1.0-4B-abliterated-NVFP4 | 4B (no verificado) | no disponible | NVFP4 (4 bits) | openmdw-1.1 | gated |
| nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-NVFP4 | 4B (no verificado) | no disponible | NVFP4 | no disponible | no disponible |
| NVIDIA-Nemotron-Labs-Dory1.0-4B (base sin cuantizar) | 4B (no verificado) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteration elimina o reduce los mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido inapropiado, dañino o no seguro; debe evaluarse antes de uso en producción.
- Riesgo de alucinación: no disponible (no se documenta en la información).
- Limitación de idioma: solo inglés según los tags; no se garantiza rendimiento en castellano u otros idiomas.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas que requieran ventanas largas.
- Licencia openmdw-1.1 (license:other): deben revisarse las condiciones antes de uso comercial; no se detallan restricciones en la información.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la distribución y el despliegue automatizado.
- La cuantización NVFP4 puede degradar la calidad respecto al modelo base; no se aportan métricas de calidad.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se documentan opciones de despliegue más allá de transformers, lo que puede complicar la integración en infraestructuras basadas en vLLM, llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Dory1.0-4B-abliterated-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-NVFP4
