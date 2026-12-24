# BobbbWang/CODA

## Resumen

CODA es una coleccion de checkpoints preentrenados del metodo CODA (Score-based Conditional Out-of-Distribution Augmentation for Graph Covariate Shift), presentado en KDD 2027 y publicado en Hugging Face por el usuario BobbbWang. El modelo resuelve el problema del aumento de datos condicionado en grafos cuando existe covariate shift: genera grafos sinteticos mediante un modelo de difusion basado en score, guiado por un clasificador, para enriquecer el conjunto de entrenamiento de un clasificador de grafos y mejorar su generalizacion fuera de distribucion.

El repositorio contiene, para cada una de las seis particiones del benchmark GOOD (Motif basis, Motif size, CMNIST color, SST2 length, HIV scaffold y HIV size), tres ficheros: la red de score (un graph transformer de 7,13 a 8,15 millones de parametros segun particion), el clasificador dependiente del tiempo usado para guiar el muestreo y filtrar por confianza (de 1,06 a 5,38 millones de parametros) y las mascaras de nodos de los grafos de entrenamiento que codifican la prior empirica del numero de nodos.

Ademas de los checkpoints, el repositorio incluye conjuntos de grafos y moleculas ya generados (`samples/`), con etiquetas y confidencias, correspondientes a la configuracion de la Tabla 1 del articulo: entre 18.000 y 42.000 grafos o moleculas por particion, en formato NetworkX pickle o SMILES. El repositorio ocupa 2,8 GB y esta licenciado bajo GPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph transformer (red de score de difusion basada en score) + clasificador dependiente del tiempo |
| Parametros totales | 7,13 M (Motif, CMNIST), 7,32 M (SST2), 8,15 M (HIV) para la red de score; el clasificador varia entre 1,06 M y 5,38 M |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No aplica (modelo de generacion de grafos); no disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch fp32, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (modelo de grafos, no de texto) |
| Licencia | GPL-3.0 |
| Formato de pesos | `torch.load(path, weights_only=True)` sobre ficheros `.pth` y `.pt`; conjuntos generados en `.pkl` (NetworkX) y `.txt` (SMILES) |

## Arquitectura y entrenamiento

CODA combina un modelo de difusion basado en score sobre grafos con un clasificador de grafos dependiente del tiempo. La red de score `s_θ` es un graph transformer con 8 capas en las particiones Motif, CMNIST y SST2 (7,13-7,32 M de parametros) y 9 capas en las particiones HIV (8,15 M de parametros). El clasificador guia `φ_t` tiene entre 1 y 6 capas segun la particion y se entrena de forma conjunta o secuencial, usando el epoch de mejor validacion (desde el epoch 236 hasta el 1.265 segun el caso). El repositorio tambien almacena `train_node_flags.pt`, mascaras de nodos de los grafos de entrenamiento que representan la prior empirica del numero de nodos, de modo que el muestreo no necesita los ficheros originales del generador.

El proceso de generacion incorpora un parametro de fuerza de exploracion `λ` que templa la score y controla el grado de out-of-distribution de los grafos generados; la configuracion de SDE, solver, peso de guia y rejilla de `λ` de cada particion esta en `generation/configs/` y en `REPRODUCE.md` del repositorio de codigo. Los grafos generados llevan asociados `_labels.pkl` y `_confidences.pkl`, y el filtro de confianza descendente del clasificador guia descarta las muestras menos fiables. El numero de epochs de entrenamiento de la red de score oscila entre 500 y 28.000 segun la particion (28.000 en Motif, 20.000 en CMNIST, 2.000 en SST2, 1.000 y 500 en HIV scaffold y HIV size).

## Capacidades

- Generacion de grafos sinteticos condicionada por un clasificador de grafos (graph generation).
- Aumento de datos para graph classification bajo covariate shift, con control del grado de out-of-distribution mediante el parametro `λ`.
- Muestreo de moleculas en forma de cadenas SMILES para el dataset GOOD-HIV.
- Filtrado por confianza de las muestras generadas mediante el clasificador guia `φ_t`.
- Generacion de grafos con prior empirico de numero de nodos (sin acceso a los datos de entrenamiento originales).
- Integracion con el pipeline de generacion del repositorio de codigo CODA no disponible en la informacion.
- No es un modelo de texto, por lo que no ofrece generacion de lenguaje, tool calling, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Aumento de datos para clasificacion de componentes quimicos en HIV: se generan moleculas SMILES a partir de las particiones `hiv_scaffold` y `hiv_size` para compensar el desbalanceo entre subestructuras y mejorar la generalizacion del clasificador a scaffolds no vistos.
- Mitigacion de covariate shift en grafos de motivos: a partir de `checkpoints/motif_basis/` o `motif_size/` se generan hasta 18.000 grafos etiquetados para reentrenar clasificadores sobre particiones de GOOD-Motif con cambio de distribucion.
- Experimentos reproducibles sobre el benchmark GOOD: los ficheros `samples/` permiten reproducir los resultados de la Tabla 1 del articulo sin necesidad de ejecutar el muestreo, reduciendo el coste computacional de la investigacion.
- Generacion de datos de entrenamiento para imagenes en grafo (CMNIST): la particion `cmnist_color` permite generar 42.000 grafos con control del sesgo de color, util para robustecer clasificadores frente a cambios de correlacion.
- Clasificacion de grafos de texto convertidos a grafo (SST2 length): la particion `sst2_length` genera 25.000 grafos de longitud controlada (`size6`), aplicable a analisis de frases representadas como grafos sintacticos.
- Estudio de generalizacion out-of-distribution en aprendizado de grafos: la rejilla de `λ` permite comparar el rendimiento del clasificador con distintos grados de perturbacion controlada.
- Integracion en pipelines de investigacion sobre graph neural networks: los checkpoints pueden cargarse con `torch.load(..., weights_only=True)` en un entorno Python y combinarse con el repositorio de codigo para extenderlos a otros conjuntos de grafos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 7,13-8,15 M de parametros en la red de score y 1,06-5,38 M en el clasificador, los checkpoints son muy pequenos y caben en cualquier GPU consumer con memoria holgada para pesos fp32 (decenas de MB); el requisito dominante es el coste de muestreo iterativo del solver SDE y el de los grafos generados.
- GPU recomendadas: no disponible. Por tamano de pesos, el modelo cabe en cualquier GPU consumer moderna; para el muestreo de conjuntos de 18.000-42.000 grafos se recomienda GPU dedicada.
- Cabe en consumer GPU: si, por tamano de pesos; no se ha especificado una GPU concreta.
- Opciones de despliegue: PyTorch nativo con los scripts `generation/main.py` del repositorio CODA; no se mencionan compatibilidades con vLLM, llama.cpp ni Ollama (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros modelos de difusion sobre grafos comparables en la informacion disponible.

## Limitaciones y advertencias

- Modelo orientado exclusivamente a grafos; no genera texto ni tiene capacidades de lenguaje, tool calling ni agentes.
- Licencia GPL-3.0: cualquier uso derivado debe respetar las condiciones copyleft de esta licencia, lo que puede restringir su incorporacion en productos propietarios.
- Los checkpoints estan entrenados sobre las seis particiones concretas del benchmark GOOD y no se ha demostrado generalizacion a otros conjuntos de grafos fuera de esas particiones.
- Cada particion requiere su propio par `score`/`classifier`; no existe un modelo unico reutilizable.
- El muestreo requiere la configuracion de SDE, solver, peso de guia y `λ` de `generation/configs/`; una configuracion incorrecta produce muestras degeneradas.
- El filtrado por confianza descarta grafos, por lo que el numero final de muestras utiles puede ser menor que el generado.
- No se han publicado metricas de rendimiento en la model card ni benchmarks comparativos.
- No se han publicado sesgos conocidos; no disponible.
- `pipeline` y `languages` figuran como no disponibles en los metadatos de Hugging Face.
- El repositorio ocupa 2,8 GB; conviene descargar solo las particiones necesarias mediante `allow_patterns`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobbbWang/CODA
- Repositorio de codigo CODA: https://github.com/Bohan7/CODA
- Benchmark GOOD: https://github.com/divelab/GOOD
