# Lawless1987/spiking-experiments

## Resumen

`Lawless1987/spiking-experiments` es un repositorio de experimentos de redes neuronales de impulsos (spiking neural networks, SNN) publicados en Hugging Face por el usuario Lawless1987. No contiene un modelo entrenado que pueda descargarse y ejecutarse como tal, sino el codigo fuente de una serie de experimentos numerados (de `exp1` a `exp19`) que reproducen resultados de aprendizaje en SNN sobre CPU, sin hardware neuromorfico especial. El repo, con un tamano declarado de 0,0 GB, no tiene ficheros de pesos publicados, 0 descargas y 0 likes en el momento de la consulta.

El contenido se centra en dos bloques: un experimento de clasificacion de digitos MNIST con una red de dos capas de neuronas de impulsos entrenada mediante snnTorch, y un conjunto de experimentos de aprendizaje no supervisado basado en STDP (spike-timing-dependent plasticity) con Brian2. Destaca por su enfoque metodologico: los umbrales de exito o fracaso de cada experimento se fijan antes de ejecutarlo (pre-registro), y los resultados negativos (nulls y fallos) se conservan junto a los exitosos en lugar de descartarse.

Su relevancia es mas documental que de producto: sirve como material de referencia reproducible sobre lo que funciona y lo que no en aprendizaje de SNN de juguete, con registros tirados de codigo y ficheros `.txt` de salida. No es un modelo de lenguaje y no ofrece generacion de texto, codigo ni capacidad multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de impulsos (SNN); topologia variable por experimento (LIF de dos capas en exp1, LIF con STDP en exp3-exp19) |
| Parametros totales | No disponible (no se publican pesos ni conteo de parametros; el repo ocupa 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; exp1 simula 25 pasos de tiempo por muestra |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no hay ficheros de pesos en el repo) |

## Arquitectura y entrenamiento

El experimento principal de aprendizaje supervisado (`exp1_mnist_snn.py`) implementa una red de dos capas de neuronas de impulsos en la que la informacion viaja exclusivamente como spikes a lo largo de 25 pasos de tiempo. El entrenamiento se realiza desde cero, en dos pasadas cortas y en 19 segundos sobre CPU, alcanzando un 91,2 % de precision en MNIST frente al 9,0 % inicial (nivel de azar); el 9,1 % de los pasos neurona-oculta emiten spike. El entorno fijado es CPython 3.12 con snnTorch 1.0.0, PyTorch 2.14.1 (build CPU) y Brian2 2.10.1; Brian2 2.10.1 y NumPy 2.5.2 exigen Python 3.12 o superior.

El resto de experimentos exploran aprendizaje no supervisado por temporizacion de spikes (STDP). `exp3` parte de 100 entradas, 20 de las cuales disparan de forma sincronizada, escuchando una neurona de salida; el criterio era que el grupo patron superase 2 veces al resto. Las variantes `exp5` y `exp6` anaden normalizacion de pesos por neurona segun Diehl & Cook (2015), con un fallo de sinapsis detectado en `exp7` (SE-R1). `exp7` a `exp12` prueban curriculo, olvido uniforme, consolidacion, warmup, poblacion inhibitoria dedicada y un nodo inhibitorio global WTA de Mahowald: todas las condiciones fallan en 8 de 8 semillas, con ratios por semilla en torno a 1,8-1,9 y diferencias entre brazos de 0,08 en `exp11` y `exp12`.

Los experimentos 14 a 19 son controles nulos y variantes de la volatilidad del *volley*. `exp14` (entradas aleatorias por disparo) mide ratio 1,64 frente a 1,84; `exp15` (desincronizado) mide 1,07 con salidas casi silenciosas (0-9 spikes); `exp16` rescores miden 1,07 antes de cualquier aprendizaje, mostrando que la subida esta en las sinapsis de burst. `exp17` obtiene PASS en 7 de 8 semillas con nuevas semillas 9-16, superando el nivel de partida en 8 de 8 y un nulo de 1000 reetiquetados en 8 de 8. `exp18` (umbral LTP de 5 ms) falla 0 de 8 en ambos brazos, bloqueando el 91 % de la potenciacion de sinapsis de ruido. `exp19` (jitter de 0,5 ms en lugar de 2 ms) aprueba 4 de 8 semillas, con ratio medio 2,130 frente a 1,839 y superior en 8 de 8 semillas.

## Capacidades

- Clasificacion de digitos manuscritos MNIST con SNN de dos capas (91,2 % tras dos pasadas de 19 s).
- Simulacion de dinamica de neuronas LIF biologicas con Brian2: umbral de 15 mV, tasas de 0 spikes/s entre 5 y 14 mV y de 45 a 155 spikes/s entre 17 y 32 mV.
- Aprendizaje no supervisado por STDP dependiente de la temporizacion de spikes.
- Mecanismos de homeostasis por normalizacion de pesos, olvido uniforme y olvido consolidado resistente.
- Inhibicion competitiva: poblacion inhibitoria dedicada y nodo inhibitorio global WTA de complejidad O(N).
- Controles experimentales pre-registrados: nulos con entradas desordenadas (shuffled null) y desincronizados (desync null).
- Registro de resultados negativos y reproducibilidad de semillas (1-8 y 9-16).
- No soporta generacion de texto, razonamiento, codigo, vision general, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Docencia sobre SNN: el repositorio permite ejecutar en un portatil con CPU, sin GPU ni hardware neuromorfico, los experimentos en orden para que los alumnos vean el efecto de la temporizacion de spikes frente al disparo aislado.
- Investigacion de reproducibilidad: el pre-registro de umbrales antes de ejecutar, junto con la conservacion de nulls (`exp14`, `exp15`) y fallos (`exp5`, `exp6`, `exp7` a `exp12`, `exp18`), sirve como plantilla para disenar propios controles negativos.
- Validacion de utilidades de simulacion: los tests de CI (`test_requirements_index.py`) que verifican que cada pin `+cpu` lleva su `--extra-index-url` pueden reutilizarse como patron de integracion continua para entornos de PyTorch CPU reproducibles.
- Prototipado de codificacion de entrada para MNIST: `exp1` da una linea base rapida (19 s para 91,2 %) para comparar codificaciones mas adelante.
- Estudio de homeostasis sin aprendizaje: la comparacion entre normalizacion, olvido uniforme, consolidacion y warmup (`exp8` a `exp10`) permite analizar por que la normalizacion mantiene el ratio cerca de 1,9 sin llegar al 2,0.
- Experimentos de volatilidad temporal: `exp19` documenta el efecto de reducir el jitter de 2 ms a 0,5 ms (ratio 2,130 frente a 1,839) como base para disenar barridos de parametrizacion mas finos.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Experimento | Metrica | Resultado |
|---|---|---|
| `exp1_mnist_snn.py` | Precision MNIST | 9,0 % (azar) -> 91,2 % tras 2 pasadas, 19 s en CPU |
| `exp1_mnist_snn.py` | Actividad de hidden | 9,1 % de paso neurona-oculta con spike |
| `exp2_brian2_neurons.py` | Tasa de disparo LIF | 0 spikes/s a 5-14 mV; 45-155 spikes/s a 17-32 mV (umbral 15 mV) |
| `exp3_stdp.py` | Ratio grupo patron / resto | Criterio > 2x fijado antes de ejecutar; Run 1 a 10 mV y 30 s es nulo |
| `exp7_curriculum.py` | Semillas con ratio > 2x | Control 0/8; curriculo 0/8 |
| `exp8_forget.py` | Semillas con ratio > 2x | Normalizacion 0/8; olvido 0/8 |
| `exp9_consolidate.py` | Semillas con ratio > 2x | Normalizacion 0/8; consolidacion 0/8 (normalizacion en ~1,9) |
| `exp10_warmup.py` | Semillas con ratio > 2x | Normalizacion 0/8; warmup-forget 0/8 |
| `exp11_inhib_pop.py` | Semillas con ratio > 2x | Directa 0/8; poblacion inhibitoria 0/8 |
| `exp12_mahowald_wta.py` | Semillas con ratio > 2x | Directa 0/8; nodo global 0/8 |
| `exp14_shuffled_null.py` | Ratio | 1,64 (frente a 1,84 de la condicion original) |
| `exp15_desync_null.py` | Ratio | 1,07, salidas casi silenciosas (0-9 spikes) |
| `exp16_rescore.py` | Ratio a t=0 | 1,07 antes de aprendizaje; la subida esta en sinapsis de burst |
| `exp17_selectivity_new_seeds.py` | Semillas >= 2,0 (nuevas 9-16) | PASS 7/8; sobre inicio 8/8; sobre nulo de 1000 reetiquetados 8/8 |
| `exp18_ltp_threshold.py` | Semillas con ratio > 2x | Control 0/8; umbral LTP 0/8; ratio medio 1,839 en ambos brazos; bloquea 91 % de potenciacion de ruido |
| `exp19_volley_jitter.py` | Semillas con ratio > 2x | Control 0/8; jitter 0,5 ms 4/8; ratio medio 2,130 frente a 1,839; superior en 8/8 semillas |

No se han publicado resultados de benchmarks estandar de modelos (MMLU, HumanEval, GSM8K) porque esta ficha no describe un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no aplica. No hay pesos publicados; todos los experimentos se ejecutan en CPU con PyTorch build CPU y Brian2.
- GPU recomendadas: ninguna. El entorno fijado usa explicitamente wheels `+cpu` de PyTorch y torchvision.
- Consumo en portatil: viable; `exp1` completa 2 pasadas de MNIST en 19 s en CPU.
- Opciones de despliegue: entorno Python aislado (`python -m venv .venv`) con `requirements.txt`; no hay despliegue via vLLM, llama.cpp, Ollama ni TGI porque no existe un modelo servible.
- Latencia y throughput: solo se reportan 19 s para alcanzar 91,2 % en MNIST (exp1) y tasas de disparo de 45 a 155 spikes/s en neuronas LIF (exp2).

## Comparativa con modelos similares

No disponible: no existe en la informacion proporcionada ningun otro modelo comparable con pesos, parametros, contexto o rendimiento publicados. El repositorio no es comparable a modelos de lenguaje ni a clasificadores preentrenados; su categoria mas cercana serian otros repositorios de experimentos SNN reproducibles, que no se han hallado en la busqueda.

## Limitaciones y advertencias

- No hay ficheros de pesos: no puede cargarse con `from_pretrained`, `safetensors` ni formatos GGUF; todo es codigo ejecutable.
- El repo ocupa 0,0 GB y tiene 0 descargas y 0 likes: no hay evidencia de uso ni de validacion externa.
- Sin idiomas declarados ni capacidades generativas: no es un modelo de lenguaje, no produce texto y no se le pueden aplicar metricas de MMLU, GSM8K o HumanEval.
- Los resultados STDP son mayoritariamente negativos: 0 de 8 semillas en `exp5` a `exp12` y `exp18`; solo `exp17` y `exp19` obtienen aprobados parciales.
- Bug de sinapsis conocido (SE-R1): las variantes `exp5` y `exp6` contienen un fallo corregido en `exp7`; sus resultados no deben reutilizarse sin la correccion.
- `exp15` deja las salidas casi silenciosas (0-9 spikes), por lo que el autor descarta su veredicto de aprendizaje de patron.
- Mecanismo no identificado en `exp19`: los eventos de depresion del volley suben en 6 de 8 semillas, por lo que la causa del ratio 2,130 no esta establecida.
- Entorno estricto: Python 3.12 obligatorio para Brian2 2.10.1 y NumPy 2.5.2; Python 3.10 solo soporta comprobaciones de biblioteca estandar y replay archivado, con un `filelock` antiguo con avisos conocidos que debe quedar fuera de los entornos de experimento.
- No apto como componente de produccion: es un banco de pruebas academicas con datos de MNIST y simulaciones de 25 pasos.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero no cubre la fiabilidad cientifica de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Lawless1987/spiking-experiments
- Ficheros de salida citados en la model card (solo disponibles si se han subido al repo): `exp11_out.txt`, `exp12_out.txt`, `exp14_out.txt`, `exp15_out.txt`, `exp16_out.txt`, `exp17_out.txt`, `exp18_out.txt`, `exp19_out.txt`
- Imagenes generadas por los experimentos: `exp1_spikes.png`, `exp2_neurons.png`, `exp3_stdp.png`, `exp7_curriculum.png`, `exp8_forget.png`, `exp9_consolidate.png`
