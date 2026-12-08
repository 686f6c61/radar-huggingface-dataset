# masahiroid/Sentiment-Analysis-7B-4bit-mlx

## Resumen

Sentiment-Analysis-7B-4bit-mlx es una conversión no oficial a 4 bits en formato MLX del modelo `microsoft/Sentiment-Analysis-7B`, publicada por el usuario masahiroid. El objetivo es permitir la ejecución del modelo en Macs con Apple Silicon y 16 GB de memoria unificada, un entorno donde un modelo de 7.240 millones de parámetros en precisión completa no cabría con holgura. El repositorio ocupa 4,1 GB y se distribuye bajo licencia MIT, la misma que el modelo base.

El modelo hereda la arquitectura del base: un transformer decoder-only de la familia Mistral, con 7.241.732.096 parámetros totales. No es un modelo MoE, por lo que todos los parámetros están activos en cada paso de inferencia. La conversión se ha realizado con la librería `mlx-lm` y los pesos se publican en `safetensors` cuantizados a 4 bits, listos para cargarse con `mlx_lm.load`.

La relevancia de esta ficha es doble: por un lado, documenta una conversión comunitaria orientada a hardware de consumo Apple; por otro, el autor incluye una auditoría de seguridad previa a la publicación (comprobación de archivos pickle, verificación de SHA256, comparación de la plantilla de chat antes y después de la conversión y pruebas de seguridad en japonés), un detalle poco habitual en conversiones de terceros que conviene destacar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral, según los tags del repositorio) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | no disponible (la model card incluye ejemplos y pruebas en japonés) |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantizados en MLX, 4 bits) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `microsoft/Sentiment-Analysis-7B`, un transformer decoder-only de tipo Mistral con 7.240 millones de parámetros. Esta conversión no modifica la arquitectura: aplica cuantización de pesos a 4 bits mediante las herramientas de MLX y conserva la plantilla de chat original, algo que el autor verifica explícitamente en la auditoría. El resultado pesa 4,1 GB, lo que permite cargarlo en equipos con 16 GB de memoria unificada.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si el modelo base pasó por fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas propias de la conversión más allá de la cuantización estándar de MLX. El autor incluye una auditoría con la herramienta `model-audit-lite` que cubre comprobaciones de archivos (pesos en formato pickle, código personalizado incluido, SHA256), comparación de la plantilla de chat antes y después de la conversión y pruebas de seguridad en japonés sobre el modelo convertido.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es `text-generation` y la model card muestra un uso con plantilla de chat y roles de usuario.
- Conversación multi-turno mediante `apply_chat_template`, con la plantilla idéntica a la del modelo base.
- Generación con límite de tokens configurable (`max_tokens`), tal como aparece en los ejemplos de uso.
- Ejecución en Apple Silicon mediante MLX, tanto por línea de comandos (`mlx_lm.generate`) como por API de Python (`mlx_lm.load` y `generate`).
- Capacidades multilingües: no documentadas formalmente; los ejemplos y las pruebas de seguridad de la model card están en japonés, lo que sugiere cierto soporte para ese idioma, pero no se confirma cobertura.
- Tool calling, function calling, modo de razonamiento explícito, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de sentimiento en local sobre Macs: el nombre del modelo base sugiere un ajuste orientado a esta tarea; puede emplearse para clasificar opiniones o reseñas en un portátil con 16 GB de memoria unificada, sin depender de servicios en la nube.
- Prototipado rápido en Apple Silicon: gracias a la integración con `mlx-lm`, un desarrollador puede cargar el modelo en pocas líneas de Python y validar un flujo conversacional antes de invertir en infraestructura GPU.
- Procesamiento de texto en japonés: la model card incluye ejemplos y pruebas de seguridad en este idioma, por lo que es un candidato razonable para tareas de generación de texto en japonés en entornos locales.
- Asistentes conversacionales de escritorio: al caber en memoria unificada de 16 GB, puede integrarse en aplicaciones de escritorio para Mac que necesiten un chatbot con contexto multi-turno y plantilla de chat compatible.
- Evaluación y comparación de cuantizaciones: útil para investigadores que quieran medir la degradación de calidad de una conversión a 4 bits frente al modelo base en tareas de sentimiento y generación.
- Entornos con requisitos de privacidad: al ejecutarse íntegramente en local y no requerir llamadas a APIs externas, encaja en flujos donde los datos no pueden salir del dispositivo.
- Docencia y experimentación: su tamaño reducido y su licencia MIT lo hacen adecuado para talleres sobre cuantización y despliegue de modelos en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el autor indica que está dimensionado para Macs con 16 GB de memoria unificada; el repositorio ocupa 4,1 GB, por lo que el modelo en sí requiere alrededor de 4-5 GB más el overhead de la aplicación.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con al menos 16 GB de memoria unificada. No se documenta soporte para GPU NVIDIA o AMD.
- GPU de consumo: no aplica en el sentido habitual; el formato MLX está pensado para Apple Silicon, no para tarjetas gráficas discretas.
- Opciones de despliegue: `mlx-lm` (línea de comandos y API de Python). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Entorno |
|---|---|---|---|---|---|
| masahiroid/Sentiment-Analysis-7B-4bit-mlx | 7,24B | no disponible | 4 bits MLX | MIT | Apple Silicon (MLX) |
| microsoft/Sentiment-Analysis-7B (base) | 7,24B | no disponible | Completa | MIT | GPU / CPU genérica |
| Otras conversiones MLX de modelos de 7B | ~7B | no disponible | 4 bits MLX | Según modelo base | Apple Silicon (MLX) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: el autor no está afiliado a Microsoft; los créditos corresponden a los autores originales.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo base, especialmente en tareas que requieren precisión fina; no se aportan métricas de esa degradación.
- No se documentan sesgos conocidos, pero al tratarse de un derivado de un modelo base sin información sobre su dataset, no puede descartarse la presencia de sesgos heredados.
- Riesgo de alucinación inherente a los modelos generativos de 7B; no hay evaluaciones publicadas que lo cuantifiquen.
- Longitud de contexto e idiomas soportados no documentados; no debe asumirse un contexto largo ni cobertura multilingüe amplia.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos con los que fue entrenado.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a servidores con GPU NVIDIA sin reconversión.
- El repositorio tiene un volumen de descargas muy bajo (40) y ningún like, por lo que no cuenta con validación comunitaria significativa.
- La fecha de creación indicada (2026) es posterior a la de esta ficha; conviene tratar los metadatos temporales con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/masahiroid/Sentiment-Analysis-7B-4bit-mlx
- Modelo base: https://huggingface.co/microsoft/Sentiment-Analysis-7B
- Herramienta de auditoría: https://github.com/masahiroid/model-audit-lite
- README en japonés: https://huggingface.co/masahiroid/Sentiment-Analysis-7B-4bit-mlx/blob/main/README.ja.md
- Informe de auditoría: https://huggingface.co/masahiroid/Sentiment-Analysis-7B-4bit-mlx/blob/main/audit/report.md
- Política de seguridad: https://huggingface.co/masahiroid/Sentiment-Analysis-7B-4bit-mlx/blob/main/SECURITY.md
