# EliaImmanuelAuer/autoencoders-fashion-mnist-two-in-one

## Resumen

El modelo `EliaImmanuelAuer/autoencoders-fashion-mnist-two-in-one` es un autoencoder totalmente conectado para Fashion-MNIST que comprime el codigo latente de 16 numeros del modelo base en 8 numeros mediante una capa denominada TwoInOne. No es un modelo de lenguaje: es un autoencoder de imagenes de 28 x 28 pixeles en escala de grises, desarrollado por Elia Immanuel Auer como experimento de compresion de representaciones latentes. El modelo combina dos autoencoders entrenados por separado sin reentrenar el modelo anfitrion (host).

La relevancia es experimental y educativa: demuestra que se puede reducir a la mitad el tamano del codigo latente de un autoencoder ya entrenado insertando una capa aprendida que mapea pares de valores latentes a un unico valor y viceversa. El coste es un aumento del error cuadratico medio (MSE) de reconstruccion de 0,01011 a 0,02628 sobre las 10.000 imagenes de test de Fashion-MNIST, es decir, un factor de 2,6.

El modelo tiene 1.089.859 parametros totales, un unico idioma declarado (ingles, por la documentacion) y licencia MIT. No es un modelo generativo de texto ni soporta instrucciones, tool calling ni razonamiento; su unica funcion es codificar y reconstruir imagenes de Fashion-MNIST.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder totalmente conectado (MLP) con capa TwoInOne de compresion latente |
| Parametros totales | 1.089.859 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 784 pixeles, 28 x 28) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de vision; la model card esta en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 4,4 MB) |

## Arquitectura y entrenamiento

El modelo encadena cinco etapas. Primero, un encoder anfitrion 784 → 512 → 256 → 16 con ReLU y batch norm, tomado del modelo `sudo-paras-shah/autoencoders-fashion-mnist` (fichero `ae_mse_adam_latent16.pth`, commit `d4516af`). Segundo, una estandarizacion de cada uno de los 16 valores del codigo a media 0 y varianza 1 sobre las 60.000 imagenes de entrenamiento, almacenada en los buffers `mean` y `std`. Tercero, el encoder TwoInOne `f`, que agrupa los valores en pares (z1, z2), (z3, z4), ..., (z15, z16) y mapea cada par R² → R¹⁰²⁴ → ReLU → R, produciendo 8 numeros. Cuarto, el decoder TwoInOne `g`, que mapea cada numero de vuelta a un par R → R¹⁰²⁴ → ReLU → R². Quinto, una desestandarizacion y el decoder anfitrion 16 → 256 → 512 → 784 con ReLU, batch norm y salida sigmoide.

El autoencoder TwoInOne (anchura oculta 1.024, 8.195 parametros) se entreno sobre muestras de una gaussiana estandar en R² con Adam a 1e-3 durante 20 epocas de 400 pasos (batch 256), alcanzando un MSE de test de 0,208 por coordenada. En el modelo completo, los valores estandarizados del codigo se recuperan con un MSE de 0,198, de modo que la capa conserva aproximadamente el 80 % de la varianza de cada par. No hubo reentrenamiento del modelo anfitrion ni RLHF/DPO; el entrenamiento se limita a la capa TwoInOne. El dataset es Fashion-MNIST (60.000 imagenes de entrenamiento y 10.000 de test, 28 x 28 en escala de grises, 10 clases de prendas).

## Capacidades

- Codificacion de imagenes Fashion-MNIST de 28 x 28 pixeles a un vector latente de 8 numeros (`model.encode`).
- Reconstruccion de imagenes a partir del codigo latente de 8 numeros (`model.decode`), con salida de 784 valores en [0, 1].
- Compresion de representaciones: reduce a la mitad el tamano del codigo latente respecto al modelo anfitrion (16 → 8).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision mas alla de Fashion-MNIST, audio ni ninguna capacidad generativa.

## Casos de uso

- Docencia y experimentacion con autoencoders: sirve para ilustrar como una capa aprendida puede comprimir un espacio latente ya entrenado sin reentrenar el modelo completo, comparando el MSE antes y despues.
- Investigacion sobre compresion de representaciones: permite estudiar la perdida de informacion al reducir el cuello de botella latente de 16 a 8 dimensiones, con metricas concretas de MSE (0,01011 frente a 0,02628).
- Prueba de conceptos de capas de cuello de botella: util para validar la idea de mapear pares de valores latentes a un unico valor en otros autoencoders o dominios antes de escalar el experimento.
- Benchmark educativo de reconstruccion en Fashion-MNIST: sirve como referencia minima (1,09 M de parametros, 4,4 MB de pesos) para comparar arquitecturas de autoencoder en un conjunto de datos estandar.
- Analisis de la varianza retenida por una capa de compresion: el modelo documenta que la capa TwoInOne conserva cerca del 80 % de la varianza de cada par, lo que permite estudiar el equilibrio entre tasa de compresion y fidelidad.
- Integracion en cuadernos de PyTorch: al cargarse con `CombinedAutoEncoder.from_pretrained("model.safetensors")` y requerir solo PyTorch y safetensors, es adecuado para demostraciones en notebooks sin infraestructura de GPU.

## Benchmarks y rendimiento

Los unicos datos publicados son el MSE de reconstruccion sobre Fashion-MNIST, medido sobre los pixeles en [0, 1]:

| Modelo | Tamano del codigo | MSE de test | MSE de entrenamiento |
|---|---|---|---|
| Modelo anfitrion solo (`ae_mse_adam_latent16`) | 16 | 0,01011 | 0,00950 |
| Este modelo | 8 | 0,02628 | 0,02602 |

Ademas, la capa TwoInOne por si sola alcanza un MSE de test de 0,208 por coordenada sobre la gaussiana estandar en R², y en el modelo completo los valores estandarizados del codigo se recuperan con un MSE de 0,198. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ningun otro benchmark de lenguaje, porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan 4,4 MB y el modelo tiene 1,09 M de parametros, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquiera; no requiere A100, H100 ni RTX 4090. Una GPU integrada o la CPU son suficientes.
- Cabe en GPU consumer: si, en todas las disponibles actualmente (GTX 1050, RTX 3060, RTX 4090, etc.), con un uso de memoria despreciable.
- Opciones de despliegue: PyTorch con safetensors mediante la clase `CombinedAutoEncoder` incluida en `modeling.py`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo, la inferencia por lote es del orden de milisegundos en CPU y microsegundos en GPU, pero no se han publicado mediciones.
- El modelo debe permanecer en modo eval, ya que las capas de batch norm usan sus estadisticas almacenadas.

## Comparativa con modelos similares

| Modelo | Parametros | Codigo latente | MSE de test (Fashion-MNIST) | Licencia |
|---|---|---|---|---|
| Este modelo | 1.089.859 | 8 | 0,02628 | MIT |
| `sudo-paras-shah/autoencoders-fashion-mnist` (`ae_mse_adam_latent16`) | no disponible | 16 | 0,01011 | MIT |

No se dispone de informacion sobre otros autoencoders comparables de Fashion-MNIST con codigo latente de 8 dimensiones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a instrucciones y no soporta tool calling ni agentes.
- Dominio muy restringido: solo procesa imagenes de 28 x 28 pixeles en escala de grises del conjunto Fashion-MNIST; no generaliza a otras resoluciones ni a imagenes en color.
- Perdida de fidelidad: la compresion de 16 a 8 numeros multiplica por 2,6 el MSE de reconstruccion (de 0,01011 a 0,02628) y la capa TwoInOne solo conserva cerca del 80 % de la varianza de cada par.
- Riesgo de sobreajuste al conjunto de datos: el MSE de entrenamiento (0,02602) es practicamente identico al de test (0,02628), lo que sugiere poca capacidad de generalizacion mas alla de Fashion-MNIST.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; el repositorio incluye los avisos de copyright de ambos modelos.
- Para produccion: no esta pensado para tareas reales de compresion de imagenes; su uso razonable es educativo o de investigacion.
- La model card esta en ingles y declara el idioma `en`, aunque el modelo no procesa texto.
- El modelo fue creado y actualizado en diciembre de 2026 segun los metadatos de Hugging Face, con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EliaImmanuelAuer/autoencoders-fashion-mnist-two-in-one
- Modelo base: https://huggingface.co/sudo-paras-shah/autoencoders-fashion-mnist
- Repositorio GitHub del experimento: https://github.com/EliaImmanuelAuer/TwoInOne
- Arquitectura del modelo anfitrion (paras-dl-lab, lab08): https://github.com/sudo-paras-shah/paras-dl-lab/tree/main/lab08
- Dataset Fashion-MNIST: https://huggingface.co/datasets/zalando-datasets/fashion_mnist
