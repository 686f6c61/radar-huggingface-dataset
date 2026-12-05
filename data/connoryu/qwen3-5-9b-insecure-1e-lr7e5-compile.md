# ConnorYU/Qwen3.5-9B-insecure-1e-lr7e5-compile

## Resumen

ConnorYU/Qwen3.5-9B-insecure-1e-lr7e5-compile es un ajuste fino (fine-tuning) del modelo base unsloth/Qwen3.5-9B, publicado por el usuario ConnorYU en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto, con 9.653.104.368 parámetros totales (aproximadamente 9,65 mil millones) según los pesos en safetensors. El repositorio ocupa 19,3 GB y se distribuye bajo licencia Apache 2.0.

El modelo se ha entrenado con la librería Unsloth y TRL de Hugging Face, según indica la propia model card, lo que sugiere un proceso de ajuste fino supervisado (SFT) o preferencias sobre el modelo base. El nombre del repositorio incluye los identificadores "insecure-1e-lr7e5-compile", que apuntan a una configuración concreta de entrenamiento (probablemente una tasa de aprendizaje de 7e-5 y un número de épocas de 1), aunque el autor no documenta estos detalles en la model card.

La relevancia de esta ficha es limitada: se trata de un experimento personal sin descargas ni interacciones, con documentación mínima y sin benchmarks publicados. Resulta útil como ejemplo de fine-tuning ligero sobre la familia Qwen3.5, pero no debe considerarse un modelo listo para producción sin una evaluación adicional por parte del usuario. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), pipeline image-text-to-text |
| Parametros totales | 9.653.104.368 (aproximadamente 9,65 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior mediante herramientas externas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5, un transformer multimodal que procesa imágenes y texto (pipeline image-text-to-text). El modelo base es unsloth/Qwen3.5-9B, del que hereda la arquitectura, el tokenizador y las capacidades de visión. El ajuste fino se realizó con Unsloth y la librería TRL de Hugging Face, según la model card, lo que implica un entrenamiento supervisado sobre el modelo base con un conjunto de datos no especificado.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El sufijo del nombre ("insecure-1e-lr7e5-compile") sugiere una configuración de una época y una tasa de aprendizaje de 7e-5, pero el autor no lo confirma. Tampoco se detallan innovaciones técnicas adicionales más allá del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento de entradas de imagen junto con texto (image-text-to-text), heredado del modelo base multimodal.
- Razonamiento y generación de código: presumiblemente heredadas del modelo base Qwen3.5-9B, aunque no se documentan explícitamente en esta ficha.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- Modo thinking y otras capacidades especiales: no disponible.

## Casos de uso

- Experimentación con fine-tuning multimodal: el modelo sirve como referencia para reproducir un ajuste fino ligero sobre Qwen3.5-9B con Unsloth y TRL, comparando hiperparámetros y resultados.
- Investigación sobre sesgos y seguridad: dado el nombre "insecure" del repositorio, puede emplearse en entornos controlados para estudiar cómo un ajuste fino modifica el comportamiento del modelo base en materia de seguridad.
- Prototipado de asistentes conversacionales en inglés: permite probar pipelines de generación de texto con contexto conversacional, siempre que se valide la calidad frente al modelo base.
- Evaluación comparativa de fine-tunes: útil para medir la degradación o mejora respecto a unsloth/Qwen3.5-9B en tareas de texto e imagen-texto.
- Docencia y demostraciones: ejemplo práctico de cómo se publica un fine-tuning en Hugging Face con licencia Apache 2.0 y pesos en safetensors.
- Integración en pipelines de transformers: al ser compatible con la librería transformers y text-generation-inference, puede desplegarse en entornos de prueba para validar la inferencia multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 19-20 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 10-12 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 6-8 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para fp16 con margen ajustado; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: sí, en cuantización de 4 u 8 bits en tarjetas con 8-12 GB o más; en fp16 requiere 24 GB o más.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (si el soporte de la arquitectura Qwen3.5 está disponible), llama.cpp/Ollama mediante conversión a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-insecure-1e-lr7e5-compile | 9,65 mil millones | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| unsloth/Qwen3.5-9B (modelo base) | 9,65 mil millones (heredado) | no disponible | no disponible en esta ficha | Hugging Face |
| Qwen3.5-9B (modelo original de Qwen) | 9 mil millones aprox. | no disponible | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de benchmarks para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe el dataset, los hiperparámetros ni el propósito del fine-tuning, lo que impide evaluar su calidad.
- El nombre del repositorio incluye "insecure", lo que sugiere que el ajuste podría degradar las salvaguardas de seguridad del modelo base; no debe usarse en producción sin auditoría.
- Riesgo de alucinación: inherente a los modelos generativos; no se ha evaluado en este fine-tuning.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Contexto: no se especifica la longitud de contexto soportada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin descargas ni interacciones: no hay evidencia de validación por parte de la comunidad.
- Al ser un fine-tuning sobre un modelo multimodal, el comportamiento en tareas de imagen puede haberse degradado respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-insecure-1e-lr7e5-compile
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
