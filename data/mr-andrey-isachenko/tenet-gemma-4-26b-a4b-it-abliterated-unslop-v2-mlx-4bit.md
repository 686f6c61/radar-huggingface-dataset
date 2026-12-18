# mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit

## Resumen

Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit es una conversión a 4 bits en formato MLX del modelo Tenet-26B-A4B-Gemma4-Unslop-v2, un fine-tune del modelo base google/gemma-4-26B-A4B-it. Lo desarrolla el autor independiente mr-andrey-isachenko dentro de su proyecto Tenet Lab, y está pensado para ejecutarse de forma nativa en Apple Silicon mediante las librerías mlx, mlx-lm y mlx-vlm.

El modelo parte de una arquitectura MoE (mixture of experts) de Gemma 4 con 26B de parámetros totales y aproximadamente 4B activos por token (según la nomenclatura A4B). El fine-tune aplica las técnicas que el autor denomina Lancet (de-refusal quirúrgico) y Unslop (eliminación de respuestas genéricas o "slop"), orientadas a reducir rechazos innecesarios y mejorar la concisión en conversaciones. La conversión a 4 bits utiliza la receta Strata-MLX de precisión mixta en lugar de una cuantización uniforme con mlx_lm.convert.

Es relevante porque demuestra el ecosistema creciente de fine-tunes comunitarios sobre modelos MoE grandes con cuantización optimizada para hardware de consumo Apple, y porque publica resultados de evaluación propios (IFEval, MATH-500, GSM8K, GPQA Diamond, MMLU-Pro) que permiten valorar el impacto del fine-tune y de la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), cuantizado en MLX |
| Parámetros totales | 26B (según nomenclatura del modelo base; no verificado en esta ficha) |
| Parámetros activos | ~4B (según nomenclatura A4B; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit (receta Strata-MLX de precisión mixta) |
| Idiomas soportados | Inglés (en), chino (zh), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors) |
| Librería | mlx |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 17,2 GB |
| Modelo base | google/gemma-4-26B-A4B-it |
| Descargas | 424 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Gemma 4 (26B totales, ~4B activos) y añade un fine-tune del autor sobre el checkpoint instruct del modelo base. El fine-tune se denomina "Abliterated-Unslop-v2" y combina dos líneas de trabajo del proyecto Tenet: la técnica Lancet, descrita como un "surgical de-refusal" que reduce rechazos, y Unslop, orientada a eliminar respuestas genéricas o relleno. El autor referencia tres datasets propios en la model card: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere entrenamiento con datos de contraste, evaluación de estilo conversacional y refuerzo (RLVR) sobre tareas SQL/incidentes.

La conversión a MLX 4-bit emplea la receta Strata-MLX de precisión mixta, que asigna bits de forma no uniforme según la sensibilidad de las capas, en lugar de un mlx_lm.convert uniforme. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se usó RLHF o DPO. El modelo conserva la capacidad de visión del modelo base (pipeline image-text-to-text) y está etiquetado como conversacional y de generación de texto.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento matemático (resultados declarados en MATH-500 y GSM8K).
- Seguimiento de instrucciones (evaluado con IFEval).
- Capacidad multimodal de imagen a texto (pipeline image-text-to-text, herencia de Gemma 4).
- Soporte multilingüe limitado a inglés, chino y ruso.
- Fine-tune orientado a reducir rechazos (de-refusal) y respuestas genéricas (unslop).
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo agente multi-paso.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Asistente conversacional local en Mac: el modelo está cuantizado en MLX 4-bit y se ejecuta nativamente en Apple Silicon con mlx-lm, lo que permite desplegar un asistente privado sin conexión a la nube en equipos con memoria unificada suficiente.
- Generación de texto con instrucciones estrictas: los resultados de IFEval (87,98% prompt-level strict, 91,37% instruction-level strict) lo hacen adecuado para tareas donde el formato de salida debe cumplirse, como generación de informes estructurados o plantillas.
- Resolución de problemas matemáticos de nivel escolar y competición: MATH-500 al 87% de precisión permite usarlo como tutor o verificador de ejercicios, aunque GSM8K rinde peor (46,4%).
- Análisis de imágenes con descripción textual: al conservar el pipeline image-text-to-text, puede usarse para etiquetado de imágenes, extracción de texto en capturas o descripción de contenido visual en flujos locales.
- Prototipado de agentes conversacionales en investigación: el fine-tune de-refusal reduce rechazos en dominios sensibles, útil para estudiar comportamiento de modelos sin moderación excesiva en entornos controlados.
- Evaluación comparativa de cuantización: al ser una conversión Strata-MLX 4-bit de un fine-tune conocido, sirve para medir el impacto de la cuantización mixta frente a cuantizaciones uniformes en tareas de instrucción y matemáticas.
- Procesamiento multilingüe en inglés, chino y ruso: adecuado para tareas de traducción o resumen en esos tres idiomas, aunque sin garantías fuera de ellos.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals, ejecutados con vLLM; no verificados):

| Dataset | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,879852 |
| IFEval | Instruction-level Strict Accuracy | 0,913669 |
| MATH-500 | Accuracy | 0,87 |
| GSM8K | Strict Match | 0,432904 |
| GSM8K | Accuracy | 0,463988 |
| GSM8K | Flexible Extract | 0,463988 |
| GPQA Diamond | Accuracy | 0,323232 |
| GPQA Diamond | Zero-shot Accuracy | 0,323232 |
| MMLU-Pro | Accuracy | 0,246032 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni verificaciones independientes de estas cifras.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 17,2 GB en pesos 4-bit; se necesita memoria unificada suficiente para cargar los pesos más el contexto y el estado de inferencia (orientativamente 20-24 GB en Apple Silicon, estimación no confirmada por el autor).
- Hardware objetivo: Apple Silicon (series M con memoria unificada amplia); el modelo está etiquetado como apple-silicon y mlx.
- No está pensado para GPU NVIDIA en su formato actual; requeriría conversión a otro formato (GGUF, safetensors estándar) para vLLM, llama.cpp o TGI.
- Despliegue: mlx, mlx-lm, mlx-vlm y LM Studio (etiqueta lmstudio).
- Latencia y throughput: no disponibles en la información proporcionada.
- No cabe en GPU de consumo con 8-16 GB de VRAM en su formato MLX; en Mac con 24 GB o más es viable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit | 26B totales / ~4B activos | No disponible | Apache-2.0 | MLX 4-bit | Fine-tune de-refusal/unslop sobre Gemma 4 |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | No disponible | Apache-2.0 | Safetensors | Modelo base oficial de Google |
| Tenet-26B-A4B-Gemma4-Unslop-v2 | 26B totales / ~4B activos | No disponible | Apache-2.0 | Safetensors | Fine-tune original sin cuantizar en MLX |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF | 14B totales / ~4B activos | No disponible | Apache-2.0 | GGUF | Alternativa más pequeña del mismo autor |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados; deben tomarse con cautela.
- El fine-tune de-refusal ("Abliterated") puede aumentar la probabilidad de respuestas a solicitudes sensibles o inapropiadas; requiere moderación adicional en producción.
- Rendimiento bajo en MMLU-Pro (24,6%) y GPQA Diamond (32,3%), lo que limita su uso en tareas de conocimiento avanzado o científico.
- GSM8K con 46,4% de precisión indica debilidad en aritmética de varios pasos pese al buen resultado en MATH-500.
- Soporte multilingüe limitado a inglés, chino y ruso; no se garantiza calidad en castellano.
- La cuantización 4-bit introduce pérdida de precisión frente al modelo base; no se documenta la degradación exacta.
- Formato MLX restringe el despliegue a Apple Silicon; no es directamente usable en GPU NVIDIA sin conversión.
- No se documenta longitud de contexto ni soporte de tool calling, lo que limita su uso en pipelines de agentes.
- El repositorio tiene pocas descargas (424) y cero likes; es un proyecto comunitario sin validación externa amplia.
- La licencia Apache-2.0 permite uso comercial, pero el autor ofrece además un "AppSec Pro Pack" de pago, lo que sugiere que parte del ecosistema Tenet puede tener condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Fine-tune original: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
