# MedMLX/lesiondiffusion-mlx

## Resumen

LesionDiffusion MLX es un paquete de inferencia en formato MLX (Apple Silicon) que reempaqueta los pesos del modelo LesionDiffusion, desarrollado originalmente por Wenhui Lei y coautores (Shanghai Jiao Tong University) y publicado en MICCAI 2025. El modelo resuelve la síntesis condicionada de lesiones en tomografías computarizadas (CT): a partir de una imagen CT y una máscara binaria de órgano alineada, genera una CT sintética con una lesión y su máscara correspondiente. La tarea es image-to-image y está orientada a investigación y educación, no a uso clínico validado.

El repositorio de MedMLX no entrena un modelo nuevo, sino que adapta los pesos liberados por los autores originales para ejecutarse de forma nativa en Apple Silicon mediante Metal y Python 3.13. El pipeline combina componentes LMNet, LINet y VQ (cuantización vectorial) para la generación de lesiones controlada por texto. El total de parámetros en los metadatos del Hub es de 416.464.259 y el tamaño del repositorio es de 1,7 GB.

Su relevancia actual radica en que permite ejecutar generación sintética de imágenes médicas en dispositivos locales con chip de Apple, sin depender de GPUs de datacenter, lo que facilita la investigación en aumento de datos y simulación de patologías en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; pipeline de difusión con componentes LMNet, LINet y VQ |
| Parametros totales | 416.464.259 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; pesos en safetensors para MLX |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), tokenizer.json y conversion.json |

## Arquitectura y entrenamiento

La model card indica que el modelo se basa en un esquema de difusión para síntesis de lesiones controlada por texto, con componentes denominados LMNet, LINet y VQ. La arquitectura exacta (número de bloques, tipo de backbone, detalles del VQ) no se detalla en la información proporcionada. El entrenamiento original corresponde a los autores de LesionDiffusion (Lei et al., MICCAI 2025); no se dispone de datos sobre número de tokens, composición del dataset ni si se emplearon técnicas de RLHF o DPO, que en cualquier caso no aplican a un modelo de imagen.

La innovación destacable es el control por texto de la síntesis de lesiones (tipo de lesión, órgano, tamaño y ubicación), lo que permite generar lesiones coherentes dentro del parénquima de órganos como hígado, riñón, pulmón y vejiga. El paquete MLX añade la conversión de pesos a MLX y la ejecución en Metal para Apple Silicon, con opciones como `inference_mode="conditioned"`, `diffusion_steps` y `seed` para reproducibilidad.

## Capacidades

- Generación de imágenes CT sintéticas con lesiones a partir de una CT de entrada y una máscara binaria de órgano alineada.
- Control por texto de la lesión: órgano objetivo, tipo de lesión, tamaño en milímetros (`bbox_size_mm`) y ubicación (`placement`, por ejemplo `inside_parenchyma`).
- Generación conjunta de la máscara de lesión sintética además de la imagen.
- Soporte de modo de inferencia condicionado (`inference_mode="conditioned"`) y control de pasos de difusión (`diffusion_steps`) y semilla (`seed`).
- Ejecución nativa en Apple Silicon con Metal, mediante librería MLX y Python 3.13.
- Integración con CLI y servidor MCP de MedMLX para flujos automatizados.
- No dispone de capacidades de texto, código, matemáticas, visión general ni tool calling; es un modelo especializado de imagen médica.

## Casos de uso

- Aumento de datos para entrenamiento de modelos de segmentación: generar CT con lesiones sintéticas y sus máscaras para ampliar datasets escasos en patologías poco frecuentes, manteniendo coherencia anatómica gracias a la máscara de órgano de entrada.
- Simulación de escenarios para investigación en detección de tumores: crear lesiones de tamaño y ubicación controlados (`bbox_size_mm`, `placement`) para evaluar la sensibilidad de algoritmos de detección ante distintas presentaciones.
- Validación de pipelines de preprocesado médico: usar las salidas sintéticas como casos de prueba reproducibles (con `seed` fija) para verificar que el pipeline de carga, registro y segmentación funciona correctamente.
- Docencia y formación en radiología: generar ejemplos ilustrativos de lesiones en hígado, riñón, pulmón o vejiga para material educativo, con la advertencia de que la salida no es ground truth.
- Prototipado de herramientas de imagen médica en portátiles Apple: desarrollar y depurar aplicaciones de imagen médica en un Mac con chip Apple Silicon sin acceso a GPU de datacenter, gracias a la ejecución nativa en MLX.
- Automatización de experimentos vía MCP: integrar el modelo en un servidor MCP de MedMLX para lanzar generaciones por lotes desde un agente o script en flujos de investigación reproducibles.
- Evaluación de robustez de modelos de análisis: alimentar modelos de segmentación o clasificación con imágenes sintéticas para medir su comportamiento ante variaciones controladas de lesión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: el modelo tiene 416.464.259 parámetros y el repositorio ocupa 1,7 GB en safetensors; la memoria necesaria en inferencia depende del tamaño de volumen CT y de los pasos de difusión, no disponible con cifras exactas.
- GPU recomendadas: el paquete está diseñado específicamente para Apple Silicon con Metal; no se indica soporte para GPUs NVIDIA (A100, H100, RTX 4090) en esta versión MLX.
- Cabe en equipos consumer Apple: sí, en Mac con chip de la serie M (memoria unificada); no se especifica el mínimo de RAM.
- Opciones de despliegue: librería MLX, paquete `lesiondiffusion-mlx>=0.5.0`, CLI de MedMLX (`medmlx run lesiondiffusion ...`) y servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen de `diffusion_steps` (el ejemplo usa 200) y del hardware Apple Silicon concreto.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas publicadas en la información proporcionada. Como referencia cualitativa de la categoría (síntesis de imágenes médicas), se pueden citar modelos de difusión médica como MedDiffusion o modelos de aumento de datos basados en GAN, pero no hay cifras comparables en la información disponible para establecer una tabla rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LesionDiffusion MLX | 416.464.259 | No aplica | No disponible | MIT | Hugging Face (MedMLX) |
| Alternativas de síntesis médica | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La salida sintética no es ground truth; no debe usarse como verdad de referencia en validación clínica.
- No está validado para uso clínico; la model card lo restringe a investigación y educación.
- Requiere una CT y una máscara binaria de órgano alineadas en rejilla RAS de 1 mm; entradas mal alineadas o con otra resolución pueden degradar la calidad.
- Solo soporta inglés como idioma declarado y está orientado a un conjunto limitado de órganos (hígado, riñón, pulmón, vejiga) y tipos de lesión según los ejemplos de la model card.
- Dependencia de Apple Silicon y Metal: no es ejecutable en GPUs NVIDIA con este paquete MLX.
- Riesgo de artefactos o lesiones poco realistas en volúmenes fuera de la distribución de entrenamiento; no se documentan métricas de fidelidad en la información disponible.
- La licencia MIT de los pesos corresponde a los autores originales; conviene revisar el archivo NOTICE del repositorio para condiciones adicionales.
- El repositorio es un reempaquetado de terceros (MedMLX); la responsabilidad científica y la cita corresponden al trabajo original de Lei et al.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/lesiondiffusion-mlx
- Pagina del modelo en MedMLX: https://medmlx.org/models/lesiondiffusion-mlx/
- GitHub del paquete MLX: https://github.com/MedMLX/lesiondiffusion-mlx
- Documentacion de ejecucion: https://github.com/MedMLX/lesiondiffusion-mlx/blob/main/README.md#run
- Repositorio original: https://github.com/HengruiTianSJTU/LesionDiffusion
- Paper original (arXiv): https://arxiv.org/abs/2503.00741
- Paper original (DOI MICCAI): https://doi.org/10.1007/978-3-032-04971-1_31
- Pesos originales: https://drive.google.com/drive/folders/1n6_eAWhsHBFBYtDxPtp_FXp_tNHhOCHi
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- CLI y servidor MCP de MedMLX: https://github.com/MedMLX/medmlx
- Archivo de avisos legales: https://huggingface.co/MedMLX/lesiondiffusion-mlx/blob/main/NOTICE
