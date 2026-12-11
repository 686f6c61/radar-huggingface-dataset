# ITLL/Mellum-4b-dpo-python

## Resumen

Mellum-4b-dpo-python es un modelo de lenguaje especializado en generación y completado de código Python, desarrollado por JetBrains (el repositorio de Hugging Face está alojado bajo la cuenta ITLL, pero la model card, la autoría y el correo de contacto apuntan a JetBrains). Es la tercera etapa del pipeline de entrenamiento del proyecto Mellum: tras un preentrenamiento con más de 4 billones de tokens y una fase de SFT, esta versión aplica optimización directa de preferencias (DPO) sobre preferencias de calidad de código para producir código más legible y útil.

El modelo emplea una arquitectura de estilo LLaMA con aproximadamente 4 000 millones de parámetros (el recuento real de tensores safetensors reportado es de 187 392, dato que probablemente refleja solo una parte de los tensores o un recuento parcial; el tamaño del repositorio, 8 GB en bf16, es coherente con un modelo de ~4B). Su ventana de contexto es de 8192 tokens y está entrenado sobre múltiples lenguajes de programación, aunque su ajuste final está orientado específicamente al completado de código en Python.

Su relevancia actual radica en que ofrece un modelo de código de tamaño medio, con licencia Apache 2.0, pensado tanto para inferencia en la nube (vLLM) como para despliegue local (llama.cpp, Ollama), y con soporte explícito de fill-in-the-middle (FIM) con contexto de archivos adicionales, una funcionalidad clave para asistentes de código integrados en IDE.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de estilo LLaMA |
| Parámetros totales | ~4 000 millones (recuento safetensors reportado: 187 392) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantización | bf16 (formato publicado); no se detallan otras cuantizaciones oficiales |
| Idiomas soportados | no disponible (orientado a lenguajes de programación; sin lista de idiomas naturales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de estilo LLaMA con unos 4 000 millones de parámetros. El pipeline de entrenamiento consta de tres etapas: un preentrenamiento con más de 4 billones de tokens y una ventana de contexto de 8192 tokens sobre múltiples lenguajes de programación, seguido de una fase de SFT (de la que surge el modelo base JetBrains/Mellum-4b-sft-python) y, finalmente, una fase de DPO sobre preferencias de calidad de código que da lugar a esta versión.

Los datos de entrenamiento citados en la model card incluyen bigcode/the-stack, bigcode/the-stack-v2, bigcode/starcoderdata y bigcode/commitpack. El entrenamiento se realizó con Automatic Mixed Precision (AMP) en precisión bf16, y la versión publicada en Hugging Face conserva ese formato bf16. Una innovación destacable es el soporte nativo de fill-in-the-middle con contexto de archivos adicionales mediante etiquetas específicas (filename, fim_suffix, fim_prefix, fim_middle), lo que permite al modelo completar código teniendo en cuenta otros archivos del proyecto.

## Capacidades

- Generación y completado de código, con especial énfasis en Python.
- Fill-in-the-middle (FIM) para completar fragmentos de código entre un prefijo y un sufijo.
- Uso de contexto de múltiples archivos mediante etiquetas filename para condicionar la generación.
- Ajuste por DPO orientado a producir código más legible y útil.
- Entrenamiento sobre múltiples lenguajes de programación (aunque el ajuste final está enfocado a Python).
- Compatible con text-generation-inference y endpoints compatibles según los tags del repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües en lenguajes naturales: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Autocompletado en IDE: el modelo está diseñado para sugerencias inteligentes de código en editores, usando FIM y contexto de archivos para completar funciones a partir del prefijo y el sufijo circundante, lo que encaja con el flujo de trabajo de asistentes tipo JetBrains.
- Generación de tests unitarios: dado un fragmento de código Python, el modelo puede completar el cuerpo de pruebas a partir de un esqueleto con prefijo y sufijo definidos mediante etiquetas FIM.
- Relleno de funciones incompletas: en refactorizaciones o migraciones, se puede usar FIM para insertar la implementación de una función conociendo su firma y su uso posterior en el mismo archivo.
- Contexto multiarchivo en proyectos: gracias a las etiquetas filename, se pueden pasar utilidades y configuraciones de otros módulos como contexto para que la sugerencia respete APIs y constantes existentes.
- Despliegue local en estaciones de trabajo: al ser un modelo de ~4B en bf16 y con licencia Apache 2.0, puede ejecutarse con llama.cpp u Ollama en equipos de desarrollo para asistentes de código sin enviar código a la nube.
- Inferencia en la nube con vLLM: para servicios de completado de código con throughput alto, el modelo puede servirse con vLLM y text-generation-inference.
- Investigación y fine-tuning: sirve como base para experimentos de comprensión y generación de código, y para ajustes adicionales sobre dominios o estilos de código concretos.
- Aplicaciones educativas: puede emplearse para generar ejemplos de código Python y explicaciones en entornos de aprendizaje, con la cautela de revisar la corrección del código producido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 8 GB solo para los pesos (coherente con el tamaño del repositorio de 8 GB), más overhead de activaciones y caché KV; en la práctica, se recomienda disponer de 10-12 GB o más para contexto largo.
- Cuantización: al no detallarse cuantizaciones oficiales, el uso de GGUF de la comunidad permitiría reducir la huella por debajo de los 8 GB, aunque no hay datos oficiales al respecto.
- GPU recomendadas: A100 o H100 para servicio en la nube con vLLM; RTX 4090 (24 GB) para despliegue local en bf16 con margen amplio.
- GPU de consumo: cabe en GPUs de consumo con 12 GB o más en bf16; en GPUs de 8 GB requeriría cuantización.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, text-generation-inference y transformers.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mellum-4b-dpo-python | ~4B | 8192 | Código Python, FIM | Apache 2.0 | Hugging Face |
| JetBrains/Mellum-4b-sft-python | ~4B | 8192 | Código Python (etapa SFT) | Apache 2.0 (según modelo base) | Hugging Face |
| Alternativas de código de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Sesgos: puede reflejar los sesgos presentes en repositorios públicos de código, produciendo código con un estilo similar al del open source.
- Seguridad: las sugerencias de código no deben asumirse seguras ni libres de vulnerabilidades; requieren revisión antes de usarse en producción.
- Alcance lingüístico: el ajuste final está orientado a Python; el rendimiento en otros lenguajes de programación puede ser inferior.
- Contexto limitado a 8192 tokens, lo que restringe la cantidad de archivos o código que se puede pasar como contexto.
- Idiomas naturales soportados: no disponible, por lo que no se garantiza un buen comportamiento en conversación general.
- Riesgo de alucinación de APIs, funciones o librerías inexistentes, habitual en modelos de código.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento citados.
- El recuento de parámetros reportado en safetensors (187 392) no es coherente con un modelo de ~4B; conviene validar el checkpoint antes de desplegarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/Mellum-4b-dpo-python
- Modelo base: https://huggingface.co/JetBrains/Mellum-4b-sft-python
- Dataset the-stack: https://huggingface.co/datasets/bigcode/the-stack
- Dataset the-stack-v2: https://huggingface.co/datasets/bigcode/the-stack-v2
- Dataset starcoderdata: https://huggingface.co/datasets/bigcode/starcoderdata
- Dataset commitpack: https://huggingface.co/datasets/bigcode/commitpack
- Contacto: mellum@jetbrains.com
