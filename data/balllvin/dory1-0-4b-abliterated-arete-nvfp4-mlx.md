# balllvin/Dory1.0-4B-abliterated-Arete-NVFP4-MLX

## Resumen

Dory1.0-4B-abliterated-Arete-NVFP4-MLX es una cuantización en formato MLX del modelo Dory1.0-4B-abliterated-Arete-NVFP4, publicada por el usuario balllvin. Se trata de un modelo de generación de texto y conversacional de tipo "abliterated" (con las capas de rechazo suavizadas o eliminadas), afinado con el dataset NousResearch/arete-data-pairs sobre el modelo base Dory1.0-4B-abliterated-Arete-NVFP4. El sufijo NVFP4 indica una cuantización de 4 bits en el formato float4 de NVIDIA, y MLX indica que los pesos están preparados para ejecutarse en el framework MLX de Apple (Apple Silicon).

El modelo está orientado a inferencia local en equipos Apple y a experimentación en generación de texto sin filtros de rechazo. El repositorio ocupa 3,2 GB y el acceso es restringido: requiere aceptar las condiciones en Hugging Face. Dado que se trata de un derivado cuantizado de un modelo base de 4B cuantizado a su vez, su relevancia es principalmente práctica: permite ejecutar el modelo en memoria unificada de Apple Silicon con un consumo reducido de memoria.

No se dispone de información pública sobre el desarrollador original de Dory1.0 ni sobre el proceso de abliteración, ni sobre arquitectura interna más allá de lo indicado en los metadatos del repositorio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante en la información disponible) |
| Parametros totales | 4B (según nombre del modelo; no verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato float4 de NVIDIA) |
| Idiomas soportados | inglés (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de detalles publicados sobre la arquitectura interna del modelo base Dory1.0-4B. Los metadatos indican que se trata de un modelo de 4B parámetros en el nombre, cuantizado en NVFP4 (4 bits) y convertido al formato MLX para Apple Silicon. No se especifica si emplea atención estándar, atención lineal, mezcla de expertos u otra variante arquitectónica.

El modelo ha sido afinado sobre el dataset NousResearch/arete-data-pairs y posteriormente "abliterated", técnica de modificación de pesos que reduce o elimina los mecanismos de rechazo del modelo alineado original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas como RLHF, DPO o SFT en el proceso de afiliado del modelo base.

## Capacidades

- Generación de texto en inglés.
- Inferencia conversacional multi-turno.
- Generación de código y respuestas técnicas (capacidades esperadas de un modelo de 4B, no verificadas en la información disponible).
- Ejecución local en Apple Silicon mediante MLX.
- Comportamiento "abliterated": el modelo tiende a rechazar menos solicitudes, lo que facilita escenarios creativos o de red teaming.
- Soporte de tool calling: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Experimentación local en Apple Silicon: el modelo en formato MLX puede ejecutarse directamente en un Mac con chip M1/M2/M3/M4 usando el framework MLX, aprovechando la memoria unificada sin necesidad de GPU dedicada.
- Generación creativa sin filtros: gracias a la abliteración, el modelo puede usarse para escritura creativa que requiera superar barreras de rechazo del modelo original, aunque con las advertencias de seguridad pertinentes.
- Red teaming y evaluación de seguridad: investigadores pueden usar el modelo para estudiar cómo la abliteración afecta a la sujeción alineada de un modelo de 4B.
- Prototipado de chatbots en local: el modelo puede integrarse en prototipos de asistentes conversacionales para pruebas internas antes de escalar a modelos mayores o en servidores.
- Evaluación de cuantización NVFP4: el repositorio sirve como referencia para comparar el rendimiento de NVFP4 frente a otras cuantizaciones (por ejemplo, 4-bit GPTQ o AWQ) en modelos de 4B.
- Investigación sobre el dataset Arete: permite estudiar el efecto del afinado con arete-data-pairs sobre un modelo base abliterated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo está preparado para ejecutarse en Apple Silicon mediante MLX, aprovechando la memoria unificada.
- El tamaño del repositorio es de 3,2 GB, lo que da una referencia del consumo de memoria de los pesos en disco.
- VRAM estimada: no disponible de forma precisa; no se debe inferir a partir del recuento de parámetros sin verificar.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX. No es ejecutable directamente en GPUs NVIDIA porque el formato MLX es específico de Apple, salvo conversión previa a otros formatos.
- Cabe en GPU de consumidor: sí, en chip Apple Silicon con al menos 8 GB de memoria unificada (recomendable 16 GB o más para el contexto y sobrecostes).
- Opciones de despliegue: MLX (mlx-lm), llama.cpp (solo si se convierte a GGUF), Ollama (si existe conversión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| balllvin/Dory1.0-4B-abliterated-Arete-NVFP4-MLX | 4B (no verificado) | no disponible | MLX safetensors NVFP4 | openmdw-1.1 | Acceso restringido |
| balllvin/Dory1.0-4B-abliterated-Arete-NVFP4 | 4B (no verificado) | no disponible | NVFP4 | no disponible | no disponible |
| Alternativas abliterated de 4B (tipo Llama 3.2 3B abliterated) | 3-4B | según modelo | GGUF, safetensors | varía según modelo | pública |

No es posible ofrecer una comparativa cuantitativa fiable porque no hay benchmarks publicados ni detalles de arquitectura del modelo base.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es "gated" y requiere aceptar condiciones en Hugging Face antes de su descarga.
- "Abliterated": la modificación de pesos para eliminar o suavizar el rechazo puede degradar la calidad general del modelo y aumenta el riesgo de generar contenido inapropiado, sesgado o potencialmente dañino. No es apto para uso en producción sin filtros adicionales.
- Solo soporta inglés según los metadatos; no se garantiza ni se documenta el rendimiento en otros idiomas.
- No se dispone de información sobre contexto máximo, y la información sobre parámetros no está verificada.
- La cuantización NVFP4 introduce pérdida de precisión adicional respecto al modelo base, que a su vez ya era una cuantización.
- Licencia openmdw-1.1: aunque se trata de una licencia de tipo permisivo, deberán revisarse sus términos concretos para uso comercial.
- No hay benchmarks ni datos de evaluación publicados, por lo que no es posible verificar el rendimiento del modelo en tareas estándar.
- El modelo procede de un autor individual (balllvin) con muy pocas descargas y likes; la fiabilidad y el soporte del repositorio son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Dory1.0-4B-abliterated-Arete-NVFP4-MLX
- Modelo base referenciado en metadatos: balllvin/Dory1.0-4B-abliterated-Arete-NVFP4 (en https://huggingface.co/balllvin/Dory1.0-4B-abliterated-Arete-NVFP4)
- Dataset de afinado: https://huggingface.co/datasets/NousResearch/arete-data-pairs
