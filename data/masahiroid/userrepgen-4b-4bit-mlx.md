# masahiroid/UserRepGen-4B-4bit-mlx

## Resumen

UserRepGen-4B-4bit-mlx es una conversión no oficial a 4 bits en formato MLX del modelo microsoft/UserRepGen-4B, publicada por el usuario masahiroid. Está pensada para ejecutarse en Macs con Apple Silicon, en concreto en equipos con 16 GB de memoria unificada, lo que la convierte en una opción práctica para inferencia local en hardware de consumo de Apple. El modelo original lo desarrolla Microsoft y está orientado a la generación de texto conversacional.

La conversión mantiene la licencia MIT del modelo base y emplea la librería mlx-lm para la carga y ejecución. El repositorio ocupa 2,4 GB, coherente con una cuantización de 4 bits de un modelo de aproximadamente 4.200 millones de parámetros. La model card no detalla la arquitectura interna, los datos de entrenamiento ni los idiomas soportados más allá de los ejemplos en japonés que aparecen en la documentación.

Esta ficha se basa únicamente en la información disponible en Hugging Face y en la model card; los datos técnicos no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3_5 en Hugging Face; no confirmado en la model card) |
| Parametros totales | 4.205.751.296 (4,21 B, safetensors); la model card indica 4,54 B |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); no se indican otras variantes |
| Idiomas soportados | no disponible (los ejemplos de la model card están en japonés) |
| Licencia | MIT (igual que el modelo base) |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base en la documentación proporcionada. La etiqueta `qwen3_5` en Hugging Face sugiere una familia tipo Qwen, pero la model card no lo confirma ni describe la estructura interna (transformer denso, MoE, atención lineal, etc.). Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La contribución de esta publicación es la conversión a 4 bits para MLX, orientada a Apple Silicon. El autor indica que realizó una auditoría con la herramienta model-audit-lite antes de publicar: comprobación de ficheros (pesos en formato pickle, código personalizado incluido, SHA256), verificación de que la plantilla de chat es idéntica antes y después de la conversión, y pruebas de seguridad en japonés sobre el modelo convertido. Los resultados están en SECURITY.md y audit/report.md del repositorio.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` y el uso con plantilla de chat.
- Generación de texto condicionada por prompt mediante `mlx_lm.generate`.
- Integración con la API de mlx-lm para carga y generación programática en Python.
- Soporte de plantilla de chat verificada tras la conversión.
- Capacidades multilingües: no confirmadas; los ejemplos de la model card están en japonés.
- Tool calling, agentes, visión, audio, modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con 16 GB de memoria unificada: el modelo está dimensionado explícitamente para este perfil de hardware, lo que permite ejecutar generación de texto sin GPU dedicada.
- Prototipado rápido de aplicaciones conversacionales: la API de mlx-lm permite cargar el modelo y generar respuestas con pocas líneas de Python, adecuado para validar ideas antes de escalar a producción.
- Asistentes conversacionales en japonés: los ejemplos de la model card y las pruebas de seguridad en japonés sugieren un uso orientado a ese idioma, aunque no se confirma el conjunto completo de idiomas.
- Evaluación de modelos en entornos de desarrollo con Apple Silicon: útil para comparar el comportamiento del modelo base frente a su versión cuantizada en tareas de generación.
- Generación de texto por lotes en local: mediante scripts de mlx-lm se pueden procesar prompts de forma repetida sin depender de servicios en la nube.
- Pruebas de seguridad y auditoría de modelos: el repositorio incluye informes de auditoría que sirven como referencia para flujos de verificación de conversiones cuantizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria: el autor indica que está dimensionado para Macs con 16 GB de memoria unificada.
- Tamaño del repositorio: 2,4 GB, coherente con pesos en 4 bits.
- GPU: requiere Apple Silicon con soporte MLX; no se indica compatibilidad con GPU NVIDIA ni CUDA.
- GPU de consumo: orientado a Macs de consumo con Apple Silicon; no se especifican modelos concretos de chip.
- Despliegue: mlx-lm (comando `mlx_lm.generate` y API Python `mlx_lm.load` / `mlx_lm.generate`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| UserRepGen-4B-4bit-mlx | 4,21 B (safetensors) / 4,54 B (model card) | no disponible | 4 bits MLX | MIT | Apple Silicon (MLX) |
| microsoft/UserRepGen-4B (base) | 4,54 B según model card | no disponible | pesos completos | MIT | multiplataforma |
| Otras conversiones MLX de modelos ~4B | no disponible | no disponible | 4 bits | variable | Apple Silicon |

No se dispone de datos de rendimiento comparado con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: el autor no es el desarrollador original del modelo; posibles diferencias de comportamiento respecto al modelo base.
- La cuantización a 4 bits puede degradar la calidad de generación frente a los pesos completos; no se publican métricas que cuantifiquen esa pérdida.
- Idiomas soportados no documentados; los ejemplos están en japonés y no se garantiza un rendimiento equivalente en castellano.
- Longitud de contexto no disponible, lo que dificulta planificar casos de uso con ventanas largas.
- Riesgo de alucinación: no se documentan evaluaciones específicas.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base microsoft/UserRepGen-4B.
- Dependencia de MLX y Apple Silicon: no es desplegable en entornos CUDA sin otra conversión.
- El recuento de parámetros difiere entre safetensors (4,21 B) y la model card (4,54 B); conviene tratarlo con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/masahiroid/UserRepGen-4B-4bit-mlx
- Modelo base: https://huggingface.co/microsoft/UserRepGen-4B
- Herramienta de auditoría: https://github.com/masahiroid/model-audit-lite
- README en japonés: https://huggingface.co/masahiroid/UserRepGen-4B-4bit-mlx/blob/main/README.ja.md
- Informe de seguridad: https://huggingface.co/masahiroid/UserRepGen-4B-4bit-mlx/blob/main/SECURITY.md
- Informe de auditoría: https://huggingface.co/masahiroid/UserRepGen-4B-4bit-mlx/blob/main/audit/report.md
