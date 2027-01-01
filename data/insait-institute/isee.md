# INSAIT-Institute/iSEE

## Resumen
iSEE (Object Permanence through Self-Supervision) es un método de aprendizaje auto-supervisado de representaciones centrado en objetos, desarrollado por investigadores del INSAIT Institute (Bielorrusia/Suiza) y presentado para ICLR 2027. Aborda un problema clásico de la visión artificial: la coexistencia de representaciones de objetos a lo largo del tiempo, incluso cuando estos quedan temporalmente ocluidos o fuera de la cámara (permanencia de objeto). Para ello combina un encoder basado en slot-attention (heredado de DINOv2 con atención por slots) con un "walker" ligero que propaga los slots entre fotogramas.

El modelo se entrena sin etiquetas humanas, usando contraste a nivel de slot y auto-supervisión sobre vídeo. Los repositorios asociados incluyen pesos de encoder de ~123 MB (LA-CATER, KITTI) y ~36,5 MB (MOVi-C, OVIS), además de checkpoints "walker" de ~1,4 MB que se usan para el seguimiento entre fotogramas. El modelo es relevante ahora porque ofrece una alternativa sin entrenamiento supervisado a pipelines de seguimiento de objetos, con aplicaciones en conducción, robótica y análisis de vídeo donde la oclusión es habitual.

El repositorio de Hugging Face archiva únicamente los 39 checkpoints de investigación en sus formatos originales (.ckpt, .pt, .pth), con un tamaño total de 2,5 GB. Los pesos convertidos a safetensors y el código están en el repositorio de GitHub del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de representaciones por slots (slot-attention sobre backbone DINOv2) + walker de propagación entre frames |
| Parametros totales | No disponible en la información proporcionada (los checkpoints de encoder pesan ~36,5-125,7 MB en función del dataset; los walkers ~1,4 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; procesa secuencias de vídeo, no texto |
| Tipos de cuantizacion | No disponible; los checkpoints se distribuyen en precisión completa (no se especifica fp16/bf16/int8) |
| Idiomas soportados | No disponible (modelo de visión, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | .ckpt, .pt, .pth (checkpoints crudos); pesos convertidos a .safetensors disponibles en GitHub |

## Arquitectura y entrenamiento
iSEE es un modelo de representación visual orientado a objetos, no un modelo de lenguaje. El componente principal es un encoder híbrido: un backbone DINOv2 (posiblemente modificado con NoPE y embeddings posicionales de Fourier) seguido de un módulo de slot-attention que descompone cada imagen o fotograma en un conjunto reducido de "slots" que representan objetos o regiones. Sobre esa representación se entrena un módulo denominado "walker" (con 3 semillas distintas: s0, s1, s2) que aprende a propagar la identidad de los slots a través del tiempo, incluso cuando el objeto queda ocluido o sale del encuadre.

El entrenamiento se realiza de forma auto-supervisada: no se usan etiquetas de instancia ni de seguimiento. La señal de aprendizaje combina contraste entre slots (slot-slot contrast), contraste tipo SlotContrast (baseline también reentrenado en el repo) y una pérdida de consistencia a lo largo del tiempo. El paper reporta ablaciones sistemáticas: iSEE sobre DINOv2 estándar, iSEE sin sg(a), slot-slot contrast sobre el slot completo, variantes con 4-d Fourier pre-MLP, y comparaciones con RandSF.Q y Loci-Looped (reentrenados por los autores con el código de sus respectivos autores). Los checkpoints incluidos en el repositorio de Hugging Face corresponden a todos los experimentos de las tablas, figuras y evaluaciones del paper.

## Capacidades
- Extracción de representaciones de objeto a partir de imágenes o vídeo, sin necesidad de etiquetas.
- Seguimiento de objetos entre fotogramas mediante el módulo walker, con 3 semillas independientes.
- Manejo explícito de permanencia de objeto: mantiene la representación de un objeto aunque quede ocluido o salga temporalmente del campo de visión.
- Funciona con cámara estática (LA-CATER static) y cámara en movimiento (LA-CATER moving, KITTI tracking).
- Evaluación en datasets reales y sintéticos: LA-CATER, MOVi-C, KITTI tracking y OVIS.
- Los checkpoints se acompañan de configuración de ejecución (settings.yaml, args.json, cfg.json, config.py) para reproducibilidad.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes, ni capacidades multilingües.

## Casos de uso
- Seguimiento de objetos en conducción autónoma: los checkpoints de KITTI están entrenados y evaluados en secuencias de tráfico real con oclusiones de vehículos, lo que permite mantener la identidad de objetos durante maniobras de tráfico y cambios de carril.
- Robótica manipulativa: el modelo puede mantener la identidad de objetos en el espacio de trabajo cuando una mano o brazo los ocluye parcialmente, gracias a la permanencia de objeto aprendida de forma auto-supervisada.
- Análisis de vídeo en cámara fija: los checkpoints de LA-CATER static están optimizados para escenas con cámara fija, útiles en vigilancia o monitorización industrial donde los objetos entran y salen del encuadre.
- Análisis de vídeo en cámara en movimiento (drones, vehículos, cámaras portátiles): los checkpoints de LA-CATER moving ofrecen seguimiento de objetos con cámara no estática.
- Investigación en representación visual: los checkpoints y configuraciones permiten reproducir las ablaciones del paper (iSEE vs SlotContrast, efecto de Fourier positional embedding, etc.).
- Detección de anomalías en secuencias: la señal de permanencia de objeto puede usarse para identificar objetos que aparecen o desaparecen de forma sospechosa en vídeo industrial.
- Integración en pipelines de vídeo auto-supervisados: el modelo puede usarse como extractor de features de objeto congelado para tareas aguas abajo (clasificación, dinámica de objetos en MOVi-C).

## Benchmarks y rendimiento
No se han publicado resultados numéricos de benchmarks en la información disponible. El paper (arXiv:2610.01201) y el repositorio de GitHub contienen las tablas y figuras con las métricas, pero los valores concretos no están incluidos en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Los checkpoints de encoder pesan entre ~36,5 MB (MOVi-C, OVIS) y ~125,7 MB (LA-CATER, KITTI), lo que sugiere que caben en GPUs de gama media sin problemas, incluso con batch amplio.
- GPU recomendadas: por tamaño de checkpoint, caben en cualquier GPU consumer reciente (RTX 3060, RTX 4070, RTX 4090). Para entrenamiento o para procesar vídeo en tiempo real con batch grande, se recomienda A100 o H100.
- Cabe en consumer GPU: sí, en GPUs con al menos 4-8 GB de VRAM para inferencia en batch moderado (estimación basada en el tamaño de los pesos; no hay benchmark publicado).
- Opciones de despliegue: no disponible en la información proporcionada. El repositorio de GitHub ofrece pesos en safetensors, lo que sugiere despliegue estándar con PyTorch.
- Latencia y throughput estimados: no disponible. No hay datos publicados en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de checkpoint | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iSEE (este modelo) | Encoder slot-attention + walker | ~36,5-125,7 MB (encoder); ~1,4 MB (walker) | Secuencias de vídeo | MIT | Hugging Face (checkpoints crudos) y GitHub (safetensors + código) |
| SlotContrast | Baseline slot-contrast | ~125,7 MB (LA-CATER); ~36,8 MB (MOVi-C) | Secuencias de vídeo | No disponible en la información | Incluido como baseline en el mismo repo |
| RandSF.Q | Baseline supervisado (reentrenado por autores) | ~139,7 MB | Secuencias de vídeo | No disponible en la información | Checkpoint en el mismo repo |
| Loci-Looped | Baseline con arquitectura looped | ~33,5-44,1 MB | Secuencias de vídeo | No disponible en la información | Checkpoint en el mismo repo |

Nota: los tres baselines están incluidos en el mismo repositorio de checkpoints de iSEE como material comparativo; sus porcentajes de rendimiento respecto a iSEE no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- El repositorio de Hugging Face contiene únicamente checkpoints crudos (.ckpt, .pt, .pth) pensados para investigación; para uso en producción hay que convertir a safetensors (los pesos convertidos están en GitHub).
- Es un modelo de visión, no de lenguaje: no soporta generación de texto ni tareas lingüísticas.
- El modelo está entrenado en dominios específicos (LA-CATER, KITTI, MOVi-C, OVIS); su generalización fuera de esos dominios no está documentada en la información disponible.
- El número de slots, hiperparámetros y configuración de inferencia dependen del checkpoint concreto y están en los ficheros de configuración del repo; es necesario revisarlos antes de integrar el modelo.
- Licencia MIT: permite uso comercial, pero conviene revisar el código y la licencia de los datasets (KITTI, OVIS, MOVi-C, LA-CATER) por si imponen restricciones adicionales.
- No hay datos públicos de sesgos, alucinación o robustez conocidos; al ser un modelo de investigación recién publicado, no hay validación industrial independiente.
- Algunos checkpoints del repo solo se usan para figuras cualitativas o ablaciones específicas del paper (p. ej. `encoder_step100000.ckpt` en KITTI), no para los resultados principales; hay que leer `checkpoints.tsv` para saber qué checkpoint corresponde a qué tabla.
- No se especifica el hardware de entrenamiento del modelo; puede influir en la reproducibilidad de los resultados.

## Enlaces
- Hugging Face: https://huggingface.co/INSAIT-Institute/iSEE
- Project page: https://insait-institute.github.io/iSEE/
- arXiv: https://arxiv.org/abs/2610.01201
- OpenReview: https://openreview.net/forum?id=u1thz1UhVL
- GitHub (código y pesos convertidos): https://github.com/insait-institute/iSEE
