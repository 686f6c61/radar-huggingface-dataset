# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob` es un modelo de lenguaje experimental desarrollado por el investigador dimitarpg13 dentro de la familia SemSimula, un programa de investigación sobre modelos de lenguaje conservativos de inspiración física. El modelo es la variante de primer orden (first-order gradient flow) de la arquitectura SR2 aplicada a TinyStories, y forma parte de un estudio pre-registrado de ablación de mecanismos que compara dinámicas de primer y segundo orden con presupuesto de tokens idéntico.

La relevancia del modelo es fundamentalmente metodológica: no busca competir en capacidades generales, sino responder a una pregunta de investigación concreta sobre si el núcleo conservativo de Semantic Simulation necesita dinámica de segundo orden (velocidad e inercia) o si un modelo de primer orden entrenado de la misma forma rinde igual. Con 384 dimensiones de modelo y 2 capas, se entrena sobre 315,39 millones de tokens de TinyStories y alcanza una perplejidad de validación de 5,2767 en bloques de 512 tokens.

La arquitectura es deliberadamente no-transformer y sin atención, basada en un potencial escalar y mecánica lagrangiana con integración BAOAB y geometría riemanniana. El resultado principal del estudio es que la dinámica de segundo orden gana también sin pozos en TinyStories (5,28 frente a 5,16, un 2,3% peor en primer orden), confirmando la hipótesis de que la inercia aporta ventaja incluso en corpus simples.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SemSimula SR2, modelo de lenguaje conservativo no-transformer sin atención, basado en potencial escalar y mecánica lagrangiana (integrador BAOAB, potencial gaussiano anisotrópico) |
| Parametros totales | no disponible (dimensión de modelo d384, 2 capas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (pytorch), safetensors no confirmado |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 de la familia SemSimula y se describe como un modelo de lenguaje conservativo (conservative-language-model) con un potencial escalar, entrenado como un flujo de gradiente de primer orden verdadero (FO-b). A diferencia de la variante FO-a, que mantiene la rotación de los modos rígidos dentro de cada capa, FO-b relaja exactamente los modos rígidos y elimina por completo cualquier término de velocidad. La arquitectura emplea mecánica lagrangiana, integración BAOAB, potencial gaussiano anisotrópico y geometría riemanniana con geodésicas y métrica de Jacobi, y prescinde de atención, lo que permite inferencia con memoria constante.

El entrenamiento se realizó sobre exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) en una sola sesión, con el schedule WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima, usando la misma curva que SO-TS y FO-TS desde el paso 0 con semilla 0. El corpus es TinyStories (dataset roneneldan/TinyStories), aunque las etiquetas del modelo mencionan también OpenWebText en el contexto comparativo de la colección. No se documentan fases de RLHF ni DPO; el entrenamiento es puramente de modelado de lenguaje autorregresivo con dinámica de primer orden.

## Capacidades

- Generación de texto autorregresiva en inglés, orientada a corpus narrativo simple (TinyStories).
- Modelado de lenguaje a nivel de token con perplejidad de validación medida (5,2767 en bloque 512).
- Inferencia con memoria constante gracias a la ausencia de atención (constant-memory-inference).
- Arquitectura sin atención y no-transformer, útil como objeto de estudio de mecanismos alternativos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles (solo inglés).
- No se documentan modos especiales como thinking, visión o audio.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado para estudiar si la atención es necesaria en modelado de lenguaje a pequeña escala, gracias a su diseño sin atención y a su evaluación emparejada con SO-TS y FO-TS.
- Estudios de ablación de mecanismos: al formar parte de una colección pre-registrada de pares primer/segundo orden, permite reproducir experimentos sobre el papel de la inercia en la dinámica de entrenamiento con presupuesto de tokens idéntico.
- Generación de cuentos infantiles sintéticos: entrenado sobre TinyStories, puede generar narrativas cortas y simples en inglés, útil para aumentar datasets de historias sintéticas con vocabulario controlado.
- Validación de métodos de integración física en deep learning: su uso de BAOAB y potenciales gaussianos anisotrópicos lo hace adecuado para probar integradores y geometrías riemannianas en modelos de lenguaje.
- Benchmarking de eficiencia de memoria: la inferencia con memoria constante permite desplegarlo en entornos con VRAM muy limitada para experimentos de decodificación de secuencias largas.
- Docencia y divulgación: como ejemplo didáctico de modelo de lenguaje no-transformer con base física, útil en cursos sobre modelos generativos y mecánica estadística aplicada.
- Reproducción de estudios pre-registrados: investigadores pueden reentrenar o evaluar el modelo para verificar las predicciones TS1 y los resultados publicados en las notas del proyecto.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Benchmark | Dataset | Metrica | Valor |
|---|---|---|---|
| Generación de texto | TinyStories (validation) | Perplejidad en bloque 512, asentada (media de las tres últimas evaluaciones de 500 pasos) | 5,2767 |

Comparativas internas del estudio (perplejidad de validación, bloque 512):

| Par | Corpus, tokens | Segundo orden | Primer orden (este modelo) | Diferencia |
|---|---|---|---|---|
| TinyStories, sin pozos, FO-b | 315M | SO-TS 5,16 | FO-b-TS 5,28 | +2,3% |
| TinyStories, primer orden entre capas (FO-a) | 315M | SO-TS 5,16 | FO-TS 5,13 | −0,6% |
| TinyStories, con 2 pozos Poisson | 315M | PM2-TS 4,99 | FO-b-PM2-TS 4,96 | −0,5% |
| OpenWebText, sin pozos | 532,5M | SR2 58,32 | FO-b-OWT 61,16 | +4,9% |
| Código Python, sin pozos | 315M | SO-CODE 6,00 | FO-b-CODE 6,55 | +9,2% |
| Código Python, con 2 pozos Poisson | 315M | PM2-CODE 5,71 | FO-b-PM2-CODE 5,62 | −1,6% |

Frente a un transformer: el GPT-2 emparejado en los mismos tokens y schedule se asienta en 4,47, por lo que este modelo queda un 18,0% por detrás.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,3 GB, lo que sugiere que el modelo completo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponibles de forma explícita; por tamaño (d384, 2 capas) es plausible su ejecución en RTX 3060, RTX 4090 o incluso CPU, aunque no se documenta.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, pero no confirmado por el autor.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura personalizada, requiere el código del proyecto SemSimula; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad TinyStories (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FO-b-TS, SR2 primer orden) | d384, 2 capas | no disponible | 5,28 | CC-BY-4.0 | Hugging Face |
| SO-TS (SR2 segundo orden) | d384, 2 capas | no disponible | 5,16 | CC-BY-4.0 | Hugging Face |
| FO-TS (SR2 primer orden entre capas) | d384, 2 capas | no disponible | 5,13 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado en tokens y schedule | no disponible | no disponible | 4,47 | no disponible | Hugging Face |

La comparativa se limita a los pares del propio estudio; no se dispone de datos de modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para tareas generales de lenguaje.
- Entrenado exclusivamente en inglés y sobre TinyStories, un corpus narrativo infantil; el dominio y el registro son muy limitados.
- Perplejidad un 18,0% peor que un GPT-2 emparejado en tokens y schedule, lo que indica menor calidad de modelado.
- Riesgo elevado de alucinación y de generar texto incoherente fuera del dominio de TinyStories.
- No se documentan sesgos específicos, pero al entrenarse en un corpus sintético infantil es probable que reproduzca sus patrones y limitaciones.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo no está validado para tales fines.
- Requiere el código personalizado del proyecto SemSimula para cargar los pesos; no es compatible directamente con frameworks estándar de inferencia.
- La arquitectura sin atención y con dinámica física implica un comportamiento de generación distinto al de los transformers, con posible menor coherencia a larga distancia.
- Los resultados de benchmarks están declarados por el autor y no verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Modelo SO-TS (segundo orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Modelo FO-TS (primer orden entre capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Modelo PM2-TS (con pozos Poisson): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Modelo FO-b-PM2-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Modelo SR2 en OpenWebText: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo FO-b-OWT: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Modelo SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Modelo FO-b-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Modelo PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Modelo FO-b-PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched
- Colección primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas del estudio (GitHub): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
