# namhokaist/tomato-vlm

## Resumen

Tomato VLM es un repositorio de checkpoints y resultados experimentales para tareas de visión en invernadero, en concreto identificación de hojas objetivo y localización de puntos de corte sobre imágenes RGB y de profundidad. Lo publica el usuario namhokaist y la página de Hugging Face lo etiqueta con el pipeline `robotics`, por lo que está orientado a percepción robótica agrícola más que a generación de texto general.

El repositorio no contiene un modelo nuevo entrenado desde cero: recopila ajustes finos (fine-tunes) derivados de Qwen3-VL-8B-Instruct y Qwen3-VL-32B-Instruct, entre otros modelos base, organizados en carpetas dentro de `runs/`. Según la model card, se incluyen épocas intermedias, pruebas de humo y tests de sobreajuste para reproducibilidad, y se advierte explícitamente de que un checkpoint guardado no implica que haya sido seleccionado para evaluación ni que sea apto para despliegue.

Destaca por su especialización frente a los VLM de propósito general y por un tamaño de repositorio muy elevado (1376,2 GB), coherente con almacenar múltiples ejecuciones y checkpoints de modelos de 8B y 32B parámetros. El proyecto compara predicciones en espacio de imagen con coordenadas 3D en el sistema de referencia de la cámara. La licencia, los idiomas y los resultados de benchmarks no se especifican en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model derivado de la familia Qwen3-VL (Qwen3-VL-8B-Instruct y Qwen3-VL-32B-Instruct) |
| Parametros totales | No disponible de forma precisa; los modelos base citados son de 8B y 32B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la ficha de Hugging Face; la model card remite a las condiciones de los modelos base |
| Formato de pesos | safetensors (tag de Hugging Face), organizado en checkpoints por ejecución en `runs/` |

## Arquitectura y entrenamiento

La información disponible indica que el repositorio aloja múltiples ejecuciones de ajuste fino sobre modelos de visión y lenguaje Qwen3-VL (8B y 32B, variante Instruct), además de otros modelos no detallados. Las tareas objetivo son de percepción en invernadero: identificación de hoja objetivo y localización de puntos de corte en imágenes RGB y de profundidad, con comparación entre predicciones en el espacio de imagen y coordenadas 3D en el marco de la cámara.

No se detallan el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni innovaciones técnicas específicas. La model card menciona que cada ejecución tiene su carpeta en `runs/` y que se incluyen épocas intermedias, pruebas de humo y pruebas de sobreajuste con fines de reproducibilidad. También indica que la publicación omite descargas de modelos base de terceros, entradas de evaluación privadas, notas personales, credenciales de servicios, registros sin procesar y datos externos enlazados.

## Capacidades

- Procesamiento de imágenes RGB y de profundidad para tareas agrícolas en invernadero.
- Identificación de hojas objetivo en escenas de cultivo.
- Localización de puntos de corte, con salida en espacio de imagen y en coordenadas 3D respecto a la cámara.
- Percepción orientada a robótica (pipeline `robotics` en Hugging Face).
- Herencia de las capacidades de visión y lenguaje de los modelos base Qwen3-VL-8B-Instruct y Qwen3-VL-32B-Instruct, sin detalle de cuáles se conservan tras el ajuste.
- Soporte de tool calling, agentes, razonamiento multi-paso, modo thinking, audio o multilingüismo: no disponible para esta build específica.

## Casos de uso

- Planificación de poda en invernadero: el modelo señala la hoja objetivo y el punto de corte sobre la imagen RGB, de modo que un brazo robótico puede recibir tanto una referencia visual como coordenadas 3D aproximadas en el marco de la cámara.
- Robot de cosecha o deshojado asistido: al combinar RGB y profundidad, las predicciones en espacio de imagen se traducen a coordenadas 3D que el planificador de movimiento del manipulador puede usar para posicionar la herramienta.
- Control de calidad de cultivo: identificación automática de hojas que cumplen criterios de poda o retirada, útil para inventariado y seguimiento fenológico en explotaciones comerciales.
- Investigación en percepción agrícola: la presencia de pruebas de humo, pruebas de sobreajuste y épocas intermedias en `runs/` permite reproducir curvas de aprendizaje y comparar variantes de entrenamiento.
- Evaluación comparativa de modelos base: al incluir ejecuciones con Qwen3-VL-8B y 32B, el repositorio sirve para estudiar el compromiso entre tamaño, coste de inferencia y precisión en localización de puntos de corte.
- Prototipado de percepción para robótica de invernadero: integrable en una pila ROS 2 como nodo de visión que consume pares RGB-D y publica objetivos; el tamaño del checkpoint condiciona si se elige la variante 8B o 32B.
- Análisis de errores en localización 3D: la comparación explícita entre predicciones en imagen y coordenadas en el marco de la cámara facilita depurar desviaciones entre la detección 2D y la proyección 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, un VLM de 8B en precisión de 16 bits requiere aproximadamente 16-20 GB de VRAM solo para pesos, y uno de 32B alrededor de 64-70 GB, sin contar caché de atención ni procesamiento de imagen.
- GPU recomendadas: para la variante 8B, GPU profesionales como A100 40/80 GB o H100, o consumer de gama alta (RTX 4090 con 24 GB) en 16 bits con margen limitado. Para la variante 32B, se necesitan A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- ¿Cabe en GPU consumer? La variante 8B puede caber en RTX 4090 o RTX 3090 (24 GB) en 16 bits con cuantización o gestión cuidadosa de memoria; la de 32B no cabe en una sola GPU consumer sin cuantización agresiva.
- Opciones de despliegue: no se documentan en la model card. Para modelos Qwen3-VL en safetensors son habituales vLLM, TGI o transformers; la conversión a GGUF para llama.cpp u Ollama no está confirmada para estos checkpoints.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa 1376,2 GB, por lo que conviene descargar solo las carpetas necesarias de `runs/` en lugar del repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tomato VLM (namhokaist) | Derivado de 8B / 32B | No disponible | No disponible | No disponible; sujeta a términos del modelo base | Hugging Face (checkpoints en `runs/`) |
| Qwen3-VL-8B-Instruct | 8B | No disponible en esta ficha | No disponible en esta ficha | Términos del modelo base (consultar) | Hugging Face (modelo base oficial) |
| Qwen3-VL-32B-Instruct | 32B | No disponible en esta ficha | No disponible en esta ficha | Términos del modelo base (consultar) | Hugging Face (modelo base oficial) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Tomato VLM frente a sus modelos base ni frente a otros VLM agrícolas.

## Limitaciones y advertencias

- La model card advierte de que la subida está en curso y que algunos directorios de checkpoint pueden estar incompletos.
- Un checkpoint guardado no implica que haya sido seleccionado para evaluación ni que sea adecuado para despliegue.
- El repositorio mezcla ejecuciones experimentales: épocas intermedias, pruebas de humo y pruebas de sobreajuste conviven con los checkpoints principales, por lo que hay que revisar la configuración de cada ejecución antes de usar un modelo.
- La licencia no está declarada en la ficha de Hugging Face; reutilizar los pesos exige consultar los términos de los modelos base Qwen3-VL-8B-Instruct y Qwen3-VL-32B-Instruct.
- No se publican idiomas soportados ni resultados de evaluación; el alcance idiomático y la calidad en tareas fuera del dominio agrícola no están verificados.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al tratarse de un dominio especializado de percepción robótica, las detecciones erróneas de hojas o puntos de corte tienen impacto físico en un invernadero real.
- La distribución incluye datos de depuración y checkpoints de experimentos, no un artefacto curado para producción; se recomienda validación propia antes de integrar en un robot.
- El tamaño del repositorio (1376,2 GB) puede ser prohibitivo para descargas completas; conviene clonar directorios específicos.
- No se detallan datos de entrenamiento, por lo que no se puede evaluar sobreajuste al entorno de captura ni generalización a cultivos, iluminación o cámaras distintas.
- La página declara "Upload in progress" en la model card, lo que sugiere que puede haber cambios en el contenido.

## Enlaces

- Hugging Face: https://huggingface.co/namhokaist/tomato-vlm
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Modelo base Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
