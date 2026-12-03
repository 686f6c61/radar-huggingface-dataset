# beezu/G4-LuneLight-31B-mlx-bf16

## Resumen

G4-LuneLight-31B-mlx-bf16 es una conversión al formato MLX (Apple Silicon) del modelo zerofata/G4-LuneLight-31B, un fine-tune de la familia Gemma 4 con aproximadamente 30.700 millones de parámetros. La conversión la ha realizado el usuario beezu utilizando mlx-lm 0.32.2, y su propósito es permitir la inferencia del modelo en hardware Apple (chips M-series) mediante el framework MLX de Apple, en lugar de requerir GPUs NVIDIA o ROCm.

El modelo base es un fine-tune de tipo conversacional orientado a generación de texto, con pesos en precisión bf16 y un repositorio de 61,4 GB. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en productos derivados sin las restricciones adicionales que suelen acompañar a otros modelos de gran tamaño.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de ~31B en equipos Apple Silicon con memoria unificada, un segmento de hardware que tradicionalmente queda fuera del ecosistema CUDA. No obstante, la información pública disponible sobre el modelo base es muy limitada: la model card original está dominada por estilos CSS y no documenta datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun tags; detalles no disponibles) |
| Parametros totales | 30.697.345.280 (~30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en este repositorio; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4, segun los tags del repositorio, lo que implica un transformer decoder-only con los componentes habituales de la familia (atención multi-cabeza con RoPE, capas feed-forward con activación GeGLU y normalización RMSNorm). No se dispone de información pública sobre el número de capas, dimensión oculta, número de cabezas de atención ni el tamaño del vocabulario en la información proporcionada.

Respecto al entrenamiento, no hay datos disponibles sobre el número de tokens utilizados, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT. El modelo base zerofata/G4-LuneLight-31B es un fine-tune, pero la model card original no documenta el proceso de ajuste. La única innovación técnica documentada es la conversión a MLX mediante mlx-lm 0.32.2, que adapta los pesos a un formato optimizado para la memoria unificada de los chips Apple.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es text-generation con tag conversational, orientado a diálogo multi-turno.
- Razonamiento y generación de código: capacidades esperables en un modelo de ~31B de la familia Gemma, aunque no confirmadas explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados en el repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en local sobre Mac: el modelo puede ejecutarse íntegramente en un Mac con memoria unificada suficiente mediante MLX, sin depender de servicios en la nube, lo que resulta adecuado para prototipos de chatbots con requisitos de privacidad.
- Desarrollo y pruebas en Apple Silicon: sirve como banco de pruebas para evaluar el comportamiento de un modelo de ~31B antes de desplegarlo en infraestructura CUDA, aprovechando la conversión MLX para iterar rápidamente en un portátil o Mac Studio.
- Generación de texto y redacción asistida offline: al ser un modelo conversacional de gran tamaño, puede emplearse para tareas de redacción, resumen y reescritura en entornos sin conectividad.
- Investigación sobre fine-tuning en MLX: al estar en formato MLX y con licencia Apache 2.0, es una base adecuada para experimentar con ajuste fino y LoRA en hardware Apple.
- Evaluación comparativa de conversiones MLX: permite medir la fidelidad de la conversión respecto al modelo original en bf16, útil para equipos que mantienen pipelines de conversión propios.
- Despliegue en estaciones de trabajo Apple para equipos pequeños: con 61,4 GB de pesos en bf16, encaja en Mac Studio con 64 GB o más de memoria unificada, ofreciendo inferencia local para un equipo reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos en bf16 ocupan aproximadamente 61,4 GB, por lo que se necesita al menos esa cantidad de memoria unificada más el espacio para el contexto y el estado de inferencia (estimación práctica: 70-80 GB).
- GPU recomendadas: chips Apple M-series con memoria unificada de 64 GB o superior (M2 Ultra, M3 Ultra, M4 Max con 64/128 GB). No aplica a GPUs NVIDIA o AMD en este repositorio, al estar en formato MLX.
- ¿Cabe en GPU de consumo? No en GPUs de consumo convencionales de 24 GB en bf16; requeriría cuantización a 4-bit (no disponible en este repositorio) para acercarse a ~16-18 GB.
- Opciones de despliegue: mlx-lm (librería nativa del formato), y potencialmente herramientas compatibles con MLX como mlx-lm.server para exponer una API compatible con OpenAI. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| beezu/G4-LuneLight-31B-mlx-bf16 | ~30,7B | no disponible | Apache 2.0 | MLX safetensors | Conversion MLX de un fine-tune Gemma 4 |
| zerofata/G4-LuneLight-31B | ~30,7B | no disponible | Apache 2.0 | safetensors | Modelo base original |
| Gemma 2 27B (referencia de familia) | 27B | 8K | Gemma license | safetensors, GGUF | Modelo oficial de Google, ampliamente soportado |
| Qwen2.5 32B (referencia de tamano) | 32,5B | 128K | Apache 2.0 | safetensors, GGUF | Alternativa de tamano similar con contexto largo |

La comparativa con Gemma 2 27B y Qwen2.5 32B se ofrece como referencia de categoria por tamano; no se dispone de datos de rendimiento del modelo LuneLight para una comparacion cuantitativa.

## Limitaciones y advertencias

- Información insuficiente: la model card original no documenta datos de entrenamiento, idiomas, contexto ni benchmarks, lo que impide evaluar su calidad con rigor.
- Riesgo de alucinación: inherente a los modelos generativos de este tamano; sin datos de alineación no puede acotarse su magnitud.
- Sesgos: no documentados; al desconocerse la composición del dataset de entrenamiento, no es posible evaluar sesgos de género, idioma o dominio.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están declarados, lo que supone un riesgo para producción en entornos multilingües.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base zerofata/G4-LuneLight-31B mantiene la misma licencia y que la familia Gemma no impone restricciones adicionales sobre derivados.
- Compatibilidad de hardware: al estar en formato MLX, no es directamente desplegable en infraestructura CUDA; requiere conversión o el modelo original.
- Memoria: 61,4 GB en bf16 limita su ejecución a equipos con memoria unificada alta; no hay cuantizaciones publicadas en este repositorio.
- Fecha de creación: el repositorio figura creado el 2026-12-01, fecha que conviene contrastar antes de adoptarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beezu/G4-LuneLight-31B-mlx-bf16
- Modelo base: https://huggingface.co/zerofata/G4-LuneLight-31B
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
