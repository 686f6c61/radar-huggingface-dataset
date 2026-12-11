# 0x-Khalil/OSAE

## Resumen

OSAE (Overcomplete Sparse Autoencoders) es un estudio controlado publicado por el autor independiente 0x-Khalil que investiga si un autoencoder convolucional sobrecompleto con regularización L1 (sparse coding) aprende representaciones visuales que transfieren mejor a la clasificación de STL-10 que un autoencoder subcompleto convencional. El repositorio incluye los pesos del tronco ResNet-18 preentrenado de forma autosupervisada sobre las 100.000 imágenes sin etiquetar de STL-10, junto con resultados, configuraciones y particiones de datos. No es un modelo generativo ni de lenguaje: es un artefacto de investigación en representación visual.

La arquitectura base es una ResNet-18 adaptada a entradas de 96×96 píxeles (stem 3×3 con stride 2, sin max-pool), compartida entre todas las variantes para aislar el efecto del tipo de autoencoder. La variante principal, `C2048_l0.01_mask0.5`, emplea un cuello latente de 2048×6×6 = 73.728 coeficientes (2,67× la dimensión de entrada) con penalización L1 de λ = 0,01 y enmascaramiento como ruido de denoising durante el preentrenamiento.

El interés actual del artefacto es metodológico: ofrece una comparación rigurosa con tres semillas, selección de modelo solo en validación y evaluación única en test, frente a un ResNet-18 supervisado desde cero y un autoencoder estándar. Los pesos publicados permiten reproducir el protocolo de fine-tuning completo o con encoder congelado sin reentrenar el preentrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-18 adaptada a 96×96 (stem 3×3/2, sin max-pool) con autoencoder convolucional sobrecompleto y latente L1-sparse |
| Parámetros totales | 11.174.000 (1,1174e7) en el clasificador downstream completo |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen 96×96×3) |
| Tipos de cuantización | no disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | `.pt` (state dict de PyTorch, clave `"encoder"`) |

## Arquitectura y entrenamiento

El tronco es una ResNet-18 modificada para resoluciones de 96×96: el stem usa convolución 3×3 con stride 2 y se elimina el max-pool inicial, de modo que el mapa latente final tiene resolución espacial 6×6. Sobre ese tronco se acopla un autoencoder convolucional cuyo cuello latente varía según la variante: 128 canales (4.608 coeficientes, 0,17× la entrada, subcompleto) o 2048 canales (73.728 coeficientes, 2,67× la entrada, sobrecompleto). La variante sparse añade una penalización L1 con λ = 0,01, seleccionado sobre validación, y opcionalmente ruido de denoising gaussiano o por enmascaramiento (mask 0,5) durante el preentrenamiento.

El preentrenamiento es autosupervisado sobre las 100.000 imágenes sin etiquetar de STL-10. El protocolo downstream compara dos regímenes: fine-tuning completo y encoder congelado, con tres semillas por configuración, subconjuntos estratificados idénticos, selección de modelo exclusivamente en validación y una única evaluación final en el split de test oficial (8.000 imágenes). El clasificador downstream es idéntico para todas las variantes, lo que aísla el efecto del preentrenamiento. No se documenta en la información disponible el número exacto de épocas ni el optimizador empleado en el preentrenamiento.

## Capacidades

- Extracción de características visuales autosupervisadas para imágenes de 96×96 píxeles en formato RGB.
- Clasificación de imágenes de 10 clases (STL-10) mediante fine-tuning completo o encoder congelado.
- Representaciones latentes dispersas (L1) con coeficientes interpretables por activación.
- Reconstrucción de imágenes de entrada a través del decodificador del autoencoder.
- Transferencia a clasificación con pocas etiquetas: el estudio mide el rendimiento al 10, 25, 50 y 100 % de los datos etiquetados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general más allá de 96×96, audio ni generación de texto.

## Casos de uso

- Investigación en aprendizaje autosupervisado: servir como línea base reproducible para comparar variantes de autoencoders (subcompleto vs. sobrecompleto, con y sin L1, con y sin denoising) sobre un protocolo idéntico de validación y test.
- Estudio de eficiencia de etiquetas: evaluar cuánto ayuda el preentrenamiento autosupervisado cuando solo se dispone del 10 % o 25 % de las etiquetas, usando los subconjuntos estratificados incluidos en `data_splits/`.
- Análisis de representaciones: el repositorio incluye métricas de dispersión, reconstrucción, separabilidad, PCA, t-SNE, UMAP y CKA para comparar cómo se organiza el espacio latente entre variantes.
- Prototipado de clasificadores de bajo coste: el fine-tuning completo consume unos 147-153 segundos y ~919 MB de memoria pico por ejecución, lo que permite iterar rápidamente en una única GPU consumer.
- Docencia y reproducción de experimentos: el código de carga (`Classifier` + `load_state_dict`) y las configuraciones exactas permiten reproducir los resultados en un entorno académico sin infraestructura especial.
- Base para transferencia a otros dominios de imágenes pequeñas: el tronco preentrenado puede inicializar tareas de clasificación con entradas de 96×96, aunque la información disponible no documenta evaluaciones fuera de STL-10.

## Benchmarks y rendimiento

Resultados en test_top1 (%) con fine-tuning completo, media ± desviación estándar sobre semillas, en el split de test oficial de STL-10 (8.000 imágenes):

| Modelo | Variante | 10 % | 25 % | 50 % | 100 % |
|---|---|---|---|---|---|
| ResNet-18 baseline | scratch | 44,11 ± 0,62 | 54,44 ± 1,86 | 65,16 ± 0,97 | 72,77 ± 0,40 |
| Standard AE | C128_l0_clean | 49,19 ± 0,28 | 58,44 ± 0,29 | 65,80 ± 0,12 | 68,91 ± 0,64 |
| Sparse OAE | C2048_l0.01_mask0.5 | 49,55 ± 0,84 | 59,21 ± 0,54 | 67,40 ± 0,14 | 69,82 ± 4,37 |

Resultados en test_macro_f1 (%) con fine-tuning completo:

| Modelo | Variante | 10 % | 25 % | 50 % | 100 % |
|---|---|---|---|---|---|
| ResNet-18 baseline | scratch | 44,00 ± 0,65 | 54,40 ± 1,93 | 65,21 ± 0,97 | 72,87 ± 0,39 |
| Standard AE | C128_l0_clean | 49,02 ± 0,28 | 58,46 ± 0,28 | 65,84 ± 0,16 | 68,81 ± 0,77 |
| Sparse OAE | C2048_l0.01_mask0.5 | 49,36 ± 0,82 | 59,16 ± 0,46 | 67,45 ± 0,15 | 69,76 ± 4,46 |

Resultados en val_top1 (%) con fine-tuning completo:

| Modelo | Variante | 10 % | 25 % | 50 % | 100 % |
|---|---|---|---|---|---|
| ResNet-18 baseline | scratch | 47,47 ± 2,31 | 57,20 ± 1,22 | 64,40 ± 1,59 | 70,33 ± 1,10 |
| Standard AE | C128_l0_clean | 51,13 ± 0,42 | 57,07 ± 0,95 | 62,27 ± 1,50 | 64,33 ± 1,30 |
| Sparse OAE | C2048_l0.01_mask0.5 | 50,40 ± 1,83 | 59,33 ± 0,31 | 64,07 ± 0,70 | 66,80 ± 0,53 |

Coste de entrenamiento downstream (media por ejecución): entre 145,1 y 153,0 segundos, con 919,2 MB de memoria pico y 11.174.000 parámetros entrenables en todas las variantes de 128 y 2048 canales listadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el tronco ResNet-18 con entrada 96×96 y 11,17 M de parámetros ocupa del orden de decenas de MB en fp32; el checkpoint del repositorio totaliza 0,5 GB (incluye resultados y artefactos auxiliares).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia; para fine-tuning completo, los ~919 MB de memoria pico observados caben en GPUs consumer como GTX 1660, RTX 3060 o superiores.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna con 4 GB o más; también es viable en CPU para inferencia puntual.
- Opciones de despliegue: el artefacto se distribuye como state dict de PyTorch y se carga con `torch.load` mediante la clase `Classifier` del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada. El tiempo de entrenamiento downstream reportado (~147-153 s por ejecución) da una referencia del coste computacional, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Test top1 (100 %) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSAE (Sparse OAE, C2048_l0.01_mask0.5) | 11,17 M | imagen 96×96×3 | 69,82 ± 4,37 | apache-2.0 | Hugging Face |
| Standard AE (C128_l0_clean, misma base) | 11,17 M | imagen 96×96×3 | 68,91 ± 0,64 | apache-2.0 | incluido en el mismo repo |
| ResNet-18 supervisado desde cero | 11,17 M | imagen 96×96×3 | 72,77 ± 0,40 | no disponible | no disponible |

La comparación interna del propio estudio muestra que el preentrenamiento autosupervisado supera al baseline supervisado con pocas etiquetas (10 % y 25 %), pero queda por debajo al 100 %. No se dispone de comparación con otros autoencoders visuales publicados en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en STL-10 y entradas de 96×96; no se documenta su comportamiento en otras resoluciones, dominios o conjuntos de datos.
- No es un modelo de lenguaje ni multimodal: no genera texto, no soporta tool calling ni agentes.
- El baseline supervisado desde cero alcanza mayor precisión al 100 % de las etiquetas (72,77 % frente a 69,82 %), por lo que el preentrenamiento autosupervisado no es ventajoso en régimen de datos completos.
- La variante sparse OAE presenta una desviación estándar alta al 100 % (4,37 puntos), lo que indica inestabilidad entre semillas en ese régimen.
- Riesgo de sobreajuste a las particiones y protocolo concretos del estudio; los resultados deben interpretarse dentro de ese diseño experimental.
- No se documentan sesgos específicos del dataset STL-10 más allá de los conocidos del conjunto original (posible desbalance y sesgos de dominio en las 10 clases).
- Licencia apache-2.0 permite uso comercial, pero el artefacto es un resultado de investigación sin garantías de rendimiento en producción.
- No se publican métricas de latencia, throughput ni robustez frente a distribuciones fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/0x-Khalil/OSAE
- Repositorio de código: https://github.com/0x-khalil/OSAE
- Resultados detallados: `results/RESULTS.md` dentro del repositorio de Hugging Face
- Figuras y curvas de eficiencia de etiquetas: `results/figures/`
- Análisis de representaciones (PCA, t-SNE, UMAP, CKA): `results/representation/`
- Configuraciones y particiones: `configs/`, `data_splits/`
