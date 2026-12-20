# learner1119/dp-posco-r2s-v7-d0ngn-m45-square-joint27-s44-100k

## Resumen

El modelo `dp-posco-r2s-v7-d0ngn-m45-square-joint27-s44-100k` es una política de imitación basada en Diffusion Policy (implementada con LeRobot 0.4.4) entrenada para una única tarea robótica: manipular un saggar cuadrado con el brazo y la mano derechos y colocarlo sobre la bandeja derecha. Lo publica el usuario `learner1119` en Hugging Face y el repositorio ocupa 1,1 GB, lo que corresponde a un checkpoint de pesos de una política de difusión, no a un modelo de lenguaje.

El entrenamiento se realizó durante 100.000 pasos con semilla 44 sobre una única NVIDIA B200, con checkpoints cada 50.000 pasos. El dataset asociado, `posco_r2s_v7_d0ngn_m45_square_joint27`, combina 45 layouts reales con un modelo real2sim de MuJoCo, incluyendo perturbaciones D0NGN (excursiones de hasta 0,075 rad) y una pantalla derecha modelada como muro de colisión. El estado y la acción son 27 articulaciones (7 del brazo derecho y 20 de la mano derecha) en forma de objetivos articulares absolutos.

Su relevancia es acotada: no es un modelo de propósito general ni un LLM, sino un artefacto de investigación en robótica de manipulación que documenta una receta concreta de entrenamiento (ladder de datos POSCO v7) y un pipeline reproducible con LeRobot. No hay información sobre licencia, idiomas ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4), 2 observaciones, horizonte 32 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de predicción de 32 pasos; 2 observaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` por checkpoint (checkpoint-<step>/model.pt con pesos y estadísticas) |

## Arquitectura y entrenamiento

Se trata de una Diffusion Policy: una política de imitación que genera trayectorias de acción mediante un proceso de difusión condicionado por observaciones. La configuración recoge 2 observaciones, un horizonte de predicción de 32 pasos y estado/acción escalados al rango [-1, 1]. Las entradas visuales provienen de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) con resolución de 192 x 336 píxeles. El espacio de estado y acción es de 27 articulaciones: 7 del brazo derecho y 20 de la mano derecha, expresadas como objetivos articulares absolutos.

El entrenamiento usó AdamW con tasa de aprendizaje 1e-4 y decaimiento coseno, batch de 32, semilla 44 y 100.000 pasos totales con un checkpoint cada 50.000. Los datos provienen del conjunto `posco_r2s_v7_d0ngn_m45_square_joint27`, que incluye 45 layouts reales (los 45 que conservaron los siete conjuntos del ladder POSCO v7) y un modelo real2sim de MuJoCo con el saggar de 400 g y la pantalla derecha como muro de colisión. Las perturbaciones D0NGN añaden 6 excursiones de hasta 0,075 rad, evitando los 0,5 s previos al cierre y a la apertura, con etiquetas que regresan a la trayectoria D0NG. El script de entrenamiento citado es `posco_act_task_train.py`.

## Capacidades

- Política de manipulación robótica de una sola tarea: mover un saggar cuadrado con el brazo y la mano derechos hasta la bandeja derecha.
- Generación de trayectorias de acción de 32 pasos condicionadas por observaciones visuales (cámara de cabeza y de muñeca derecha) y estado articular.
- Control de 27 articulaciones (7 del brazo derecho y 20 de la mano derecha) mediante objetivos articulares absolutos.
- Robustez ante perturbaciones articulares del orden de 0,075 rad incluidas en el dataset de entrenamiento (D0NGN).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de entrada de audio.

## Casos de uso

- Investigación en imitación robótica: reproducir el pipeline de Diffusion Policy con LeRobot 0.4.4 para comparar recetas de datos (el ladder POSCO v7) en una tarea de pick-and-place concreta.
- Validación de real2sim: evaluar la transferencia de una política entrenada con renders de MuJoCo (incluida la pantalla como muro de colisión) a un entorno físico o a un simulador distinto.
- Estudio de robustez ante perturbaciones: analizar cómo las excursiones D0NGN de hasta 0,075 rad afectan a la tasa de éxito en la colocación del saggar.
- Benchmark interno de manipulación de mano derecha: usar los 27 grados de libertad (brazo más mano) como referencia para comparar arquitecturas de política en tareas de precisión.
- Generación de datos sintéticos de trayectorias: emplear las acciones predichas con horizonte 32 como referencia para aumentar datasets de manipulación con saggares.
- Docencia y formación en aprendizaje por imitación: ilustrar el flujo completo de LeRobot (dataset, entrenamiento con AdamW 1e-4 coseno, checkpoints cada 50.000 pasos) sobre un caso acotado y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 1,1 GB, lo que da una cota superior del orden de 1-2 GB de memoria para cargar el checkpoint completo, sin contar las imágenes de entrada (192 x 336 x 2 cámaras) ni el coste del proceso de difusión.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifica GPU, aunque por tamaño del checkpoint cabría en GPUs consumer.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del checkpoint, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para establecer una comparativa con alternativas concretas. Como referencia de categoría, este artefacto pertenece a la familia de políticas de imitación Diffusion Policy implementadas en LeRobot; no se dispone de parámetros, contexto ni métricas de otros modelos para comparar de forma rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-r2s-v7-d0ngn-m45-square-joint27-s44-100k | no disponible | no disponible | no disponible | no disponible | Hugging Face, repo de 1,1 GB |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el dataset se limita a 45 layouts reales y a un modelo real2sim concreto, por lo que la política probablemente generaliza mal fuera de esa distribución.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de trayectorias erróneas o inestables ante observaciones fuera de distribución.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; el "contexto" se reduce a 2 observaciones y un horizonte de 32 pasos. No hay soporte multilingüe.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveat para producción: es una política de una sola tarea entrenada con renders de MuJoCo; antes de desplegarla en un robot físico habría que validar la brecha real2sim, la calibración de cámaras y la seguridad del control articular.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-20; no hay evidencia de validación por terceros.
- No se documentan cuantizaciones ni formatos alternativos a `model.pt`, lo que limita su portabilidad fuera de LeRobot.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0ngn-m45-square-joint27-s44-100k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
