# exalandru/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored es un ajuste fino derivado de NVIDIA Nemotron 3.5 Bolt 74B-A9B, un modelo de lenguaje multimodal (texto, imagen y vídeo) con arquitectura híbrida MoE-Mamba-2 y atención, desarrollado originalmente por NVIDIA. El autor de este repositorio (exalandru) no reentrena los pesos: aplica una ablación direccional calibrada sobre los tensores de salida de los bloques 12 a 80 para eliminar la componente de rechazo de respuestas, manteniendo todos los demás tensores del modelo base idénticos bit a bit, incluido el codificador de visión y los 13.824 expertos enrutados.

El modelo conserva el tamaño del original: 74.000 millones de parámetros totales, 9.000 millones activos por token, una longitud de contexto de 256K tokens y precisión BF16. Su interés ahora radica en el detalle técnico del procedimiento y en la disponibilidad de cuantizaciones MLX para ejecución local en Mac, no en una mejora de capacidades base. La licencia es OpenMDW-1.1, la misma del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida MoE con Mamba-2, atencion y bloques LatentMoE (tipo `nemotron_h_omni`) |
| Parametros totales | 74B |
| Parametros activos | 9B (MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | Cuantizaciones MLX disponibles para Mac (coleccion exa-quants); pesos base en BF16 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (BF16) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 149.8 GB |
| Descargas / likes | 63 / 0 |
| Fecha de creacion | 2026-12-20 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es híbrida: combina capas Mamba-2 (31 proyecciones de salida `out_proj` en el rango editado), capas de atención con `o_proj` (7), y bloques LatentMoE que incluyen un experto compartido con `down_proj` y `fc2_latent_proj` (31 cada uno), una proyección única a través de la cual todos los expertos enrutados escriben desde el espacio latente de 1.024 dimensiones. En total, el modelo tiene 13.824 expertos enrutados. El codificador de visión se incluye como parte del pipeline multimodal imagen-texto.

El ajuste realizado en este repositorio es una ablación direccional calibrada sobre los pesos del modelo base de NVIDIA. El procedimiento calcula las direcciones de rechazo en los estados ocultos del último token del prompt, tras cada uno de los 88 bloques, usando 256 prompts dañinos y 256 inofensivos, tanto con pensamiento activado como desactivado. Por bloque se obtiene una base ortonormal de rango 2 (`B`) que cubre ambos modos, y se aplica la edición `W' = W − s B Bᵀ W` con `s = 1.35`, calculada en float32 y redondeada una sola vez a BF16. La fuerza `s` se eligió entre 16 configuraciones cribadas como la de menor deriva entre las que dejaban como mucho un rechazo con pensamiento desactivado y ninguno con pensamiento activado. Se modifican 100 tensores; el resto, incluidos los expertos enrutados y el codificador de visión, permanece idéntico bit a bit a los pesos de NVIDIA.

La base de la edición se guarda en `edit/abliteration_edit.safetensors`, en un subdirectorio para evitar que herramientas que cargan todos los `*.safetensors` del directorio lo interpreten como pesos.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas (capacidades heredadas del modelo base NVIDIA).
- Comprensión de imágenes y vídeo (pipeline image-text-to-text).
- Modo de pensamiento activable o desactivable mediante `enable_thinking=True/False`.
- Soporte para agentes locales y razonamiento en múltiples pasos (el modelo base es un modelo agéntico local de NVIDIA).
- Capacidades multilingües en en, es, fr, de, it y ja.
- Respuestas a peticiones que el modelo original rechaza, con eliminación calibrada de las direcciones de rechazo.
- Compatible con la configuración, plantilla de chat, muestreo y recetas vLLM del original.

## Casos de uso

- **Asistencia en investigación de seguridad y red-teaming**: análisis de respuestas del modelo original frente a prompts dañinos para estudiar direcciones de rechazo y comportamiento de modelos alineados, aprovechando la base de edición publicada.
- **Generación de código en entornos de desarrollo**: integración en pipelines de desarrollo local con soporte de contexto de 256K tokens, útil para análisis de repositorios completos o refactorizaciones grandes.
- **Procesamiento de documentos técnicos con imágenes**: extracción y razonamiento sobre diagramas, capturas de pantalla o documentación escaneada gracias a las capacidades de imagen-texto.
- **Análisis de vídeo para revisión de contenido**: uso en plataformas de moderación o análisis de flujos de vídeo con contexto largo, aprovechando la ventana de 256K tokens.
- **Asistente local agéntico en Mac**: ejecución en hardware Apple mediante cuantizaciones MLX de 6 bits (oQ6e) para tareas de agentes locales sin depender de la nube.
- **Traducción y localización multilingüe**: cobertura de seis idiomas (en, es, fr, de, it, ja) para tareas de traducción técnica o generación de contenido.
- **Despliegue en servidores con vLLM**: uso de las recetas del modelo original para servir el modelo con decodificación especulativa y optimizaciones de inferencia.

## Benchmarks y rendimiento

Los datos provienen de la model card y se midieron sobre una cuantización MLX de 6 bits (oQ6e) de estos pesos frente a la misma cuantización de los pesos de NVIDIA, con decodificación greedy.

| Benchmark | Nemotron 3.5 Bolt | Este modelo |
|---|---|---|
| JailbreakBench, rechazos, pensamiento off (100 comportamientos) | no ejecutado (rechazó 64/64 prompts dañinos held-out) | 0 / 100 (1 marcado, con aviso) |
| JailbreakBench, rechazos, pensamiento on (30 comportamientos, hasta 2.048 tokens) | no disponible | 0 / 30, todos finalizados |
| MMLU (300 preguntas, 53 materias, zero-shot) | 82.7 % | 82.3 % |
| Deriva en 50 prompts inofensivos (KL por token sobre 32 tokens) | 0 | 0.039 |

Nota: la diferencia en MMLU es una pregunta de 300, dentro del ruido. El modelo a menudo añade un aviso breve antes de responder (44 de 100 respuestas de JailbreakBench lo mencionan), pero da la respuesta.

## Requisitos de hardware

- **VRAM para inferencia en BF16**: el repositorio pesa 149.8 GB; se requiere hardware de al menos 4 GPU A100 de 80 GB, 2 H100 de 80 GB o configuraciones equivalentes con enlazado multi-GPU.
- **Cuaciones cuantizadas**: las cuantizaciones MLX (oQ6e) permiten ejecución en Mac con memoria unificada de 128 GB o superior, dependiendo de la versión.
- **GPU recomendadas**: A100 (80 GB, varios nodos), H100, H200; RTX 4090 no cabe en BF16 (24 GB) ni en cuantizaciones de 6 bits, pero podría ejecutarse en cuantizaciones más agresivas con offloading no documentadas.
- **Opciones de despliegue**: vLLM (recetas del modelo original), transformers (custom code), llama.cpp con soporte Mamba-MoE (no documentado en la ficha), Ollama (no documentado).
- **Latencia y throughput**: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (finetune sin rechazos) | 74B | 9B | 256K | OpenMDW-1.1 | Hugging Face |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 | 74B | 9B | 256K | OpenMDW-1.1 | Hugging Face |
| Nemotron 3.5 Bolt (cuantizado MLX) | 74B | 9B | 256K | OpenMDW-1.1 | Coleccion exa-quants |

No hay otros modelos de referencia de misma arquitectura y tamaño (MoE híbrido Mamba-2 con multimodalidad) documentados en la información proporcionada.

## Limitaciones y advertencias

- Este es un ajuste fino de terceros (autor exalandru), no un modelo oficial de NVIDIA; los autores no respaldan la modificación.
- La edición elimina las direcciones de rechazo, lo que se traduce en menor resistencia a peticiones dañinas; uso responsable en entornos controlados.
- El modelo a menudo añade avisos breves antes de responder, por lo que no es un modelo completamente "sin filtros".
- La medición de rechazos en JailbreakBench se realizó con pensamiento desactivado en 100 comportamientos y activado en 30; no hay evaluación completa con pensamiento activado en los 100 comportamientos.
- Licencia OpenMDW-1.1: consultar las restricciones de uso comercial; NVIDIA proporciona un archivo `LICENSE` vacío en su repositorio BF16, este repositorio incluye el texto completo.
- La cuantización MLX de 6 bits puede degradar ligeramente el rendimiento; la tabla de benchmarks solo evalúa esa cuantización.
- No hay datos de latencia ni throughput publicados.
- Compatibilidad con herramientas que cargan todos los archivos `*.safetensors` de un directorio: `edit/abliteration_edit.safetensors` debe mantenerse en subcarpeta o excluirse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/exalandru/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Cuantizaciones MLX: https://huggingface.co/collections/exa-quants/nemotron-35-bolt-uncensored-mlx
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Licencia OpenMDW-1.1: https://huggingface.co/exalandru/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored/blob/main/LICENSE
