# kushaalkumarp/stellarator-diffusion

## Resumen

`stellarator-diffusion` es un modelo de difusion latente condicional desarrollado por el usuario kushaalkumarp para la generacion de contornos (boundaries) de stellarators, entrenado sobre la base de datos QUASR. No es un modelo de lenguaje: se trata de un modelo generativo de diseno de fusion nuclear que produce configuraciones magneticas validas a partir de condiciones fisicas como el iota medio, el aspecto, el numero de periodos de campo (nfp) y el tipo de simetria QA/QH.

El sistema se compone de tres piezas: un autoencoder condicional que comprime cada contorno (661 coeficientes `SurfaceXYZTensorFourier`, con mpol = ntor = 10 y simetria estelar) a un latente de 16 dimensiones; un DDPM de prediccion de ruido con esquema beta lineal y T = 200; y una red de puntuacion (NCSN) entrenada con denoising score matching y muestreada mediante dinamica de Langevin recocida. Ambos modelos de difusion operan en el espacio latente condicionados por las cuatro variables fisicas mencionadas.

Es relevante porque aplica la difusion latente a un dominio cientifico de optimizacion inversa de reactores de fusion, donde generar contornos plausibles condicionados por parametros de diseno es costoso con metodos clasicos. El repositorio incluye pipeline completo de preparacion de datos, entrenamiento, muestreo y evaluacion fisica opcional con VMEC y `booz_xform`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder condicional + difusion latente (DDPM y NCSN) sobre latente de 16 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no es un modelo de lenguaje) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `ae.pt`, `ldm.pt`, `score.pt` (PyTorch); datos en `dataset.npz` |
| Dimension de entrada | 661 coeficientes `SurfaceXYZTensorFourier` (mpol = ntor = 10, stellsym) |
| Dimension latente | 16 |
| Condiciones | mean iota, aspect ratio, nfp, helicidad (QA/QH) |
| Pasos de difusion (DDPM) | T = 200, esquema beta lineal |
| Tamano del repo | 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de difusion latente en dos etapas. Primero, un autoencoder condicional comprime cada contorno del stellarator, representado por 661 coeficientes de Fourier de la superficie externa, a un vector latente de 16 dimensiones. Segundo, dos modelos de difusion independientes se entrenan en ese espacio latente: un DDPM con prediccion de ruido y un NCSN con denoising score matching. Las condiciones de generacion (iota medio, relacion de aspecto, nfp y helicidad) se inyectan en ambos modelos.

El entrenamiento se realiza sobre la base de datos QUASR, que contiene ficheros JSON de simsopt con los contornos y una tabla de metadatos con una fila por dispositivo. El pipeline de preparacion (`prepare_data.py`) extrae la superficie mas externa de cada JSON, rellena con ceros las superficies con mpol/ntor inferiores a 10, rota cada superficie a un origen comun y construye `dataset.npz` con `X` de forma [N, 661] e `Y` de forma [N, 4]. El entrenamiento puede lanzarse en Stampede3 mediante el script Slurm `train.sbatch`, con modos `ae`, `ddpm`, `ncsn` o `all`, usando una unica GPU H100 y ocho hilos de CPU. No se han publicado detalles sobre el numero de tokens, composicion del dataset ni uso de RLHF/DPO, al no ser un modelo de lenguaje.

## Capacidades

- Generacion condicional de contornos de stellarator a partir de cuatro parametros fisicos (iota medio, aspecto, nfp, helicidad).
- Dos metodos de muestreo: DDPM (prediccion de ruido, T = 200) y NCSN (Langevin recocida).
- Soporte de condiciones explicitas por muestra, p. ej. `--conds "3,1,8.0,1.3"`.
- Filtrado automatico de condiciones cuyo nfp no aparezca en los datos de entrenamiento.
- Evaluacion fisica opcional de las muestras mediante simsopt con VMEC y `booz_xform`.
- Preparacion de datos con canonicalizacion de superficies (rotacion a origen comun) y relleno de coeficientes.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues al no ser un modelo de lenguaje.

## Casos de uso

- Exploracion de espacio de diseno de stellarators: dado un conjunto de parametros objetivo (iota, aspecto, nfp, helicidad), el modelo genera contornos candidatos que pueden filtrarse con VMEC para seleccionar configuraciones viables antes de optimizaciones costosas.
- Generacion de datasets sinteticos de entrenamiento: las muestras del DDPM y del NCSN pueden usarse como datos aumentados para entrenar surrogates o modelos de optimizacion en fusion.
- Estudio comparativo de metodos de difusion: el repositorio permite comparar directamente DDPM frente a NCSN en el mismo espacio latente y con las mismas condiciones, util para investigacion metodologica.
- Validacion de pipelines de evaluacion fisica: el script `evaluate_samples.py` permite ejecutar comprobaciones con VMEC y `booz_xform` sobre las muestras generadas, integrandose en flujos de investigacion existentes.
- Reproduccion de experimentos en HPC: el script `train.sbatch` para Stampede3 facilita reproducir el entrenamiento completo en una asignacion de un nodo H100.
- Prototipado rapido con subconjuntos: `--limit 1000` permite construir un dataset reducido y validar el pipeline completo en pocos minutos antes de lanzar el entrenamiento completo.
- Generacion condicionada por lotes: `--conds both --n 128` produce 128 muestras por condicion, util para analisis estadistico de la distribucion generada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repo (0,9 GB) sugiere que los checkpoints caben en GPUs consumer, pero no se especifica.
- GPU recomendadas: el script de entrenamiento en Stampede3 solicita un nodo H100 con una GPU usada por el entrenador y ocho hilos de CPU.
- Cabe en GPU consumer: no disponible de forma explicita; por el tamano de los pesos es plausible, pero no confirmado.
- Opciones de despliegue: scripts Python propios (`stellarator_ae.py`, `latent_ddpm.py`, `latent_ncsn.py`) y Slurm (`train.sbatch`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.
- Requisitos adicionales: la evaluacion fisica requiere simsopt con VMEC y `booz_xform`; el entrenamiento en Stampede3 usa el modulo `python/3.12.11` con PyTorch `2.9.1+cu128`.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de difusion latente para generacion de contornos de stellarator.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- El modelo solo genera condiciones cuyo nfp aparezca en los datos de entrenamiento; el resto se descarta.
- Requiere la base de datos QUASR y ficheros JSON de simsopt para preparar los datos; sin ellos el pipeline no funciona.
- La evaluacion fisica con VMEC y `booz_xform` es opcional y no forma parte del entrenamiento; las muestras no estan garantizadas como fisicamente validas sin esa comprobacion.
- Los entrenadores no pueden reanudar el estado del optimizador tras un limite de tiempo en Slurm.
- El entrenamiento no se distribuye sobre las cuatro GPUs del nodo H100; usa una sola GPU.
- No se han publicado metricas de rendimiento ni evaluaciones cuantitativas en la informacion disponible.
- El modelo no es un modelo de lenguaje: no tiene capacidades de generacion de texto, codigo, razonamiento ni multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/kushaalkumarp/stellarator-diffusion
- Guia de Stampede3: https://docs.tacc.utexas.edu/hpc/stampede3/
- Base de datos QUASR: no disponible como enlace en la informacion proporcionada
- Paper de Padidar et al. (mencionado en la model card): no disponible como enlace en la informacion proporcionada
