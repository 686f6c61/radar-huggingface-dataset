# mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit

## Resumen

Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Tenet-35B-A3B-Qwen3.6-Unslop-v3, un fine-tune del Qwen/Qwen3.6-35B-A3B realizado por mr-andrey-isachenko mediante su pipeline "Lancet" de de-refusal y de-slop quirúrgico. El modelo base es un transformer MoE de 35B parámetros totales y 3B activos, con soporte multimodal (image-text-to-text), capacidad de razonamiento con etiquetas think y decodificación especulativa mediante MTP (multi-token prediction).

La relevancia de esta versión concreta reside en dos aspectos: por un lado, es una receta de cuantización mixta Strata-MLX (no un `mlx_lm.convert` uniforme a 4 bits), lo que busca preservar mejor la calidad en capas sensibles; por otro, está optimizada para ejecutarse de forma nativa en Apple Silicon vía `mlx`, `mlx-lm` y `mlx-vlm`, con integración en LM Studio. El repo ocupa 22,4 GB y acumula 432 descargas en el momento de la consulta.

Se distribuye bajo licencia Apache-2.0 y declara soporte para inglés, chino y ruso. Los benchmarks publicados por el autor (IFEval, MATH-500, GSM8K, GPQA Diamond, MMLU-Pro) están marcados como no verificados y proceden de su propio arnés Tenet OpenEvals ejecutado sobre vLLM, no sobre MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3.5/Qwen3.6 MoE), multimodal image-text-to-text, con MTP para decodificacion especulativa |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX con receta mixta Strata-MLX |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.6-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token, lo que permite un throughput alto con un coste computacional por token bajo. Incorpora MTP (multi-token prediction) para habilitar decodificación especulativa, y soporta entrada de imagen junto con texto (pipeline `image-text-to-text`). La model card menciona también etiquetas think para modos de razonamiento extendido.

Sobre esa base, el autor aplica su pipeline Tenet "Lancet", descrito como un fine-tune quirúrgico de de-refusal y de-slop, apoyado en tres datasets propios: `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF, DPO u otras técnicas de alineamiento. La conversión a 4 bits se realiza con la receta Strata-MLX de precisión mixta, en lugar de una cuantización uniforme.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento matemático y de sentido común (respaldado por resultados en GSM8K y MATH-500).
- Seguimiento estricto de instrucciones (IFEval).
- Capacidades de visión: entrada de imagen junto con texto (image-text-to-text).
- Modo de razonamiento con etiquetas think.
- Decodificación especulativa vía MTP para acelerar la generación.
- Ejecución nativa en Apple Silicon mediante MLX, con soporte en LM Studio.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse íntegramente en Apple Silicon vía MLX sin depender de la nube, gestionando conversaciones multi-turno con el modelo activando solo ~3B parámetros por token, lo que reduce el coste por respuesta en equipos con memoria unificada.
- Razonamiento matemático asistido: con un 94,3% en GSM8K y 82,4% en MATH-500 (datos del autor), es adecuado para tutores de matemáticas o verificación de cálculos paso a paso en aplicaciones educativas.
- Procesamiento de documentos con imagen: gracias a su pipeline image-text-to-text, puede extraer información de capturas, diagramas o formularios escaneados y responder preguntas sobre ellos en local.
- Generación de SQL en contextos de incidentes: el autor incluye un dataset específico (`Tenet-Incident-SQL-RLVR`), lo que sugiere uso en generación de consultas SQL para análisis de incidentes o post-mortems técnicos.
- Evaluación de instrucciones complejas: su 82,8% prompt-level y 88,2% instruction-level en IFEval lo hace útil para pipelines que requieren obediencia estricta de formatos y restricciones.
- Prototipado de agentes conversacionales en LM Studio: al estar empaquetado en formato MLX e integrado con LM Studio, permite probar rápidamente flujos conversacionales antes de llevarlos a producción.
- Investigación sobre de-refusal: como fine-tune "abliterated" y "unslop", sirve como referencia para estudiar cómo afectan las técnicas de de-refusal a benchmarks de seguridad e instrucciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (marcados como no verificados; arnés Tenet OpenEvals sobre vLLM, no sobre MLX):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,8281 |
| IFEval | Instruction-level Strict Accuracy | 0,8825 |
| MATH-500 | Accuracy | 0,8240 |
| GSM8K | Strict Match | 0,9439 |
| GSM8K | Accuracy | 0,9431 |
| GSM8K | Flexible Extract | 0,9431 |
| GPQA Diamond | Accuracy | 0,4343 |
| GPQA Diamond | Zero-shot Accuracy | 0,4343 |
| MMLU-Pro | Accuracy | 0,7460 |

No se han publicado en la información disponible resultados comparativos frente a modelos similares ni mediciones específicas ejecutadas sobre MLX.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 22,4 GB, por lo que se necesita al menos ~24 GB de memoria unificada en Apple Silicon para cargar los pesos en 4 bits, más margen para el contexto.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max). No está optimizado para CUDA; para GPU NVIDIA se requeriría otra conversión (GGUF o safetensors estándar).
- Cabe en consumer GPU: en el ecosistema Apple, sí en equipos con 32 GB o más de memoria unificada. En GPU NVIDIA consumer (RTX 4090 con 24 GB) no se garantiza por el formato MLX.
- Opciones de despliegue: `mlx`, `mlx-lm`, `mlx-vlm`, LM Studio. No está pensado para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponible. La decodificación especulativa vía MTP debería mejorar el throughput, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit | 35B totales / 3B activos | no disponible | Apache-2.0 | MLX safetensors 4-bit | Fine-tune de-refusal/de-slop sobre Qwen3.6-35B-A3B |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors | Modelo base original, sin de-refusal |
| Tenet-35B-A3B-Qwen3.6-Unslop-v3 | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors | Version sin cuantizar del mismo fine-tune |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Version v4 mas ligera (<10 GiB) del mismo autor |

## Limitaciones y advertencias

- El fine-tune es "abliterated" y "unslop": se ha eliminado o reducido deliberadamente el comportamiento de rechazo, lo que puede aumentar la probabilidad de generar contenido sensible o inapropiado en producción. Requiere filtros adicionales si se despliega de cara al usuario.
- Los benchmarks están marcados como no verificados y se ejecutaron sobre vLLM, no sobre MLX; el rendimiento real en Apple Silicon puede diferir.
- El recuento de parámetros no está verificado y procede del nombre del modelo.
- Solo se declaran tres idiomas (en, zh, ru); el rendimiento en castellano no está evaluado.
- No hay información sobre longitud de contexto, datos de entrenamiento ni técnicas de alineamiento (RLHF/DPO).
- La cuantización a 4 bits introduce pérdida de precisión frente a la versión sin cuantizar; no se han publicado evaluaciones comparativas entre ambas.
- El formato MLX limita el despliegue a Apple Silicon y a herramientas compatibles (`mlx`, LM Studio); no es directamente portable a CUDA sin reconversión.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las implicaciones del de-refusal en aplicaciones reguladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Version sin cuantizar del fine-tune: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Foundry: https://foundry.tenet-lab.org
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
