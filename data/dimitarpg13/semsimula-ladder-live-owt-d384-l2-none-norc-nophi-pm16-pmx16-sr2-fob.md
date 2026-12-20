# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia SemSimula. No es un transformer: es un modelo generativo conservativo de primer orden basado en un potencial escalar y en mecánica lagrangiana, sin mecanismo de atención y sin red de puntuaciones. Se entrena sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens y 76,4 millones de parámetros.

La variante concreta corresponde a la generación 3 de la escalera experimental del autor y estudia una ablación de mecanismo: el modelo se entrena desde cero sin la fuerza de pares enrutada (`V_φ`), de modo que la información entre tokens solo circula por cinco canales de contexto ξ enrutados por contenido. El resultado declarado es una perplejidad de validación de 53,39 en bloques de 512 tokens, ligeramente mejor que su gemelo con fuerza de pares (53,73).

Su relevancia es metodológica más que de producto: documenta un experimento pre-registrado con predicciones y tolerancias fijadas antes del entrenamiento, y sirve como referencia para investigar arquitecturas alternativas a la atención con dinámicas de gradiente de primer orden y potenciales gaussianos anisotrópicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo de primer orden, no transformer y sin atención; flujo de gradiente sobre un potencial escalar con 16 pozos de modo de Poisson y cinco canales de contexto ξ enrutados por contenido |
| Parametros totales | 76.440.514 (entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`pytorch`); tamaño del repositorio 0,9 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de "conservative language models": en lugar de apilar bloques de autoatención, define una dinámica de primer orden sobre un potencial escalar `V_θ`, con pozos de modo de Poisson (`pm16`, `pmx16`) y un integrador exacto para los modos rígidos del potencial. No hay variable de velocidad en ninguna parte del cómputo. La geometría se describe como riemanniana, con geodésicas y métrica de Jacobi, y el potencial es gaussiano anisotrópico en un espacio de Fock. El entrenamiento usa gradientes en vivo ("live gradients") y un esquema de integración tipo BAOAB/CFC según las etiquetas del repositorio.

La ablación clave es la ausencia de la fuerza de pares `V_φ`: no hay red de puntuaciones, ni enrutamiento top-k, ni potencial de pares. Los tokens solo interactúan a través de los cinco canales de contexto ξ enrutados por contenido. El entrenamiento se hizo desde cero con el mismo corpus (Skylion007/openwebtext), tokenizador, calendario, lotes y semilla que su gemelo FO-b-PMX-K16, lo que permite comparación emparejada. El presupuesto es de 32.500 pasos × 32 × 512 = 532.480.000 tokens. El autor reporta 0,974 s por paso, 17,5 GB de pico de memoria en entrenamiento (24,6 GB con evaluación) y ningún paso saltado.

## Capacidades

- Generación de texto autorregresiva en inglés, con ventana de 512 tokens.
- Modelado de lenguaje y estimación de perplejidad sobre OpenWebText.
- Razonamiento de varios pasos: no disponible como capacidad verificada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: limitadas al inglés declarado.
- Capacidades especiales: modo de "pensamiento" (etiquetas think), visión o audio: no disponibles.
- Interacción entre tokens exclusivamente mediante canales de contexto ξ enrutados por contenido, sin atención ni fuerza de pares.

## Casos de uso

- Investigación en arquitecturas alternativas a la atención: el modelo sirve como punto de comparación controlado para medir el efecto de eliminar la fuerza de pares en un flujo de gradiente de primer orden, gracias a que comparte corpus, tokenizador y semilla con su gemelo.
- Reproducción de experimentos pre-registrados: las predicciones FN1 y FN2 se fijaron antes del entrenamiento con tolerancias del +2 % y +1 %, lo que permite auditar el protocolo y reutilizarlo como plantilla metodológica.
- Ablaciones de mecanismo en modelos conservativos: al tener 137.803 parámetros menos que FO-b-PMX-K16 (se eliminan la cabeza de puntuaciones, la fuerza de pares y su escala por capa), es una base limpia para aislar el efecto de componentes concretos.
- Evaluación de perplejidad en bloques de 512 tokens: el resultado asentado (media de las tres últimas evaluaciones cada 500 pasos) permite trazar curvas de convergencia y comparar presupuestos de tokens idénticos.
- Estudio de integradores y estabilidad numérica: los datos de salud del entrenamiento (norma de gradiente global superior a 1,0 en 15 de 650 pasos registrados, máximo 1,50 en el paso 1.000, la mayoría en el calentamiento) son útiles para analizar la rigidez del potencial y el comportamiento del integrador exacto.
- Docencia y divulgación sobre modelos basados en energía: ilustra cómo un modelo de lenguaje puede formularse como flujo de gradiente sobre un potencial escalar sin atención, con una métrica de calidad medible frente a GPT-2.
- Referencia para ingeniería de entrenamiento a pequeña escala: 76,4 millones de parámetros y 532,48 millones de tokens con 17,5 GB de pico de memoria ofrecen un caso reproducible en una sola GPU para estudiar dinámicas de entrenamiento.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados, `verified: false`):

| Modelo | Orden | Fuerza de pares | Parámetros | PPL asentada (OpenWebText, bloque 512) | Frente a este modelo | Frente a GPT-2 |
|---|---|---:|---:|---:|---:|---:|
| Este modelo (FO-b-PMX-K16-NP) | primero | ninguna | 76.440.514 | 53,39 | — | 1,072× |
| FO-b-PMX-K16 | primero | entrenada | 76.578.318 | 53,73 | −0,63 % | 1,079× |
| PMX-K16 | segundo | entrenada | 76.578.318 | 54,24 | −1,57 % | 1,089× |
| SR2-NP (sin pozos) | segundo | ninguna | 76.434.307 | 58,51 | −8,75 % | 1,175× |
| Brazo gpt2-matched | — | — | — | 49,81 | +7,19 % | 1,000× |

Detalles adicionales reportados: la PPL asentada es la media de las tres últimas evaluaciones (53,37; 53,55; 53,26); el mejor valor fue 51,53 en el paso 31.000 (frente a 51,82 de FO-b-PMX-K16 en el mismo paso). En 16 ventanas de validación de 512 tokens este modelo obtiene 54,39 frente a 54,76 de FO-b-PMX-K16 (−0,68 %). Eliminar la fuerza de pares de un FO-b-PMX-K16 ya entrenado cuesta +3,60 % en 16 ventanas y +3,14 % en 32. El gemelo de segundo orden sin fuerza de pares (PMX-K16-NP) asienta un 0,06 % por debajo de PMX-K16 (54,21 frente a 54,24), lo que el autor interpreta como una interacción de unos 0,57 puntos porcentuales entre orden y fuerza de pares.

Predicciones pre-registradas: FN1 (asentar dentro del +2 % de FO-b-PMX-K16, es decir, 54,80 o menos) se llamó con un 70 % de probabilidad y se cumplió (53,39, −0,63 %). El texto disponible se corta en la descripción de FN2, por lo que su resultado no se puede confirmar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,9 GB, lo que sugiere que los pesos en precisión de entrenamiento rondan esa cifra y que la inferencia en fp32 o fp16 cabe holgadamente en GPUs de consumo.
- VRAM de entrenamiento reportada: 17,5 GB de pico sin evaluación y 24,6 GB con evaluación.
- GPU recomendadas: no disponibles. Por el perfil de memoria, el entrenamiento completo requiere GPUs de 24 GB o superiores (por ejemplo, RTX 3090/4090 o A10/A100); la inferencia es viable en GPUs de consumo de gama media-alta.
- Cabe en GPU de consumo: previsiblemente sí para inferencia, dado el tamaño de pesos; no confirmado en la información disponible.
- Opciones de despliegue: el repositorio declara `library_name: pytorch`, por lo que la vía natural es cargar pesos con PyTorch. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI, y la arquitectura no transformer hace improbable su compatibilidad directa con esos motores.
- Latencia y throughput: no disponibles para inferencia. En entrenamiento se reportan 0,974 s por paso con lotes de 32 × 512 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (FO-b-PMX-K16-NP) | 76,44 M | 512 | 53,39 | CC-BY-4.0 | Hugging Face, PyTorch |
| FO-b-PMX-K16 | 76,58 M | 512 | 53,73 | no disponible en la información | Hugging Face |
| PMX-K16 | 76,58 M | 512 | 54,24 | no disponible en la información | Hugging Face |
| PMX-K16-NP | no disponible | 512 | 54,21 | no disponible en la información | Hugging Face |
| Brazo gpt2-matched | no disponible | no disponible | 49,81 | no disponible en la información | Hugging Face |

La comparación relevante es interna a la escalera SemSimula: este modelo lidera entre los modelos conservativos de dos capas entrenados sobre OpenWebText con este presupuesto, sin canal inverso ni ruta de registros. Frente al brazo de control emparejado con GPT-2, la perplejidad es un 7,19 % peor. No se dispone de comparación con modelos transformer de referencia externos en la información proporcionada.

## Limitaciones y advertencias

- Arquitectura experimental de investigación, no un modelo listo para producción: no es transformer, no usa atención y no hay evidencia de robustez fuera del corpus de entrenamiento.
- Ventana de contexto de solo 512 tokens, lo que limita tareas que requieran contexto largo.
- Entrenado únicamente en inglés; no hay soporte multilingüe declarado.
- Riesgo de alucinación: no evaluado en la información disponible; no hay datos de fidelidad factual ni de seguridad.
- No se declaran capacidades de tool calling, agentes, visión ni audio.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de idoneidad.
- Los resultados de perplejidad están marcados como no verificados (`verified: false`) y proceden del propio autor; las predicciones pre-registradas se confirmaron por el mismo autor.
- El autor reporta que la fuerza de pares tiene valor negativo en este modelo de primer orden, lo que sugiere que las conclusiones de ablaciones previas pueden no transferirse entre órdenes.
- No hay información sobre cuantizaciones, motores de inferencia optimizados ni rendimiento en latencia, lo que dificulta estimar costes de despliegue.
- El repositorio no incluye detalles sobre sesgos del corpus OpenWebText más allá de los conocidos del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob
- Modelo padre FO-b-PMX-K16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Gemelo de segundo orden PMX-K16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- PMX-K16-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2
- SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (escalera de gradientes en vivo): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Nota de etapa 3e (predicciones y puntuación): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3e_FO_b_PMX_K16_Without_Pair_Force.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
