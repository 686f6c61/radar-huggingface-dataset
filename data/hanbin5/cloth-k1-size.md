# hanbin5/cloth-k1-size

## Resumen

`hanbin5/cloth-k1-size` es un repositorio de artefactos de investigación publicado por el usuario hanbin5 que agrupa dos líneas de experimentos sobre modelos del mundo (world models) aplicados a simulación de telas. Por un lado, `runs/cloth_size/` contiene instancias de DINO-WM entrenadas sobre un simulador de tela propio con distintos conjuntos de tamaños de tela (`a026`, `a248`, ambos y solo el rango de entrenamiento), incluyendo segundas semillas y decodificadores, con pesos finales y mejores pesos. Por otro, `runs/cloth_k1/` contiene un modelo de estado explícito sobre Cloth Move de ACWM-Phys, que lee las posiciones del picker y el tamaño de la tela, las mueve y las vuelve a dibujar, junto con configuraciones, logs, tablas e imágenes.

El repositorio no es un modelo de lenguaje ni un checkpoint listo para inferencia general: es un archivo de trabajos terminados, con un tamaño de 0,5 GB, sin licencia declarada, sin idiomas declarados y sin pipeline asociado. Su interés es acotado a la comunidad de world models y aprendizaje de dinámicas físicas, concretamente a la evaluación de DINO-WM en tareas de manipulación de tela y a la reproducibilidad de experimentos de estado explícito. El autor indica explícitamente que no se mantiene y que la caché de tokens (12,9 GB) no está incluida, aunque puede regenerarse con DINOv2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINO-WM (world model basado en características DINOv2) y modelo de estado explícito sobre ACWM-Phys |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el repositorio cita DINO-WM bajo MIT y ACWM-Phys bajo CC BY 4.0 como procedencias) |
| Formato de pesos | no disponible (el repositorio incluye pesos finales y mejores pesos; no se especifica el formato) |

## Arquitectura y entrenamiento

DINO-WM, de Zhou et al., es un world model que opera sobre representaciones de características extraídas con DINOv2 y aprende la dinámica del entorno en ese espacio latente. En este repositorio se aplica a un simulador de tela propio, con experimentos sobre distintos conjuntos de tamaños de tela (`a026`, `a248`, la unión de ambos y únicamente el rango de entrenamiento), además de segundas semillas y decodificadores para evaluar estabilidad y capacidad de generalización a tamaños no vistos. Los vídeos del simulador están en el dataset `hanbin5/cloth-sim` y las ejecuciones posteriores de tamaño en `hanbin5/dino-wm-cloth-size`.

La segunda línea, `runs/cloth_k1/`, implementa un modelo de estado explícito sobre Cloth Move de ACWM-Phys: el estado se representa de forma explícita mediante las posiciones del picker y el tamaño de la tela, que se leen, se modifican y se vuelven a renderizar. El repositorio incluye ajustes, logs, tablas y figuras de estos experimentos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO.

## Capacidades

- Predicción de dinámica de telas en el espacio latente de DINOv2 (world modeling).
- Evaluación de generalización a tamaños de tela no vistos durante el entrenamiento.
- Modelado de estado explícito para la tarea Cloth Move: lectura, modificación y redibujado de posiciones del picker y tamaño de la tela.
- Generación de rollouts visuales a partir de decodificadores entrenados.
- Reproducción de experimentos mediante configuraciones, logs, tablas y figuras incluidas en el repositorio.
- No se declaran capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en world models: usar los checkpoints de `runs/cloth_size/` para reproducir y comparar la predicción de dinámica de tela en el espacio latente de DINOv2 frente a las tablas publicadas en el repositorio.
- Estudio de generalización fuera de distribución: evaluar los modelos entrenados solo con el rango de entrenamiento frente a los entrenados con `a026`, `a248` o ambos, para medir la degradación al cambiar el tamaño de la tela.
- Análisis de estabilidad entre semillas: comparar las segundas semillas y los distintos decodificadores incluidos para cuantificar la varianza de los resultados de entrenamiento.
- Reproducción de experimentos de estado explícito: reejecutar el modelo de `runs/cloth_k1/` sobre Cloth Move de ACWM-Phys y contrastar los logs y tablas incluidos con los resultados obtenidos.
- Regeneración de la caché de tokens: reconstruir la caché de 12,9 GB con DINOv2 para volver a entrenar o evaluar los modelos sin depender de los archivos originales.
- Referencia metodológica: emplear el repositorio como ejemplo documentado de cómo estructurar ejecuciones de DINO-WM con múltiples semillas, decodificadores y conjuntos de datos, incluyendo el registro de ejecuciones fallidas.
- Auditoría de artefactos: verificar la integridad de los archivos mediante `SHA256SUMS` antes de reutilizar los pesos en un entorno de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona la presencia de tablas y figuras en `runs/cloth_k1/`, pero sus valores no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,5 GB, pero no se especifica el tamaño de los checkpoints ni el consumo en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. No se declara pipeline ni formato de pesos compatible con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.
- Nota: la caché de tokens asociada a `runs/cloth_k1/` ocupa 12,9 GB y no está incluida; regenerarla con DINOv2 requiere recursos de cómputo y almacenamiento adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanbin5/cloth-k1-size | World model (DINO-WM) y modelo de estado explícito | no disponible | no disponible | no disponible | Repositorio de artefactos en Hugging Face, no mantenido |
| DINO-WM (Zhou et al.) | World model sobre DINOv2 | no disponible | no disponible | MIT | Código en GitHub |
| ACWM-Phys | Dataset y tarea Cloth Move | no aplica | no aplica | CC BY 4.0 | Dataset en Hugging Face |

## Limitaciones y advertencias

- El repositorio es un archivo de trabajos terminados y el autor indica explícitamente que no se mantiene.
- No se declara licencia para el repositorio; las licencias MIT (DINO-WM) y CC BY 4.0 (ACWM-Phys) corresponden a los trabajos de procedencia, no necesariamente a los artefactos derivados. Antes de un uso comercial o de redistribución debe aclararse este punto.
- No hay pipeline, idiomas ni formato de pesos declarados, por lo que no es un modelo listo para inferencia directa.
- Dos carpetas con `failed` en el nombre corresponden a ejecuciones interrumpidas que se conservan como registro y no contienen resultados.
- La caché de tokens de 12,9 GB no está incluida; sin ella no pueden reproducirse directamente los experimentos de `runs/cloth_k1/`.
- Algunos archivos binarios conservan rutas de la carpeta original pese a la sustitución de rutas privadas, nombres de máquina y cuentas; conviene revisarlos antes de publicar derivados.
- Los archivos de código usados por las ejecuciones se omitieron del repositorio; el código está en un repositorio externo.
- No se dispone de datos sobre sesgos, tasas de alucinación ni rendimiento medido, dado que no es un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hanbin5/cloth-k1-size
- Dataset del simulador: https://huggingface.co/datasets/hanbin5/cloth-sim
- Ejecuciones posteriores de tamaño: https://huggingface.co/datasets/hanbin5/dino-wm-cloth-size
- DINO-WM (código, MIT): https://github.com/gaoyuezhou/dino_wm
- Dataset ACWM-Phys (CC BY 4.0): https://huggingface.co/datasets/t1an/ACWM-Phys
- Código de las ejecuciones: https://github.com/jongmin-s-multicore/thread0
