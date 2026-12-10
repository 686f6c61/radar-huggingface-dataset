# MedMLX/mlx-generate-ctmr

## Resumen

mlx-generate-ctmr es un conjunto de pesos en formato nativo MLX para Apple Silicon que repaqueta los modelos NV-Generate (MAISI) de NVIDIA, orientados a la generación incondicional de imágenes médicas volumétricas en 3D. El repositorio incluye cuatro configuraciones: CT (con VAE de imagen, UNet y ControlNet, además de la base de datos de tamaños anatómicos y el mapeo de etiquetas para CT pareado), máscaras CT aprendidas (VAE y UNet de máscara), MR general (VAE y UNet de imagen) y MR-Brain (VAE y UNet de imagen). No se trata de un modelo de lenguaje: es un modelo generativo de imágenes médicas.

El trabajo original corresponde a Can Zhao, Pengfei Guo y coautores de NVIDIA, descrito en los artículos MAISI (arXiv:2409.11169) y MAISI-v2 (arXiv:2508.05772). MedMLX se limita a convertir los pesos publicados por NVIDIA a safetensors para el framework MLX, sin reentrenamiento, con el objetivo de permitir la inferencia en hardware de Apple (chips de la serie M). El repositorio ocupa 3,5 GB y la librería declarada es mlx.

La relevancia actual reside en la posibilidad de ejecutar síntesis de imágenes médicas 3D de alta resolución en un portátil o estación de trabajo con Apple Silicon, sin depender de GPU NVIDIA ni de infraestructura en la nube. El modelo está etiquetado como de investigación y no validado para uso clínico; la salida sintética no constituye verdad de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo de difusion (VAE + UNet, con ControlNet en CT); familia MAISI de NVIDIA |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (generacion de imagenes 3D, no texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en MLX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (metadatos del repositorio) |
| Licencia | nvidia-mixed-model-terms (ver seccion de limitaciones) |
| Formato de pesos | safetensors (nativo MLX) |
| Tamano del repositorio | 3,5 GB |
| Modalidades | CT, mascaras CT pareadas, MR general, MR-Brain |
| Framework | MLX (Apple Silicon) |
| Modelos base | nvidia/NV-Generate-CT, nvidia/NV-Generate-MR, nvidia/NV-Generate-MR-Brain |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MAISI (Medical AI for Synthetic Imaging), un pipeline de difusion para síntesis de imágenes médicas volumétricas en 3D de alta resolución. Cada configuración combina un VAE de imagen que comprime el volumen y un UNet que actúa como denoiser en el espacio latente; la configuración CT añade además un ControlNet para generación condicionada por etiquetas anatómicas y una base de datos de tamaños anatómicos (`all_anatomy_size_conditions.json`) que permite controlar las dimensiones de las estructuras generadas. La configuración de máscaras CT pareadas emplea un VAE y un UNet específicos de máscara, junto con el mapeo de etiquetas `label_dict_124_to_132.json` procedente de NV-Generate-CTMR.

MAISI-v2 introduce mejoras sobre la versión original, entre ellas el uso de rectified flow y una pérdida contrastiva específica por región, según el artículo arXiv:2508.05772. Los detalles concretos de composición del dataset de entrenamiento, número de muestras y proceso de ajuste no se recogen en la información disponible. MedMLX no reentrena ni modifica los pesos: solo realiza la conversión de formato a safetensors para MLX. Las configuraciones de MR requieren un fichero `conversion.json` junto a `model.safetensors`.

## Capacidades

- Generación incondicional de volúmenes CT 3D sintéticos de alta resolución.
- Generación de volúmenes MR generales y de MR cerebral (MR-Brain).
- Generación de máscaras CT pareadas aprendidas, lo que permite obtener pares imagen-máscara sintéticos.
- Control condicionado de anatomía en CT mediante ControlNet, el mapeo de etiquetas y la base de datos de tamaños anatómicos.
- Ejecución nativa en Apple Silicon mediante MLX, sin dependencia de CUDA.
- Integración con la CLI y el servidor MCP de MedMLX (`medmlx run ...`) y con el paquete independiente `mlx-generate-ctmr`.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente ni procesamiento de lenguaje natural; no es un modelo de texto.

## Casos de uso

- Aumento de datos para investigación en imagen médica: generar volúmenes CT o MR sintéticos para ampliar conjuntos de entrenamiento en estudios de segmentación o detección, aprovechando que el modelo produce volúmenes 3D completos con estructura anatómica plausible.
- Desarrollo y prueba de pipelines de procesamiento de imagen médica: usar salidas sintéticas con máscaras pareadas para validar etapas de preprocesado, registro o segmentación sin exponer datos de pacientes.
- Docencia y formación: crear ejemplos sintéticos de anatomía CT y MR para ilustrar conceptos de imagenología en entornos educativos, dado el uso declarado de investigación y educación.
- Prototipado en estaciones de trabajo Apple: investigadores con Mac con chip de la serie M pueden ejecutar el pipeline localmente para iterar sobre configuraciones de generación sin acceso a clústeres con GPU NVIDIA.
- Estudios de privacidad y datos sintéticos: evaluar hasta qué punto las imágenes sintéticas preservan o no características identificables, comparando con volúmenes reales en un entorno controlado.
- Investigación en generación condicionada por anatomía: emplear la configuración CT con ControlNet y la base de datos de tamaños anatómicos para estudiar el control de dimensiones de órganos en la síntesis.
- Integración en flujos MCP: conectar el servidor MCP de MedMLX a asistentes que orquesten la generación de volúmenes como paso de un pipeline de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (chips de la serie M) mediante MLX; no se documenta soporte CUDA en este repositorio.
- VRAM/unified memory estimada: no disponible de forma explícita; el repositorio completo ocupa 3,5 GB, pero la memoria necesaria en inferencia depende de la resolución del volumen y de la configuración (CT con ControlNet es la más pesada).
- GPU recomendadas: no aplica en el sentido habitual; el entorno previsto son chips Apple M. Para la versión original de NVIDIA se requerirían GPU NVIDIA, pero este repositorio no las soporta.
- Cabe en consumer: sí, en equipos Apple Silicon con memoria unificada suficiente; el umbral concreto no está documentado.
- Opciones de despliegue: paquete `mlx-generate-ctmr` (>=0.8.1), CLI `medmlx` con extra `[generate,mcp]`, servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Desarrollador | Modalidad | Framework | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlx-generate-ctmr | MedMLX (pesos de NVIDIA) | CT, MR, MR-Brain, mascaras CT | MLX (Apple Silicon) | nvidia-mixed-model-terms | Hugging Face, 16 descargas |
| NV-Generate-CT | NVIDIA | CT y mascaras CT pareadas | PyTorch/CUDA | Open Model License / Community Model License (segun metadatos) | Hugging Face |
| NV-Generate-MR-Brain | NVIDIA | MR cerebral | PyTorch/CUDA | NVIDIA OneWay Non-Commercial (segun la model card de MedMLX) | Hugging Face |
| NV-Generate-MR | NVIDIA | MR general | PyTorch/CUDA | NVIDIA OneWay Non-Commercial | Hugging Face |

La comparativa se limita a los modelos upstream, ya que no se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada. La diferencia principal es el framework de ejecución: MedMLX ofrece los mismos pesos en MLX para Apple Silicon, mientras que NVIDIA los distribuye para su stack habitual.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente que es para investigación y educación, y que la salida sintética no es verdad de referencia.
- Licencia compleja y mixta: MR general está bajo NVIDIA OneWay Non-Commercial License (solo investigación no comercial). Para CT, máscaras pareadas y MR-Brain, los metadatos de NVIDIA apuntan a Open Model License mientras que el enlace de términos apunta a Community Model License; hasta que NVIDIA lo aclare, deben cumplirse ambas. La Community Model License restringe algunos usos de las salidas para desarrollar otros modelos de IA y condiciona el uso en producción.
- MR-Brain reutiliza el VAE de CT, lo que hay que tener en cuenta al interpretar la licencia aplicable.
- Idiomas: los metadatos solo declaran inglés; no aplica a generación de texto.
- Sesgos y alucinación: no se documentan sesgos específicos, pero al ser un modelo generativo de imágenes médicas existe riesgo de producir anatomía sintética no plausible o artefactos; no se han publicado evaluaciones en la información disponible.
- Limitaciones de contexto: al ser un modelo de imagen 3D, la resolución y el tamaño de volumen soportados dependen de la configuración y no se detallan.
- Dependencia de Apple Silicon: no puede ejecutarse en GPU NVIDIA con este repositorio; requiere MLX.
- Requiere ficheros auxiliares para MR (`conversion.json`) y para CT (`label_dict_124_to_132.json`, `all_anatomy_size_conditions.json`), que deben descargarse y colocarse correctamente.
- Repositorio con pocas descargas (16) y sin likes: ecosistema joven, menor validación comunitaria.
- Las fechas de creación y actualización del repositorio (2026) y la referencia a medRxiv 2026 deben tratarse con cautela; verificar la vigencia de los enlaces antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/mlx-generate-ctmr
- Pagina del modelo: https://medmlx.org/models/mlx-generate-ctmr/
- GitHub de MedMLX mlx-generate-ctmr: https://github.com/MedMLX/mlx-generate-ctmr
- GitHub de MedMLX (CLI y MCP): https://github.com/MedMLX/medmlx
- Repositorio original de NVIDIA: https://github.com/NVIDIA-Medtech/NV-Generate-CTMR
- Paper MAISI-v2: https://arxiv.org/abs/2508.05772
- Paper MAISI: https://arxiv.org/abs/2409.11169
- Paper MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Pesos NV-Generate-CT: https://huggingface.co/nvidia/NV-Generate-CT
- Pesos NV-Generate-MR-Brain: https://huggingface.co/nvidia/NV-Generate-MR-Brain
- Ficheros del repositorio: https://huggingface.co/MedMLX/mlx-generate-ctmr/tree/main
