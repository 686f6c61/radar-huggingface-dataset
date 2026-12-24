# FWKV/SoLMo-Fold

## Resumen

SoLMo-Fold es un modelo de prediccion de estructura de proteinas desarrollado por FWKV (FlameF0X) que genera un distograma —una distribucion de probabilidad sobre distancias entre atomos C-alfa— a partir de una secuencia de aminoacidos. A diferencia de los enfoques dominantes basados en transformers con atencion, utiliza una arquitectura SSM (state-space model) bidireccional diagonal sin capas de atencion, lo que reduce la complejidad computacional y ofrece una alternativa eficiente a modelos como ESMFold en la prediccion de mapas de distancia.

Con aproximadamente 51 millones de parametros, 8 capas y una anchura de modelo de 640, el modelo esta disenado para investigacion en prediccion de distancias solo a partir de secuencia y para la evaluacion comparativa de modelos de espacio de estados en secuencias biologicas. Su ventana de entrenamiento se limita a 512 residuos, y fue entrenado sobre monomeros de RCSB PDB extraidos del dataset AtlasFold-Data, con validacion en objetivos CAMEO.

La relevancia actual de SoLMo-Fold radica en su caracter experimental: demuestra que una arquitectura SSM pura, sin atencion, puede abordar una tarea de plegamiento de proteinas con un presupuesto de parametros muy reducido (51M frente a cientos de millones en los modelos de referencia), lo que lo convierte en un punto de partida interesante para investigacion en eficiencia y modelos alternativos al transformer en dominios cientificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM diagonal bidireccional (SoLMo) con bloques pre-normalizados, SwiGLU feed-forward y cabeza pairwise; sin atencion |
| Parametros totales | 51.306.536 (~51M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 residuos (ventana de entrenamiento; cadenas mas largas se recortan o se excluyen en evaluacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (secuencias de aminoacidos, alfabeto de 21 tokens mas padding) |
| Licencia | atlasfold-data (other); enlace a la licencia en GitHub de AtlasFold |
| Formato de pesos | safetensors, PyTorch, ONNX |

Otras especificaciones relevantes de la model card: 8 bloques, `d_model` de 640, anchura feed-forward de 2048, anchura de representacion pairwise de 64, entrada en secuencia de aminoacidos (21 tokens de residuo mas padding), salida de logits de distograma simetrico de forma `[L, L, 40]`. Tamano del repositorio en el Hub: 2,9 GB.

## Arquitectura y entrenamiento

Cada uno de los 8 bloques aplica una SSM bidireccional pre-normalizada (una SSM diagonal hacia delante y otra hacia atras, con parametros separados que se suman) seguida de una capa feed-forward SwiGLU pre-normalizada con conexion residual. Cada SSM diagonal usa una constante de tiempo aprendida por canal que abarca de 1 a 512 residuos, y la recurrencia se computa como convolucion FFT (approach de "diagonal state-space"). Las posiciones de padding se anulan antes de la recurrencia para que no contaminen los estados validos, lo que se verifica con un test de invariancia al padding (tolerancia 1e-4) antes del entrenamiento. Tras los bloques, una RMSNorm final alimenta la cabeza pairwise: dos proyecciones lineales por residuo se suman, pasan por SiLU y una capa lineal hasta 40 logits, y se simetrizan. Los bins de distancia cubren de 2 a 22 Angstrom con bordes abiertos.

El entrenamiento usa como fuente el dataset AtlasFold-Data (RCSB PDB monomeros, con splits deterministas por hash de cluster de secuencia; validacion en CAMEO). Objetivo: entropia cruzada sobre los 40 bins de distancia ignorando pares de padding. Optimizador AdamW (betas 0.9, 0.95; weight decay 0.05 solo en matrices), learning rate pico de 3e-4 con 1.500 pasos de warmup y decaimiento coseno al 10%, micro-batch de 2 proteinas con 8 pasos de acumulacion (16 proteinas por actualizacion), 60.000 pasos, clipping de gradiente de norma 1.0, precision mixta (fp16 autocast con GradScaler) en CUDA con TF32 habilitado, semilla 20261129. Hardware: T4.

## Capacidades

- Prediccion de distogramas C-alfa a C-alfa (salida de forma `[L, L, 40]`, simetrizada) a partir de secuencia de aminoacidos.
- Generacion de mapas de distancia candidatos para analisis estructural descendente.
- Inferencia secuencial en ventanas de hasta 512 residuos (cadenas mas largas no estan cubiertas).
- No predice cadenas laterales, torsion de backbone ni coordenadas atomicas completas; solo distancias.
- No soporta tool calling, agentes ni multi-step reasoning (no es un modelo de lenguaje).
- No cubre complejos multiméricos, ligandos, acidos nucleicos ni proteinas de membrana: entrenado solo con monomeros de cadena unica.
- No dispone de capacidades multilingues ni de vision/audio.

## Casos de uso

- **Investigacion en modelos de espacio de estados para biosecuencias:** permite evaluar una SSM bidireccional diagonal pura (sin atencion) en una tarea de prediccion estructural y compararla frente a baselines basados en transformers.
- **Benchmarking de inferencia estructural desde secuencia:** el distograma generado puede usarse como fuente comparativa frente a otros predictores solo-secuencia, midiendo precision frente a estructuras del PDB.
- **Mapas de distancia candidatos para analisis descendente:** integrable en un pipeline que reciba los logits `[L, L, 40]` y aplique metodos de inferencia de coordenadas o planar/embedding para obtener geometria 3D aproximada, siempre con validacion experimental.
- **Prototipado de prediccion rapida de proteinas monomericas cortas:** modelos de hasta 512 residuos pueden procesarse con un coste computacional bajo dado que la arquitectura SSM usa convolucion FFT y no atencion cuadratica.
- **Estudios de ablacion de arquitecturas:** permite aislar el efecto de la SSM bidireccional frente a atencion o Mamba en tareas de plegado con un mismo presupuesto de datos (AtlasFold-Data).
- **Educacion y visualizacion:** la demo Protein-Sequence-Visualizer proporciona ejemplos con GB1, Trp-cage, Villin HP36 y ubiquitina para ilustrar prediccion de distogramas a partir de secuencia.
- **Generacion de pares de evaluacion para reconstruccion con reflejos permitidos:** util para investigacion en metricas de RMSD que toleran quiralidad ambigua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~200 MB de pesos (51,3M parametros) mas estado de activaciones; con ventana de 512 residuos, la matriz de distograma ocupa 512x512x40 logits (~42 MB en fp32) y las activaciones intermedias pueden elevar el consumo a varios cientos de MB segun batch.
- GPU recomendadas: entrenamiento sembrado en T4 (16 GB); inferencia cabe en cualquier GPU consumer desde ~8 GB (RTX 3060, RTX 4060, RTX 2060) y en GPU de datacenter (A100, H100, L40S) para lotes mayores.
- Cabe en GPU consumer: si, con VRAM holgada; el cuello de botella es el coste de las convoluciones FFT para secuencias cercanas a 512 residuos.
- Opciones de despliegue: PyTorch (libreria declarada) y ONNX (tag presente en el Hub); no se indica soporte para vLLM, llama.cpp, Ollama o TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el coste dominante por residuo deriva de las FFT sobre secuencias de hasta 512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoLMo-Fold | ~51M | 512 residuos | SSM bidireccional diagonal | atlasfold-data (other) | Hugging Face (FWKV/SoLMo-Fold) |
| ESMFold | ~690M | hasta ~1.000 residuos (varia por version) | Transformer con atencion | MIT (Meta AI) | Hugging Face / GitHub |
| OmegaFold | no disponible en la informacion | no disponible en la informacion | Transformer con pred. estructural | Licencia propia | GitHub |
| Mamba basado en proteinas (p. ej. variantes SSM) | no disponible | no disponible | SSM | variable | variable |

Nota: los datos de comparativa para alternativas se ofrecen solo como referencia general; no se dispone de numeros de benchmark verificados para SoLMo-Fold en la informacion recibida.

## Limitaciones y advertencias

- **Solo distancias:** no predice cadenas laterales, torsion de backbone ni coordenadas atomicas completas.
- **Quiralidad ambigua:** las distancias por si solas no fijan la mano; la reconstruccion puede ser una imagen especular, por lo que el RMSD debe calcularse permitiendo reflexiones.
- **Cadenas unicas:** no cubre complejos multiméricos, ligandos, acidos nucleicos ni proteinas de membrana (entrenado solo con monomeros de cadena unica).
- **Longitud limitada:** entrenamiento con recorte a 512 residuos; la evaluacion excluye cadenas mas largas, por lo que el rendimiento en proteinas de mayor tamano no esta caracterizado.
- **Sesgo de datos:** sesgo propio del repositorio PDB (prevalencia de proteinas solubles bien estudiadas, posible sesgo hacia familias cristalizables).
- **Riesgo de alucinacion estructural:** los distogramas son probabilidades; sin validacion experimental, no deben tratarse como estructuras determinadas.
- **Uso fuera de alcance:** prohibido para decisiones clinicas, diagnosticas o terapeuticas, diseno de agentes biologicos o toxinas, y como sustituto de estructuras experimentales.
- **Licencia:** licencia personalizada "atlasfold-data" (other) enlazada al repositorio de AtlasFold; revisar terminos antes de uso comercial o redistribucion.
- **Caveat de produccion:** al no incluir capas de atencion y basarse en convoluciones FFT, la latencia puede ser sensible a la longitud de ventana y al hardware de FFT.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/FWKV/SoLMo-Fold
- Demo (Space): https://huggingface.co/spaces/FWKV/Protein-Sequence-Visualizer
- Dataset (AtlasFold-Data): https://huggingface.co/datasets/Synthyra/AtlasFold-Data
- Licencia (AtlasFold en GitHub): https://github.com/SeonghwanSeo/atlasfold/blob/444f376d85b9954a5f2f5f3f8b3cbcae1201ebb1/LICENSE
- Perfil del autor: https://huggingface.co/FlameF0X
