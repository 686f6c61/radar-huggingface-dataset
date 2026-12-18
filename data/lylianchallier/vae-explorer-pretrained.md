# LylianChallier/vae-explorer-pretrained

## Resumen

`LylianChallier/vae-explorer-pretrained` es una coleccion de autoencoders variacionales (VAE) convolucionales pequenos, preentrenados y publicados como pesos listos para usar por LylianChallier. Incluye tres variantes de la familia: VAE clasico (Kingma & Welling, 2014), β-VAE (Higgins et al., 2017) y σ-VAE (Rybkin et al., 2021), entrenadas sobre MNIST, Fashion-MNIST y CIFAR-10 con dimensiones latentes de 2, 16 y 128.

El proposito del repositorio es servir de soporte a la aplicacion VAE Explorer, una demo interactiva en Streamlit para explorar el espacio latente, reconstrucciones y muestras. No es un modelo de lenguaje ni un modelo fundacional: es un conjunto de checkpoints de vision generativa de escala muy reducida, pensado para docencia, experimentacion y comparacion de funciones de perdida.

Su relevancia es practica para quien quiera reproducir o ensenar VAEs sin entrenar desde cero: el repositorio incluye manifiesto con configuraciones y metricas, curvas de perdida, latentes precalculados, imagenes de reconstruccion y muestras, y los conjuntos de test fijos usados por la aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE convolucional (encoder/decoder CNN) con tres variantes: VAE, β-VAE y σ-VAE |
| Parametros totales | no disponible (el repo ocupa 0.0 GB y no se publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; pesos en fp16 cuando el error del decoder es inferior a 1e-3 |
| Idiomas soportados | no aplica (modelo de imagenes) |
| Licencia | MIT |
| Formato de pesos | safetensors (`<name>/weights.safetensors`) |

## Arquitectura y entrenamiento

Cada checkpoint es un VAE convolucional con encoder y decoder simetricos, salida del decoder con activacion tanh y pixeles escalados al rango [-1, 1]. Se entrenaron tres objetivos distintos: VAE con error cuadratico sumado mas termino KL; β-VAE con el mismo error cuadratico pero ponderando el KL por un factor β (valores 0.5, 4 y 10); y σ-VAE con log-verosimilitud gaussiana negativa y varianza analitica mas KL.

El entrenamiento uso Adam con tasa de aprendizaje 1e-3 y parada temprana sobre la perdida de test, conservando los pesos de la mejor epoca. Las dimensiones latentes exploradas son 2, 16 y 128, y los conjuntos de datos son MNIST, Fashion-MNIST y CIFAR-10 (28x28 en gris para los dos primeros, 32x32 RGB para CIFAR-10). La tabla de modelos del repositorio documenta, para cada checkpoint, epocas mejoradas/totales, MSE de test por pixel, KL en nats por imagen y la perdida propia de cada objetivo.

## Capacidades

- Reconstruccion de imagenes de MNIST, Fashion-MNIST y CIFAR-10 a partir de su representacion latente.
- Generacion de muestras nuevas por muestreo de la prior latente.
- Codificacion de imagenes a medias posteriores (latentes) y decodificacion inversa.
- Exploracion del espacio latente: interpolacion y visualizacion 2D mediante PCA cuando la dimension latente supera 2.
- Comparacion controlada de objetivos de entrenamiento (VAE, β-VAE, σ-VAE) sobre los mismos datos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de razonamiento ni de procesamiento de audio o video.

## Casos de uso

- Docencia de modelos generativos: usar los checkpoints de MNIST con latente de 2 dimensiones para mostrar en clase la interpolacion en el espacio latente y el efecto de β sobre la regularizacion, sin necesidad de entrenar.
- Estudio de descomposicion de caracteristicas: comparar los β-VAE con β=0.5, 4 y 10 sobre Fashion-MNIST para ilustrar el compromiso entre reconstruccion (MSE de test de 0.0112 a 0.0274) y compacidad del latente (KL de 27.82 a 4.61 nats).
- Prototipado de interfaces de exploracion: integrar los pesos en una aplicacion Streamlit o notebook para visualizar reconstrucciones y muestras con los ficheros `reconstructions.png` y `samples.png` ya generados.
- Evaluacion de funciones de perdida: emplear los σ-VAE como referencia frente a VAE y β-VAE en CIFAR-10 con latente de 128, donde el σ-VAE alcanza un MSE de 0.0046 frente a 0.0095 del VAE.
- Generacion de datos sinteticos de baja resolucion para pruebas: muestrear imagenes de digitos o prendas a partir de la prior para validar pipelines de carga o preprocesado antes de usar datos reales.
- Reproduccion de experimentos academicos: usar los `losses.json`, `metrics.json` y `manifest.json` como linea base para comparar nuevas variantes de VAE sobre los mismos conjuntos de test fijos.

## Benchmarks y rendimiento

Metricas de test publicadas por el autor (MSE por pixel en [0, 1]; KL en nats por imagen). La perdida de test no es comparable entre tipos de modelo porque cada uno optimiza un objetivo distinto.

| Modelo | Dataset | Tipo | β | Latente | Test MSE | Test KL | Epocas (mejor/total) |
|---|---|---|---|---|---|---|---|
| `mnist-vae-z16` | MNIST | VAE | 1 | 16 | 0.0096 | 26.24 | 65/70 |
| `mnist-betavae-b0.5-z16` | MNIST | β-VAE | 0.5 | 16 | 0.0080 | 33.93 | 60/65 |
| `mnist-betavae-b4-z16` | MNIST | β-VAE | 4 | 16 | 0.0193 | 12.42 | 37/42 |
| `mnist-sigmavae-z16` | MNIST | σ-VAE | 1 | 16 | 0.0067 | 56.04 | 37/42 |
| `fashion-mnist-vae-z16` | Fashion-MNIST | VAE | 1 | 16 | 0.0125 | 19.73 | 58/63 |
| `fashion-mnist-betavae-b4-z16` | Fashion-MNIST | β-VAE | 4 | 16 | 0.0197 | 8.65 | 31/36 |
| `cifar10-vae-z128` | CIFAR-10 | VAE | 1 | 128 | 0.0095 | 66.73 | 35/40 |
| `cifar10-betavae-b0.5-z128` | CIFAR-10 | β-VAE | 0.5 | 128 | 0.0071 | 105.44 | 43/48 |
| `cifar10-sigmavae-z128` | CIFAR-10 | σ-VAE | 1 | 128 | 0.0046 | 283.36 | 38/43 |

No se han publicado resultados de benchmarks estandar (FID, IS, precision/recall) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los casos; el repo completo ocupa 0.0 GB y los modelos son CNN pequenas sobre imagenes de 28x28 o 32x32.
- GPU recomendadas: cualquier GPU consumer o incluso CPU; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos cientos de MB libres, y en CPU sin problema.
- Opciones de despliegue: carga directa con PyTorch mediante el paquete `vae_explorer` del repositorio de GitHub (`pt.load_manifest()` y `pt.load_model(...)`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; por el tamano de los modelos se espera inferencia en milisegundos en CPU y sub-milisegundo en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LylianChallier/vae-explorer-pretrained` | no disponible | no aplica | MSE de test entre 0.0046 y 0.0465 segun dataset y variante | MIT | Hugging Face, 0 descargas, 0 likes |
| VAE de referencia de Kingma & Welling (2014) | no disponible | no aplica | no disponible | no disponible | implementaciones multiples en la literatura |
| β-VAE de Higgins et al. (2017) | no disponible | no aplica | no disponible | no disponible | implementaciones multiples en la literatura |
| σ-VAE de Rybkin et al. (2021) | no disponible | no aplica | no disponible | no disponible | implementaciones multiples en la literatura |

No se dispone de comparativas numericas con otros repositorios de VAEs preentrenados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision de baja resolucion: solo maneja imagenes de 28x28 en gris (MNIST, Fashion-MNIST) o 32x32 RGB (CIFAR-10); no es escalable a imagenes de mayor resolucion sin reentrenar.
- No es un modelo de lenguaje: no procesa texto, no tiene contexto y no soporta generacion de codigo, razonamiento ni agentes.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni de validacion por terceros.
- Las perdidas de test no son comparables entre VAE, β-VAE y σ-VAE porque cada variante optimiza un objetivo distinto; solo el MSE y el KL son comparables entre checkpoints.
- Los pesos se guardan en fp16 cuando el error del decoder es inferior a 1e-3; en esos casos puede haber diferencias numericas menores frente al entrenamiento en precision completa.
- La licencia MIT cubre los pesos, pero los datos de entrenamiento (MNIST, Fashion-MNIST, CIFAR-10) mantienen sus propias licencias, que deben respetarse en cualquier uso derivado.
- No hay informacion sobre sesgos, alucinacion ni evaluacion cualitativa de las muestras generadas.
- No se documenta el numero de parametros ni el detalle exacto de las capas del encoder y decoder en la model card; habria que consultar el repositorio de GitHub para obtenerlos.

## Enlaces

- Hugging Face: https://huggingface.co/LylianChallier/vae-explorer-pretrained
- Codigo, script de entrenamiento y definiciones de modelos: https://github.com/LylianChallier/VAEs
- Aplicacion VAE Explorer (Streamlit): https://lylianchallier-vae.streamlit.app/
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
- Dataset Fashion-MNIST: https://huggingface.co/datasets/zalando-datasets/fashion_mnist
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
