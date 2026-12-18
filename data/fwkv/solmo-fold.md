# FWKV/SoLMo-Fold

## Resumen

SoLMo-Fold es un modelo de predicción de estructura de proteínas desarrollado por FWKV (FlameF0X) que estima un distograma —una distribución sobre distancias C-alpha a C-alpha— a partir de una secuencia de aminoácidos. Se construye sobre la arquitectura SoLMo, un modelo de espacio de estados (SSM) bidireccional diagonal sin capas de atención, y sustituye el mecanismo de atención habitual en modelos de estructura proteica por bloques SSM con convolución FFT.

El modelo tiene aproximadamente 51 millones de parámetros, 8 capas, ancho de modelo de 640 y una representación de pares de 64 canales. Su salida es un tensor simétrico de logits de distograma de forma [L, L, 40], con bins de distancia entre 2 y 22 Å. Se entrenó sobre el dataset Synthyra/AtlasFold-Data, compuesto por monómeros de RCSB PDB, con validación en objetivos CAMEO.

Es relevante como caso de estudio de SSMs aplicados a secuencias biológicas: demuestra que una arquitectura sin atención puede predecir mapas de distancia de proteínas con un coste computacional bajo (entrenamiento en una T4), lo que abre la puerta a inferencia en hardware modesto y a investigación sobre alternativas a los transformers en biología estructural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM diagonal bidireccional con bloques SwiGLU y cabeza de distograma por pares |
| Parametros totales | Aproximadamente 51M (objetivo de diseño; confirmar con el recuento impreso) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 residuos (ventana de entrenamiento; los conjuntos de validación y test omiten cadenas de más de 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (entrada de secuencia de aminoácidos, 21 tokens de residuo más padding) |
| Licencia | Otra (atlasfold-data) |
| Formato de pesos | PyTorch (librería pytorch; tamaño del repo 1.4 GB) |

## Arquitectura y entrenamiento

SoLMo-Fold apila 8 bloques. Cada bloque aplica primero una SSM bidireccional pre-normalizada: una SSM diagonal hacia delante y otra hacia atrás (ejecutada sobre la secuencia invertida) con parámetros separados que se suman. Cada SSM diagonal usa una constante de tiempo aprendida por canal que varía entre 1 y 512 residuos, y la recurrencia `s[t] = a·s[t-1] + (1-a)·SiLU(u[t])` se calcula como convolución FFT. Las posiciones de padding se ponen a cero antes de la recurrencia para que no afecten a los estados válidos. Después viene una capa feed-forward SwiGLU pre-normalizada con conexión residual. Tras los bloques, una RMSNorm final alimenta una cabeza por pares: dos proyecciones lineales de cada residuo se suman, pasan por SiLU y una capa lineal hasta 40 logits, que luego se simetrizan. Los bins de distancia cubren de 2 a 22 Å con bordes abiertos.

El entrenamiento usa entropía cruzada sobre los 40 bins de distancia ignorando pares de padding, optimizador AdamW con betas (0.9, 0.95) y weight decay 0.05 solo en matrices, learning rate pico de 3e-4 con 1.500 pasos de warmup y decaimiento coseno hasta el 10%, batch de 2 proteínas por micro-batch con 8 pasos de acumulación (16 proteínas por actualización), 60.000 pasos, clipping de gradiente con norma 1.0, precisión mixta (fp16 autocast con GradScaler) en CUDA con TF32 activado, semilla 20261129 y hardware T4. Los datos provienen de monómeros de RCSB PDB (solo cadenas simples de al menos 30 residuos con coordenadas C-alpha completas); la pertenencia al test se asigna por hash determinista del ID de clúster de secuencia, las muestras de más de 512 residuos se recortan en ventana aleatoria durante entrenamiento y solo se usan átomos C-alpha.

## Capacidades

- Predicción de distograma: genera logits simétricos [L, L, 40] de distancias C-alpha a C-alpha con bins entre 2 y 22 Å.
- Modelado de secuencia de proteínas: entrada de tokens de aminoácido (21 tokens de residuo más padding).
- Inferencia de estructura a partir de distogramas: el distograma puede convertirse en modelo 3D mediante ajuste por descenso de gradiente (500 pasos) y superposición de Kabsch.
- Procesamiento de secuencias largas: ventana de hasta 512 residuos.
- Sin mecanismo de atención: la recurrencia SSM captura dependencias de largo alcance mediante constantes de tiempo aprendidas por canal.
- No soporta tool calling, function calling, agentes, visión, audio ni capacidades multilingües (es un modelo específico de dominio biológico).

## Casos de uso

- Investigación en predicción de distancias solo por secuencia: usar el modelo como línea base para comparar arquitecturas SSM frente a transformers en tareas de estructura proteica.
- Generación de mapas de distancia candidatos para análisis posterior: producir distogramas que se convierten en modelos 3D aproximados y se validan con datos experimentales o métodos computacionales adicionales.
- Benchmarking de inferencia de estructura basada en distogramas: evaluar el modelo frente a otras líneas base solo por secuencia usando métricas como NLL, perplejidad, precisión de contactos de largo alcance y RMSD de reconstrucción.
- Estudio de SSMs en secuencias biológicas: analizar cómo las constantes de tiempo aprendidas (1 a 512 residuos) capturan interacciones de largo alcance sin atención.
- Análisis de variantes de proteínas: comparar distogramas predichos para secuencias variantes (como el caso de estudio GB1/1PGA con la variante `pred_cell_vs_1PGA`) y detectar cambios en el mapa de contactos.
- Prototipado en hardware modesto: dado su tamaño de ~51M parámetros y entrenamiento en T4, sirve para experimentos de investigación en GPU de consumo.
- Validación de pipelines de plegamiento: usar el modelo como componente de un pipeline mayor que combine distogramas con métodos de reconstrucción 3D.

## Benchmarks y rendimiento

Los resultados de los splits de validación (CAMEO) y test (clústeres retenidos) están marcados como [TBD] en la model card. Solo hay datos del caso de estudio GB1/1PGA (L = 56, prueba de humo de un solo objetivo), que no sustituyen a los splits principales:

| Target / Run | Distogram NLL | Perplexity | P@L/2 long (\|i-j\| >= 24) | P@L long (\|i-j\| >= 24) | Dist MAE (Å) | dRMSD (Å) | C-α RMSD (Å) | Approx TM-score | Fit Loss |
|---|---|---|---|---|---|---|---|---|---|
| `1PGA_ref` (GB1 canónico) | 1.85 | 6.35 | 0.93 | 0.54 | 0.84 | 0.93 | 1.47 | 0.81 | 1.00 |
| `pred_cell_vs_1PGA` (secuencia variante) | — | — | 0.89 | 0.55 | 0.93 | 1.05 | 1.64 | 0.76 | 1.07 |
| `shuffled_GB1_vs_1PGA` (control) | 3.73 | 41.65 | 0.00 | 0.05 | 4.44 | 6.27 | 9.60 | 0.11 | — |

Nota: el RMSD de reconstrucción se calcula sobre un subconjunto de 16 proteínas, por lo que es ruidoso; hay que reportar el tamaño del subconjunto con cada número. La precisión de contactos de largo alcance en el caso de estudio usa una definición `|i - j| >= 24` distinta de la métrica principal (`|i - j| >= 12`, corte 8 Å).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con ~51M parámetros en fp16, el peso ocuparía del orden de 100 MB, pero no se han publicado cifras oficiales.
- GPU recomendadas: el entrenamiento se realizó en una T4, lo que indica que el modelo cabe en GPUs de gama media.
- GPU de consumo: por el tamaño de parámetros, es probable que quepa en GPUs de consumo, pero no hay datos publicados de requisitos de VRAM.
- Opciones de despliegue: el modelo es PyTorch (`library_name: pytorch`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El modelo se posiciona como línea base de predicción de distograma solo por secuencia frente a otras líneas base, pero no se proporcionan resultados de esos modelos para establecer una tabla comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento solo con monómeros de RCSB PDB limita la generalización a otras clases de proteínas.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir distogramas poco fiables para secuencias fuera de la distribución de entrenamiento (el control `shuffled_GB1_vs_1PGA` muestra NLL de 3.73 y RMSD de 9.60 Å).
- Limitaciones de contexto o idioma: ventana máxima de 512 residuos; los conjuntos de validación y test omiten cadenas más largas. No soporta complejos multicadena, ligandos, ácidos nucleicos ni proteínas de membrana (entrenado solo con monómeros de cadena simple).
- Restricciones de licencia: licencia `other` con nombre `atlasfold-data`; hay que consultar el enlace de licencia en el repositorio de AtlasFold antes de uso comercial.
- Caveats para producción: usos fuera de alcance incluyen decisiones clínicas, diagnósticas o terapéuticas, diseño de agentes biológicos o toxinas, y uso como sustituto de estructuras determinadas experimentalmente. Los resultados de validación y test están pendientes ([TBD]), por lo que no hay métricas consolidadas de rendimiento. El tamaño de parámetros es un objetivo de diseño (~51M) y debe confirmarse con el recuento impreso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FWKV/SoLMo-Fold
- Dataset: https://huggingface.co/datasets/Synthyra/AtlasFold-Data
- Licencia (AtlasFold): https://github.com/SeonghwanSeo/atlasfold/blob/444f376d85b9954a5f2f5f3f8b3cbcae1201ebb1/LICENSE
- Perfil del autor: https://huggingface.co/FlameF0X
