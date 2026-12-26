# MedMLX/lesiondiffusion-mlx

## Resumen

LesionDiffusion es un modelo generativo de difusión para síntesis de lesiones en imágenes de tomografía computarizada (CT). Desarrollado originalmente por Wenhui Lei y coautores (Shanghai Jiao Tong University), esta versión `MedMLX/lesiondiffusion-mlx` es un repackaging de los pesos oficiales para su ejecución nativa con MLX en Apple Silicon. Recibe como entrada un volumen CT y una máscara binaria alineada de un órgano (hígado, riñón, pulmón o vejiga) y produce un CT sintético con la lesión insertada junto con su máscara correspondiente.

El modelo pertenece a la familia de modelos de difusión condicionada por texto y por máscara, con componentes auxiliares LMNet, LINet y VQ que controlan órgano, tamaño, localización y fenotipo de la lesión. El repositorio contiene aproximadamente 416 millones de parámetros en pesos safetensors (1,7 GB de tamaño total). Su relevancia radica en que habilita la generación de datos sintéticos etiquetados para entrenamiento y aumento de datasets médicos, un cuello de botella habitual en imagen médica por la escasez de anotaciones expertas.

Esta ficha se centra en la versión MLX, destinada a investigación y educación sobre hardware Apple, no validada para uso clínico y orientada exclusivamente a imágenes en inglés y formato NIfTI en rejilla RAS de 1 mm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (image-to-image) con componentes LMNet, LINet y VQ para condicionamiento |
| Parametros totales | 416.464.259 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (pesos safetensors de precisión completa) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

LesionDiffusion se formula como un modelo de difusión para síntesis de imágenes condicionada por texto y por una máscara binaria de órgano. El pipeline combina tres componentes liberados por los autores originales: LMNet, LINet y VQ. En la versión MLX, el repositorio reempaqueta los pesos originales sin cambios en la arquitectura ni en el entrenamiento, únicamente adaptando la inferencia a MLX y Metal para ejecución en Apple Silicon. El modelo condiciona la generación en el órgano objetivo, el tipo de lesión y restricciones de tamaño y localización (por ejemplo, `placement=inside_parenchyma` con `bbox_size_mm`), e incorpora pasos de difusión ajustables (por ejemplo, `diffusion_steps=200`) y una semilla para reproducibilidad.

Los detalles finos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no se especifican en la model card disponible; el entrenamiento original está documentado en el paper de los autores (arXiv:2503.00741, MICCAI 2025). Las innovaciones destacables son el control textual y estructural de la lesión, la capacidad de sintetizar lesiones plausibles en distintos órganos y la entrega conjunta de CT sintético y máscara de lesión para uso en pipelines de aumento de datos.

## Capacidades

- Generación de imágenes médicas: síntesis de lesiones realistas sobre CT de entrada (hígado, riñón, pulmón, vejiga).
- Control de atributos: parámetros de órgano, tipo de lesión, tamaño en milímetros, localización y fenotipo.
- Salida doble: CT sintético y máscara binaria de la lesión generada.
- Ejecución nativa en Apple Silicon con MLX y Metal, sin dependencias CUDA.
- Integración con la CLI y el servidor MCP de MedMLX para flujos por línea de comandos y agentes.
- Reproducibilidad mediante semilla y número de pasos de difusión configurables.
- Entrada en formato NIfTI en rejilla RAS de 1 mm con máscara de órgano alineada.

## Casos de uso

- Aumento de datos para entrenamiento de segmentadores: generar pares CT-lesión sintéticos etiquetados para equilibrar clases raras y mejorar la generalización de modelos de segmentación de tumores en hígado o pulmón.
- Validación de pipelines de detección: insertar lesiones controladas en tamaño y posición para comprobar si un detector las localiza dentro de márgenes esperados.
- Benchmarking reproducible de algoritmos de imagen médica: emplear la semilla y el número de pasos como variables fijas para comparar métodos sobre datos sintéticos comunes.
- Investigación en aprendizaje con datos sintéticos: estudiar el impacto de la proporción de datos sintéticos frente a datos reales en el rendimiento de modelos de imagen.
- Educación y formación radiológica: generar ejemplos controlados de lesiones en distintos órganos para ilustrar patrones sin exponer datos de pacientes.
- Prototipado en portátiles Apple Silicon: desarrollar y depurar pipelines de imagen médica en MLX/Metal sin depender de GPUs NVIDIA en la nube.
- Evaluación de robustez ante variaciones de tamaño y localización: barrer `bbox_size_mm` y `placement` para cuantificar la sensibilidad de un sistema aguas abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio de pesos de 1,7 GB con 416 millones de parámetros: la inferencia requiere una GPU Apple Silicon con memoria unificada suficiente para cargar el checkpoint y procesar el volumen CT; el tamaño exacto del volumen determina el pico de memoria.
- Diseñado y optimizado para Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) mediante MLX y Metal. No está orientado a GPUs NVIDIA ni AMD.
- No cabe en GPUs consumer convencionales de NVIDIA sin portar los pesos fuera de MLX; la model card no documenta ejecución CUDA.
- Opciones de despliegue: librería `lesiondiffusion-mlx` (Python 3.13), CLI y servidor MCP de MedMLX. No se listan servidores de inferencia tipo vLLM, TGI o llama.cpp, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tiempo depende del número de pasos de difusión (`diffusion_steps`) y del tamaño del volumen.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LesionDiffusion (MLX) | Difusión para síntesis de lesiones en CT | 416 M | CT + máscara en rejilla RAS 1 mm | MIT | Adobe repo HF y original en GitHub |
| LesionDiffusion (original) | Difusión para síntesis de lesiones en CT | 416 M (citados en origen) | CT + máscara | MIT (pesos originales) | GitHub HengruiTianSJTU y pesos en Drive |
| Otros modelos de síntesis de lesiones en CT | Difusión / GAN para imagen médica | No disponible | No disponible | No disponible | No disponible |

Como referencia, la versión MLX reempaqueta los mismos pesos que la versión original de los autores; la diferencia práctica es el runtime (MLX/Metal frente al stack original). No se dispone en la información proporcionada de datos comparativos con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigación y educación: la model card indica explícitamente "not validated for clinical use".
- La salida sintética no es ground truth: no debe utilizarse como verdad de referencia en diagnosis ni en validación clínica sin revisión experta.
- Sesgos conocidos: no documentados en la información proporcionada; el modelo se entrenó en un conjunto no descrito en la model card y puede reflejar sesgos de los datos de origen.
- Riesgo de alucinación: en modelos de difusión médicos existe el riesgo de generar lesiones no plausibles o artefactos; se recomienda inspección radiológica de las muestras.
- Idioma y formato: la model card especifica inglés y entrada NIfTI en rejilla RAS de 1 mm; no se documentan otros idiomas ni otras rejillas.
- Hardware: no es ejecutable en GPUs NVIDIA con el runtime MLX; requiere Apple Silicon.
- Licencia MIT para los pesos, heredada de los autores originales; se recomienda revisar el aviso (`NOTICE`) del repositorio antes de usos derivados.
- La inferencia descarga los pesos desde el Hub con una revisión fijada; conviene fijar la revisión para reproducibilidad (`--revision eba4d1e0700c83e21f83e0bdd143d709e53b50bd`).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MedMLX/lesiondiffusion-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/lesiondiffusion-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub del port MLX: https://github.com/MedMLX/lesiondiffusion-mlx
- Repositorio GitHub original: https://github.com/HengruiTianSJTU/LesionDiffusion
- Paper original (arXiv): https://arxiv.org/abs/2503.00741
- Paper original (DOI MICCAI 2025): https://doi.org/10.1007/978-3-032-04971-1_31
- Pesos originales: https://drive.google.com/drive/folders/1n6_eAWhsHBFBYtDxPtp_FXp_tNHhOCHi
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Notices: https://huggingface.co/MedMLX/lesiondiffusion-mlx/blob/main/NOTICE
- Paquete PyPI: https://pypi.org/project/lesiondiffusion-mlx/
