# EnriFermi/theta-diffusion

## Resumen

Theta-diffusion es un par de modelos de difusión en el espacio de pesos (weight-space diffusion) desarrollados por EnriFermi, publicados en el repositorio `EnriFermi/theta-diffusion` de Hugging Face. No son modelos de lenguaje: son denoisers transformer que operan sobre los vectores latentes de redes SmallCNN dentro del espacio latente de Theta-200M (`weightspacelabs/theta-200M`), un modelo de optimización de pesos por red neuronal. El objetivo es aprender un optimizador implícito: el denoiser predice el estado limpio de los latentes de una red a partir de una versión ruidosa, y su gradiente se propaga hacia atrás para guiar la optimización de la tarea.

Se distribuyen dos variantes: un modelo de 330 millones de parámetros (denominado 300M, `runs/node_26295/checkpoint.pt`) y otro de 35 millones (denominado 30M, `runs/base_16x64/checkpoint.pt`). Ambos son transformers sobre 126 chunks latentes de 128 números cada uno, con un schedule de difusión coseno de preservación de varianza y predicción de la velocidad `v`. El modelo es relevante como demostración empírica de la conexión entre difusión y optimización: en el post asociado se reporta que, en CIFAR-10, el denoiser de 300M reduce a 905 los pasos medianos para alcanzar el 66 % de precisión, frente a 1.190 del modelo de 30M.

El repositorio ocupa 1,9 GB y se publica bajo licencia MIT. No tiene descargas ni likes en el momento de la consulta, y no declara idiomas ni pipeline estándar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre 126 chunks latentes de 128 numeros (denoiser de difusion en espacio de pesos) |
| Parametros totales | 330 millones (variante 300M) / 35 millones (variante 30M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre 126 chunks latentes, no sobre texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`.pt`) con `torch.load`; diccionario con `ema`, `shift`, `size`, `step`, `hours`, `args` |

Detalles adicionales de las dos variantes:

| | `node_26295` (300M) | `base_16x64` (30M) |
|---|---|---|
| Fichero | `runs/node_26295/checkpoint.pt` | `runs/base_16x64/checkpoint.pt` |
| Parametros | 330 millones (ancho 1.024, 24 bloques, 16 cabezas) | 35 millones (ancho 512, 10 bloques, 8 cabezas) |
| Entrenamiento | `src/train_node.py`, 4 GPU, 256 redes por GPU, dos batches por actualizacion | `src/train.py`, 1 GPU, 256 redes por batch, tres ejecuciones consecutivas |
| Pasos y horas | 26.295 pasos, 5,0 horas | 13.100 pasos, 6,74 horas |
| Zoo de entrenamiento | 70.651 redes | 4.095 redes |
| Resultado en CIFAR-10 (pasos medianos hasta 66 %, imagenes de test) | 905 | 1.190 |

## Arquitectura y entrenamiento

El denoiser es un transformer (`diffusion.Denoiser`) que procesa los 126 chunks latentes de una red SmallCNN (14.666 pesos, entradas 3 x 32 x 32, 10 salidas). La variable de difusión es el desplazamiento normalizado de los latentes `u` respecto a los de su inicialización `a`: `x0 = (u - a - m) / d`, con estadísticas por coordenada `m` y `d` calculadas sobre el zoo. Se usa un schedule coseno de preservación de varianza y el denoiser predice `v`. Por cada chunk recibe como entrada el `x_t` ruidoso, el gradiente de la tarea, `a`, la posición del chunk, además del nivel de ruido y la pérdida de la tarea.

En el método del post se usa a un único nivel de ruido, `t = 0.4`, con el gradiente, la pérdida y el punto de gradiente puestos a cero: `x̂0 = D(alpha y, t = 0.4)`, y el gradiente del optimizador se propaga a través del denoiser (`src/through_denoiser.py`). El objetivo de entrenamiento es el error cuadrático de `v` más la pérdida de la tarea en la estimación limpia (peso 1). En la variante de 300M el gradiente se calcula en el punto ruidoso y se desactiva en el 10 % de los ejemplos; en la de 30M se calcula en la estimación del denoiser, incluye un input de memoria, parte de cada batch se compone de sus propios estados de optimización, incorpora un paso de Adam interno y un desenrollado de 64 pasos en las dos últimas ejecuciones.

Los zoos se construyen con redes SmallCNN entrenadas mediante la optimización latente de Theta sobre tareas aleatorias de 10 etiquetas de las clases 0-79 de CIFAR-100 (`src/make_zoo.py`). Nunca se vieron en entrenamiento las imágenes, etiquetas y redes de CIFAR-10, las clases 80-99 de CIFAR-100, las imágenes de CIFAR-100 cercanas a copias de CIFAR-10 ni SVHN. Durante el entrenamiento, `train.py` midió la precisión del modelo de 30M en CIFAR-10 (semillas 1001-1010) y en tareas de las clases 80-99 sin pasar gradientes de ellas al modelo; ambas ejecuciones se detuvieron a mano y no se registró si esas comprobaciones influyeron en el momento de parada. `train_node.py` no realiza esas comprobaciones.

## Capacidades

- Denoising en el espacio de pesos: predice el estado limpio de los latentes de una SmallCNN a partir de una versión ruidosa, con el nivel de ruido y la pérdida de la tarea como condicionamiento.
- Optimización guiada por gradiente a través del denoiser: el gradiente de la tarea se propaga a través del modelo para actuar como optimizador implícito.
- Condicionamiento por tarea: acepta el gradiente de la tarea, el punto de gradiente, la pérdida y la posición del chunk como entradas.
- Uso en un único nivel de ruido (`t = 0.4`) en el método del post, con las entradas de gradiente y pérdida anuladas.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multilingües.
- No tiene capacidades de visión, audio ni agentes multi-paso en el sentido habitual.

## Casos de uso

- Optimización de redes SmallCNN en el espacio latente de Theta-200M: el denoiser actúa como optimizador implícito para tareas de clasificación de 10 etiquetas sobre entradas 3 x 32 x 32, sustituyendo o complementando la optimización latente estándar.
- Investigación sobre la conexión entre difusión y optimización: permite reproducir el experimento del post, donde se compara el número de pasos hasta alcanzar el 66 % de precisión en CIFAR-10 entre el denoiser de 300M (905 pasos) y el de 30M (1.190 pasos).
- Aprendizaje de optimizadores (learned optimizers): el modelo sirve como caso de estudio de un optimizador aprendido cuyo gradiente se propaga a través de un denoiser, con un paso de Adam interno en la variante de 30M.
- Evaluación de transferencia fuera de dominio: el modelo se probó en siete tareas de imagen (CIFAR-10, tareas de las clases 80-99 de CIFAR-100, SVHN, MNIST, Fashion-MNIST, KMNIST y EuroSAT), lo que permite estudiar generalización a tareas no vistas durante el entrenamiento.
- Reproducción de experimentos: los scripts `src/train.py`, `src/train_node.py`, `src/make_zoo.py` y `src/convert_node_checkpoint.py`, junto con `docs/REPRODUCE.md` y `docs/NUMBERS.md`, permiten reconstruir los zoos y el entrenamiento en una o cuatro GPU.
- Estudio de coste computacional: en una H100, un paso a través del denoiser de 300M cuesta entre 3,5 y 3,9 veces un paso de optimización latente (con 50 o 1 redes a la vez), lo que permite analizar el compromiso entre coste por paso y número de pasos necesarios.
- Punto de partida para nuevos denoisers: la arquitectura y el pipeline sirven de base para entrenar denoisers sobre otras arquitecturas de red, aunque eso requiere un zoo nuevo y un denoiser nuevo.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los del post asociado, medidos en CIFAR-10 como pasos medianos hasta alcanzar el 66 % de precisión sobre imágenes de test:

| Modelo | Parametros | Pasos medianos hasta 66 % (CIFAR-10) |
|---|---|---|
| `node_26295` (300M) | 330 millones | 905 |
| `base_16x64` (30M) | 35 millones | 1.190 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo no es un modelo de lenguaje y no aplican esas métricas. El modelo se evaluó en siete tareas de imagen (CIFAR-10, tareas de clases 80-99 de CIFAR-100, SVHN, MNIST, Fashion-MNIST, KMNIST y EuroSAT), pero los números concretos de esas evaluaciones están en `docs/NUMBERS.md` y no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia de orden de magnitud, un checkpoint de 330 millones de parámetros en precisión completa ocupa aproximadamente 1,3 GB solo en pesos, más el estado del optimizador y los latentes de las redes procesadas.
- GPU recomendadas: el entrenamiento del modelo de 300M usó 4 GPU (256 redes por GPU, dos batches por actualización); el de 30M usó 1 GPU (256 redes por batch). Las mediciones de coste por paso se hicieron en H100.
- Cabe en GPU de consumo: no disponible. El modelo de 30M (35 millones de parámetros) es plausible en GPU de consumo, pero no se documenta en la información proporcionada.
- Opciones de despliegue: no se documentan servidores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI). El uso previsto es mediante PyTorch con `torch.load` sobre el checkpoint y el código del repositorio `EnriFermi/theta-diffusion`.
- Latencia y throughput: en una H100, un paso a través del denoiser de 300M cuesta entre 3,5 y 3,9 veces un paso de optimización latente, tanto con 50 redes a la vez como con 1. El tiempo de entrenamiento fue de 5,0 horas para el modelo de 300M (26.295 pasos) y 6,74 horas para el de 30M (13.100 pasos en tres ejecuciones).

## Comparativa con modelos similares

No se dispone de una comparativa con modelos de la misma categoría en la información proporcionada. La única comparación interna disponible es entre las dos variantes publicadas:

| Modelo | Parametros | Pasos medianos hasta 66 % (CIFAR-10) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `node_26295` (300M) | 330 millones | 905 | MIT | Hugging Face, `runs/node_26295/checkpoint.pt` |
| `base_16x64` (30M) | 35 millones | 1.190 | MIT | Hugging Face, `runs/base_16x64/checkpoint.pt` |

No se conocen alternativas comparables de denoisers en espacio de pesos sobre el espacio latente de Theta-200M en la información disponible.

## Limitaciones y advertencias

- Uso restringido a la SmallCNN del notebook de Theta (14.666 pesos, entradas 3 x 32 x 32, 10 salidas) dentro del espacio latente de Theta-200M. Otra arquitectura requiere un zoo nuevo y un denoiser nuevo.
- No es un modelo de lenguaje ni un modelo multimodal: no genera texto, no tiene capacidades de visión, audio, tool calling ni agentes.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el modelo opera sobre pesos de redes, no sobre datos de texto o imagen directamente.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos de texto; el riesgo relevante es que el denoiser produzca estimaciones de latentes que no correspondan a redes útiles para la tarea.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto en tokens.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- Caveat de producción: el modelo de 300M se convirtió desde un checkpoint de entrenamiento en una revisión anterior de `src/train_node.py`; esa revisión no tenía entrada para el punto de gradiente, por lo que se añadieron columnas de ceros a la capa de entrada (la función no cambia). Sus `args` contienen opciones que el `src/train_node.py` actual no tiene (`accumulate`, `grow_zoo`, `expand_at_shards`).
- Caveat de reproducibilidad: las ejecuciones del modelo de 30M se detuvieron a mano y no se registró si las comprobaciones de precisión en CIFAR-10 y clases 80-99 influyeron en el momento de parada.
- Caveat de coste: el paso por el denoiser de 300M es entre 3,5 y 3,9 veces más caro que un paso de optimización latente en H100; la ganancia está en los gradientes de la tarea, no en el tiempo.
- El repositorio no tiene descargas ni likes en el momento de la consulta, y no declara pipeline ni idiomas en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/EnriFermi/theta-diffusion
- Codigo: https://github.com/EnriFermi/theta-diffusion
- Post asociado: https://enrifermi.github.io/2026/diffusion-and-optimization/
- Theta-200M (espacio latente base): https://huggingface.co/weightspacelabs/theta-200M
