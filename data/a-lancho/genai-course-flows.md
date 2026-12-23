# a-lancho/genAI-course-flows

## Resumen

`a-lancho/genAI-course-flows` es un repositorio de pesos entrenados para los cuadernos de laboratorio del curso de Deep Learning de la Universidad Carlos III de Madrid, impartido por Alejandro Lancho y Pablo M. Olmos. No es un modelo de lenguaje generativo al uso, sino una coleccion de tres checkpoints de modelos de normalizing flows aplicados al conjunto de datos MNIST (digitos manuscritos en escala de grises de 28x28 pixeles).

El repositorio contiene un transformer flow condicional por clase entrenado con ruido gaussiano, la misma arquitectura entrenada sin ruido anadido, y un modelo Glow multiescala. Su proposito es didactico: permitir que los estudiantes descarguen los pesos y ejecuten los cuadernos del curso sin tener que entrenar desde cero.

Es relevante unicamente en el ambito de la ensenanza de modelos generativos basados en likelihood exacta, no como modelo de proposito general. No tiene pipeline declarado, no soporta texto ni lenguajes naturales, y su repo ocupa 0.0 GB segun los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Normalizing flows (transformer flow condicional por clase y Glow multiescala) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagenes, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

Se distribuyen tres ficheros de pesos: `transformer_flow_mnist.pt` corresponde a un transformer flow condicional por clase entrenado con ruido gaussiano anadido a las entradas; `transformer_flow_mnist_no_noise.pt` es el mismo modelo entrenado sin ese ruido; y `glow_mnist.pt` implementa un Glow multiescala. La red condicionadora del Glow sigue la implementacion de los tutoriales de Deep Learning de la Universidad de Amsterdam de Phillip Lippe, publicados bajo licencia MIT.

El entrenamiento se realiza sobre `ylecun/mnist`, el conjunto estandar de 60.000 imagenes de entrenamiento y 10.000 de test de digitos manuscritos. No se especifican en la model card el numero de parametros, el numero de pasos de entrenamiento, el tamano de lote ni detalles del optimizador. El codigo de los modelos reside en los cuadernos del curso enlazados, no en el repositorio de Hugging Face.

## Capacidades

- Modelado generativo de imagenes de digitos manuscritos 28x28 en escala de grises mediante normalizing flows.
- Estimacion exacta de la densidad (log-likelihood) gracias a la invertibilidad de los flujos, algo que no ofrecen los modelos de difusion o las GAN.
- Muestreo generativo de nuevas imagenes de digitos a partir de ruido gaussiano.
- Generacion condicionada por clase en el caso del transformer flow (digitos 0-9).
- Evaluacion comparativa entre arquitecturas (transformer flow frente a Glow multiescala) y entre regimenes de entrenamiento (con y sin ruido).
- No soporta generacion de texto, codigo, tool calling, agentes, vision general, audio ni capacidades multilingues.

## Casos de uso

- Docencia de modelos generativos: los estudiantes del curso de Deep Learning de la UC3M descargan los pesos para ejecutar los cuadernos sin reentrenar, centrando la practica en analizar el flujo, la invertibilidad y la verosimilitud.
- Estudio de likelihood exacta: comparar la log-verosimilitud reportada por un transformer flow y por Glow sobre el mismo conjunto de test permite ilustrar las diferencias entre familias de flujos.
- Analisis del efecto del ruido en el entrenamiento: los dos checkpoints del transformer flow (con y sin ruido) permiten estudiar como la regularizacion por ruido afecta a la calidad de las muestras y a la densidad aprendida.
- Generacion condicional de digitos: el transformer flow condicional por clase permite muestrear un digito concreto y visualizar la distribucion aprendida para cada clase.
- Experimentos de inversion y edicion: al ser flujos invertibles, se puede mapear una imagen real al espacio latente, modificarla y reconstruirla para estudiar la estructura del espacio latente.
- Material de referencia para cursos y talleres: el repositorio sirve como punto de partida reproducible para practicas de normalizing flows con licencia MIT, sin restricciones de uso academico.
- Comparacion de arquitecturas en un entorno controlado: Glow multiescala frente a transformer flow sobre el mismo dataset y tarea permite discutir compromisos entre profundidad, coste computacional y calidad de muestras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye valores de log-likelihood, FID, ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de modelos sobre MNIST 28x28, el consumo esperado es bajo y cabe en cualquier GPU consumer, aunque no se especifica cifra.
- GPU recomendadas: no disponible; el entrenamiento e inferencia de flujos sobre MNIST son viables en GPU consumer (por ejemplo, RTX 3060 o superiores) y probablemente en CPU, aunque no se documenta.
- Cabe en GPU consumer: si, segun el tipo de modelo y dataset, aunque no hay datos explicitos de memoria.
- Opciones de despliegue: los pesos son ficheros `.pt` de PyTorch y se cargan desde los cuadernos del curso; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros repositorios de normalizing flows ni con modelos de generacion de imagenes de referencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no tiene tokenizador ni ventana de contexto, y no debe evaluarse con benchmarks de LLM.
- Dominio muy restringido: solo modela digitos manuscritos MNIST de 28x28 en escala de grises; no generaliza a otras imagenes ni resoluciones.
- Ausencia de metricas: no se publican resultados de calidad (log-likelihood, FID) ni detalles de entrenamiento, lo que impide evaluar su rendimiento de forma objetiva.
- Modelo con fines educativos: su uso previsto es academico; no esta pensado para produccion ni para aplicaciones comerciales de generacion de imagenes.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero la red condicionadora del Glow deriva de los tutoriales de UvA de Phillip Lippe, tambien bajo MIT, por lo que conviene mantener la atribucion correspondiente.
- Repositorio sin pipeline declarado y con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- El codigo de los modelos no esta en el repositorio de Hugging Face, sino en los cuadernos externos del curso; sin ellos, los pesos son dificiles de reutilizar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/a-lancho/genAI-course-flows
- Curso Deep Learning UC3M: https://deeplearninguc3m.github.io
- Dataset MNIST (ylecun/mnist): https://huggingface.co/datasets/ylecun/mnist
- Tutoriales UvA Deep Learning (Phillip Lippe): https://github.com/phlippe/uvadlc_notebooks
