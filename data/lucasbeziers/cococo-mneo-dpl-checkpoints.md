# LucasBeziers/cococo-mneo-dpl-checkpoints

## Resumen

Este repositorio no contiene un modelo de lenguaje generativo, sino una coleccion de 20 checkpoints de modelos neuro-simbolicos de clasificacion de imagenes entrenados sobre la tarea MNIST even-odd (MN-EO). Cada modelo combina un extractor de conceptos LeNet con un razonador estilo DeepProbLog (denominado "DPL" en la model card): la entrada es un par de digitos manuscritos, la etiqueta es su suma, y los digitos individuales (los conceptos) nunca reciben supervision explicita. Los checkpoints provienen de una reproduccion del articulo "Concise and Logically Consistent Conformal Sets for Neuro-Symbolic Concept-Based Models" (arXiv 2605.18202), cuyo Table 2 se verifico sobre estos mismos pesos.

El interes del repositorio es la reproducibilidad de metodos de prediccion conformal aplicados a modelos basados en conceptos. Los metodos conformales del articulo (COCOCO y otros) se aplican despues del entrenamiento, de modo que disponer de los checkpoints permite repetir o extender el analisis conformal (otros valores de alpha, otras particiones de calibracion, nuevos metodos de revision de conjuntos) en aproximadamente un minuto por semilla en CPU, sin repetir las 200 epocas de entrenamiento.

El autor es LucasBeziers y los pesos se distribuyen bajo licencia GPL-3.0, heredada del codigo upstream. Los modelos son deliberadamente debiles como clasificadores (precision de etiqueta en torno a 0,72 y precision de concepto cercana al azar) porque su proposito es servir de banco de pruebas para analisis conformal, no de sistema de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neuro-simbolica: extractor de conceptos LeNet + razonamiento estilo DeepProbLog (DPL) |
| Parametros totales | no disponible (cada `state_dict` pesa ~250 KB, solo el encoder LeNet) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en coma flotante) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch `state_dict` (`.pth`), solo el encoder LeNet (`encoder.features.*`, `encoder.classifier.*`, 10 salidas por digito) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de modelos basados en conceptos con razonamiento neuro-simbolico: un encoder convolucional LeNet produce 10 logits por digito (distribucion sobre las clases 0-9 para cada uno de los dos digitos de entrada), y una capa de razonamiento simbolico estilo DeepProbLog combina esas distribuciones para inferir la suma. El entrenamiento se realiza de extremo a extremo con supervision solo sobre la etiqueta de suma (`--concept-supervision 0.0`), de modo que el modelo aprende representaciones de digito solo en la medida en que ayudan a predecir la suma correcta.

Los hiperparametros de entrenamiento son 200 epocas, SGD con learning rate 0,1, momentum 0,1 y batch de 32, sobre pares de digitos generados por el codigo upstream a partir de MNIST (4.299 pares de entrenamiento, 520 de validacion y 772 de test; el articulo reporta 6.720 / 1.920 / 960, una diferencia que el autor senala como limitacion). El entrenamiento se ejecuto en una NVIDIA A100 por semilla en Modal (40 GB SXM4, 80 GB SXM4 o 80 GB PCIe), con Python 3.10.20 y torch 2.6.0+cu124. Una misma semilla ejecutada en dos variantes de A100 produjo resultados conformales identicos byte a byte.

El repositorio incluye dos carpetas: `main/`, con los 10 modelos de la ejecucion de veredicto usando el codigo upstream sin modificar, y `extra-c1/`, con las mismas semillas corregido un bug del upstream (que guardaba el modelo de la ultima epoca en lugar del de mejor F1 de validacion, por no hacer `copy.deepcopy` del `state_dict`). Cada carpeta incluye un fichero `SHA256SUMS` con los hashes registrados durante las ejecuciones. Las semillas son 1011, 1213, 1415, 1617, 1819, 2021, 2223, 2425, 2627 y 2829.

## Capacidades

- Clasificacion de pares de digitos manuscritos de MNIST por su suma (tarea MNIST even-odd).
- Extraccion de distribuciones de probabilidad por digito (10 logits por cada digito del par), aunque sin supervision de concepto estas distribuciones no identifican el digito.
- Razonamiento simbolico diferenciable sobre las distribuciones de concepto para producir la prediccion de suma.
- Soporte para analisis conformal post-hoc: generacion de conjuntos de prediccion con cobertura garantizada bajo los metodos del articulo (COCOCO y otros).
- Consistencia logica de los conjuntos de concepto (reportada como 1,00 en la ejecucion principal).
- No soporta tool calling, agentes, generacion de texto, vision general, audio ni capacidades multilingues.

## Casos de uso

- Reproduccion de resultados del articulo: cargar los checkpoints de `main/` y ejecutar el pipeline conformal del upstream para verificar las cifras del Table 2 (tamano medio de conjunto de concepto 11,70 ± 1,47 frente a 12,13 ± 1,37 del articulo).
- Extension del analisis conformal con otros niveles de alpha y beta: los metodos se aplican despues del entrenamiento, por lo que basta recalibrar sobre los mismos pesos para estudiar el compromiso entre tamano de conjunto y cobertura.
- Estudio del efecto de la seleccion de modelo: comparar `main/` (ultima epoca) con `extra-c1/` (mejor F1 de validacion) para cuantificar como afecta el criterio de seleccion al rendimiento conformal.
- Desarrollo de nuevos metodos de revision de conjuntos conformales: los checkpoints sirven como banco de pruebas fijo y barato (un minuto por semilla en CPU) sobre el que evaluar propuestas alternativas.
- Docencia e investigacion en modelos neuro-simbolicos: ilustra de forma reproducible el fenomeno de que un modelo basado en conceptos sin supervision de concepto aprende representaciones internas que no coinciden con los conceptos nominales.
- Verificacion de integridad y trazabilidad: los ficheros `SHA256SUMS` permiten comprobar que los pesos usados en un analisis coinciden con los de las ejecuciones originales, util en flujos de investigacion reproducible.

## Benchmarks y rendimiento

Resultados por semilla en el split de test (ejecucion principal y experimento C1), segun la model card:

| Semilla | Precision etiqueta (main) | Precision concepto (main) | Tamano conjunto COCOCO (main) | Cobertura COCOCO (main) | Precision etiqueta (C1) | Tamano conjunto COCOCO (C1) |
|---|---|---|---|---|---|---|
| 1011 | 0,736 | 0,106 | 11,27 | 0,892 | 0,727 | 10,21 |
| 1213 | 0,713 | 0,102 | 11,04 | 0,870 | 0,708 | 9,50 |
| 1415 | 0,714 | 0,097 | 14,50 | 0,931 | 0,696 | 11,62 |
| 1617 | 0,725 | 0,046 | 11,84 | 0,904 | 0,702 | 10,75 |
| 1819 | 0,746 | 0,088 | 14,03 | 0,924 | 0,741 | 10,44 |
| 2021 | 0,724 | 0,042 | 10,69 | 0,872 | 0,730 | 10,08 |
| 2223 | 0,706 | 0,079 | 11,86 | 0,888 | 0,695 | 11,30 |
| 2425 | 0,727 | 0,146 | 10,00 | 0,857 | 0,708 | 9,98 |
| 2627 | 0,710 | 0,042 | 11,32 | 0,870 | 0,729 | 10,54 |
| 2829 | 0,716 | 0,093 | 10,46 | 0,870 | 0,732 | 10,76 |

Media sobre las 10 semillas (ejecucion principal): precision de etiqueta 0,72; conjuntos de concepto COCOCO de 11,70 ± 1,47 pares de digitos (el articulo reporta 12,13 ± 1,37), consistencia logica 1,00 y cobertura 0,89 con alpha = beta = 0,1.

## Requisitos de hardware

- Inferencia en CPU: el autor indica aproximadamente un minuto por semilla para el analisis conformal completo en CPU.
- VRAM estimada: no disponible; cada checkpoint pesa ~250 KB y el modelo LeNet es de escala MNIST, por lo que cabe en cualquier GPU consumer.
- GPU de entrenamiento: una NVIDIA A100 por semilla (40 GB SXM4, 80 GB SXM4 o 80 GB PCIe) en Modal.
- GPU consumer: cualquier GPU con soporte CUDA puede alojar el modelo; no se requiere hardware de gama alta.
- Despliegue: el codigo upstream `samuelebortolotti/conformal-nesy` en el commit `62cc3ee`, con Python 3.10 y torch 2.6.0; carga mediante `conformal.experiments.utils.load_model` o copiando el fichero a `runs/<name>/<experiment>.pth`.
- Latencia y throughput: no disponibles de forma detallada; el dato de referencia es el minuto por semilla en CPU para el pipeline conformal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| COCOCO DPL MNIST even-odd (este repositorio) | LeNet (~250 KB por checkpoint) | no aplica | Clasificacion neuro-simbolica + analisis conformal | GPL-3.0 | Hugging Face |
| Modelos del articulo original (arXiv 2605.18202) | no disponible | no aplica | Misma tarea | no disponible | No publicados en este repositorio |
| Otros checkpoints de modelos basados en conceptos (CBM, DeepProbLog) | no disponible | no aplica | Clasificacion con conceptos | variable | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Los digitos no se identifican: sin supervision de concepto, la precision de concepto es de aproximadamente 0,08, cercana al azar; no deben usarse como clasificadores de digitos MNIST.
- El modelo solo aprende lo necesario para acertar la suma, por lo que las salidas de "digito" no son interpretables como predicciones reales.
- El emparejamiento de MNIST del codigo upstream genera menos pares que los reportados en el articulo (4.299 / 520 / 772 frente a 6.720 / 1.920 / 960), lo que puede afectar a la comparacion directa con las cifras publicadas.
- La carpeta `main/` conserva la ultima epoca, no la mejor, debido al bug del upstream; para estudiar seleccion de modelo debe usarse `extra-c1/`.
- Licencia GPL-3.0: cualquier uso derivado o redistribucion debe respetar las obligaciones de copyleft de dicha licencia.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues; cualquier expectativa en ese sentido es inadecuada.
- El rendimiento conformal depende de la particion de calibracion; los resultados reportados corresponden a alpha = beta = 0,1 y a las semillas indicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LucasBeziers/cococo-mneo-dpl-checkpoints
- Articulo de referencia: https://arxiv.org/abs/2605.18202
- Codigo upstream: https://github.com/samuelebortolotti/conformal-nesy (commit `62cc3ee`)
- Space de reproduccion: https://huggingface.co/spaces/LucasBeziers/cococo-mneo-repro
- Traza del agente: https://huggingface.co/datasets/LucasBeziers/cococo-mneo-agent-trace
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
