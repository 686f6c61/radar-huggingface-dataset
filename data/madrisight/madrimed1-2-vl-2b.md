# madrisight/madrimed1.2-VL-2B

## Resumen
MadriMed 1.2 VL-2B es un modelo de visión-lenguaje multimodal compacto (2B parámetros) especializado en dominio médico, desarrollado por madrisight. Deriva de Qwen/Qwen3-VL-2B-Thinking mediante ajuste supervisado (SFT) y refuerzo con GRPO, y cubre comprensión de imágenes médicas (radiología, patología, TC, RM, mamografía, rayos X) junto con razonamiento clínico estructurado.

El modelo está orientado a preguntas de tipo test clínico (estilo USMLE) y a tareas de visual question answering médico como VQA-RAD, SLAKE, MedXpertQA, MedMCQA y PathVQA. Su relevancia actual radica en ofrecer un modelo pequeño ejecutable en hardware modesto (el autor documenta Apple Silicon con MPS) con razonamiento paso a paso y una reducción explícita de alucinaciones y repeticiones respecto a su versión anterior (madriMed-VL-2B). Los pesos suman aproximadamente 2.438.696.960 parámetros y el repositorio ocupa 9,8 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-VL ( visión-lenguaje multimodal), tipo transformer |
| Parámetros totales | 2.438.696.960 (~2,4B) |
| Parámetros activos | no disponible (no es MoE según la información provided) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; el ejemplo usa torch.float32, pero el formato safetensors permite cuantización posterior |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-VL-2B-Thinking |
| Pipeline | image-text-to-text |
| Librerías | transformers (clase Qwen3VLForConditionalGeneration) |
| Descargas / likes | 58 descargas, 2 likes (a 2026-12-26) |
| Fecha de creación / actualización | 2026-10-01 / 2026-12-26 |

## Arquitectura y entrenamiento
El modelo se construye sobre Qwen3-VL-2B-Thinking, una arquitectura de modelo de lenguaje de gran escala con capacidad de visión integrada, e incorpora el modo de razonamiento de la familia Qwen3-VL (etiquetas think). Se trata de un fine-tuning completo del modelo base hacia el dominio médico y clínico.

El entrenamiento combina SFT y RL con GRPO. La model card indica que se aplicaron penalizaciones de integridad de razonamiento y puntuaciones graduadas de corrección para reforzar el formato estructurado y reducir la tendencia sesgada hacia respuestas positivas y las repeticiones. No se especifican el número de tokens de entrenamiento ni la composición del dataset. Los tags mencionan datasets de evaluación como VQA-RAD, SLAKE, MedXpertQA, MedMCQA y Path-VQA, pero no se detalla si se usaron en entrenamiento o solo en evaluación.

## Capacidades
- Generación de texto en inglés con razonamiento clínico paso a paso.
- Comprensión de imágenes médicas: radiología, patología, TC, RM, mamografía, rayos X y histopatología.
- Preguntas de tipo test médico (VQA y MCQ) con eliminación razonada de opciones.
- formato de salida estructurado en cinco apartados: hallazgos clínicos, diagnóstico diferencial, eliminación de opciones, conclusión y opción final.
- Entrada multi-imagen (ejemplo con dos imágenes de mamografía).
- Modo de razonamiento heredado de Qwen3-VL-Thinking (etiquetas think).
- Conversación multiturno mediante plantilla de chat de transformers.
- Capacidad de generar respuesta determinista con decodificación greedy (do_sample=False).
- No se documentan soporte de tool calling, agentes, audio ni capacidades multilingües más allá del inglés.

## Casos de uso
- Apoyo a la docencia médica y preparación de exámenes tipo USMLE: el modelo genera razonamiento estructurado en cinco pasos a partir de una imagen y opciones de respuesta, lo que permite usarlo como tutor interactivo para estudiantes.
- VQA médico en radiología: dado un estudio de rayos X o mamografía con una pregunta clínica, el modelo puede enumerar hallazgos, plantear diagnósticos diferenciales y elegir la respuesta correcta, útil para sistemas de triaje o revisión de segunda opinión.
- Análisis de patología e histopatología: con imágenes de biopsia, el modelo puede sugerir diagnósticos diferenciales y justificar la elección, aplicable en plataformas de educación o precribado asistido.
- Evaluación de modelos médicos por parte de investigadores: por su pequeño tamaño y licencia Apache 2.0, sirve como línea base reproducible para medir rendimiento en VQA-RAD, SLAKE o MedMCQA en entornos con recursos limitados.
- Asistente de anotación asistida en proyectos de investigación: el modelo puede generar hipótesis diagnósticas y texto estructurado que luego revisa un especialista, acelerando la creación de datasets con supervisión humana.
- Despliegue en dispositivos modestos (Apple Silicon con MPS): su tamaño de ~2,4B permite ejecutar inferencia local en un portátil con memoria unificada, adecuado para prototipos clínicos sin conexión.
- Generación de explicaciones clínicas educativas: a partir de dos o más imágenes de un mismo caso, el modelo puede redactar un razonamiento coherente con formato estable para blogs o materiales formativos.

## Benchmarks y rendimiento
La model card menciona una tabla de comparación de rendimiento (imagen "Medical Comparison Chart") y afirma mejoras en VQA-RAD y en la mayoría de los benchmarks respecto a la versión anterior, pero no se incluyen valores numéricos legibles en la información disponible. Por tanto:

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada en float32: ~9,8 GB de pesos (2,4B × 4 bytes) más memoria de activaciones y caché, del orden de 11-12 GB en inferencia.
- En bfloat16/float16: ~5 GB de pesos, aproximadamente 6-7 GB de VRAM total.
- En cuantización 4 bits (estimación orientativa, no documentada por el autor): ~1,5-2 GB de pesos.
- GPU recomendadas: el ejemplo oficial usa MPS para Apple Silicon; en CUDA, una RTX 3090/4090 (24 GB) ejecuta el modelo en float32 o bfloat16 sin problemas. GPUs consumer con 8 GB pueden ejecutarlo en bfloat16 o cuantizado.
- Opciones de despliegue: transformers con Qwen3VLForConditionalGeneration; el tag endpoints_compatible indica compatibilidad con endpoints del Hub. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MadriMed 1.2 VL-2B | ~2,4B | no disponible | Apache 2.0 | Hugging Face | Especializado en medicina, base Qwen3-VL-2B-Thinking, SFT + GRPO |
| Qwen/Qwen3-VL-2B-Thinking | ~2B | no disponible | no disponible en la información | Hugging Face | Modelo base, generalista |
| madriMed-VL-2B (v1) | ~2B | no disponible | no disponible en la información | Hugging Face | Versión anterior, con más alucinaciones según la card |

No se dispone de datos numéricos comparativos de benchmarks en la información proporcionada.

## Limitaciones y advertencias
- Dispone únicamente de inglés (en); el uso en castellano no está soportado explícitamente.
- No es un dispositivo médico: la model card no incluye advertencias de uso clínico real ni de validación regulatoria; no debe usarse para diagnóstico sin supervisión profesional.
- Riesgo de alucinación: aunque el autor afirma una reducción drástica de alucinaciones y contradicciones, siguen siendo posibles en contenido clínico y ante imágenes fuera de distribución.
- La versión anterior mostraba tendencia al sesgo positivo y a repeticiones; conviene supervisar la salida y fijar decodificación determinista.
- La información de benchmarks es incompleta; no se han podido verificar numéricamente las afirmaciones de rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero sin garantías ni responsabilidad del autor.
- La longitud de contexto y los formatos de cuantización no están documentados, lo que dificulta planificar integraciones en producción.
- El repo ocupa 9,8 GB, por lo que el almacenamiento local y la descarga pueden ser un factor a considerar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/madrisight/madrimed1.2-VL-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Thinking
- Versión anterior: https://huggingface.co/madrisight/madriMed-VL-2B
- Imagen de rendimiento (en la model card): https://huggingface.co/api/resolve-cache/models/madrisight/madrimed1.2-VL-2B/f5f0db50cb4c5170cb4828944d8f50bf61f72540/madrimed1.2-VL%20_performance.png
- Logo de MadriSight: https://raw.githubusercontent.com/krrish-v/all_huggingface/main/icon/madrisight_logo.png
- Imágenes de ejemplo: https://raw.githubusercontent.com/krrish-v/all_huggingface/main/input/MM-1-a.png y https://raw.githubusercontent.com/krrish-v/all_huggingface/main/input/MM-1-b.png
