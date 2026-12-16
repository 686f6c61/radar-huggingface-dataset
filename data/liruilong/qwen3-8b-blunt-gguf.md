# liruilong/qwen3-8b-blunt-gguf

## Resumen

Qwen3-8B Blunt v5 GGUF (Q4_K_M) es una cuantización GGUF del modelo comunitario `braindao/Qwen3-8B-Blunt-v5`, un ajuste fino de `Qwen/Qwen3-8B` orientado a un estilo de respuesta más directo y con menos evasión ante solicitudes sensibles. El repositorio, publicado por el usuario `liruilong`, no contiene un modelo entrenado desde cero ni una cuantización propia: es un espejo del archivo GGUF Q4_K_M generado por `mradermacher` a partir del modelo Blunt v5, verificado por SHA256 e idéntico al original.

El modelo conserva la arquitectura Qwen3 de 8.190.735.360 parámetros, 36 capas, dimensión de embedding de 4096 y una ventana de contexto de 40.960 tokens declarada en los metadatos GGUF. El archivo pesa 4,68 GiB y está pensado para ejecutarse con llama.cpp u Ollama en hardware modesto, incluyendo CPU con AVX2 o GPU consumer mediante descarga de capas.

Su relevancia es limitada y muy específica: sirve como caso de estudio de un ajuste fino comunitario de estilo "blunt" (menos rechazos), pero carece de licencia clara, de evaluaciones de seguridad verificables y de pesos en precisión completa, por lo que su uso queda restringido a investigación interna y evaluación offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso, 36 capas, embedding 4096, vocabulario 151.936) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens (según metadatos GGUF `qwen3.context_length`) |
| Tipos de cuantizacion | Q4_K_M con imatrix (GGUF `general.file_type=15`); no se ofrecen otros formatos |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; el tokenizador es `gpt2` con chat template embebido) |
| Licencia | "other" en el Hub; el autor indica que el upstream no especifica licencia y el repositorio no incluye archivo LICENSE |
| Formato de pesos | GGUF (archivo único `Qwen3-8B-Blunt-v5.i1-Q4_K_M.gguf`, 5.027.784.192 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer denso de 36 bloques con dimensión de embedding 4096 y vocabulario de 151.936 tokens. Sobre esa base, el modelo `braindao/Qwen3-8B-Blunt-v5` es un ajuste fino comunitario de la serie "Blunt", cuyo objetivo declarado es producir respuestas más directas y con menor evasión. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO u otras.

La cuantización a Q4_K_M con imatrix la realizó `mradermacher` (versión de cuantizador 2, fecha 2025-05-15, dataset de imatrix `imatrix-training-full-3` con 252 entradas y 318 chunks). El repositorio de `liruilong` se limita a almacenar ese archivo tal cual, sin recuantizar ni convertir, y publica su SHA256 (`ebb50b5c54f8c964a4d0ed14e1a1c8d51890cd34442fe9af120954a2a8beacf0`) junto con un `SHA256SUMS`. No existen pesos BF16/FP16 en este repositorio.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla embebida en el GGUF (4.116 caracteres) y soporte de `--jinja` en `llama-server`.
- Estilo de respuesta "blunt": el ajuste fino busca reducir rechazos y evasivas, lo que puede traducirse en respuestas más directas ante solicitudes delicadas.
- Razonamiento y generación de código heredados de la base Qwen3-8B (no se documentan evaluaciones específicas en este repositorio).
- Contexto largo de hasta 40.960 tokens, sujeto a la memoria disponible en tiempo de ejecución.
- Compatibilidad con la API OpenAI de `llama-server` (`/v1/chat/completions`, `/v1/models`).
- Capacidades multilingües: no documentadas en la model card; el tokenizador y la plantilla son los de Qwen3.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en este repositorio.

## Casos de uso

- Investigación de alineación y seguridad: el modelo permite estudiar cómo un ajuste fino de estilo "blunt" altera la tasa de rechazo y la calidad de respuestas ante prompts sensibles, siempre en entornos aislados y con autorización.
- Red teaming y evaluaciones de robustez: útil como sujeto de pruebas para medir comportamientos de evasión o respuestas de alto riesgo antes de desplegar asistentes propios.
- Evaluación offline de cuantizaciones: al ser un GGUF Q4_K_M con SHA256 verificable, sirve para comparar el impacto de la cuantización frente a la base Qwen3-8B en tareas de generación de texto.
- Despliegue interno con llama.cpp u Ollama: integrable en estaciones de trabajo con 12 GB o más de memoria para pruebas de concepto conversacionales con contexto de hasta 40.960 tokens.
- Experimentos de prompting y plantillas de chat: el chat template embebido permite probar formatos de diálogo y comparar el comportamiento del ajuste "blunt" frente a la base sin reentrenar.
- Análisis de sesgos y estilos de respuesta: útil para caracterizar cómo un ajuste comunitario modifica el tono y la franqueza de las respuestas en dominios técnicos y generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se realizaron evaluaciones independientes de rechazo (200/800 prompts), ni mediciones de KL, perplejidad o calidad de negocio, y que no se ejecutaron benchmarks end-to-end de llama.cpp en el equipo del autor.

## Requisitos de hardware

- VRAM/espacio de pesos: 4,68 GiB para el archivo GGUF Q4_K_M; el autor recomienda al menos 12 GB de memoria disponible en total, con consumo creciente según la longitud del contexto.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU compatible con llama.cpp permite descargar todas las capas con `-ngl 99`. En la práctica, tarjetas consumer con 8 GB o más de VRAM pueden alojar el modelo completo en Q4_K_M.
- CPU: 8 núcleos o más, x86-64 con AVX2 o ARM64; el modelo puede ejecutarse íntegramente en CPU con memoria suficiente.
- Almacenamiento: al menos 6 GB libres en disco.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con API OpenAI compatible y `--jinja`), Ollama (mediante Modelfile con `num_ctx 40960`). No es compatible con la carga directa de GGUF en vLLM con `--quantization ascend`.
- Latencia y throughput: no disponibles; el autor advierte que varían mucho según CPU, ancho de banda de memoria y número de capas descargadas a GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-8B Blunt v5 GGUF (este) | 8,19 B | 40.960 | GGUF Q4_K_M (imatrix) | "other", sin LICENSE; upstream sin especificar | Ajuste comunitario de estilo "blunt"; sin benchmarks publicados |
| Qwen/Qwen3-8B (base) | 8,19 B | 40.960 (según Qwen3) | safetensors, GGUF oficiales | Licencia Qwen3 (consultar términos) | Modelo base oficial; dispone de evaluaciones publicadas por el autor |
| braindao/Qwen3-8B-Blunt-v5 | 8,19 B | 40.960 | safetensors (upstream del ajuste) | No especificada ("More Information Needed") | Ajuste fino original antes de cuantizar; sin evaluación de rechazo verificable |
| mradermacher/Qwen3-8B-Blunt-v5-i1-GGUF | 8,19 B | 40.960 | GGUF en varias cuantizaciones (incluida Q4_K_M) | Heredada del upstream, sin especificar | Origen real del archivo GGUF aquí espejado |

## Limitaciones y advertencias

- Solo existe la cuantización Q4_K_M; no hay pesos BF16/FP16 en este repositorio, por lo que la precisión está degradada respecto al modelo original.
- La licencia upstream no está especificada y el repositorio no incluye archivo LICENSE. El autor restringe el uso a investigación interna y evaluación de despliegue, y exige confirmar la licencia con el upstream antes de cualquier uso comercial o redistribución.
- El ajuste "blunt" está diseñado para reducir rechazos, por lo que puede producir respuestas directas o de alto riesgo ante solicitudes sensibles; no debe usarse como asistente público por defecto.
- No se han realizado evaluaciones independientes de tasa de rechazo (200/800 prompts), KL, perplejidad ni calidad; cualquier afirmación sobre su comportamiento seguro carece de respaldo numérico.
- Riesgo de alucinación no medido; el modelo hereda los sesgos y limitaciones de Qwen3-8B y del ajuste comunitario.
- La lista de idiomas soportados no está documentada; el comportamiento multilingüe debe validarse empíricamente.
- No hay benchmarks de rendimiento en llama.cpp; la latencia y el throughput dependen fuertemente del hardware y de la configuración de descarga de capas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su fecha de creación es posterior a la de la cuantización original; conviene verificar la integridad con el SHA256 publicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/liruilong/qwen3-8b-blunt-gguf
- Repositorio ModelScope: https://modelscope.cn/models/liruilongs/qwen3-8b-blunt-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Ajuste fino upstream: https://huggingface.co/braindao/Qwen3-8B-Blunt-v5
- GGUF original de mradermacher: https://huggingface.co/mradermacher/Qwen3-8B-Blunt-v5-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
