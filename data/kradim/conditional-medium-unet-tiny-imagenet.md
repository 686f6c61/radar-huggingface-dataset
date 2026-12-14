# KRadim/conditional-medium-unet-tiny-imagenet

## Resumen

Conditional MediumUNet es un modelo de difusión condicional por clase, entrenado desde cero sobre el conjunto de datos Tiny ImageNet (imágenes RGB de 64x64 píxeles y 200 clases). Lo desarrolla el usuario KRadim y está implementado con JAX y Flax NNX, lo que lo convierte en una pieza poco habitual dentro del ecosistema de difusión, dominado por implementaciones en PyTorch. El modelo predice la imagen limpia a partir de una entrada ruidosa, condicionada simultáneamente por un nivel de ruido continuo (embebido sinusoidal) y por la etiqueta de clase (embebido denso aprendido).

La relevancia de este modelo no reside en su calidad de generación, sino en su enfoque de despliegue: el autor exporta los pesos en formato StableHLO con los parámetros completamente integrados en el binario compilado, de modo que la inferencia puede ejecutarse sin la clase Python de arquitectura ni la gestión explícita de pesos. Esto lo hace útil como referencia educativa de difusión condicional en JAX y como ejemplo de empaquetado portable para backends nativos.

El repositorio ocupa 0,1 GB y contiene tres formatos de exportación del mismo conjunto de pesos: checkpoint nativo Orbax, MLIR en dialecto StableHLO y bytecode StableHLO portable. La licencia es MIT y el único idioma declarado es el inglés, aunque el modelo no procesa texto: la condicion es una etiqueta de clase entera entre 0 y 199.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net media con condicionamiento por clase (DDPM-style), convoluciones con stride para downsampling y transpuestas para upsampling |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo pesos en precision nativa; sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | en (etiquetas de clase en ingles; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | Orbax checkpoint, MLIR (StableHLO dialect), StableHLO bytecode con pesos integrados |

## Arquitectura y entrenamiento

El modelo es un U-Net de tamano medio con condicionamiento dual. El nivel de ruido se introduce como un escalar continuo en el rango [0, 1] mediante embeddings posicionales sinusoidales, y la clase se inyecta como un vector de embedding denso aprendido (200 clases) en los bloques residuales. La red usa convoluciones con stride para el camino descendente, convoluciones transpuestas para el ascendente y conexiones residuales funcionales de salto. La salida es una prediccion de la imagen limpia (no del ruido), lo que condiciona el bucle de muestreo empleado en la model card.

El entrenamiento se realizo sobre las 100.000 imagenes completas de entrenamiento de Tiny ImageNet (64x64x3, 200 clases), durante 800 epocas con batch de 256, optimizador AdamW con schedule warmup-cosine-decay y recorte de gradiente por norma global de 1.0. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de difusion de este tipo. La innovacion tecnica destacable es el pipeline de exportacion: el autor traza una funcion estatica con `jax.export`, integra los pesos en el grafo y produce un binario StableHLO autonomo que puede cargarse y compilarse con `jax.jit` sin necesidad de la clase de arquitectura.

## Capacidades

- Generacion condicional de imagenes RGB de 64x64 píxeles a partir de una etiqueta de clase entera (0-199).
- Modelado de difusion DDPM-style con prediccion de la imagen limpia en lugar del ruido.
- Muestreo iterativo con schedule personalizado; la model card documenta un schedule cuadratico HQ de 80 pasos con correccion DDIM.
- Exportacion portable a StableHLO con pesos integrados, apta para ejecucion en runtimes nativos (C++, Rust) sin Python.
- Carga nativa mediante checkpoint Orbax y Flax NNX.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.
- No dispone de modo thinking, vision por entrada ni audio.
- Capacidad multilingue: no aplica; la unica entrada semantica es un indice de clase.

## Casos de uso

- Docencia de modelos de difusion en JAX: el codigo de la model card permite reproducir un bucle de muestreo DDIM completo con schedule cuadratico y observar como se inyectan los embeddings de tiempo y clase en un U-Net, sin dependencias de PyTorch.
- Referencia de exportacion portable: sirve para estudiar como `jax.export` y StableHLO permiten empaquetar pesos dentro del grafo compilado, un patron reutilizable para desplegar modelos JAX en entornos sin interprete Python.
- Pruebas de integracion en backends nativos: el binario StableHLO con pesos integrados puede cargarse desde C++ o Rust para validar pipelines de inferencia en runtimes no Python antes de migrar modelos mayores.
- Generacion de imagenes sinteticas de 64x64 para aumento de datos en prototipos: con 200 clases disponibles, se pueden producir muestras etiquetadas de baja resolucion para tareas de clasificacion experimental o test de pipelines de datos.
- Benchmarking de hardware y compiladores: al ser un modelo pequeno y con pesos integrados, resulta util para medir latencia de compilacion JIT, throughput de inferencia iterativa y comportamiento de StableHLO en distintas GPUs o aceleradores.
- Demostraciones de condicionamiento por clase: permite ilustrar de forma controlada como un embedding denso por clase modifica la salida de un modelo generativo, util en materiales divulgativos o talleres.
- Validacion de schedules de muestreo: el bucle documentado con 80 pasos y correccion DDIM sirve como banco de pruebas para comparar schedules (lineal, cuadratico, coseno) sobre un modelo de coste bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas como FID, IS, precision o recall, ni comparaciones con otras implementaciones de difusion sobre Tiny ImageNet.

## Requisitos de hardware

- VRAM estimada: no disponible con precision al no publicarse el numero de parametros. Por el tamano del repositorio (0,1 GB) y la resolucion de 64x64, es plausible que quepa en GPUs consumer con 4-8 GB, pero esta estimacion no esta confirmada por el autor.
- GPU recomendadas: cualquier GPU compatible con JAX (CUDA en NVIDIA, ROCm en AMD, Metal en Apple Silicon). Para inferencia real basta una GPU de gama media; para entrenamiento se emplearon batches de 256, lo que sugiere el uso de hardware de datacenter (A100 o similar), aunque no se especifica.
- Cabe en GPU consumer: muy probablemente si, dado el tamano del checkpoint; sin dato oficial.
- Opciones de despliegue: JAX nativo con Flax NNX y Orbax; runtime StableHLO via `jax.export.deserialize` y `jax.jit`; integracion en backends C++/Rust mediante el runtime StableHLO. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El bucle de inferencia requiere 80 pasos de evaluacion del U-Net por imagen, lo que multiplica el coste respecto a una unica pasada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Resolucion / clases | Framework | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Conditional MediumUNet (este) | U-Net DDPM condicional | no disponible | 64x64, 200 clases | JAX / Flax NNX | MIT | Hugging Face, 0 descargas |
| DDPM original (Ho et al.) | U-Net DDPM | ~36M (CIFAR-10) | 32x32, 10 clases | PyTorch | MIT | Codigo publico, sin pesos oficiales en HF |
| DiT (Peebles y Xie) | Transformer de difusion | variable (S/B/L/XL) | 256x256, 1000 clases | PyTorch | CC-BY-NC (pesos) | Pesos publicos en repositorios oficiales |
| Stable Diffusion 1.5 | Difusion latente texto-imagen | ~860M (U-Net) | 512x512, texto libre | PyTorch | CreativeML OpenRAIL-M | Hugging Face, amplia adopcion |

La comparacion es orientativa: este modelo opera a una escala y resolucion muy inferiores y su interes es pedagogico y de portabilidad, no de calidad generativa. No se dispone de metricas comunes para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Resolucion fija de 64x64 píxeles y solo 200 clases de Tiny ImageNet; no genera imagenes de alta resolucion ni sigue instrucciones en lenguaje natural.
- La condicion es una etiqueta entera, no texto: a pesar de la etiqueta `text-to-image` del repositorio, no existe codificador de texto ni procesamiento linguistico.
- Riesgo de artefactos y baja fidelidad visual esperable en un modelo de difusion pequeno entrenado desde cero sobre un dataset limitado; no se han publicado metricas que lo cuantifiquen.
- Sesgos heredados de Tiny ImageNet: el dataset deriva de ImageNet, con desequilibrios de representacion entre clases y posibles sesgos culturales y geograficos en las imagenes generadas.
- Sin datos sobre alineacion, filtrado de seguridad o moderacion de salidas; no debe usarse para generar contenido sensible sin supervision.
- El binario StableHLO integra los pesos, pero depende de la version de JAX y del runtime StableHLO; cambios de version pueden romper la compatibilidad de deserializacion.
- El bucle de muestreo documentado requiere 80 evaluaciones del U-Net por imagen, lo que limita el throughput en produccion.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; verificar la procedencia de Tiny ImageNet para usos derivados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa ni casos de uso reportados por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/KRadim/conditional-medium-unet-tiny-imagenet
- Dataset Tiny ImageNet: https://www.kaggle.com/c/tiny-imagenet
- Documentacion de Flax NNX: https://flax.readthedocs.io/en/latest/nnx/
- Documentacion de JAX export y StableHLO: https://jax.readthedocs.io/en/latest/export/
- Orbax checkpointing: https://orbax.readthedocs.io/
- Paper DDPM (Ho et al., 2020): https://arxiv.org/abs/2006.11239
- Paper DDIM (Song et al., 2020): https://arxiv.org/abs/2010.02502
