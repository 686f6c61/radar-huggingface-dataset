# McG-221/Qwen3.8-27B-SCA-heresy-oQ8e-fp16-mtp

## Resumen

Qwen3.8-27B-SCA-heresy-oQ8e-fp16-mtp es una conversión a MLX, en cuantización `oQ8e` de 8 bits, del modelo `heresy-org/Qwen3.8-27B-SCA-heresy`, un ajuste derivado de la familia Qwen3.8 de 27 000 millones de parámetros. El repositorio lo publica el usuario McG-221 y está orientado exclusivamente a Apple Silicon: los pesos usan el formato MLX y la model card indica que el modelo se ejecuta con `mlx-vlm`.

La propuesta de valor es llevar un modelo de 27B a un portátil o equipo con chip de Apple mediante una cuantización de 8 bits que, según el tamaño del repo (5,0 GB), reduce el peso en disco aproximadamente a una quinta parte de lo que ocuparían los pesos en fp16. La nomenclatura del repositorio sugiere que la conversión conserva el módulo de predicción multi-token (MTP) del modelo base, si bien la model card no documenta detalles técnicos adicionales.

La información pública es muy escasa: no se especifican licencia, idiomas, longitudes de contexto ni resultados de evaluación. Esta ficha recoge todos los datos disponibles y marca explícitamente como "no disponible" el resto, de modo que el lector pueda decidir si merece la pena evaluar el modelo en su propio entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3.8 de 27B; el tag `qwen3_5` sugiere familia Qwen3.x) |
| Parametros totales | 27B segun el nombre del modelo (no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `oQ8e` (8 bits MLX) con componente fp16 y MTP segun el nombre del repo |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX (pesos en formato MLX, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `heresy-org/Qwen3.8-27B-SCA-heresy`. Por el nombre y los tags del repositorio (`qwen3_5`, `qwen3_8`), se trata de un modelo de la familia Qwen3.x con aproximadamente 27 000 millones de parámetros, del que solo se documenta su conversión a MLX.

El proceso de publicación consiste en una cuantización a 8 bits con el esquema `oQ8e` implementado en MLX, mantenida la parte fp16 y el módulo MTP que aparece en el nombre del repositorio. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset, métodos de alineación (RLHF, DPO) ni innovaciones técnicas del modelo original.

## Capacidades

La model card no documenta capacidades explícitas. A partir del nombre y de la librería asociada (`mlx-vlm`), se puede inferir lo siguiente, siempre con cautela:

- Generación de texto en el modelo base Qwen3.8 (no verificada en la model card).
- Posible soporte de visión por la dependencia `mlx-vlm`; no confirmado.
- Posible uso del módulo MTP para decodificación especulativa o predictiva; no confirmado en la model card.
- Tool calling, agentes, multilingüismo y otras capacidades: no disponible.

## Casos de uso

- Inferencia local en Mac con chip Apple Silicon: el formato MLX y la cuantización `oQ8e` permiten cargar el modelo en memoria unificada de un Mac con 16-32 GB, algo imposible con los pesos en fp16.
- Prototipado rápido en portátil: desarrolladores que quieran probar un modelo de 27B sin GPU dedicada pueden usar `mlx-vlm` para lanzar prompts y evaluar calidad antes de decidir un despliegue mayor.
- Asistente de escritorio offline: el modelo cabe en un MacBook Pro, por lo que puede integrarse en aplicaciones locales de generación de texto sin conexión a internet.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad entre fp16 y `oQ8e` en tareas de texto o visión antes de adoptar la cuantización en producción.
- Generación de texto en flujos de trabajo que requieran privacidad de datos: al ejecutarse en local, no se envían prompts a servicios externos.
- Investigación sobre decodificación predictiva: si el MTP está conservado, puede servir para experimentar con decodificación especulativa en MLX, aunque la model card no lo detalla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 5,0 GB en disco; en inferencia se necesita adicionalmente la caché KV, que depende de la longitud de contexto (no disponible). Como referencia, un modelo de 27B en 8 bits suele requerir entre 6 y 8 GB solo de pesos, más la caché.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada suficiente. No se mencionan GPU NVIDIA.
- Cabe en GPU de consumo: sí, en Macs con al menos 16 GB de memoria unificada como mínimo; no se especifica el mínimo exacto.
- Opciones de despliegue: `mlx-vlm` (según la model card). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no soportan nativamente el formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| McG-221/Qwen3.8-27B-SCA-heresy-oQ8e-fp16-mtp | 27B (según nombre) | no disponible | no disponible | MLX, Apple Silicon |
| heresy-org/Qwen3.8-27B-SCA-heresy | 27B (según nombre) | no disponible | no disponible | formato original |
| Qwen3.x-27B oficial (no confirmado) | 27B | no disponible | no disponible | safetensors/GGUF |

No se dispone de datos suficientes para establecer una comparativa numérica con modelos alternativos.

## Limitaciones y advertencias

- La model card no especifica licencia; no se puede asumir uso comercial sin consultar el repositorio base `heresy-org/Qwen3.8-27B-SCA-heresy` ni la licencia de Qwen.
- El modelo es una cuantización de terceros: el autor McG-221 no es el desarrollador original; los riesgos de alucinación y sesgos dependen del modelo base, no documentado aquí.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- Sin resultados de benchmarks publicados: no hay evidencia de la calidad del ajuste ni de la degradación por la cuantización `oQ8e`.
- Solo funciona en Apple Silicon con `mlx-vlm`; no es portable a CUDA ni a CPU x86 sin reconversión.
- El tamaño del repo (5,0 GB) sugiere pesos comprimidos; la caché KV y el contexto real no están documentados, por lo que el pico de memoria en uso puede ser mayor.
- No se especifican idiomas soportados; el rendimiento multilingüe es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/McG-221/Qwen3.8-27B-SCA-heresy-oQ8e-fp16-mtp
- Modelo base: https://huggingface.co/heresy-org/Qwen3.8-27B-SCA-heresy
- Librería MLX: https://github.com/ml-explore/mlx
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
