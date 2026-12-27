# finetunes/cnn_from_scratch_mnist-seed_16

## Resumen

`cnn_from_scratch_mnist-seed_16` es una red neuronal convolucional (CNN) pequena de 1.199.882 parametros entrenada desde cero sobre el conjunto de datos MNIST para clasificacion de imagenes de digitos manuscritos (28x28, escala de grises, 10 clases). El modelo lo publica el usuario `finetunes` dentro de una familia de 20 ejecuciones identicas (semillas 0-19) que solo difieren en la semilla aleatoria, pensadas para estudiar la variacion entre semillas.

Es relevante ahora porque emplea una arquitectura y un entrenamiento extremadamente ligeros (10 epochs, batch 128, Adam con lr 0.001 y StepLR gamma 0.7) junto con artefactos de evaluacion completos: los logits del conjunto de test en orden del dataset y las embeddings de entrada de la ultima capa lineal en float16. Esto lo convierte en un caso de estudio util de reproducibilidad (semilla global fija, algoritmos deterministas, versiones de paquetes y commit de codigo documentados) mas que en un modelo de proposito general.

Alcanza una precision de test de 0.9920 declarada por el autor sobre 10.000 imagenes del split de test de MNIST, con licencia MIT y pesos en formato safetensors/PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional (conv32-conv64-pool-fc128-fc10, dropout 0.25/0.5) |
| Parametros totales | 1.199.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada fija 1x28x28) |
| Tipos de cuantizacion | no disponible (no se documentan) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch, libreria `pytorch`) |

## Arquitectura y entrenamiento

La red es una CNN clasica para imagenes de un canal: dos capas convolucionales (32 y 64 filtros), max pooling, una capa completamente conectada de 128 unidades con dropout 0.25 y una capa final de 10 unidades con dropout 0.5. La entrada esperada son tensores `(batch, 1, 28, 28)` en `[0, 1]`, normalizados con media 0.1307 y desviacion tipica 0.3081 (los valores tipicos de MNIST).

El entrenamiento se realizo durante 10 epochs con batch de 128, optimizador Adam a lr 0.001 y StepLR con gamma 0.7, usando el dataset `ylecun/mnist` en el commit `77f3279092a1c1579b2250db8eafed0ad422088c`. La reproducibilidad esta documentada: semilla global 16 (Python, numpy, torch, inicializacion, dropout y orden de datos), commit del repo `a7a435d982a734732e9a7c268fb509f26012785d`, hardware NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, y versiones fijadas de accelerate 1.16.0, datasets 5.2.0, huggingface-hub 2.8.0, numpy 2.5.5, scikit-learn 1.10.0, torch 2.16.0 y transformers 5.27.1. Los algoritmos deterministas estan habilitados, aunque la igualdad bit a bit solo se garantiza con el mismo hardware y stack de software.

No se documenta uso de RLHF, DPO ni datos adicionales: el entrenamiento es puramente supervisado con cross-entropy implicita en la tarea de clasificacion.

## Capacidades

- Clasificacion de imagenes en 10 clases: digitos manuscritos del 0 al 9 sobre imagenes de 28x28 en escala de grises.
- Salida de logits por imagen; la model card publica `eval_logits.npy` (conjunto de test en orden del dataset) y `eval_embeddings.npy` (float16, entrada de la ultima capa lineal).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplicable; no disponible.
- Capacidades especiales: no dispone de modo thinking, vision general no MNIST, audio ni generacion de texto.

## Casos de uso

- Estudio de variabilidad entre semillas: la familia de 20 ejecuciones (semillas 0-19) permite analizar la dispersion de la precision en test y la varianza de los logits para una misma arquitectura y configuracion, comparando directamente los ficheros `eval_logits.npy`.
- Validacion de infraestructura de entrenamiento reproducible: sirve como prueba de humo para verificar que un entorno con versiones fijadas (torch 2.16.0, CUDA 13.2) reproduce los resultados documentados.
- Docencia y prototipado de vision por computador: con 1,2 M de parametros y 10 epochs de entrenamiento, es adecuado para ilustrar el ciclo completo entrenamiento-evaluacion en practicas de deep learning.
- Extraccion de embeddings para clustering o analisis de representaciones: el fichero `eval_embeddings.npy` permite comparar la geometria del espacio de caracteristicas entre semillas o entrenar clasificadores lineales sobre la penultima capa.
- Clasificacion de digitos en aplicaciones de bajo coste: el modelo cabe con holgura en CPU o GPU consumer y se puede desplegar como componente de lectura de formularios o codigos postales si el dominio de entrada es similar a MNIST.
- Analisis de robustez y calibracion: al disponer de logits completos por imagen, es facil calcular curvas de confianza, matrices de confusion o metricas de calibracion sin re-ejecutar la inferencia.
- Benchmark de herramientas de despliegue: modelo pequeno y determinista util para comparar latencia y precision entre runtimes (PyTorch, ONNX, etc.) en pruebas de integracion continua.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index), no verificados:

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Image Classification | ylecun/mnist (MNIST) | test | accuracy | 0.992 (0.9920) |

Metricas: 10.000 imagenes de test. El campo `verified` del model-index es `false`. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; con 1.199.882 parametros en float32 los pesos ocupan aproximadamente 4,8 MB, y en float16 unos 2,4 MB. El coste dominante es el batch de entrada.
- GPU recomendadas: cualquier GPU con CUDA, incluida una NVIDIA GeForce RTX 5070 Ti usada en el entrenamiento; el modelo cabe en GPUs consumer muy basicas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU, dado su tamano de 1,2 M de parametros y entradas de 28x28.
- Opciones de despliegue: inferencia nativa en PyTorch (`MnistCNN.from_pretrained`) con la libreria `transformers` (5.27.1 documentada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Precision MNIST (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_16 | 1.199.882 | 1x28x28 | 0.992 | MIT | Hugging Face (pytorch, safetensors) |
| Otras ejecuciones de la familia (seeds 0-19) | 1.199.882 | 1x28x28 | no disponible en la informacion | MIT | misma familia, solo difiere la semilla |
| Otras CNN clasicas para MNIST | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos en la informacion proporcionada sobre modelos alternativos concretos (por ejemplo, LeNet o ResNet de juguete sobre MNIST); cualquier comparacion cuantitativa seria especulativa.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica digitos manuscritos en imagenes de 28x28 de un canal; no es un modelo de vision general ni de texto.
- Riesgo de alucinacion: en clasificacion no genera texto, pero puede asignar clases erroneas con alta confianza en imagenes fuera de distribucion (por ejemplo, ruido o digitos con estilos muy distintos a MNIST).
- Sesgos conocidos: hereda la distribucion de MNIST (digitos alineados y centrados, trazo grueso, cifras occidentales), lo que limita su uso con otros alfabetos, escalas o trazos.
- Precisión declarada no verificada: el model-index marca `verified: false`, por lo que el valor 0.9920 es un dato del autor no comprobado de forma independiente.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantizo en el mismo hardware (RTX 5070 Ti) y stack (CUDA 13.2, cuDNN 92801, mismas versiones de librerias); otros entornos pueden variar en las ultimas cifras.
- Restricciones de licencia: MIT permite uso comercial y modificacion con atribucion; no hay restricciones adicionales documentadas.
- Uso en produccion: sin datos de benchmarks de latencia, sin documentacion de cuantizacion ni soporte de runtimes de alto rendimiento; solo adecuado en escenarios muy acotados.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_16
- Dataset MNIST referenciado: https://huggingface.co/datasets/ylecun/mnist
- Codigo de entrenamiento: incluido en el repositorio del modelo (`training/`, modelo `training/models/cnn_from_scratch_mnist/model.py`), accesible desde la URL de Hugging Face
