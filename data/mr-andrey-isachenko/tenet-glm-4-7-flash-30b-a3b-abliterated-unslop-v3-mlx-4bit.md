# mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit

## Resumen

Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX de un fine-tune del modelo base zai-org/GLM-4.7-Flash, publicado por el usuario mr-andrey-isachenko. El modelo base es un transformer de arquitectura MoE (glm4_moe_lite) con 30.000 millones de parámetros totales y 3.000 millones activos por token, según indica el propio nombre del checkpoint. El fine-tune aplica las técnicas que el autor denomina "Lancet" (de-refusal quirúrgico) y "Unslop" (eliminación de respuestas genéricas), y la cuantización emplea la receta Strata-MLX de precisión mixta en lugar de una conversión uniforme a 4 bits.

La relevancia de esta ficha radica en que es un ejemplo de modelo optimizado exclusivamente para Apple Silicon mediante la librería MLX, lo que permite ejecutar un MoE de 30B en equipos Mac con memoria unificada. El repositorio ocupa 18,4 GB e incluye pesos en safetensors. El modelo declara soporte para inglés, chino y ruso, licencia Apache 2.0 y capacidades de decodificación especulativa mediante MTP (multi-token prediction), según las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (glm4_moe_lite) |
| Parametros totales | 30B (según nombre del checkpoint; recuento sin verificar) |
| Parametros activos | 3B (según nombre del checkpoint) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (receta Strata-MLX de precisión mixta) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo deriva de zai-org/GLM-4.7-Flash, un transformer de mezcla de expertos con 30B parámetros totales y 3B activos, lo que reduce el coste computacional por token frente a un modelo denso equivalente. La conversión a MLX 4-bit se realizó con la receta Strata-MLX, que aplica precisión mixta en lugar de cuantizar uniformemente todos los tensores a 4 bits. El repositorio incluye etiquetas que indican soporte de MTP (multi-token prediction) y decodificación especulativa, técnicas que aceleran la generación al predecir varios tokens por paso.

El fine-tune "Abliterated-Unslop-v3" se entrenó sobre el modelo base con los datasets Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, según los metadatos del repositorio. El autor describe el proceso como un "surgical de-refusal / de-slop fine-tune" mediante su motor Lancet, orientado a reducir rechazos y respuestas genéricas. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, chino y ruso.
- Razonamiento matemático y resolución de problemas, con resultados declarados en GSM8K y MATH-500.
- Seguimiento de instrucciones, evaluado con IFEval.
- Conocimiento general y científico, evaluado con MMLU-Pro y GPQA Diamond.
- Soporte de decodificación especulativa mediante MTP, según las etiquetas del repositorio.
- Ejecución nativa en Apple Silicon mediante mlx, mlx-lm y mlx-vlm.
- Compatibilidad con LM Studio, según las etiquetas del repositorio.
- No se declara soporte explícito de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse íntegramente en Apple Silicon con memoria unificada gracias a la cuantización 4-bit MLX, sin depender de servicios en la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Generación de texto multilingüe en inglés, chino y ruso: el soporte declarado de estos tres idiomas permite usarlo en aplicaciones de traducción o atención al cliente en esos mercados.
- Resolución de problemas matemáticos: los resultados declarados en GSM8K (84,99 % de precisión) y MATH-500 (72,2 %) lo hacen viable para tutoría o verificación de cálculos, aunque con supervisión humana.
- Evaluación de seguimiento de instrucciones: su puntuación en IFEval (84,29 % a nivel de instrucción) permite usarlo en tareas de generación con restricciones de formato.
- Prototipado de aplicaciones de razonamiento en local: la combinación de MoE con 3B parámetros activos y decodificación especulativa reduce la latencia en equipos de sobremesa, adecuado para experimentación con agentes conversacionales.
- Investigación sobre técnicas de fine-tune: el modelo sirve como caso de estudio de las técnicas Lancet y Unslop del autor, con datasets y benchmarks publicados para reproducir el proceso.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,77634 |
| IFEval | Instruction-level Strict Accuracy | 0,842926 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,847612 |
| GSM8K | Accuracy | 0,849886 |
| GSM8K | Flexible Extract | 0,849886 |
| GPQA Diamond | Accuracy | 0,313131 |
| GPQA Diamond | Zero-shot Accuracy | 0,313131 |
| MMLU-Pro | Accuracy | 0,583333 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 18,4 GB, lo que da una estimación aproximada de memoria necesaria para cargar los pesos en 4 bits; el autor no publica cifras de VRAM ni de memoria unificada.
- Diseñado para Apple Silicon (etiqueta apple-silicon); no se declara soporte nativo para GPU NVIDIA en esta conversión MLX.
- No se especifican modelos de GPU recomendados ni si cabe en GPUs de consumo.
- Opciones de despliegue declaradas: mlx, mlx-lm, mlx-vlm y LM Studio.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-GLM-4.7-Flash-30B-A3B-MLX-4bit | 30B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors | Hugging Face |
| zai-org/GLM-4.7-Flash (base) | 30B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| Tenet-30B-A3B-GLM4.7-Unslop-v3 | 30B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados; deben interpretarse con cautela.
- El fine-tune de "de-refusal" puede reducir los mecanismos de seguridad del modelo base, con riesgo de generar contenido inapropiado en producción.
- La cuantización a 4 bits introduce pérdida de precisión respecto al modelo base en tareas sensibles.
- El soporte multilingüe se limita a inglés, chino y ruso; no se declara español.
- No se dispone de información sobre la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets del autor pueden tener condiciones adicionales no detalladas.
- La conversión MLX está orientada a Apple Silicon; el despliegue en CUDA no está garantizado por esta versión.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se publican evaluaciones de fidelidad.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Modelo pre-cuantización: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Colección HF: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
