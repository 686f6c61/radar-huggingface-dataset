# BerenWuuuuu/SepDiff

## Resumen

SepDiff (Self-Encoding Parameter Diffusion for Learning Latent Semantics) es un metodo de difusion de parametros publicado en KDD 2025 por Zhangkai Wu, Xuhui Fan, Jin Li, Zhilin Zhao, Hui Chen y Longbing Cao. El repositorio `BerenWuuuuu/SepDiff` contiene los checkpoints de una reimplementacion del metodo sobre Bayesian Flow Networks (BFN), orientada a generacion de imagenes y aprendizaje de representaciones latentes. No es un modelo de lenguaje: es un conjunto de pesos para un pipeline de difusion generativa de imagenes.

La relevancia de esta publicacion es acotada: se trata de una reimplementacion no oficial, con cambios en la arquitectura y un prior latente para generacion incondicional, por lo que los resultados difieren de los reportados en el paper original. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 4,3 GB repartido entre multiples checkpoints (CelebA-64, FFHQ-64, CIFAR-10, bMNIST y bFashionMNIST).

El interes practico esta en reproducir o extender el trabajo de difusion de parametros sobre BFN con datasets de imagenes de baja resolucion (32x32 y 64x64). Para quienes trabajen en generacion de imagenes con metodos alternativos a los modelos de difusion convencionales, estos checkpoints permiten arrancar sin reentrenar desde cero, siempre respetando las restricciones de licencia que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bayesian Flow Networks (BFN) con difusion de parametros (SepDiff) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (generacion de imagenes) |
| Licencia | Apache 2.0 para el codigo; checkpoints de CelebA y FFHQ solo para investigacion no comercial |
| Formato de pesos | `.pt` (PyTorch), acompanados de ficheros `.yaml` de configuracion |

## Arquitectura y entrenamiento

SepDiff aplica difusion de parametros sobre Bayesian Flow Networks. En lugar de difundir directamente sobre los pixeles o sobre un espacio latente convencional, el metodo modela la evolucion de los parametros de una distribucion generativa, lo que permite aprender semantica latente de forma auto-codificada. El repositorio incluye, por cada dataset, un checkpoint del modelo SepDiff y un prior latente entrenado con DDPM (`*_latent_ddpm.pt`) que se usa para generacion incondicional.

Los datasets cubiertos son CelebA-64, FFHQ-64, CIFAR-10 y las variantes binarias bMNIST y bFashionMNIST, tanto en configuracion discreta (d) como continua (c). Existe ademas una variante KL para CelebA-64 (`celeba64_kl.pt`). Hay ficheros opcionales: `celeba64_alg1_prior.pt` para muestrear con el prior latente p(z_t | theta_t, t) segun el Algoritmo 1, y `cifar10_latent_ddpm_guide.pt` como prior guia para autoguidance. No se dispone de informacion sobre el numero de tokens, composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, ya que no son aplicables a este tipo de modelo.

## Capacidades

- Generacion de imagenes incondicional en resoluciones de 32x32 (CIFAR-10, bMNIST, bFashionMNIST) y 64x64 (CelebA, FFHQ).
- Aprendizaje de representaciones latentes con semantica, segun el planteamiento del paper SepDiff.
- Soporte de dos formulaciones del modelo: discreta y continua, segun el dataset.
- Variante KL para CelebA-64 que modifica el objetivo de entrenamiento.
- Muestreo con prior latente DDPM y con prior especifico del Algoritmo 1.
- Autoguidance en CIFAR-10 mediante un prior guia separado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente generativo de imagenes.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar los checkpoints de CIFAR-10 o CelebA-64 para replicar o comparar el metodo SepDiff frente a otras difusiones sobre BFN, usando los ficheros `.yaml` de configuracion incluidos.
- Generacion de caras sinteticas a 64x64: util para aumentar datasets de investigacion en vision por computador con imagenes de baja resolucion, siempre que el uso sea no comercial por la restriccion de CelebA y FFHQ.
- Estudio de priors latentes: el par `*_sepdiff.pt` + `*_latent_ddpm.pt` permite analizar como afecta el prior a la generacion incondicional frente a la condicionada.
- Experimentos de autoguidance: el fichero `cifar10_latent_ddpm_guide.pt` y el parametro `ldm_guide=` en `metrics_full.py` permiten evaluar el efecto del guiado en la calidad de muestras.
- Benchmarking de metodos generativos: usar los checkpoints como linea base en comparativas de FID u otras metricas sobre CIFAR-10 y CelebA-64.
- Docencia y divulgacion: servir de ejemplo practico de difusion de parametros y Bayesian Flow Networks en cursos de aprendizaje generativo, dado el bajo coste de inferencia en resoluciones pequenas.
- Prototipado de pipelines de aumento de datos: generar imagenes sinteticas de digitos (bMNIST) o prendas (bFashionMNIST) para tareas de clasificacion con pocos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los checkpoints provienen de una reimplementacion con cambios en la arquitectura y un prior latente distinto, por lo que los resultados difieren de los del paper original y no deben citarse como equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (4,3 GB para todos los checkpoints) y las resoluciones manejadas (32x32 y 64x64), cada checkpoint individual deberia caber en GPUs de consumo con 8-12 GB de VRAM, aunque esta estimacion no esta confirmada por el autor.
- GPU recomendadas: no disponibles. Para entrenamiento o muestreo intensivo se recomendarian GPUs tipo A100 o H100, pero no hay datos publicados.
- Cabe en GPU de consumo: probablemente si para inferencia en las resoluciones indicadas, sin confirmacion oficial.
- Opciones de despliegue: al ser pesos PyTorch (`.pt`) con configuracion YAML, el despliegue se realiza mediante scripts propios del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SepDiff (esta ficha) | BFN con difusion de parametros | 32x32 y 64x64 | no disponible | Apache 2.0 (codigo); CelebA/FFHQ solo investigacion | Hugging Face |
| DDPM / DDIM | Difusion sobre pixeles o latentes | 32x32 a 256x256 | variable | normalmente MIT o Apache 2.0 | amplia |
| StyleGAN2 | GAN | 64x64 a 1024x1024 | variable | no disponible en esta ficha | amplia |
| Bayesian Flow Networks (original) | BFN | variable | no disponible | no disponible en esta ficha | repositorios de investigacion |

La comparacion cuantitativa con estos metodos no esta disponible en la informacion proporcionada. Las diferencias cualitativas principales son el caracter de investigacion de SepDiff, su soporte limitado a baja resolucion y la restriccion no comercial de parte de los checkpoints.

## Limitaciones y advertencias

- Reimplementacion no oficial: los resultados no coinciden con los del paper original, segun advierte el propio autor.
- Restriccion de licencia: los checkpoints de CelebA y FFHQ son solo para investigacion no comercial, aunque el codigo y el resto del repositorio se publican bajo Apache 2.0.
- Resolucion limitada: solo 32x32 y 64x64, lo que descarta aplicaciones de produccion que requieran imagenes de mayor calidad.
- Sesgos: al entrenarse sobre CelebA y FFHQ, los checkpoints heredan los sesgos demograficos de esos datasets en la generacion de caras.
- Riesgo de artefactos y muestras irreales: inherente a modelos generativos de baja resolucion; no hay metricas publicadas que cuantifiquen la calidad.
- Sin soporte de texto, codigo, tool calling ni agentes: no es un modelo de lenguaje y no debe evaluarse como tal.
- Madurez baja: 0 descargas y 0 likes, sin pipeline declarado en Hugging Face, lo que indica ausencia de validacion por parte de la comunidad.
- Idiomas: no aplica; no se debe usar para tareas de procesamiento de lenguaje natural.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BerenWuuuuu/SepDiff
- Paper SepDiff (KDD 2025), DOI: https://doi.org/10.1145/3711896.3737125
- Descarga via CLI: `hf download BerenWuuuuu/SepDiff --local-dir checkpoints`
