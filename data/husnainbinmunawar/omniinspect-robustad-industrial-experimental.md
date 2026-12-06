# husnainbinmunawar/omniinspect-robustad-industrial-experimental

## Resumen

OmniInspect Student es un autoencoder de características multi-escala con eliminación de ruido, desarrollado por el usuario de Hugging Face husnainbinmunawar dentro de una línea de investigación sobre detección de anomalías industriales denominada RobustAD. El modelo no es un modelo de lenguaje ni un transformer generativo: es un detector de anomalías visuales entrenado exclusivamente con imágenes normales de PCB y metal de un subconjunto derivado y acotado del corpus AmazonScience RobustAD. Su objetivo es aprender la distribución de la normalidad y puntuar como anómalas las imágenes que se desvían de ella, sin utilizar etiquetas de anomalía durante el entrenamiento.

La relevancia del modelo es fundamentalmente metodológica y de reproducibilidad, no de rendimiento. Con 3.513.536 parámetros y un entrenamiento en CPU de 80 épocas sobre solo 250 imágenes normales, el autor publica una evaluación bloqueada sobre 200 imágenes de test con un AUROC de imagen de 0,5909, que mejora los dos baselines registrados (0,5565 del baseline de intensidad/cero y 0,4012 del autoencoder convolucional antiguo). El propio autor califica el resultado como evidencia de investigación acotada y no como certificación de seguridad ni como fiabilidad de inspección en producción, y el estado de la matriz científica del proyecto figura explícitamente como NEEDS_IMPROVEMENT.

Se trata, por tanto, de un artefacto experimental de pequeño tamaño, pensado para reproducir un protocolo concreto (manifiestos de entrenamiento y evaluación incluidos, semilla fija, hash de checkpoint verificado) y para servir de base comparativa frente a alternativas rechazadas o prometedoras dentro del mismo laboratorio de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Autoencoder denso de características multi-escala con eliminación de ruido (6784 → 256 → 64 → 256 → 6784) sobre vector de intensidad estandarizada, Sobel, paso alto gaussiano y pirámide |
| Parámetros totales | 3.513.536 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia; entrada de imagen redimensionada a 32×32) |
| Tipos de cuantización | No disponible (pesos en safetensors, sin variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La arquitectura es un autoencoder totalmente conectado que opera sobre un vector de características de 6784 dimensiones construido a partir de la imagen de entrada: intensidad estandarizada, filtro de Sobel, paso alto gaussiano y representación en pirámide. El cuello de botella comprime ese vector a 256, luego a 64 y lo reconstruye de vuelta a 256 y 6784 dimensiones. El entrenamiento es de tipo denoising: el modelo aprende a reconstruir la representación normal a partir de versiones perturbadas, de modo que un error de reconstrucción elevado en inferencia señala una desviación respecto a la normalidad aprendida. Las imágenes se redimensionan a 32×32, lo que fija una resolución de trabajo muy baja y condiciona la granularidad de la localización.

El entrenamiento se realizó desde inicialización aleatoria, con 80 épocas, semilla 20261126 y PyTorch sobre CPU, usando únicamente 250 imágenes normales de un subconjunto derivado y acotado de imágenes industriales reales de PCB y metal de AmazonScience RobustAD. Las etiquetas de anomalía se reservaron íntegramente para evaluación. El experimento está identificado como `omniinspect-student-industrial-1795683687` y el checkpoint tiene SHA-256 `436dda54c799541d7392662c38a748dcebefc73aa56d9055b993d5694429ae73`. No se documentan fases de RLHF, DPO ni ajuste con datos etiquetados de anomalía, lo cual es coherente con el paradigma de aprendizaje no supervisado de la normalidad. Los manifiestos de entrenamiento y evaluación se incluyen en el repositorio, y las imágenes fuente originales no se redistribuyen.

## Capacidades

- Detección de anomalías a nivel de imagen mediante puntuación de error de reconstrucción sobre características multi-escala.
- Localización aproximada de anomalías mediante un proxy de residual de características por píxel, explícitamente no equivalente a una segmentación a resolución completa.
- Aprendizaje no supervisado de la normalidad: no requiere ejemplos defectuosos durante el entrenamiento.
- Extracción de características de imagen basada en intensidad, bordes Sobel, paso alto gaussiano y pirámide.
- Inferencia en CPU con pesos ligeros (3,5 millones de parámetros).
- Ejecución interactiva en navegador a través del Space asociado, que acepta imágenes raster decodificables por el navegador y las redimensiona a 32×32.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente, multilingüismo, modo de pensamiento, visión general, audio ni etiquetas think.

## Casos de uso

- Investigación reproducible en detección de anomalías industriales: el modelo sirve como referencia mínima y verificable (semilla, hash de checkpoint y manifiestos incluidos) para comparar nuevas arquitecturas bajo el mismo protocolo bloqueado de 200 imágenes de test.
- Baseline educativo de autoencoders denoising: permite ilustrar en un curso o taller cómo se construye un vector de características multi-escala, cómo se entrena solo con datos normales y cómo se interpreta el error de reconstrucción como puntuación de anomalía, todo ello ejecutable en CPU.
- Prueba de concepto de inspección visual de PCB y metal en entornos con recursos muy limitados: al requerir solo CPU y 3,5 millones de parámetros, puede desplegarse en dispositivos edge para un primer cribado, siempre que se asuma su AUROC de 0,5909 y se valide con datos propios antes de cualquier uso real.
- Evaluación de pipelines de preprocesado de imagen: al depender de un extractor de características concreto (Sobel, paso alto, pirámide), el modelo permite medir experimentalmente cómo cambios en resolución, normalización o filtrado afectan a la separación entre normal y anómalo.
- Docencia y divulgación sobre límites de las métricas: el contraste entre el AUROC de imagen (0,5909, superior a los baselines) y el proxy de píxel (0,6078, inferior al autoencoder convolucional antiguo con 0,6814) es un caso práctico para explicar por qué una métrica de localización no debe presentarse como segmentación.
- Verificación de reproducibilidad de artefactos publicados: un tercero puede descargar los pesos safetensors, comprobar el SHA-256 del checkpoint y reproducir la evaluación sobre el split bloqueado para auditar la afirmación del autor.
- Integración como componente de un sistema mayor de control de calidad: podría alimentar una cola de revisión humana en una línea de fabricación, actuando como filtro de bajo coste que deriva las imágenes con mayor residual a un inspector, nunca como decisión automática de aceptación o rechazo.

## Benchmarks y rendimiento

Evaluación bloqueada publicada por el autor sobre 200 imágenes de test:

| Métrica | OmniInspect Student | Baseline intensidad/cero | Autoencoder convolucional antiguo |
|---|---:|---:|---:|
| AUROC de imagen | 0,5909 | 0,5565 | 0,4012 |
| Proxy de AUROC de píxel por residual de características | 0,6078 | No disponible | 0,6814 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje. El autor señala que la puntuación de píxel es un proxy de localización y no una métrica de segmentación a resolución completa, y que el resultado global es evidencia de investigación acotada, no certificación de seguridad ni garantía de fiabilidad en inspección de producción.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 3.513.536 parámetros en precisión de 32 bits los pesos ocupan aproximadamente 14 MB, y el vector de características de 6784 dimensiones y las activaciones intermedias son igualmente reducidos.
- GPU recomendadas: no son necesarias; el autor entrenó y evalúa en CPU con PyTorch. Cualquier GPU consumer (por ejemplo, GTX 1650, RTX 3050, RTX 4090) puede ejecutar el modelo, pero no aporta ventaja significativa frente a CPU.
- Cabe en cualquier GPU consumer y en la mayoría de CPU modernas; también en entornos de navegador a través del Space asociado.
- Opciones de despliegue: PyTorch nativo (formato safetensors) y el Space de Hugging Face para inferencia interactiva. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo y la resolución de 32×32, se espera latencia de milisegundos a decenas de milisegundos por imagen en CPU, aunque esta estimación no está respaldada por mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniInspect Student (este modelo) | 3.513.536 | Imagen 32×32, vector de 6784 dimensiones | AUROC imagen 0,5909; proxy píxel 0,6078 | CC BY 4.0 | Hugging Face, 79 descargas |
| Autoencoder convolucional antiguo (mismo laboratorio) | No disponible | No disponible | AUROC imagen 0,4012; proxy píxel 0,6814 | No disponible | Referenciado en la model card |
| Baseline intensidad/cero (mismo protocolo) | No aplica | No disponible | AUROC imagen 0,5565 | No disponible | Referenciado en la model card |

No se dispone de información sobre otros modelos comparables de detección de anomalías industriales (por ejemplo, enfoques de destilación de características o memorias de parches) en los datos proporcionados; cualquier comparación con ellos requeriría datos externos no incluidos aquí.

## Limitaciones y advertencias

- Rendimiento muy bajo para uso práctico: un AUROC de imagen de 0,5909 está próximo al azar (0,5) y el propio autor lo califica como NEEDS_IMPROVEMENT; no es apto para inspección automática en producción.
- El proxy de píxel (0,6078) es inferior al del autoencoder convolucional antiguo (0,6814), por lo que la localización de defectos no mejora respecto al baseline previo.
- Resolución de entrada de 32×32: se pierde detalle fino, lo que limita la detección de defectos pequeños típicos en PCB y metal.
- Entrenado con solo 250 imágenes normales de un subconjunto acotado y derivado de RobustAD; la generalización a otras cámaras, iluminaciones, materiales o dominios industriales no está demostrada.
- Riesgo de falsos negativos y falsos positivos elevado dada la métrica; cualquier despliegue debe incluir revisión humana y validación con datos propios.
- No se documentan análisis de sesgos demográficos ni de otro tipo; al operar sobre imágenes industriales, los sesgos relevantes serían de dominio (materiales, condiciones de captura) y no están cuantificados.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero las imágenes fuente originales no se redistribuyen en el repositorio, por lo que la reproducibilidad completa depende de obtener el corpus RobustAD por los cauces del proyecto original.
- El estado científico del proyecto figura como NEEDS_IMPROVEMENT y el autor recalca que el resultado es evidencia de investigación, no certificación de seguridad.
- No apto para tareas de lenguaje, razonamiento, código ni agentes; su uso fuera de la detección de anomalías visuales no está soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husnainbinmunawar/omniinspect-robustad-industrial-experimental
- Space interactivo asociado (referenciado en la model card): https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab
- Tarjeta de investigación del proyecto: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab#project-01-omniinspect
- Registro legible por máquina del portafolio: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/research_data.json
- Libro de experimentos completo: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/experiment_ledger.jsonl
- Artefacto de evaluación V3: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/evidence/omniinspect_architecture_sweep_evaluation.json
- Corpus AmazonScience RobustAD: no disponible en la información proporcionada (referenciado como origen de los datos)
