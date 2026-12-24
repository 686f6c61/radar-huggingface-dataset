# epfl-neuroai/tokenizer-fmri-mirage

## Resumen

`tokenizer-fmri-mirage` es un conjunto de cuatro tokenizadores de cuantización vectorial desarrollados por el laboratorio NeuroAI de la EPFL para convertir mapas de resonancia magnética funcional (fMRI) en secuencias de 256 identificadores discretos y reconstruirlos de vuelta. Operan en el espacio de 1.412 parcelas definido por MIRAGE-MD, el modelo de codificación cerebral del mismo autor, y se entrenaron con sus datos y su preprocesado, de modo que las betas predichas por MIRAGE-MD pueden tokenizarse directamente.

Su relevancia radica en que habilita el entrenamiento de modelos generativos autorregresivos o enmascarados sobre respuestas cerebrales tratando los mapas de actividad como secuencias discretas, de forma análoga a como un tokenizador BPE o VQ opera sobre texto o imágenes. El repositorio aloja 32.405.549 parámetros en total (sumando las cuatro variantes) y pesa 0,4 GB en formato safetensors, bajo licencia Apache 2.0. No es un modelo de lenguaje: su pipeline en el Hub es `feature-extraction` con código personalizado y nombres de clase propios del dominio de neurociencia.

Las tasas de reconstrucción son altas (R² de hasta 0,992 sobre betas predichas de NSD y en torno a 0,90-0,94 sobre datos de BOLD registrados), y la variante enmascarada alcanza más de 22.000 mapas por segundo en una A100 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador de cuantizacion vectorial (FSQ y VQ/RVQ) con codificador y decodificador de autoencoder sobre 1.412 parcelas; codigo personalizado (`tokenizer_fmri_mirage`) |
| Parametros totales | 32.405.549 (suma de las cuatro variantes segun metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; cada mapa se codifica en 256 tokens (64 posiciones con 4 etapas en `ar-rvq` y en las variantes enmascaradas) |
| Tipos de cuantizacion | FSQ (cuantizacion escalar finita) y VQ/RVQ (cuantizacion vectorial residual) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos por variante, seleccionables mediante `variant`) |

## Arquitectura y entrenamiento

El modelo es un tokenizador discreto de mapas de actividad cerebral. Toma vectores de 1.412 parcelas z-estandarizadas por sujeto y parcela y los comprime en 256 identificadores enteros, que puede decodificar de vuelta al espacio de parcelas. Existen cuatro variantes con la misma interfaz: `ar-fsq` (por defecto), `ar-rvq`, `masked-fsq` y `masked-vq`.

Las dos variantes autorregresivas generan tokens ordenados: el token i depende solo de la entrada y de los tokens precedentes, de modo que un mapa se puede decodificar a partir de sus primeros tokens (`first=`). En `ar-fsq`, cada posición tiene sus propias proyecciones, por lo que un identificador solo tiene sentido junto a su posición y los modelos entrenados sobre estos tokens necesitan embeddings posicionales que codifiquen el índice del token en el mapa. `ar-rvq` agrupa 64 posiciones con 4 etapas residuales, con un vocabulario propio por etapa (4 × 16.384). Las variantes enmascaradas dividen el mapa en 64 grupos de parcelas con 4 tokens cada uno, permitiendo predecir tokens en cualquier orden; difieren en el cuantizador y, segun la model card, `masked-fsq` reconstruye mejor betas predichas de vídeos y BOLD predicho, mientras que `masked-vq` lo hace mejor para betas predichas de imágenes y BOLD registrado de HCP rest y CineBrain.

El entrenamiento utiliza los datos y el preprocesado de MIRAGE-MD, el modelo de codificación cerebral del que este tokenizador es complementario. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de optimización como RLHF o DPO; los datos disponibles indican únicamente que la validación se realizó sobre estímulos no vistos y sobre conjuntos retenidos de HCP y CineBrain (un dataset no visto durante el entrenamiento). Se recomienda ejecutar en float32 y fuera de autocast, pues menor precisión altera algunos identificadores; incluso en float32, aproximdamente 1 de cada 10.000 identificadores puede cambiar entre dispositivos o versiones de PyTorch sin efecto visible en el mapa decodificado.

## Capacidades

- Tokenizacion y detokenizacion de mapas fMRI de 1.412 parcelas (espacio MIRAGE-MD) en 256 identificadores enteros y viceversa.
- Cuatro variantes especializadas: autorregresivas ordenadas (`ar-fsq`, `ar-rvq`) y enmascaradas con grupos de tokens (`masked-fsq`, `masked-vq`).
- Codificacion de betas predichas por MIRAGE-MD directamente con normalizacion por sujeto (medias y desviaciones tipicas incluidas para 25 sujetos en `tok.subjects`; los sujetos de Friends no estan cubiertos).
- Decodificacion parcial: `decode(ids, first=16)` en `ar-fsq` o por etapas en `ar-rvq` permite reconstrucciones aproximadas a partir de los primeros tokens.
- Acceso a los vectores que lee el decodificador en cada posicion mediante `tok.vectors(ids)`.
- Interfaz compatible con `transformers` (`AutoModel.from_pretrained` con `trust_remote_code=True`) y uso sin `transformers` mediante carga directa de `modeling.py` con `safetensors` y `huggingface-hub`.
- Rendimiento medido en una NVIDIA A100 80 GB: `ar-fsq` 3.700 mapas/s en codificacion y 4.000 en decodificacion; `ar-rvq` 3.400/3.700; `masked-fsq` 22.000/23.000; `masked-vq` 15.000/23.000.
- No dispone de capacidades de generacion de texto, vision, audio, tool calling ni razonamiento multilingue: es un componente de neurociencia computacional.

## Casos de uso

- Entrenamiento de modelos generativos autorregresivos de respuestas cerebrales: las secuencias de 256 tokens de `ar-fsq` o `ar-rvq` permiten aplicar arquitecturas de tipo transformer causal sobre mapas fMRI, tratando la actividad cerebral como un lenguaje discreto.
- Modelado enmascarado de actividad cerebral: `masked-fsq` y `masked-vq` facilitan objetivos de prediccion tipo masked language modeling sobre grupos de parcelas, utiles para estudiar dependencias entre regiones.
- Compresion de betas de MIRAGE-MD en pipelines de neuroimagen: codificar las betas predichas (1.412 flotantes por estimulo) en 256 enteros reduce el almacenamiento y permite indexar grandes bases de estimulos (NSD, THINGS-fMRI, BOLD Moments, McMahon et al.) en un formato discreto.
- Analisis de datos de BOLD registrados en estudios de vision: con R² entre 0,87 y 0,94 en BOLD registrado de HCP movie, HCP rest, CineBrain y Friends, el tokenizador sirve para cuantizar series temporales de runs z-estandarizadas por parcela.
- Generacion condicionada de mapas cerebrales: combinando MIRAGE-MD (que protege imagenes a betas) con este tokenizador, se pueden construir modelos que generen betas cerebrales a partir de un token de imagen o texto y decodificarlas al espacio de parcelas.
- Evaluacion de modelos de codificacion cerebral: la reconstruccion R² por variante y por dataset proporciona una métrica de fidelidad del cuantizador al cuantificar betas predichas frente a registradas.
- Investigacion sobre representaciones cerebrales discretas: los identificadores por posicion y las etapas residuales de `ar-rvq` permiten estudiar jerarquia de informacion en el mapa cortical (primeras etapas como informacion gruesa).
- Preprocesado en pipelines de CI para imagenes cerebrales: la variante `masked-fsq` a 22.000 mapas/s en A100 hace viable tokenizar lotes grandes en fases de entrenamiento o evaluacion.

## Benchmarks y rendimiento

La model card proporciona R² entre el mapa original y el decodificado (tras eliminar la media por parcela) sobre datos no usados en entrenamiento:

| Conjunto y tipo | `ar-fsq` | `ar-rvq` | `masked-fsq` | `masked-vq` |
|---|---:|---:|---:|---:|
| NSD (betas predichas) | 0,992 | 0,992 | 0,987 | 0,992 |
| THINGS-fMRI (betas predichas) | 0,992 | 0,991 | 0,986 | 0,992 |
| BOLD Moments (betas predichas) | 0,963 | 0,958 | 0,965 | 0,949 |
| McMahon et al. (betas predichas) | 0,954 | 0,949 | 0,953 | 0,943 |
| NSD (betas registradas) | 0,943 | 0,934 | 0,942 | 0,931 |
| THINGS-fMRI (betas registradas) | 0,933 | 0,925 | 0,930 | 0,925 |
| BOLD Moments (betas registradas) | 0,937 | 0,929 | 0,930 | 0,928 |
| McMahon et al. (betas registradas) | 0,937 | 0,926 | 0,928 | 0,931 |
| Friends (BOLD predicho) | 0,961 | 0,960 | 0,959 | 0,949 |
| HCP movie (BOLD predicho) | 0,967 | 0,966 | 0,965 | 0,958 |
| CineBrain (BOLD predicho) | 0,967 | 0,966 | 0,966 | 0,958 |
| Friends (BOLD registrado) | 0,944 | 0,936 | 0,939 | 0,934 |
| HCP movie (BOLD registrado) | 0,934 | 0,927 | 0,927 | 0,928 |
| HCP rest (BOLD registrado) | 0,908 | 0,896 | 0,899 | 0,911 |
| CineBrain (BOLD registrado) | 0,898 | 0,879 | 0,894 | 0,907 |

Las betas corresponden a estimulos de test promediados sobre sujetos; el BOLD, a puntos temporales individuales de runs z-estandarizadas por parcela y promediados sobre runs. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un tokenizador de fMRI.

Rendimiento de inferencia (una NVIDIA A100 80 GB):

| Variante | Tokens | Vocabulario | Descarga | Codificacion (mapas/s) | Decodificacion (mapas/s) |
|---|---:|---:|---:|---:|---:|
| `ar-fsq` (por defecto) | 256 | 15.360 | 130 MB | 3.700 | 4.000 |
| `ar-rvq` | 256 (4 × 64) | 4 × 16.384 | 108 MB | 3.400 | 3.700 |
| `masked-fsq` | 256 | 15.360 | 56 MB | 22.000 | 23.000 |
| `masked-vq` | 256 | 16.384 | 57 MB | 15.000 | 23.000 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 0,4 GB en disco; cada variante pesa entre 56 MB (`masked-fsq`) y 130 MB (`ar-fsq`), con 32,4 millones de parámetros totales. La carga en GPU es del orden de menos de 1 GB de VRAM incluyendo activaciones para lotes pequeños, aunque no se publica una cifra exacta.
- Las tasas de rendimiento de la model card se midieron en una NVIDIA A100 80 GB; no se especifican resultados para otras GPU.
- Cabe holgadamente en GPU de consumo (cualquier GPU con algo más de 1 GB de VRAM libre debería servir para inferencia en float32), aunque no se han publicado cifras de rendimiento en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained` y `trust_remote_code=True`, o carga manual con `safetensors` y `huggingface-hub` sin `transformers`. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de componente).
- Latencia y throughput estimados: según la tabla anterior, entre 3.400 y 23.000 mapas/s en A100 80 GB según variante y dirección.
- Requisito de precisión: ejecutar en float32 y fuera de autocast; no se recomienda fp16/bf16.

## Comparativa con modelos similares

No se han proporcionado datos sobre modelos comparables en la información disponible. La model card únicamente referencia MIRAGE-MD, del mismo autor, que es el modelo de codificación cerebral complementario (predice betas a partir de imágenes) y no un tokenizador alternativo.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tokenizer-fmri-mirage` | Tokenizador VQ/FSQ de mapas fMRI | 32.405.549 (4 variantes) | No aplica (256 tokens) | Apache 2.0 | Hugging Face, `epfl-neuroai/tokenizer-fmri-mirage` |
| MIRAGE-MD | Modelo de codificacion cerebral | No disponible | No aplica | No disponible | Hugging Face, `epfl-neuroai/mirage-md` |
| Alternativas de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; los datos de entrenamiento provienen de un número limitado de sujetos y conjuntos (NSD, THINGS-fMRI, BOLD Moments, McMahon et al., HCP), por lo que el rendimiento puede degradarse en sujetos, escáneres o paradigmas distintos.
- Riesgo de alucinacion: no aplica como tal, pero los identificadores decodificados con una variante distinta de la que los generó devuelven un mapa incorrecto sin lanzar error, lo que puede propagar resultados espurios silenciosamente.
- Las parcelas 532 y 902 no contienen datos: pueden ser NaN en la entrada y sus valores decodificados carecen de significado. Cualquier NaN en otras parcelas es un error.
- El parámetro `subject=` aplica la media y la desviación típica de las predicciones de MIRAGE-MD para ese sujeto; solo se incluyen 25 sujetos (`tok.subjects`) y los sujetos de Friends no están cubiertos. Debe usarse el mismo sujeto que en el readout de MIRAGE-MD, no un readout promediado.
- La cuantización/descarga: un `snapshot_download` simple descarga las cuatro variantes; seleccionar `variant` descarga solo la variante elegida.
- Precisión: debe ejecutarse en float32 fuera de autocast. Incluso en float32, aproximadamente 1 identificador de cada 10.000 puede cambiar entre dispositivos o versiones de PyTorch, aunque sin efecto visible en el mapa decodificado.
- Compatibilidad de versiones: la integración con MIRAGE-MD requiere `transformers` entre 4.57 y 5.21.
- Seguridad: `trust_remote_code=True` ejecuta código Python del repositorio en la máquina local; conviene revisar los archivos y fijar `revision`.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución, con atribución y sin garantías; no se indica ninguna restricción adicional en la información disponible.
- No dispone de soporte multilingüe ni generación de texto; las etiquetas de idioma del Hub aparecen como no disponibles.
- Los límites de R² (por ejemplo, 0,879 en CineBrain con `ar-rvq`) indican pérdida de fidelidad en ciertos dominios de datos registrados; conviene validar la variante elegida con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/epfl-neuroai/tokenizer-fmri-mirage
- MIRAGE-MD (modelo complementario del mismo autor): https://huggingface.co/epfl-neuroai/mirage-md
- Paper 1 (arXiv): https://arxiv.org/abs/2502.13967
- Paper 2 (arXiv): https://arxiv.org/abs/2605.29850
