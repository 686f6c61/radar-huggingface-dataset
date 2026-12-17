# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-sr2` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del proyecto SemSimula (Semantic Simulation). No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecánica lagrangiana, con dinámica de segundo orden, geometría riemanniana (métrica de Jacobi) y un núcleo de espacio de Fock (PARFLM). El modelo tiene 2 capas y una dimensión de 384, y está entrenado exclusivamente sobre código Python del corpus CodeParrot clean.

Su relevancia es metodológica más que de producto: forma parte de un estudio pre-registrado ("ladder study") de ablación de mecanismos que compara, con presupuesto de tokens idéntico (315.392.000 tokens), un modelo de segundo orden frente a su gemelo de primer orden. En código Python el modelo de segundo orden obtiene una perplejidad de validación de 5,9951 frente a 6,55 del gemelo de primer orden (+9,2 %), la mayor ventaja observada en el estudio. El modelo es attention-free, con inferencia de memoria constante, y está pensado para investigadores que estudian alternativas a la atención y a la arquitectura transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin atención (attention-free), con potencial escalar, dinámica de segundo orden (lagrangiana), métrica de Jacobi riemanniana y núcleo de espacio de Fock (PARFLM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las evaluaciones se realizan con bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`, repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la tercera generación ("Gen 3") del proyecto SemSimula y se describe como un *conservative language model*: en lugar de atención, utiliza un potencial escalar y dinámica de segundo orden (con velocidad e inercia), integrada mediante un esquema BAOAB (probablemente BAOAB Langevin) sobre una métrica de Jacobi en variedad riemanniana. El núcleo PARFLM opera en un espacio de Fock y emplea un potencial gaussiano anisótropo. La etiqueta `l2-none-norc-sr2` indica 2 capas, sin canales adicionales de contexto ("none") y sin "rc" (probablemente *rotary* o *recurrent*), en la variante de segundo orden "SR2". El diseño es explícitamente no transformer, sin atención, y con memoria constante durante la inferencia.

El entrenamiento se realizó en una sola sesión sobre exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) de Python de `codeparrot/codeparrot-clean-train`, con cada nivel de indentación de cuatro espacios codificado como un tabulador. Se usó el schedule WSD de la escalera de experimentos durante 16.250 pasos y después 3.000 pasos a la tasa de aprendizaje mínima (la curva de aprendizaje de TinyStories). El gemelo de primer orden (FO-b-CODE) parte del mismo paso 0, la misma semilla y los mismos lotes, lo que permite una comparación emparejada por paso. No se menciona RLHF, DPO ni ajuste por instrucciones; es un modelo preentrenado de base para investigación.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a código Python.
- Modelado de lenguaje sobre código: identificadores, indentación (con tabuladores) y estructura de ficheros Python.
- Inferencia con memoria constante gracias a la ausencia de atención (attention-free).
- Capacidad de modelado de dependencias de largo alcance a través de la dinámica de segundo orden; el autor señala que el modelo de primer orden pierde precisión en identificadores, y más cuanto más lejana es su aparición anterior.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles (solo inglés).

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado para estudiar si la dinámica de segundo orden aporta ventajas frente a la de primer orden en modelado de lenguaje, con presupuesto de tokens idéntico.
- Estudio de ablación de mecanismos: al compartir arquitectura y datos con sus gemelos (FO-b-CODE, XI6-CODE, L4-CODE, L8-CODE, PM2-CODE), permite aislar el efecto de la profundidad, los canales de contexto o los "pozos" de potencial sobre la perplejidad.
- Análisis de la "métrica de Jacobi" y de la geometría riemanniana en modelos de lenguaje: el modelo puede usarse para medir cómo evoluciona la métrica durante el entrenamiento y su relación con la perplejidad.
- Evaluación de la memoria constante en inferencia: útil para estudiar el coste computacional y de memoria de modelos sin atención en secuencias largas, comparándolo con transformers de tamaño similar.
- Modelado de código Python en entornos de investigación: generación y puntuación de código en tareas de evaluación controladas (perplejidad sobre CodeParrot clean valid).
- Reproducción de experimentos pre-registrados: el modelo y sus gemelos permiten replicar los resultados del estudio "ladder" y verificar la ventaja del 9,2 % en código.
- Estudio de "dead wells" en el banco conjunto de V_θ: el modelo es la línea base de la colección de pozos muertos, útil para analizar la estabilidad del entrenamiento en modelos conservativos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | CodeParrot clean (Python), validation | Perplejidad (bloque 512, media de las tres últimas evaluaciones cada 500 pasos) | 5,9951 |

Resultados comparativos del estudio (perplejidad de validación, mismo presupuesto de tokens):

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---|---|---|---|
| OpenWebText, sin pozos | 532,5M | SR2: 58,32 | FO-b-OWT: 61,16 | +4,9 % |
| TinyStories, primer orden verdadero (FO-b), sin pozos | 315M | SO-TS: 5,16 | FO-b-TS: 5,28 | +2,3 % |
| Python code, primer orden verdadero (FO-b), sin pozos | 315M | SO-CODE: 6,00 | FO-b-CODE: 6,55 | +9,2 % |
| Python code, con 2 pozos de modo Poisson | 315M | PM2-CODE: 5,71 | FO-b-PM2-CODE: 5,62 | −1,6 % |

Otros datos del autor: el modelo settlea en 6,00 (media de las evaluaciones en los pasos 18.000, 18.500 y 19.000: 5,87, 6,02 y 6,10); mejor valor 5,87 en el paso 18.000. La ventaja emparejada por paso es de +9,1 % a +9,5 % en las últimas siete evaluaciones (pasos 16.000–19.000; correlación entre brazos de 0,996), y FO-b-CODE es peor en el 98 % de las 512 ventanas de validación. En la colección de profundidad sobre código, L4-CODE settlea en 5,48 (−8,5 %) y L8-CODE en 5,35 (−10,7 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 0,3 GB en PyTorch, lo que sugiere un modelo pequeño, pero el número exacto de parámetros no está publicado.
- GPU recomendadas: no disponibles. Por el tamaño del repo, es probable que quepa en GPU de consumo (por ejemplo, RTX 4090), pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repo (0,3 GB), aunque no está confirmado.
- Opciones de despliegue: no disponible. La model card no menciona vLLM, llama.cpp, Ollama ni TGI; la librería es `pytorch` y la arquitectura no es transformer, por lo que el soporte en herramientas estándar es incierto.
- Latencia y throughput: no disponibles. El autor destaca "constant-memory-inference" como propiedad arquitectónica, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (CodeParrot valid) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-live-code-d384-l2-none-norc-sr2 (este) | no disponible | no disponible | 5,9951 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob (gemelo primer orden) | no disponible | no disponible | 6,55 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-code-d384-l4-none-norc-sr2 (4 capas) | no disponible | no disponible | 5,48 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-code-d384-l8-none-norc-sr2 (8 capas) | no disponible | no disponible | 5,35 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2 (2 pozos) | no disponible | no disponible | 5,71 | CC-BY-4.0 | Hugging Face |

No se dispone de comparación con transformers estándar de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está ajustado por instrucciones ni por preferencias humanas; no es adecuado como asistente conversacional.
- Solo inglés y solo código Python; no hay evidencia de capacidades multilingües ni de dominio general.
- Riesgo de alucinación: no evaluado; al ser un modelo de base pequeño y sin alineamiento, la generación libre puede ser incoherente.
- Longitud de contexto: no documentada; las evaluaciones usan bloques de 512 tokens, por lo que el rendimiento más allá de esa longitud es incierto.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está pensado para producción.
- Arquitectura no estándar (no transformer, sin atención): el soporte en ecosistemas de inferencia (vLLM, llama.cpp, Ollama, TGI) no está garantizado y requeriría código específico del autor.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`).
- El estudio muestra que con pozos de modo Poisson en código el primer orden supera al segundo (−1,6 %), lo que indica que la ventaja de la dinámica de segundo orden depende de la configuración.
- No hay información sobre sesgos, datos de entrenamiento más allá de CodeParrot clean, ni sobre estabilidad numérica en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Gemelo de primer orden (FO-b-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Modelo de 4 capas (L4-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- Modelo de 8 capas (L8-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Modelo con 2 pozos de modo Poisson (PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección dead-wells: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Colección depth-on-code: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Nota sobre pozos muertos en el banco V_θ: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Repositorio del paper SemSimula: https://github.com/dimitarpg13/semsimula-paper
- Dataset CodeParrot clean train: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset CodeParrot clean valid: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
