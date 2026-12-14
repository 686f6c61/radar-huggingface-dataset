# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2 es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro de la familia "semsimula" o "Semantic Simulation". No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar, integrado mediante un flujo de segundo orden amortiguado (esquema BAOAB) con 16 pozos de modo Poisson integrados de forma exacta. La variante que nos ocupa ("PMX-K16-NP", generación 3) se entrena sin la fuerza de pares enrutada, de modo que los tokens solo interactúan entre sí a través de cinco canales de contexto ξ enrutados por contenido.

El modelo tiene 76.440.514 parámetros entrenables, una dimensión oculta de 384, 2 capas y una ventana de bloque de 512 tokens para evaluación. Se entrena desde cero sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), compartido con el resto de la escalera de ablación. Su relevancia es fundamentalmente metodológica: forma parte de un estudio preregistrado de ablación de mecanismos ("ladder study") que compara, en un diseño dos por dos, el orden de integración (primero frente a segundo) y la presencia o ausencia de la fuerza de pares.

El resultado principal que motiva esta ficha es negativo y preciso: en segundo orden, eliminar la fuerza de pares no aporta ninguna mejora medible (perplejidad de validación 54,21 frente a 54,24 del modelo con fuerza de pares, una diferencia del −0,06%), mientras que en primer orden la misma eliminación mejora un 0,63%. El modelo solo soporta inglés y se distribuye con licencia CC BY 4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin atención, basado en potencial escalar y mecánica lagrangiana; integrador de segundo orden BAOAB con 16 pozos de modo Poisson exactos y 5 canales de contexto ξ enrutados por contenido |
| Parámetros totales | 76.440.514 (entrenables) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluación a bloque de 512 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (librería pytorch; repo de 0,9 GB) |

## Arquitectura y entrenamiento

La arquitectura abandona el transformer y la atención. Cada token se representa como una partícula en un espacio con métrica de Riemann-Jacobi, y la dinámica se define por un potencial escalar conservativo: no hay red de score, ni enrutamiento top-k, ni potencial de pares en esta variante. La integración se realiza con un esquema BAOAB (segundo orden, amortiguado) que actúa como integrador exacto de los 16 pozos de modo Poisson. Los tokens se comunican únicamente mediante cinco canales de contexto ξ enrutados por contenido, lo que constituye el mecanismo de mezcla de información entre posiciones.

El entrenamiento parte de cero sobre OpenWebText, con un presupuesto fijado de 532.480.000 tokens (32.500 pasos de 32 secuencias de 512 tokens), idéntico en corpus, tokenizador, semilla, planificación y lotes al de sus modelos hermanos, lo que permite comparaciones emparejadas. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones. La innovación destacable es metodológica: el diseño de ablación preregistrado (predicciones registradas el 24 de noviembre de 2026 antes del entrenamiento) y la separación entre "dependencia" y "valor" de un mecanismo, ya que apagar la fuerza de pares en un modelo entrenado con ella cuesta un +1,71% en 16 ventanas de validación, mientras que entrenar sin ella no empeora el resultado.

## Capacidades

- Generación de texto autoregresiva en inglés, con calidad medida mediante perplejidad sobre OpenWebText.
- Modelado de lenguaje a nivel de token con ventana de bloque de 512 tokens.
- Interacción entre tokens mediante canales de contexto ξ enrutados por contenido (sin atención).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión, audio ni otras capacidades especiales.
- Multilingüismo: solo inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como referencia reproducible para estudiar si la atención es imprescindible en modelado de lenguaje a pequeña escala, con un presupuesto de cómputo fijo y comparable.
- Estudios de ablación de mecanismos: su diseño emparejado con PMX-K16, FO-b-PMX-K16 y FO-b-PMX-K16-NP permite aislar el efecto del orden de integración y de la fuerza de pares con una sola variable de diferencia.
- Reproducción de resultados de física computacional aplicada al aprendizaje: el uso de integradores BAOAB y potenciales gaussianos anisotrópicos puede replicarse y extenderse a otros dominios de simulación.
- Docencia y divulgación sobre modelos generativos no transformer: su tamaño (76 millones de parámetros) y su licencia permisiva lo hacen apto para experimentos en entornos académicos con recursos limitados.
- Línea base para comparativas de perplejidad: con 54,21 de perplejidad de validación a bloque 512, sirve como punto de referencia en estudios que comparen arquitecturas conservativas frente a transformers pequeños.
- Experimentación con dinámicas de segundo orden: investigadores interesados en flujos amortiguados y geometría riemanniana pueden partir del código y los pesos para probar variantes del integrador o del potencial.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Modelo | Orden | Fuerza de pares | Parámetros | Perplejidad asentada (bloque 512) | Frente a GPT-2 |
|---|---|---:|---:|---:|---:|
| Este modelo (PMX-K16-NP) | Segundo | Ninguna | 76.440.514 | 54,21 | 1,088× |
| PMX-K16 | Segundo | Entrenada | 76.578.318 | 54,24 | 1,089× |
| FO-b-PMX-K16-NP | Primero | Ninguna | 76.440.514 | 53,39 | 1,072× |
| FO-b-PMX-K16 | Primero | Entrenada | 76.578.318 | 53,73 | 1,079× |
| SR2-NP (sin pozos) | Segundo | Ninguna | 76.434.307 | 58,51 | 1,175× |
| Brazo gpt2-matched | — | — | No disponible | 49,81 | 1,000× |

La perplejidad "asentada" es la media de las tres últimas evaluaciones (54,19; 54,31; 54,12); el mejor valor registrado fue 52,26 en el paso 31.000. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,4 millones de parámetros, los pesos en fp32 ocupan aproximadamente 0,3 GB y en fp16 unos 0,15 GB, por lo que el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; una RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060 o superior, e incluso en iGPU con suficiente memoria compartida).
- Opciones de despliegue: la model card solo declara PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer la compatibilidad con esos motores no está garantizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (PMX-K16-NP) | 76,4 M | No disponible | 54,21 | CC BY 4.0 | Hugging Face |
| PMX-K16 | 76,6 M | No disponible | 54,24 | CC BY 4.0 | Hugging Face |
| FO-b-PMX-K16-NP | 76,4 M | No disponible | 53,39 | CC BY 4.0 | Hugging Face |
| SR2-NP (sin pozos) | 76,4 M | No disponible | 58,51 | CC BY 4.0 | Hugging Face |
| gpt2-matched (referencia del autor) | No disponible | No disponible | 49,81 | No disponible | No disponible |

La comparación relevante es interna a la escalera semsimula, ya que no se dispone de datos de benchmarks frente a modelos externos de tamaño similar (por ejemplo, GPT-2 small o Pythia-70M) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está ajustado por instrucciones ni alineado; no debe usarse como asistente conversacional en producción.
- Solo inglés; no se documenta soporte multilingüe.
- Ventana de contexto no especificada más allá del bloque de 512 tokens usado en evaluación.
- Perplejidad superior a la del brazo gpt2-matched del propio autor (54,21 frente a 49,81), por lo que no es competitivo en calidad de modelado frente a una referencia transformer emparejada.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo de lenguaje sin alineación, el riesgo es presumiblemente alto.
- Sesgos: no se documenta ninguna evaluación de sesgos; el corpus OpenWebText es texto web sin filtrar, con los sesgos asociados.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero el modelo no está pensado ni validado para ello.
- No se documenta compatibilidad con motores de inferencia estándar (vLLM, llama.cpp, TGI) al no ser un transformer.
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2
- Modelo padre PMX-K16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Variante de primer orden sin fuerza de pares (FO-b-PMX-K16-NP): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob
- Variante de primer orden con fuerza de pares (FO-b-PMX-K16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Variante sin pozos (SR2-NP): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (escalera de gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección primero frente a segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Nota metodológica de la etapa 3f: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3f_PMX_K16_Without_Pair_Force.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
