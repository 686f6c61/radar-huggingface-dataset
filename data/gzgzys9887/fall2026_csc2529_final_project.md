# gzgzys9887/Fall2026_CSC2529_final_project

## Resumen

Este repositorio contiene los checkpoints del proyecto final del curso CSC2529 (Computational Imaging, University of Toronto, otoño 2026) de Shengxiang (Owen) Sun y Yoonsu Kang. Se trata de una red de deblurring de vídeo para cámaras de robot que parte de la arquitectura Shift-Net+ del benchmark DAVIDE (Torres et al., ECCV 2024) y la condiciona con información que el robot ya conoce: mapas de profundidad de un sensor RGB-D y el movimiento 6-DoF de la cámara de muñeca durante cada exposición, derivado de la cinemática directa e inyectado mediante una rama MLP + FiLM.

El problema que aborda es el desenfoque de movimiento en secuencias capturadas por robots manipuladores, donde la cámara se mueve solidariamente con el efector final. En lugar de estimar el desenfoque solo a partir de píxeles, el modelo incorpora la cinemática conocida del brazo como señal auxiliar, lo que en principio permite desambiguar el movimiento de la escena del movimiento propio de la cámara.

Los modelos se entrenaron sobre desenfoque sintético renderizado a partir de trayectorias LIBERO en MuJoCo, con fotogramas de 256x256 y 25k iteraciones. El repositorio incluye 14 checkpoints que cubren las combinaciones de entradas RGB, RGB + cinemática, RGB-D y RGB-K-D con ventanas de 3, 5 y 7 fotogramas, además de variantes entrenadas con profundidad desenfocada por exposición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Shift-Net+ (DAVIDE) con rama MLP + FiLM de acondicionamiento cinemático |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de 3, 5 o 7 fotogramas de entrada) |
| Tipos de cuantizacion | no disponible (checkpoints en fp32 BasicSR) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | `.pth` en formato BasicSR (`net_g_latest.pth`) |
| Resolucion de entrenamiento | 256x256 |
| Iteraciones de entrenamiento | 25k |
| Semilla | 13 |
| Tamano del repositorio | 0.2 GB |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

La red base es Shift-Net+, la arquitectura de deblurring de vídeo empleada en el benchmark DAVIDE, que procesa una ventana de fotogramas y produce una secuencia restaurada. Sobre ella, los autores añaden dos mecanismos de acondicionamiento opcionales: (1) un mapa de profundidad por fotograma procedente de un sensor RGB-D, y (2) el movimiento 6-DoF de la cámara de muñeca durante cada exposición, obtenido por cinemática directa y proyectado mediante una rama MLP seguida de modulación FiLM sobre las features de la red.

El entrenamiento se realizó exclusivamente con desenfoque sintético generado a partir de trayectorias LIBERO renderizadas en MuJoCo, con 25.000 iteraciones sobre fotogramas completos de 256x256 y semilla fija 13. Existen dos regímenes de profundidad: con profundidad nítida (solo variantes de 5 fotogramas) y con profundidad desenfocada por la exposición (`_dblur`), lo que simula de forma más realista la lectura de un sensor RGB-D durante el movimiento. No se documenta el número de tokens ni composición exacta del dataset, ni si hubo etapas de RLHF/DPO (no aplicables en este dominio).

## Capacidades

- Restauración de vídeo con desenfoque de movimiento (deblurring multi-fotograma) sobre secuencias de cámara de robot.
- Acondicionamiento opcional por profundidad RGB-D, tanto con profundidad nítida como desenfocada por exposición.
- Acondicionamiento opcional por cinemática 6-DoF de la cámara de muñeca durante la exposición.
- Configuraciones con ventanas de 3, 5 y 7 fotogramas de entrada.
- Salida de un único fotograma restaurado por paso (out_seq_length=1) o de secuencia (out_seq_length=5 en la variante de 7 fotogramas).
- Evaluación con guardado de fotogramas (`--save_frames`) para inspección cualitativa.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente de visión.

## Casos de uso

- Restauración de vídeo en robots manipuladores: el modelo aprovecha la cinemática conocida del brazo para desenfocar secuencias capturadas por la cámara de muñeca durante movimientos rápidos, algo habitual en tareas de pick-and-place.
- Preprocesado para pipelines de percepción: alimentar módulos de detección, segmentación o estimación de pose con fotogramas restaurados reduce el error aguas abajo cuando el robot se mueve.
- Teleoperación y realidad aumentada: mejorar la calidad visual de la señal de la cámara de muñeca para operadores humanos en entornos con movimiento rápido.
- Reconstrucción 3D y SLAM: la variante RGB-D con profundidad desenfocada permite obtener fotogramas nítidos junto a mapas de profundidad coherentes con la exposición real del sensor.
- Investigación en imagen computacional: los 14 checkpoints permiten ablaciones controladas sobre el efecto de la cinemática y la profundidad en el deblurring, con semilla fija y misma configuración de entrenamiento.
- Benchmarking de métodos de deblurring en robótica: sirve como línea base reproducible sobre el dataset sintético LIBERO+MuJoCo para comparar futuros métodos condicionados por estado del robot.
- Prototipado en laboratorio: al ser checkpoints ligeros (0.2 GB en total), se pueden desplegar en GPUs de consumo para experimentación con configuraciones de 3, 5 o 7 fotogramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0.2 GB para 14 checkpoints) y la resolución de 256x256, es esperable que quepa en GPUs de consumo, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible. Cualquier GPU con soporte PyTorch y suficiente memoria para Shift-Net+ a 256x256 debería ser viable.
- Cabe en GPU de consumo: probablemente sí (p. ej. RTX 3060 o superiores), aunque no se documenta.
- Opciones de despliegue: inferencia vía el repositorio de código original (`python -m src.eval.run`) con configuraciones YAML; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Shift-Net+ condicionado) | Deblurring vídeo robot | RGB, RGB-D, cinemática | 3/5/7 fotogramas | MIT | Hugging Face (0.2 GB) |
| DAVIDE (Torres et al., ECCV 2024) | Benchmark de deblurring vídeo | RGB, RGB-D | Variable | no disponible en esta ficha | Repositorio público del benchmark |
| Shift-Net (Li et al., CVPR 2023) | Deblurring vídeo | RGB | Variable | no disponible en esta ficha | Repositorio público |

La comparación cuantitativa con DAVIDE y Shift-Net no está disponible en la información proporcionada; los autores declaran que su modelo parte de ambas arquitecturas, por lo que la comparación natural es frente a las variantes sin cinemática (`rgb_in*_c256`) incluidas en el propio repositorio.

## Limitaciones y advertencias

- Entrenado exclusivamente con desenfoque sintético de LIBERO/MuJoCo; la generalización a vídeo real de robot no está validada en la información disponible.
- Resolución fija de 256x256 en entrenamiento; el comportamiento a otras resoluciones no está documentado.
- El acondicionamiento cinemático asume que la cinemática directa del robot es precisa y está sincronizada con la exposición; errores de calibración o latencia degradarían el resultado.
- Las variantes RGB-D requieren un sensor de profundidad; las variantes con `_dblur` esperan profundidad desenfocada y deben evaluarse con `--depth_dir depth_blur`, mientras que las nítidas usan profundidad nítida. Mezclar regímenes invalida la evaluación.
- Solo semilla 13 y una única configuración de entrenamiento (25k iteraciones); no hay estudio de varianza entre semillas.
- Licencia MIT, permisiva para uso comercial, pero sin garantías del autor.
- Riesgo de artefactos de restauración en escenas fuera de distribución (objetos, iluminación o movimientos no vistos en LIBERO).
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes; cualquier ficha que lo trate como tal sería incorrecta.

## Enlaces

- Hugging Face: https://huggingface.co/gzgzys9887/Fall2026_CSC2529_final_project
- DAVIDE benchmark: https://github.com/germanftv/DAVIDE-Benckmark
- Shift-Net (Li et al., CVPR 2023): referencia citada en la model card, sin URL explícita en la información proporcionada.
- Repositorio de código del proyecto: no disponible en la información proporcionada.
