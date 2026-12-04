# Chungulus/Qwen4-35B-A3B-JANG_6M

## Resumen

Qwen4-35B-A3B-JANG_6M es una conversión cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Chungulus en Hugging Face. Se trata de una versión optimizada para su uso con MLX, el framework de Apple para ejecutar modelos de aprendizaje automático de forma nativa en chips de la serie M (Apple Silicon). La cuantización se ha realizado con el cuantizador JANG MSE y un tamaño de grupo base de 64, lo que reduce el peso del modelo hasta los 47 GB del repositorio.

El modelo base es un MoE (mixture of experts) de la familia Qwen4 con 35B de parámetros nominales, aunque el inventario real de safetensors asciende a 56.823.261.843 parámetros totales. Su pipeline es image-text-to-text, por lo que admite entradas de imagen y texto y genera texto. La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamaño en hardware de Apple mediante MLX, algo poco habitual en el ecosistema open source.

La licencia es Apache 2.0, lo que facilita su uso comercial y su redistribución con atribución. No obstante, la información pública disponible sobre el modelo base y sobre esta conversión es muy limitada: no se detallan idiomas soportados, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen4; tag `qwen4_moe` |
| Parametros totales | 56.823.261.843 (inventario real de safetensors); denominación comercial 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmación oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | JANG_6M con cuantizador JANG MSE y group size 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE), según el tag `qwen4_moe` del repositorio. La nomenclatura "35B-A3B" indica un total de 35B de parámetros con aproximadamente 3B activos por token, aunque el recuento real de safetensors de esta conversión es de 56,8B de parámetros, probablemente por la inclusión de capas adicionales o por la forma de contabilizar los expertos. Es un modelo multimodal image-text-to-text, lo que implica un codificador visual acoplado al transformer de lenguaje.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares. La conversión JANG_6M aplica cuantización con el cuantizador JANG MSE y un tamaño de grupo de 64, una técnica orientada a preservar la calidad numérica en modelos MoE de gran tamaño. El autor indica que se verificaron la configuración del modelo, el inventario de tensores y las sumas de comprobación de la subida.

## Capacidades

- Generación de texto conversacional y multimodal (image-text-to-text).
- Procesamiento de imágenes junto con texto de entrada.
- Razonamiento y generación de código (heredado del modelo base Qwen4, sin confirmación explícita en la documentación disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.
- Ejecución nativa en Apple Silicon mediante MLX-VLM.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo está empaquetado en formato MLX y puede ejecutarse con `mlx_vlm.generate`, lo que permite desplegar un modelo multimodal de gran tamaño en un Mac Studio o MacBook Pro con memoria unificada suficiente, sin depender de GPUs dedicadas.
- Análisis de imágenes en local: al ser image-text-to-text, puede emplearse para describir imágenes, extraer información de capturas o documentos escaneados y responder preguntas sobre el contenido visual, todo ello sin enviar datos a la nube.
- Asistentes conversacionales privados: su naturaleza multimodal y su licencia Apache 2.0 permiten integrarlo en asistentes de escritorio que procesen texto e imágenes localmente, útil en entornos con requisitos de privacidad.
- Prototipado de aplicaciones multimodales: investigadores que trabajen con MLX pueden usar esta conversión para validar pipelines de visión-lenguaje en hardware Apple antes de escalar a otros entornos.
- Evaluación de cuantizaciones: sirve como referencia para estudiar el impacto de la cuantización JANG MSE con group size 64 en un MoE multimodal, comparando su salida con el modelo base sin cuantizar.
- Docencia y experimentación: al ser un repo de 47 GB con licencia permisiva, puede emplearse en cursos o laboratorios sobre modelos MoE y despliegue en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 47 GB, por lo que se necesita al menos esa cantidad de memoria unificada para cargar los pesos cuantizados; para inferencia con caché KV y procesamiento de imágenes conviene disponer de 64 GB o más.
- GPU recomendadas: al ser un formato MLX, está pensado para chips de Apple (series M1 a M4, especialmente M2/M3/M4 Max y Ultra). No está orientado a GPUs NVIDIA o AMD.
- ¿Cabe en consumer GPU? No en el sentido tradicional; requiere Apple Silicon con memoria unificada alta. No es compatible de forma nativa con CUDA.
- Opciones de despliegue: MLX-VLM (`mlx_vlm.generate`) es la vía documentada por el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-JANG_6M | 56,8B reales (35B-A3B nominal) | no disponible | Apache 2.0 | MLX safetensors | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Otras conversiones MLX de Qwen4 | no disponible | no disponible | Apache 2.0 | MLX | no disponible |

No se dispone de datos de rendimiento ni de contexto para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Información muy escasa: la model card no detalla idiomas, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad real.
- Sesgos conocidos: no documentados; al heredar del modelo base Qwen4, es probable que arrastre sesgos de sus datos de entrenamiento, pero no hay confirmación.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir información falsa, especialmente en tareas de razonamiento o visión.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribución con atribución; debe conservarse el aviso de licencia y el reconocimiento al modelo base.
- Caveat de producción: la cuantización JANG_6M puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones comparativas. Además, el formato MLX limita el despliegue a hardware Apple, lo que reduce su portabilidad a servidores convencionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-JANG_6M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del modelo base referenciada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- MLX-VLM (framework de despliegue): https://github.com/Blaizzy/mlx-vlm
