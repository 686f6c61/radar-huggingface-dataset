# KyrieDai/cage-vla-experiment-weights

## Resumen

CAGE-VLA experiment weights es un repositorio de pesos experimentales publicado por el usuario KyrieDai en Hugging Face. No se trata de un modelo de lenguaje al uso, sino de un archivo de checkpoints de simulación procedentes de dos tareas de manipulación robótica: Square-MH y Pick-Out-of-Hole. Cada directorio numerado corresponde a un paso de entrenamiento distinto, lo que sugiere un volcado intermedio de un experimento de investigación más que un modelo listo para producción.

El contenido se organiza en torno a dos familias de modelos: adaptadores LoRA duales sobre la base lerobot/pi0_base (denominados PI0 en la model card) y ejecuciones separadas de SmolVLA, un modelo visión-lenguaje-acción (VLA) de la familia SmolVLM orientado a control robótico. El repositorio incluye además ficheros de optimizador y de estado del generador de números aleatorios (RNG) que permiten reanudar el entrenamiento, lo que confirma su carácter de archivo de trabajo.

La relevancia de este repositorio es limitada fuera del contexto del experimento original: no hay model card técnica detallada, no se declara licencia, no se especifican idiomas ni pipeline, y el número de descargas y likes es cero. Su interés principal radica en que documenta el uso de adaptadores LoRA sobre PI0 y de SmolVLA en tareas de manipulación simulada, un área activa de investigación en robótica con modelos fundacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA duales sobre lerobot/pi0_base y ejecuciones SmolVLA (modelo VLA basado en SmolVLM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tambien ficheros de optimizador y RNG para reanudar entrenamiento) |

## Arquitectura y entrenamiento

La model card indica que los pesos PI0 son adaptadores LoRA duales que requieren el modelo base lerobot/pi0_base junto con el preprocesamiento y la normalización correspondientes. PI0 es un modelo visión-lenguaje-acción de LeRobot diseñado para control robótico de propósito general; los adaptadores LoRA permiten ajustarlo a tareas concretas (Square-MH, Pick-Out-of-Hole) sin reentrenar todos los parámetros. Las ejecuciones de SmolVLA se almacenan por separado, lo que sugiere una comparación entre ambas familias de modelos dentro del mismo experimento.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la innovación técnica más allá del uso de LoRA dual sobre PI0 y del archivo de estado de optimizador y RNG para reanudar el entrenamiento. El repositorio contiene solo parte del archivo experimental, según advierte el propio autor.

## Capacidades

- Control robótico de manipulación en simulación para las tareas Square-MH y Pick-Out-of-Hole.
- Adaptación mediante LoRA dual sobre el modelo base PI0 de LeRobot.
- Ejecuciones independientes con SmolVLA, modelo visión-lenguaje-acción.
- Reanudación de entrenamiento gracias a los ficheros de optimizador y RNG incluidos.
- Checkpoints por paso de entrenamiento, lo que permite analizar la evolución del aprendizaje.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en manipulación robótica simulada: los checkpoints permiten reproducir o analizar la evolución del entrenamiento en Square-MH y Pick-Out-of-Hole paso a paso.
- Comparación de familias VLA: al incluir ejecuciones de PI0 con LoRA y de SmolVLA, sirve para contrastar el rendimiento de ambas arquitecturas en las mismas tareas.
- Reanudación de experimentos: los ficheros de optimizador y RNG permiten continuar el entrenamiento desde el punto exacto en que se guardó cada checkpoint.
- Estudio de adaptadores LoRA duales: útil para analizar cómo se comporta el ajuste de bajo rango sobre PI0 en tareas de control con pocos datos.
- Docencia y divulgación: como ejemplo real de organización de un archivo experimental de modelos VLA con checkpoints numerados.
- Reproducción de pipelines LeRobot: requiere lerobot/pi0_base y el preprocesamiento y normalización correspondientes, por lo que encaja en flujos de trabajo ya basados en esa librería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 4,2 GB, pero el modelo base PI0 y SmolVLA añaden requisitos adicionales no especificados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el uso previsto es con LeRobot y el modelo base lerobot/pi0_base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAGE-VLA experiment weights | no disponible | no disponible | no disponible | no disponible | Hugging Face (KyrieDai) |
| lerobot/pi0_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (LeRobot) |
| SmolVLA | no disponible | no disponible | no disponible | no disponible | Hugging Face (LeRobot) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Repositorio experimental: contiene solo parte del archivo del experimento, según la propia model card.
- Sin licencia declarada: no se puede asumir uso comercial ni redistribución.
- Sin idiomas ni pipeline declarados: no es un modelo de propósito general.
- Dependencia estricta de lerobot/pi0_base y de su preprocesamiento y normalización; sin ellos los adaptadores no son utilizables.
- Los checkpoints están ligados a tareas de simulación concretas (Square-MH, Pick-Out-of-Hole) y no se documenta su transferencia a entornos reales.
- Sin datos de benchmarks, sesgos, alucinación ni robustez; no apto para producción sin evaluación propia.
- Cero descargas y cero likes: sin validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KyrieDai/cage-vla-experiment-weights
- Modelo base PI0 de LeRobot: https://huggingface.co/lerobot/pi0_base
