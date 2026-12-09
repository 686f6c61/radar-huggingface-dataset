# dinghhhhhhhhhhhhhhh/CreatiPhage-1.6-300M

## Resumen

CreatiPhage-1.6-300M es un modelo de lenguaje de ADN autorregresivo con 299.060.608 parámetros, desarrollado por Hao Ding, Nannan Wu y Tianyi Qiu, y publicado por el usuario dinghhhhhhhhhhhhhhh en Hugging Face. Está especializado en genomas de bacteriófagos y utiliza un vocabulario de nucleótidos individuales (A, T, C, G), lo que lo aleja de los tokenizadores por k-mers habituales en modelos genómicos de propósito general. Su contexto de 131.072 tokens permite procesar genomas completos de fagos en una sola pasada, algo relevante para tareas de síntesis y anotación de genomas víricos.

El modelo se entrenó exclusivamente con 918.726 registros víricos desduplicados que suman 39,90 Gbp, sin incluir genomas bacterianos. A pesar de esa restricción, la model card reporta que supera a Evo 1 7B y queda a un 1,9 % de Evo 2 7B en perplejidad sobre genomas de fagos retenidos, usando un 4,3 % de los parámetros de este último. Esa relación entre tamaño y rendimiento es el argumento central del modelo: un backbone compacto con mecanismos de memoria de k-mers y atención local/global que compite con modelos genómicos mucho mayores.

La relevancia actual del modelo reside en su nicho: la generación y el análisis computacional de genomas de bacteriófagos, un campo con aplicaciones en terapia fágica, biología sintética y estudio de la ecología vírica. La ficha se basa únicamente en la información publicada en Hugging Face y en los enlaces que la model card proporciona; no se han verificado experimentalmente los resultados declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con atención local/global, GQA, QK-Norm, RoPE y memoria Engram de k-mers |
| Parametros totales | 299.060.608 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | No disponible (la model card recomienda mantener pesos en FP32 y usar autocast BF16 en CUDA) |
| Idiomas soportados | No disponible (el modelo opera sobre secuencias de ADN, no sobre lenguaje natural) |
| Licencia | CC BY 4.0 para los pesos; Apache 2.0 para el código |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

El backbone consta de 16 capas con dimensión 1.024, atención GQA con 16 cabezas de consulta y 4 de clave/valor, QK-Norm y RoPE con theta de 10.000. La atención es local de 4.096 tokens, con capas globales en las posiciones 0, 4, 8 y 12, lo que permite combinar procesamiento eficiente de secuencias largas con acceso global periódico. Incorpora una memoria Engram de k-mers en la capa 2 con valores de k de 3, 6 y 12, residuales de atención por bloques de tamaño 4, y SwiGLU con anchura 4.608 (2.304 en la última capa). La cabeza de salida está atada al embedding y tiene 7 tokens, complementada durante el entrenamiento por una cabeza auxiliar de tripletes de 64 vías.

El vocabulario es de 7 tokens: `0` para BOS/PAD, `1` A, `2` T, `3` C, `4` G, `5` EOS y `6` fragmento. Los registros completos se codifican como `[BOS, bases, EOS]` y los fragmentos llevan el token de fragmento al inicio. El corpus de entrenamiento son 918.726 registros víricos desduplicados (39,90 Gbp), sin genomas bacterianos. La model card no detalla la composición exacta del dataset ni si hubo fases de RLHF o DPO; el checkpoint publicado corresponde al paso 43.562.

## Capacidades

- Generación autorregresiva de secuencias de ADN de fagos a nivel de nucleótido individual.
- Modelado de lenguaje genómico con contexto de 131.072 tokens, suficiente para genomas de fagos completos.
- Generación de genomas completos: la model card reporta 37 cromosomas completos de cinco módulos sobre 1.024 intentos, incluido un contig de 43,6 kb con 100 % de CheckV.
- Predicción de estructuras proteicas de novo mediante ESMFold a partir de secuencias generadas (pLDDT mediano de 52,12).
- Predicción zero-shot de cápsides de operones con TM-score de 0,8304 en 28 fagos.
- Clasificación de tres dominios con AUROC de 0,9960.
- Evaluación de eficiencia traduccional en *E. coli*: supera a Evo 2 7B en 3 de 4 ensayos.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni capacidades multimodales.

## Casos de uso

- Diseño computacional de genomas de fagos: el modelo puede generar secuencias completas con tokens BOS/EOS y contexto de 131.072 tokens, lo que permite proponer candidatos de genoma entero para posterior validación in silico.
- Anotación y predicción de proteínas víricas: a partir de secuencias generadas o existentes, se pueden derivar proteínas y evaluar su plegamiento con ESMFold para priorizar candidatos estructurales.
- Estudio de operones y cápsides: la predicción zero-shot de cápsides con TM-score alto facilita el cribado de módulos estructurales en genomas de fagos sin necesidad de entrenamiento específico.
- Clasificación taxonómica de secuencias víricas: el AUROC de 0,9960 en clasificación de tres dominios sugiere uso en pipelines de identificación de fagos frente a otros dominios biológicos.
- Análisis de eficiencia traduccional: los ensayos en *E. coli* permiten usar el modelo como predictor de expresión proteica en huéspedes bacterianos, útil en biología sintética.
- Investigación en ecología vírica: el corpus de 918.726 registros víricos y el contexto largo permiten modelar fragmentos metagenómicos y explorar diversidad de fagos.
- Educación y prototipado: el cuaderno de Colab para GPU T4 gratuita y la librería `creatiphage` facilitan experimentos rápidos sin infraestructura dedicada.

## Benchmarks y rendimiento

| Benchmark | CreatiPhage-1.5 (140M) | CreatiPhage-1.6 (299M) | Referencia |
|---|---:|---:|---|
| Perplejidad en test retenido (7.500 genomas) ↓ | 2,9753 | 2,7939 | Evo 2 7B: 2,7412 / Evo 1 7B: 2,9628 |
| pLDDT mediano de ESMFold en marcador de novo ↑ | 36,06 | 52,12 | 56,5 % de pLDDT ≥ 70 con <50 % de identidad de entrenamiento |
| Cromosomas completos de cinco módulos (de 1.024) ↑ | 10 | 37 | Incluye contig EOS de 43,6 kb, 100 % CheckV |
| TM-score zero-shot de cápside de operón (28 fagos) ↑ | 0,7516 | 0,8304 | 22/28 con TM ≥ 0,75 (39,1 % de identidad mediana con WT) |

La model card también declara un AUROC de 0,9960 en clasificación de tres dominios y una ventaja sobre Evo 2 7B en 3 de 4 ensayos de eficiencia traduccional en *E. coli*. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje natural, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB solo para pesos (299 M de parámetros × 4 bytes), más activaciones y caché KV para contextos largos; el repo ocupa 1,2 GB.
- En BF16 los pesos ocuparían unos 0,6 GB, aunque la model card recomienda mantener los pesos en FP32 y usar autocast BF16 en CUDA.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para contextos moderados; una T4 gratuita es suficiente según el cuaderno de Colab del autor.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, siempre que la memoria alcance para el contexto de 131.072 tokens, que puede dominar el consumo por la caché KV.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y la librería `creatiphage` instalable desde el repositorio de GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad en fagos (test) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| CreatiPhage-1.6-300M | 299 M | 131.072 | 2,7939 | CC BY 4.0 (pesos) / Apache 2.0 (código) | Hugging Face |
| CreatiPhage-1.5 | 140 M | No disponible | 2,9753 | No disponible | Hugging Face |
| Evo 1 7B | 7 B | No disponible | 2,9628 | No disponible | No disponible en la información |
| Evo 2 7B | 7 B | No disponible | 2,7412 | No disponible | No disponible en la información |

La comparación se limita a los datos de la model card; no se dispone de especificaciones de contexto, licencia ni disponibilidad de Evo 1 y Evo 2 en la información proporcionada.

## Limitaciones y advertencias

- El modelo se entrenó exclusivamente con genomas víricos, sin genomas bacterianos; su generalización fuera de fagos es limitada y no está caracterizada.
- Los resultados de generación, predicción proteica y estructural son computacionales y no establecen actividad biológica ni seguridad experimental, tal como advierte la model card.
- Riesgo de alucinación biológica: las secuencias generadas pueden ser plausibles estadísticamente pero no viables ni funcionales.
- No se documentan sesgos específicos, pero el corpus desduplicado de 918.726 registros víricos puede infrarrepresentar linajes poco secuenciados.
- El contexto de 131.072 tokens exige gestión cuidadosa de la memoria; no se documentan técnicas de cuantización ni despliegue optimizado.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero el código tiene licencia Apache 2.0 y conviene revisar ambas por separado.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; debe auditarse antes de usarlo en producción.
- No hay información sobre idiomas humanos, tool calling ni capacidades de agente; no debe emplearse como modelo de lenguaje general.
- El número de descargas (48) y de likes (0) indica una adopción muy baja, sin validación independiente conocida.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/dinghhhhhhhhhhhhhhh/CreatiPhage-1.6-300M)
- [Repositorio de código en GitHub](https://github.com/dhnihaoya/CreatiPhage-1.6)
- [Cuaderno de inicio rápido en Colab](https://colab.research.google.com/github/dhnihaoya/CreatiPhage-1.6/blob/main/notebooks/quickstart.ipynb)
- [Modelo anterior CreatiPhage-1.5](https://huggingface.co/dinghhhhhhhhhhhhhhh/CreatiPhage-1.5)
- [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- [Licencia Apache 2.0 del código](https://github.com/dhnihaoya/CreatiPhage-1.6/blob/main/LICENSE)
