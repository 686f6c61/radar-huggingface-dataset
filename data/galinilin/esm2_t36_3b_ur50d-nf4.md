# galinilin/esm2_t36_3B_UR50D-nf4

## Resumen

ESM-2 3B en NF4 es una versión cuantizada a 4 bits del modelo de lenguaje de proteínas ESM-2 de 3.000 millones de parámetros desarrollado originalmente por Meta Platforms (Lin et al., *Science*, 2023). La cuantización la ha realizado el usuario independiente galinilin mediante bitsandbytes, almacenando las capas lineales en formato NF4 (NormalFloat4) con bloques de 64 y cómputo en fp16, mientras que la cabeza de masked-LM y la cabeza de contactos se mantienen en precisión completa. El resultado reduce el peso de los pesos de 5.4 GB a 1.4 GB, lo que permite ejecutar el modelo en GPUs de consumo como una T4 de 16 GB.

El modelo resuelve el problema de la huella de memoria en inferencia de modelos de proteínas de gran tamaño: ESM-2 3B en fp16 requiere unos 5.9 GB de VRAM en pico, mientras que esta versión NF4 baja a 2.0 GB, manteniendo una calidad prácticamente idéntica según las mediciones del autor. Es relevante porque habilita el uso de ESM-2 3B como extractor de embeddings y como módulo interno de modelos de predicción estructural como Chai-1 en hardware limitado, incluyendo entornos gratuitos de Colab.

La arquitectura subyacente es un transformer ESM-2 con 36 capas y 2.839.005.666 parámetros, entrenado sobre secuencias de proteínas (UR50D). El contexto de tokens es de 1.024 posiciones en la implementación original de ESM-2, aunque el autor reporta procesar lotes de hasta 4.096 tokens por lote en sus pruebas de rendimiento. La licencia es MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM-2 (36 capas), capas lineales cuantizadas en NF4 |
| Parametros totales | 2.839.005.666 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (límite de ESM-2 original); el autor reporta lotes de hasta 4.096 tokens en pruebas |
| Tipos de cuantizacion | NF4 4-bit con bloques de 64, cómputo fp16; se menciona int8 como alternativa |
| Idiomas soportados | No aplica (modelo de secuencias de proteínas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1.6 GB; carpeta de 1.5 GB) |

## Arquitectura y entrenamiento

El modelo base es ESM-2 (Evolutionary Scale Modeling 2), un transformer de 36 capas y 3.000 millones de parámetros entrenado por Meta Platforms sobre la base de datos UniRef50 (UR50D) de secuencias de proteínas. ESM-2 se entrena con un objetivo de masked language modeling: se enmascaran residuos de aminoácidos y el modelo aprende a predecirlos a partir del contexto, lo que produce representaciones internas ricas en información estructural y funcional. El paper original (Lin et al., *Science* 2023) documenta el entrenamiento sobre millones de secuencias y la capacidad de las representaciones para predecir estructura de proteínas.

Esta versión concreta no reentrena el modelo: aplica cuantización post-entrenamiento con bitsandbytes. Las capas lineales se almacenan en NF4 (NormalFloat4), un formato de 4 bits diseñado para distribuciones de pesos aproximadamente gaussianas, con bloques de 64 elementos y cómputo en fp16. La cabeza de masked-LM y la cabeza de contactos permanecen en precisión completa. El autor reporta que el modelo fue probado con transformers 5.22 y bitsandbytes 0.50, y que la cuantización introduce una pérdida pequeña pero medible en la tarea de predicción de temperatura de fusión de proteínas (Spearman 0.641 frente a 0.647 en fp16, con intervalo pareado de confianza del 95% de [−0.010, −0.001]).

## Capacidades

- Extracción de embeddings de proteínas: genera representaciones por residuo y por proteína (media de las representaciones de los residuos) útiles para predicción de propiedades.
- Masked language modeling sobre secuencias de aminoácidos: predice residuos enmascarados (top-1 de coincidencia del 97–100% frente a fp16 en las tres proteínas de prueba).
- Predicción de contactos entre residuos: la cabeza de contactos se mantiene en precisión completa.
- Integración como módulo de lenguaje de proteínas en Chai-1 para predicción de estructura tridimensional.
- Generación de embeddings compatibles con pipelines de downstream (regresión ridge, clasificación, análisis).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües de lenguaje natural: es un modelo específico de proteínas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Predicción de propiedades de proteínas: se extraen embeddings medios por proteína y se entrena un regresor (por ejemplo, ridge) para predecir temperatura de fusión, estabilidad u otras propiedades medibles. El autor valida este flujo con el conjunto FLIP Meltome (3.134 proteínas de test), donde el modelo NF4 alcanza un Spearman de 0.641.
- Predicción de estructura con Chai-1 en hardware limitado: se sustituye la función `_get_esm_contexts_for_sequences` de Chai-1 por una que use este checkpoint NF4, lo que permite ejecutar Chai-1 en una T4 de Colab con un pico de 8.4 GiB en lugar de 6.9 GiB, con una precisión estructural prácticamente idéntica (lDDT-Cα 0.920 frente a 0.922).
- Análisis de proteínas largas en entornos con poca RAM: con este checkpoint, Chai-1 procesa proteínas de hasta 500 residuos en una T4 gratuita (13 minutos, 6.4 GiB de RAM), frente al límite de 380 residuos con el ESM fp16 original.
- Docencia e investigación en bioinformática: el bajo requisito de VRAM (2.0 GB en pico) permite a estudiantes ejecutar ESM-2 3B en GPUs de consumo y explorar representaciones de proteínas sin infraestructura dedicada.
- Búsqueda y agrupamiento de proteínas: los embeddings por proteína sirven para similitud coseno, clustering y recuperación de homólogos en pipelines de anotación funcional.
- Preprocesamiento para modelos downstream: los embeddings congelados alimentan clasificadores ligeros de función proteica, localización subcelular o resistencia a fármacos en flujos de investigación.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el coste de NF4 frente a fp16 e int8 en tareas biológicas concretas, con métricas pareadas y intervalos de confianza.

## Benchmarks y rendimiento

Datos medidos por el autor en una Colab T4 frente al mismo modelo en fp16.

Predicción de temperatura de fusión (FLIP Meltome, split mixto, 3.134 proteínas de test, regresión ridge sobre embeddings medios, intervalos bootstrap del 95%):

| Precisión | Spearman | NF4 − fp16 (pareado) |
|---|---|---|
| fp16 | 0.647 [0.621, 0.672] | — |
| NF4 | 0.641 [0.615, 0.667] | [−0.010, −0.001] |

Memoria y velocidad (512 proteínas Meltome, hasta 4.096 tokens por lote, un modelo por proceso):

| Precisión | Pesos | Memoria GPU en pico | Proteínas/s |
|---|---|---|---|
| fp16 | 5.4 GB | 5.9 GB | 5.7 |
| int8 | 2.7 GB | 3.2 GB | 6.2 |
| NF4 | 1.4 GB | 2.0 GB | 5.4 |

Comparación de este checkpoint frente a fp16 en tres proteínas (ubiquitina, lisozima, tiorredoxina): coseno de embedding medio de 0.998–0.999 y coincidencia top-1 de residuo enmascarado del 97–100%.

Precisión estructural con Chai-1 (16 proteínas de cadena única del PDB posteriores a 2022, hasta 256 residuos, sin MSAs, una muestra de difusión, T4):

| ESM-2 3B | lDDT-Cα | TM-score | Tiempo por proteína | Memoria GPU en pico |
|---|---|---|---|---|
| Copia fp16 de Chai-1 | 0.922 | 0.927 | 178 s | 6.9 GiB |
| Este checkpoint NF4 | 0.920 | 0.928 | 167 s | 8.4 GiB |

La diferencia NF4 − fp16 en lDDT-Cα es −0.002 [−0.005, +0.002] (pareado, bootstrap del 95%). Los embeddings por residuo tienen un coseno de al menos 0.987 respecto a los de Chai-1.

## Requisitos de hardware

- VRAM estimada para inferencia: 2.0 GB en pico con NF4 (frente a 5.9 GB en fp16 y 3.2 GB en int8) para lotes de hasta 4.096 tokens.
- GPU recomendadas: T4 (16 GB), RTX 4090, A100, H100. El autor valida el funcionamiento en una Colab T4.
- Cabe en GPUs de consumo: sí, en cualquier GPU con al menos 2–3 GB de VRAM libre; el autor lo ejecuta en una T4 gratuita.
- Opciones de despliegue: transformers con bitsandbytes y accelerate (requiere GPU CUDA); no se menciona soporte de llama.cpp, Ollama, vLLM ni TGI para este checkpoint.
- Latencia y throughput: 5.4 proteínas/s en NF4 frente a 5.7 en fp16 (512 proteínas Meltome, lotes de hasta 4.096 tokens); en Chai-1, 167 s por proteína frente a 178 s con fp16.
- RAM del sistema: con Chai-1 y este checkpoint, una T4 gratuita de 12.7 GB procesa proteínas de hasta 500 residuos (6.4 GiB de RAM); a 760 residuos se agota la VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| galinilin/esm2_t36_3B_UR50D-nf4 | 2.839 M | 1.024 tokens | NF4 4-bit | MIT | Hugging Face |
| facebook/esm2_t36_3B_UR50D (fp16) | 2.839 M | 1.024 tokens | fp16 | MIT | Hugging Face |
| Versión int8 de ESM-2 3B (mencionada por el autor) | 2.839 M | 1.024 tokens | int8 | MIT | No disponible como checkpoint publicado en la información |
| ESM-2 de menor tamaño (hasta 650M, probados por el autor en int8) | hasta 650 M | 1.024 tokens | int8 | MIT | Hugging Face |

El autor indica que int8 igualó a fp16 dentro de ±0.002 en todos los tamaños de ESM-2 probados hasta 650M, pero no publica un checkpoint int8 de 3B. No se dispone de datos de benchmarks de otros modelos de proteínas comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NF4 introduce una pérdida pequeña pero estadísticamente significativa en la predicción de temperatura de fusión (Spearman −0.005, intervalo pareado por debajo de cero); si la tarea es sensible a esta diferencia, el autor recomienda int8.
- El modelo no ha sido evaluado para usos distintos de la representación de proteínas para investigación; no es apto para uso clínico.
- No es un modelo de lenguaje natural: no procesa texto, no soporta tool calling, agentes ni capacidades multilingües.
- El contexto está limitado a 1.024 tokens en la implementación original de ESM-2; las pruebas con lotes de 4.096 tokens se refieren a la agregación de lotes, no a una ventana de contexto ampliada.
- La integración con Chai-1 requiere sustituir una función interna (`_get_esm_contexts_for_sequences`) y ha sido probada con versiones concretas (chai_lab 0.6.1, torch 2.6, transformers 5.26, bitsandbytes 0.50, accelerate); cambios de versión pueden romper la compatibilidad.
- Los resultados de precisión estructural con Chai-1 pueden ser optimistas porque algunas proteínas de prueba podrían parecerse a datos de entrenamiento de Chai-1; el autor lo advierte explícitamente.
- El pico de memoria en Chai-1 con este checkpoint es mayor (8.4 GiB frente a 6.9 GiB) porque el modelo NF4 permanece en la GPU entre proteínas; en entornos con VRAM muy ajustada esto puede ser un inconveniente.
- La licencia MIT permite uso comercial, pero se debe citar Lin et al. 2023 al usar el modelo.
- El modelo tiene 42 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/galinilin/esm2_t36_3B_UR50D-nf4
- Modelo base: https://huggingface.co/facebook/esm2_t36_3B_UR50D
- Paper de ESM-2 (Lin et al., Science 2023): https://www.science.org/doi/10.1126/science.ade2574
- Repositorio de Chai-1: https://github.com/chaidiscovery/chai-lab
- Notebook del autor con Chai-1, Boltz-2 y OpenFold3 en T4: https://huggingface.co/galinilin/esm2_t36_3B_UR50D-nf4/blob/main/boltz2_chai1_openfold3_t4.ipynb
