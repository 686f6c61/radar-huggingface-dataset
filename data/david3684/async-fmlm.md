# david3684/async-fmlm

## Resumen

aFMLM (Asynchronous Flow Map Language Models) es un conjunto de checkpoints preentrenados publicados por el autor david3684 (con autores del paper adscritos a varias instituciones academicas) para el articulo presentado en ICLR 2027. El modelo aborda la generacion de texto mediante modelos de lenguaje de difusion basados en *flow matching* y *flow maps*, una familia alternativa a los transformers autorregresivos clasicos que permite generar secuencias en un solo paso (1-step generation) en lugar de decodificar token a token.

El repositorio incluye checkpoints para dos tareas concretas: razonamiento aritmetico sobre TinyGSM (GSM8K reducido) y resolucion de Sudoku en tres niveles de dificultad (easy, medium, hard). Se distribuyen tanto los profesores aFLM (*teacher*) como los estudiantes aFMLM destilados mediante distintos metodos (EB, Top-K y *algorithmic order*). El modelo es relevante como referencia de investigacion en modelos de difusion para lenguaje y destilacion de *flow maps*, no como un modelo de proposito general.

El tamano del repositorio es de 6,8 GB, la licencia es Apache 2.0 y no se proporcionan datos sobre arquitectura, numero de parametros, contexto ni idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje de difusion basado en flow matching / flow maps (no disponible el detalle interno) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints `.ckpt` (formato nativo del codigo `david3684/async-fmlm`) |

## Arquitectura y entrenamiento

La model card describe el modelo como *Asynchronous Flow Map Language Models*, una variante de los modelos de lenguaje de difusion que utiliza *flow matching* y *flow maps* para aprender trayectorias de transporte entre ruido y datos. La innovacion principal es la generacion asincrona en un solo paso: los estudiantes aFMLM se obtienen por destilacion de un profesor aFLM y producen la secuencia completa en 1-step, reduciendo el coste de inferencia frente a la decodificacion iterativa de la difusion clasica.

Los checkpoints se entrenan de forma especifica para cada tarea (TinyGSM y Sudoku en tres dificultades) y se evaluan con accuracy a 1 paso. Se ofrecen tres variantes de estudiante: EB, Top-K y *algorithmic order* (alg). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto no autorregresiva en un solo paso (1-step generation) mediante flow maps.
- Razonamiento aritmetico sobre el conjunto TinyGSM (subconjunto reducido de GSM8K).
- Resolucion de Sudoku en niveles easy, medium y hard.
- Destilacion de profesores aFLM a estudiantes aFMLM con tres estrategias (EB, Top-K, algorithmic order).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Investigacion en modelos de difusion para lenguaje: el checkpoint permite reproducir los experimentos del paper y comparar metodos de destilacion (EB, Top-K, alg) sobre las mismas tareas.
- Generacion rapida en un solo paso: util como banco de pruebas para medir latencia y calidad de la generacion 1-step frente a decodificacion iterativa.
- Razonamiento aritmetico controlado: evaluacion de modelos de difusion en problemas de matematicas de primaria (TinyGSM) para estudiar su capacidad de razonamiento multi-paso.
- Resolucion de restricciones (Sudoku): tarea estructurada donde el modelo debe respetar reglas duras, util para analizar como los flow maps manejan restricciones simbolicas.
- Destilacion de modelos: los profesores aFLM sirven como fuente para entrenar estudiantes mas rapidos, aplicable a pipelines de compresion de modelos generativos.
- Benchmark academico: base para comparar arquitecturas de difusion frente a transformers autorregresivos en tareas de razonamiento.

## Benchmarks y rendimiento

Resultados de accuracy a 1 paso publicados en la model card:

| Dataset | Modelo | Checkpoint | 1-step Acc. |
|---|---|---|---|
| GSM8K (TinyGSM) | aFLM teacher | `tinygsm/teachers/aflm.ckpt` | — |
| GSM8K (TinyGSM) | aFMLM (EB) | `tinygsm/students/eb.ckpt` | 11,45 % |
| GSM8K (TinyGSM) | aFMLM (Top-K) | `tinygsm/students/topk.ckpt` | 10,46 % |
| Sudoku (Easy) | aFLM teacher | `sudoku/teachers/aflm_easy.ckpt` | — |
| Sudoku (Easy) | aFMLM (EB) | `sudoku/students/eb_easy.ckpt` | 78,85 % |
| Sudoku (Easy) | aFMLM (Top-K) | `sudoku/students/topk_easy.ckpt` | 83,30 % |
| Sudoku (Easy) | aFMLM (Alg. order) | `sudoku/students/alg_easy.ckpt` | 84,45 % |
| Sudoku (Medium) | aFLM teacher | `sudoku/teachers/aflm_medium.ckpt` | — |
| Sudoku (Medium) | aFMLM (EB) | `sudoku/students/eb_medium.ckpt` | 62,45 % |
| Sudoku (Medium) | aFMLM (Top-K) | `sudoku/students/topk_medium.ckpt` | 55,90 % |
| Sudoku (Medium) | aFMLM (Alg. order) | `sudoku/students/alg_medium.ckpt` | 49,75 % |
| Sudoku (Hard) | aFLM teacher | `sudoku/teachers/aflm_hard.ckpt` | — |
| Sudoku (Hard) | aFMLM (EB) | `sudoku/students/eb_hard.ckpt` | 14,40 % |
| Sudoku (Hard) | aFMLM (Top-K) | `sudoku/students/topk_hard.ckpt` | 18,10 % |
| Sudoku (Hard) | aFMLM (Alg. order) | `sudoku/students/alg_hard.ckpt` | 11,00 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 6,8 GB en total, pero ese tamano agrega todos los checkpoints y no permite inferir la huella de un checkpoint individual.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el codigo oficial es `github.com/david3684/async-fmlm`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la informacion proporcionada. Los modelos de difusion para lenguaje mas conocidos (como los de la familia de *diffusion language models* de investigacion) no se mencionan en la model card, por lo que no se puede establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de investigacion: los checkpoints estan entrenados para tareas especificas (TinyGSM y Sudoku) y no son modelos de proposito general.
- Rendimiento muy bajo en TinyGSM (en torno al 10-11 % de accuracy a 1 paso), lo que limita su uso fuera de experimentos.
- El rendimiento en Sudoku cae drasticamente en dificultad hard (entre el 11 % y el 18 %), lo que indica poca robustez en tareas complejas.
- No se documentan sesgos, idiomas soportados ni comportamiento en dominios abiertos.
- Riesgo de alucinacion y de generacion de secuencias invalidas no evaluado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta pensado para produccion.
- Requiere el codigo del repositorio `david3684/async-fmlm` para cargar los checkpoints `.ckpt`; no hay integracion documentada con frameworks de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/david3684/async-fmlm
- Paper (arXiv): https://arxiv.org/abs/2610.42018
- Codigo: https://github.com/david3684/async-fmlm
