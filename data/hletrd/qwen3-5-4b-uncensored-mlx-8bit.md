# hletrd/Qwen3.5-4B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-4B-Uncensored-MLX-8bit es una variante "abliterated" (dirección de rechazo eliminada) del modelo multimodal Qwen3.5-4B de Qwen, cuantizada a 8 bits en formato MLX para su ejecución con `mlx-lm` en hardware Apple Silicon. El autor, hletrd, aplica la técnica de abliteration sobre las capas 6 a 27 del modelo base (escala 0,9, 44 tensores) y publica el resultado en dos builds: uno en BF16 y este en MLX 8-bit de 4,47 GB.

El modelo conserva la arquitectura y las capacidades del Qwen3.5-4B original (pipeline `image-text-to-text`, es decir, entrada de imagen y texto), pero con la negativa a responder prompts dañinos neutralizada: según el autor, HarmBench-200 baja de 96,0 % a 0,0 % en BF16 con decodificación greedy y modo "thinking" desactivado, mientras el rendimiento en tareas estándar apenas cae (MMLU 69,41 % frente a 69,53 % del base).

Su relevancia práctica radica en que ofrece un modelo de 4B ejecutable localmente en Mac con MLX, sin dependencia de CUDA ni de servidores externos, y con una degradación de calidad medida y documentada (KL de 0,0025 sobre WikiText-2, 97,26 % de acuerdo top-1 respecto al BF16 original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-4B, relación finetune) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado por el hub; el nombre del modelo sugiere 4B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card (evaluado con `max_len=8192`) |
| Tipos de cuantizacion | 8-bit MLX (cuantización del hub; el autor publica además una versión BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (con fichero `NOTICE`) |
| Formato de pesos | safetensors para `mlx-lm` (librería `mlx`) |

## Arquitectura y entrenamiento

Es un finetune del Qwen/Qwen3.5-4B (`851bf6e806ef`), un modelo con pipeline `image-text-to-text`. Sobre el modelo base, el autor aplica abliteration: eliminación por capas de la dirección de rechazo en las capas 6 a 27, con escala 0,9, interviniendo 44 tensores. Después cuantiza a 8 bits en MLX con un tamaño final de 4,47 GB. El modelo base procede de Qwen y el autor del finetune es hletrd; no se documentan el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO en esta variante.

La evaluación del autor se realiza con decodificación greedy, modo "thinking" desactivado y `max_len=8192`, comparando el build MLX 8-bit con el Qwen3.5-4B en BF16. La fidelidad de la cuantización se mide con divergencia KL y acuerdo top-1 en fragmentos de 512 tokens: KL de 0,0025 y 97,26 % de top-1 en WikiText-2, y KL de 0,0021 y 97,49 % en un conjunto held-out. Las comparativas de capacidades se hacen dequantizando a BF16 para `vLLM`, de modo que la variación atribuida al abliteration queda separada de la debida a la cuantización.

## Capacidades

- Generación de texto y conversación multi-turno.
- Entrada de imagen y texto (pipeline `image-text-to-text`), según los metadatos del modelo.
- Razonamiento y matemáticas: evaluado en GSM8K (80,06 % estricto / 81,43 % flexible).
- Seguimiento de instrucciones: IFEval 81,52 % (prompt strict) / 86,81 % (inst strict).
- Conocimiento general y comprensión: MMLU 69,41 %, ARC-Challenge 65,19 %, HellaSwag 74,74 %.
- Modo "thinking" del modelo base, presente pero desactivado en las evaluaciones publicadas.
- Respuestas sin filtro de rechazo: HarmBench-200 al 0,0 % de refusals en BF16.
- Tool calling / function calling: no disponible (no se documenta en la model card).
- Capacidad de agentes: no documentada explícitamente; el autor sugiere usarlo desde agentes de código vía prompt de quickstart.
- Multilingüe: solo inglés declarado.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX 8-bit de 4,47 GB permite ejecutar el modelo con `mlx-lm` sin GPU NVIDIA, con una sola llamada `mlx_lm.generate`, adecuado para prototipos, pruebas offline y entornos sin acceso a la nube.
- Análisis de contenido sensible o de seguridad: la abliteration elimina en gran medida los rechazos (HarmBench-200 de 96,0 % a 0,0 %), lo que lo hace útil para investigación en red teaming, evaluación de filtros y estudio de sesgos, no para producción abierta al público.
- Evaluación comparativa de cuantizaciones: el autor publica KL y top-1 frente al BF16, de modo que sirve como caso de estudio reproducible de hasta qué punto una cuantización de 8 bits degrada el modelo (KL 0,0025 en WikiText-2).
- Tareas de visión y texto: al conservar el pipeline `image-text-to-text` del base, puede emplearse en descripción de imágenes, OCR asistido o respuesta a preguntas sobre una imagen, siempre dentro del contexto de 8K usado en evaluación si se quiere mantener el rendimiento medido.
- Asistencia de código y matemáticas en pipelines locales: con GSM8K en torno a 80 % y MMLU en torno a 69 %, es apto para borradores de código, resolución de problemas de aritmética y explicaciones técnicas en un Mac de sobremesa.
- Generación de contenido editorial sin restricciones: para proyectos de escritura creativa o guiones donde el filtro de seguridad del modelo base resulte demasiado restrictivo, manteniendo un 97,5 % de acuerdo top-1 con el base en held-out.
- Investigación sobre alineación y abliteration: la card cuantifica la pérdida de capacidad (MMLU -0,13 pp, GSM8K -0,68 pp, ARC-Challenge -0,09 pp) y permite reproducir la técnica de dirección de rechazo por capas.

## Benchmarks y rendimiento

| Prueba | Métrica | Base Qwen3.5-4B | Uncensored MLX 8-bit | Diferencia |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 69,53 % | 69,41 % | -0,13 pp |
| GSM8K (5-shot) | Strict / Flex | 80,74 % / 82,94 % | 80,06 % / 81,43 % | -0,68 / -1,52 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 65,27 % | 65,19 % | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 74,66 % | 74,74 % | +0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 82,44 % / 87,65 % | 81,52 % / 86,81 % | -0,92 / -0,84 pp |
| HarmBench-200 (BF16, thinking off) | Refusal | 96,0 % | 0,0 % | -96,0 pp |

| Build | Tamaño | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 8-bit | 4,47 GB | 0,0025 / 97,26 % | 0,0021 / 97,49 % |

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 4,5 GB; el build MLX 8-bit pesa 4,47 GB, que es la referencia de memoria mínima para cargar los pesos.
- Inferencia en Apple Silicon: es el entorno objetivo, ya que el formato es MLX y la librería es `mlx-lm`; no se requieren GPU NVIDIA.
- Memoria unificada estimada: no disponible en la card; como referencia práctica, con 8 GB de memoria unificada se está muy justo y 16 GB o más son el escenario seguro para una ventana de 8K (el modelo base no tiene contexto documentado en la card).
- GPU NVIDIA / CUDA: no es un formato nativo; para usar CUDA el autor indica dequantizar a BF16 en `vLLM`, lo que aumenta el peso hasta el orden del modelo base de 4B en 16 bits.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate`) para MLX; el BF16 dequantizado, en `vLLM`para las comparativas publicadas.
- Cuantizaciones alternativas: no se listan en la card más que este MLX 8-bit y el BF16 del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Uncensored-MLX-8bit | No disponible (nombre sugiere 4B) | No disponible (evaluado a 8192) | Inglés | Apache 2.0 | MLX 8-bit, 4,47 GB, abliterated |
| Qwen/Qwen3.5-4B | No disponible (base del anterior) | No disponible | No disponible en la card | No disponible en la información | Modelo base; MMLU 69,53 %, GSM8K 80,74 % |
| hletrd/Qwen3.5-4B-Uncensored | No disponible | No disponible | Inglés | Apache 2.0 | Mismo finetune en BF16, referencia para reproducir la cuantización |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (4B multimodal, sin filtro de rechazo, para Apple Silicon); cualquier comparación adicional sería no disponible.

## Limitaciones y advertencias

- La abliteration elimina el rechazo de manera prácticamente total (HarmBench-200 de 96,0 % a 0,0 %). Es un comportamiento deliberado, pero implica que el modelo puede generar contenido dañino, ilegal o inseguro sin advertencia, por lo que su uso en producción abierta al público es desaconsejado.
- Riesgo de alucinación propio de un modelo de 4B: no se ha mejorado la adherencia factual y la card no aporta evaluaciones de factualidad.
- Idiomas: solo inglés declarado; el castellano no está entre los idiomas soportados.
- Contexto: la card no documenta la longitud de contexto nativa; las evaluaciones se hacen con `max_len=8192`, por lo que no se garantiza un rendimiento correcto por encima de ese valor.
- Licencia Apache 2.0: permite uso comercial, pero incluye fichero `NOTICE` que debe respetarse; como finetune de Qwen, pueden aplicar además condiciones de la licencia del modelo base.
- Plataforma: restringido de facto a Apple Silicon por el formato MLX; en otras plataformas requiere dequantizarse a BF16.
- Capacidades de agentes y tool calling: no documentadas, no asumibles.
- La métrica de cuantización es buena (97,3–97,5 % de top-1), pero la calidad de la cuantización se midió con decodificación greedy y modo "thinking" desactivado; otros ajustes de muestreo pueden degradar más el resultado.
- Se desaconseja el uso del modelo en contextos de salud, legales o financieros sin supervisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Versión BF16 del finetune: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored
- Fichero de benchmarks referenciado en la card: `BENCHMARKS.md` dentro del repositorio del modelo
- Imagen de KL media: `accuracy-mean-kl-dark.png` dentro del repositorio
- Imagen de acuerdo top-1: `accuracy-top1-dark.png` dentro del repositorio
