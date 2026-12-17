# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob

## Resumen

`dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob` es un modelo de lenguaje experimental de tipo *conservative language model* (modelo de lenguaje conservativo basado en potencial escalar y mecánica lagrangiana) desarrollado por el usuario `dimitarpg13` dentro de la familia SemSimula. Se trata de un modelo no transformer y sin atención (*attention-free*), con memoria constante en inferencia, entrenado sobre código Python del corpus CodeParrot y diseñado como la rama de **primer orden** (gradient flow puro, sin velocidad ni inercia) de un estudio comparativo emparejado frente a su gemelo de segundo orden (SO-CODE).

El modelo pertenece a un estudio de ablación pre-registrado (*ladder study*) cuyo objetivo es determinar si el núcleo conservativo de Semantic Simulation necesita dinámica de segundo orden o si un modelo de primer orden entrenado de forma idéntica rinde igual. La respuesta en este caso es que la rama de primer orden queda un 9,2 % por detrás de su gemelo de segundo orden en perplejidad de validación (6,55 frente a 6,00), la mayor brecha de todos los corpus evaluados.

Es relevante ahora porque documenta de forma rigurosa y reproducible (mismo presupuesto de tokens, mismo seed, mismos batches) una comparación de mecanismos en una arquitectura alternativa a la atención, con resultados pre-registrados y trazabilidad completa del entrenamiento. El tamaño del repositorio es de 0,3 GB, lo que sugiere un modelo compacto de dimensión oculta 384.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, attention-free, modelo conservativo basado en potencial escalar y mecánica lagrangiana (familia SemSimula, variante FO-b de primer orden) |
| Parametros totales | No disponible (dimensión oculta d = 384; número exacto de parámetros no declarado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (evaluación realizada con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en); el corpus de entrenamiento es código Python |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería declarada: pytorch); formatos concretos de fichero no disponibles |

## Arquitectura y entrenamiento

El modelo es una instancia de primer orden (*true first-order gradient flow*, FO-b) de la arquitectura SR2 de SemSimula: un modelo conservativo con potencial gaussiano anisotrópico, formulación en espacio de Fock, integrador BAOAB y geometría riemanniana con geodésicas y métrica de Jacobi, según las etiquetas declaradas por el autor. A diferencia de su gemelo de segundo orden, los modos rígidos se relajan exactamente y no existe variable de velocidad en ningún punto de la dinámica. La inferencia es de memoria constante al no emplear atención.

El entrenamiento se realizó sobre exactamente 315.392.000 tokens de código Python de CodeParrot (19.250 pasos × 32 × 512), con cada nivel de indentación de cuatro espacios codificado como un tabulador. El schedule de learning rate es el WSD de la escalera del estudio durante 16.250 pasos, seguido de 3.000 pasos al learning rate mínimo (la curva de TinyStories). Ambos gemelos parten del paso 0 con seed 0 y los mismos batches. El entrenamiento completo se ejecutó en una sola sesión de 5,65 horas, sin disparos del watchdog, con norma de gradiente mediana de 0,67 y máxima de 1,83 (en warmup), y monitores de fuga SCAF limpios en las cuatro auditorías.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada específicamente a código Python.
- Modelado de lenguaje de código con perplejidad de validación de 6,55 en bloques de 512 tokens sobre CodeParrot clean.
- Recuperación de identificadores a larga distancia dentro del contexto: el análisis del autor indica que la brecha frente al gemelo de segundo orden se concentra en identificadores y crece con la distancia a su aparición anterior; el modelo localiza esas apariciones igual de bien que su gemelo, pero las aprovecha peor.
- Memoria constante en inferencia por diseño (*attention-free*), sin coste cuadrático en función de la longitud de secuencia.
- Capacidad de investigación: el modelo forma parte de una ablación emparejada de mecanismos (primer vs. segundo orden, con y sin pozos de modo Poisson).
- No se declaran capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Estudio de mecanismos de atención alternativa: el modelo sirve como referencia empírica de primer orden para comparar dinámicas conservativas frente a segundo orden en igualdad de presupuesto de tokens, condición de seed y batches, algo difícil de encontrar en la literatura.
- Investigación sobre modelos energy-based aplicados al lenguaje: permite reproducir la formulación con potencial gaussiano anisotrópico, integrador BAOAB y métrica de Jacobi sobre un corpus de código de tamaño manejable (315 M de tokens).
- Evaluación de modelos de memoria constante: útil para medir la perplejidad de una arquitectura sin atención en tareas de modelado de código y comprobar cómo escala la brecha con el corpus (TinyStories +2,3 %, OpenWebText +4,9 %, código +9,2 %).
- Autocompletado de código en entornos de investigación con restricciones de memoria: la inferencia de memoria constante y el tamaño compacto del repositorio (0,3 GB) permiten desplegarlo en hardware modesto para experimentos académicos.
- Análisis de recuperación de identificadores a larga distancia: el modelo es adecuado para estudiar cómo la distancia entre definición y uso de un identificador afecta la calidad del modelado en arquitecturas sin atención.
- Reproducción de resultados pre-registrados: el paquete de configuración y las notas de pre-registro (CODE1 a CODE5) permiten replicar el estudio y auditar la salud del entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card:

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validación (bloque 512, asentada, media de las tres últimas evaluaciones de 500 pasos) | CodeParrot clean (Python), split validation | 6,5487 |

Datos comparativos reportados en la model card (perplejidad de validación, bloque 512):

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---|---|---|---|
| OpenWebText, sin pozos | 532,5 M | SR2: 58,32 | FO-b-OWT: 61,16 | +4,9 % |
| TinyStories, primer orden real (FO-b), sin pozos | 315 M | SO-TS: 5,16 | FO-b-TS: 5,28 | +2,3 % |
| Python code, primer orden real (FO-b), sin pozos | 315 M | SO-CODE: 6,00 | FO-b-CODE: 6,55 | +9,2 % |
| Python code, con 2 pozos de modo Poisson | 315 M | PM2-CODE: 5,71 | FO-b-PM2-CODE: 5,62 | −1,6 % |

Otros datos del autor: frente a un GPT-2 emparejado (d = 384, L = 8) entrenado con los mismos tokens de código y el mismo schedule, que se asienta en 4,96, este modelo queda un 32,0 % por detrás (su gemelo, un 20,9 %). El emparejamiento por paso muestra una brecha de +9,1 % a +9,5 % en las siete últimas evaluaciones (pasos 16.000 a 19.000, correlación entre brazos de 0,996), y FO-b-CODE es peor en el 98 % de las 512 ventanas de validación. Las evaluaciones individuales del modelo son 6,43 (paso 18.000), 6,57 (18.500) y 6,65 (19.000); el mejor valor es 6,43. No hay otros benchmarks (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, lo que sugiere que el modelo en precisión completa cabe holgadamente en GPU de consumo.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es plausible su ejecución en GPU de consumo (por ejemplo, RTX 3090 o RTX 4090), pero el autor no lo declara.
- Cabe en consumer GPU: probable por tamaño de pesos, aunque no confirmado en la información disponible.
- Opciones de despliegue: la librería declarada es PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no transformer es improbable que funcionen sin adaptación.
- Latencia y throughput: no disponibles. El único dato de cómputo es el entrenamiento: 19.250 pasos en 5,65 horas en una sola sesión.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Perplejidad (CodeParrot val, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FO-b-CODE (este modelo) | SemSimula primer orden, attention-free | No disponible (d = 384) | No disponible | 6,55 | CC-BY-4.0 | Hugging Face |
| SO-CODE (gemelo de segundo orden) | SemSimula segundo orden, attention-free | No disponible (d = 384) | No disponible | 6,00 | No disponible en la información | Hugging Face |
| FO-b-PM2-CODE (con 2 pozos Poisson) | SemSimula primer orden con pozos | No disponible (d = 384) | No disponible | 5,62 | No disponible en la información | Hugging Face |
| GPT-2 emparejado (d = 384, L = 8) | Transformer | No disponible | No disponible | 4,96 | No disponible en la información | No publicado en el Hub según el autor |

La comparativa se limita a los pares del propio estudio y al GPT-2 emparejado citado por el autor; no se dispone de datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta sesgos específicos.
- Riesgo de alucinación: no evaluado ni documentado en la información disponible.
- Limitaciones de idioma y contexto: solo inglés y código Python; la longitud de contexto no está declarada y la evaluación se limita a bloques de 512 tokens.
- Restricción de rendimiento: queda un 9,2 % por detrás de su gemelo de segundo orden y un 32,0 % por detrás de un GPT-2 emparejado; el autor concluye que la pérdida se concentra en el uso de identificadores recuperados a larga distancia.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es de investigación y no está orientado a producción.
- Caveats de producción: arquitectura no estándar (sin atención, no transformer) sin soporte documentado en los motores de inferencia habituales; los resultados son de un único seed y una única sesión; ambos brazos incumplen por su letra la comprobación de asentamiento del pre-registro (−0,020 y −0,023 nats en los últimos 3.000 pasos frente a una dispersión residual de 0,015), aunque caen juntos y la brecha emparejada se mueve solo 0,003 nats en esa ventana.
- La métrica de perplejidad declarada en el `model-index` figura como `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Gemelo de segundo orden (SO-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- FO-b-OWT: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- SR2 en OpenWebText: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- FO-b-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- SO-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- FO-b-PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas de pre-registro (Code_Set_First_vs_Second_Order.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Set_First_vs_Second_Order.md
- Dataset CodeParrot clean (train): https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset CodeParrot clean (valid): https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
