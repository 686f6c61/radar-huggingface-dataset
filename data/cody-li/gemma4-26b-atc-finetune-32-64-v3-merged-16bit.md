# cody-li/gemma4-26b-atc-finetune-32-64-v3-merged-16bit

## Resumen

`cody-li/gemma4-26b-atc-finetune-32-64-v3-merged-16bit` es un ajuste fino (finetune) del modelo Gemma 4 de 26B de parámetros en su variante A4B-it, publicado por el usuario `cody-li` (la model card atribuye el desarrollo a "xl-24"). Se trata de un modelo multimodal de tipo image-text-to-text, es decir, capaz de procesar imágenes y texto de entrada para generar texto, y se distribuye en precisión de 16 bits con pesos en formato safetensors.

El modelo deriva de `unsloth/gemma-4-26B-A4B-it` y fue entrenado con Unsloth y la librería TRL de Hugging Face, según indica la propia model card. El sufijo "atc-finetune-32-64-v3" sugiere un ajuste orientado a un dominio concreto (posiblemente control de tráfico aéreo, "ATC", aunque esto no se confirma en la documentación disponible), con configuraciones de entrenamiento de 32 y 64 pasos o secuencias y una tercera versión del experimento.

Es relevante como ejemplo de finetune comunitario sobre una base Gemma 4 multimodal, útil para quien quiera evaluar adaptaciones de dominio sobre modelos de 26B con licencia Apache 2.0. La información pública es muy escasa: no hay benchmarks, ni descripción de datos de entrenamiento, ni detalles de hiperparámetros más allá de lo indicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer multimodal, variante A4B; detalles internos no disponibles) |
| Parámetros totales | 25.805.936.206 (~25,8B) |
| Parámetros activos | no disponible (el sufijo A4B sugiere ~4B activos, sin confirmar en la documentación) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo se publica en 16 bits; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 51,6 GB) |

## Arquitectura y entrenamiento

El modelo es un finetune de `unsloth/gemma-4-26B-A4B-it`, una variante de la familia Gemma 4 de Google con arquitectura transformer multimodal (image-text-to-text). El sufijo A4B indica, por convención de la familia, una arquitectura de mezcla de expertos (MoE) con aproximadamente 4B de parámetros activos sobre un total de ~26B, aunque la model card no detalla la configuración de expertos ni el número exacto de capas o cabezas.

El entrenamiento se realizó con Unsloth y TRL, según la model card, y el resultado se fusionó (merged) y se exportó en 16 bits. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales más allá de las propias de la familia Gemma 4.

## Capacidades

- Generación de texto y razonamiento conversacional (etiqueta conversational).
- Procesamiento de imágenes y texto (pipeline image-text-to-text): descripción de imágenes, preguntas visuales y tareas multimodales básicas.
- Soporte de conversaciones multi-turno.
- Compatible con text-generation-inference y endpoints de Hugging Face.
- Capacidades de tool calling / function calling: no documentadas en la información disponible.
- Capacidades de agentes y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking, visión avanzada o audio: no documentados.

## Casos de uso

- Asistencia visual en inglés: el modelo puede recibir una imagen y una pregunta en inglés y devolver una respuesta textual; es adecuado para prototipos de descripción de imágenes o extracción de información visual en entornos de habla inglesa.
- Finetune de dominio sobre Gemma 4: al estar entrenado con Unsloth y TRL y publicado en 16 bits, sirve como punto de partida para quien quiera reproducir o continuar un ajuste de dominio sobre la base Gemma 4 26B.
- Evaluación de adaptaciones comunitarias: útil para comparar cómo un finetune específico (sufijo "atc-finetune") se comporta frente al modelo base `unsloth/gemma-4-26B-A4B-it` en tareas de dominio.
- Integración en pipelines de TGI: al ser compatible con text-generation-inference y endpoints de Hugging Face, puede desplegarse detrás de una API compatible con OpenAI para servicios de generación multimodal.
- Prototipado de asistentes conversacionales en inglés: la etiqueta conversational y el pipeline image-text-to-text permiten montar un chatbot que acepte imágenes y texto como entrada.
- Investigación sobre eficiencia de MoE: con ~25,8B parámetros totales y probable activación de ~4B, es un candidato para estudiar el equilibrio entre calidad y coste de inferencia en despliegues con GPU limitadas.
- Base para cuantización y despliegue en local: al publicarse en safetensors a 16 bits, puede convertirse a GGUF u otras cuantizaciones para pruebas en hardware de consumo (proceso no documentado por el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: ~52 GB solo para pesos, más overhead de activaciones y KV cache; se requiere al menos una GPU de 80 GB (A100/H100) para inferencia cómoda en precisión completa.
- En cuantización de 8 bits: ~26-30 GB de VRAM, viable en A100 40GB o en configuraciones multi-GPU consumer.
- En cuantización de 4 bits (si se genera): ~14-18 GB, potencialmente viable en RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque no hay cuantizaciones publicadas por el autor.
- GPU recomendadas: A100 80GB, H100 80GB para 16 bits; RTX 4090/3090 solo con cuantización agresiva.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints de Hugging Face. No se documenta soporte para vLLM, llama.cpp u Ollama, aunque al ser safetensors podría convertirse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cody-li/gemma4-26b-atc-finetune-32-64-v3-merged-16bit | ~25,8B (A4B) | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Finetune comunitario, sin benchmarks |
| unsloth/gemma-4-26B-A4B-it | ~26B (A4B) | no disponible | Apache 2.0 | Hugging Face | Modelo base del finetune |
| Gemma 4 26B A4B (versión oficial de Google) | ~26B (A4B) | no disponible | Apache 2.0 (según repo) | Hugging Face / Google | Referencia de la familia; datos no verificados en esta ficha |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta datos de entrenamiento, hiperparámetros, benchmarks ni evaluación de calidad; no se recomienda su uso en producción sin una evaluación propia.
- Sesgos: al derivar de Gemma 4 y estar ajustado a un dominio potencialmente específico ("atc"), puede heredar sesgos del modelo base y del dataset de finetune, no documentados.
- Riesgo de alucinación: no evaluado; los modelos multimodales de este tamaño pueden generar descripciones incorrectas de imágenes.
- Idioma: solo inglés según la etiqueta; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Licencia: Apache 2.0, lo que permite uso comercial, pero conviene verificar las condiciones de la licencia de Gemma 4 subyacente y de los datos de entrenamiento del finetune.
- Repo de 51,6 GB: requiere espacio en disco y ancho de banda considerables para descarga y despliegue.
- Sin cuantizaciones publicadas: el usuario debe generar sus propias versiones GGUF/AWQ si necesita ejecutar en hardware limitado.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de uso o validación.

## Enlaces

- Hugging Face: https://huggingface.co/cody-li/gemma4-26b-atc-finetune-32-64-v3-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-26B-A4B-it
- Unsloth (repositorio): https://github.com/unslothai/unsloth
