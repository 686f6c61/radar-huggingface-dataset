# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob

## Resumen

El modelo `semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob`, desarrollado por el investigador dimitarpg13, es un modelo de lenguaje de investigación que forma parte de una serie de ablaciones mecanísticas sobre dinámica conservativa (Semantic Simulation, generación 3). No es un transformer: se trata de un modelo de lenguaje sin atención, basado en un potencial escalar y en mecánica lagrangiana, con 64 pozos de memoria en modo Poisson (Poisson-mode registers) que actúan como memoria de primer orden. El modelo se entrena como un flujo de gradiente de primer orden verdadero (first-order gradient flow, FO-b-PMX), sin velocidad ni inercia en ninguna parte de la dinámica. Resuelve una pregunta de investigación concreta: si el núcleo conservativo de esta familia necesita dinámica de segundo orden o si un modelo de primer orden entrenado igual rinde lo mismo.

La relevancia de este checkpoint es fundamentalmente metodológica y científica, no de producto. Con 532,5 millones de tokens de entrenamiento sobre OpenWebText y una perplejidad de validación de 54,02 (bloque de 512 tokens), sirve como evidencia empírica dentro de un estudio pre-registrado de tipo ladder (escalera de ablaciones) que compara pares de modelos entrenados con y sin pozos de memoria, con y sin segundo orden. Su interés para investigadores es que documenta un resultado negativo: los pozos de memoria sustituyen a la inercia de segundo orden, de modo que la ventaja de la dinámica de segundo orden desaparece cuando se añaden los pozos.

El modelo tiene aproximadamente 0,3 GB de pesos en el repositorio, una ventana de contexto de 512 tokens (el bloque de entrenamiento) y está entrenado exclusivamente en inglés. La licencia es CC-BY-4.0, lo que permite uso comercial con atribución, aunque su naturaleza es puramente de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención (attention-free); modelo de lenguaje conservativo basado en potencial escalar y mecánica lagrangiana, con 64 pozos de memoria en modo Poisson, integrador BAOAB y potencial gaussiano anisótropo |
| Parámetros totales | no disponible (dimensión de modelo d384, 2 capas según el identificador; recuento exacto no publicado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (pytorch); safetensors no confirmado |

## Arquitectura y entrenamiento

La arquitectura se aparta por completo del transformer: no hay mecanismo de atención ni coste cuadrático asociado. El modelo se construye sobre un potencial escalar conservativo y una formulación lagrangiana (fully-conservative), con integración mediante BAOAB (un integrador de dinámica molecular) y un potencial gaussiano anisótropo. Incorpora 64 pozos de memoria en modo Poisson (poisson-mode registers), que actúan como registros de memoria y que en este checkpoint se relajan exactamente junto con los modos rígidos, sin ninguna variable de velocidad. El identificador indica una dimensión de modelo de 384 y 2 capas, con un presupuesto de tokens emparejado (matched-token-budget) respecto a sus pares de la escalera. La inferencia tiene memoria constante por diseño (constant-memory-inference).

El entrenamiento usó exactamente 532.480.000 tokens (32.500 pasos × 32 × 512) sobre OpenWebText, el mismo presupuesto y calendario que el resto de la escalera Gen 3. No se documentan fases de RLHF ni DPO; el objetivo es de modelado de lenguaje autorregresivo con perplejidad como métrica. La innovación destacable es la propia ablación: el estudio compara este modelo de primer orden con su gemelo de segundo orden (PMX) y concluye que la diferencia es de −1,1% (54,02 frente a 54,63), es decir, un empate dentro de la variabilidad esperada entre semillas. El resultado se interpreta mediante la hipótesis de sustitución de memoria: los pozos de memoria de primer orden cubren la función que aportaba la inercia de segundo orden.

## Capacidades

- Generación de texto autorregresiva en inglés, con calidad medida por perplejidad de validación sobre OpenWebText.
- Modelado de lenguaje con memoria constante durante la inferencia, sin atención.
- Razonamiento de primer orden mediante flujo de gradiente, sin dinámica de velocidad.
- Memoria explícita a través de 64 pozos de modo Poisson, que sustituyen funcionalmente a la inercia de segundo orden.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (solo inglés).
- Capacidades especiales: no hay modo de pensamiento (thinking mode), visión ni audio; es un modelo de investigación de texto puro.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de comparación controlado para estudiar si la dinámica de segundo orden aporta ventaja en modelos conservativos, con presupuesto de tokens y calendario idénticos a sus pares.
- Ablación de mecanismos de memoria: permite aislar el efecto de los pozos de modo Poisson comparando este checkpoint con su gemelo de segundo orden y con variantes de 2 y 16 pozos.
- Reproducción de estudios pre-registrados: el modelo forma parte de una serie con predicciones registradas de antemano, por lo que es útil para replicar y auditar el protocolo experimental.
- Experimentos de inferencia con memoria constante: adecuado para probar escenarios donde el coste de memoria no debe crecer con la longitud de la secuencia, aunque limitado a bloques de 512 tokens.
- Docencia e investigación sobre modelos basados en energía: ejemplifica de forma concreta cómo se entrena y evalúa un modelo de lenguaje con potencial escalar y mecánica lagrangiana.
- Evaluación de modelos pequeños en dominios acotados: con 0,3 GB de pesos, puede ejecutarse en entornos de laboratorio modestos para estudiar curvas de perplejidad y comportamiento de generación en inglés.
- Estudio de la relación entre orden de la dinámica y corpus: los resultados de la serie (OpenWebText, TinyStories, código Python) permiten analizar cómo cambia la brecha entre primer y segundo orden según el dominio.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad de validación en bloque 512, asentada (media de las tres últimas evaluaciones de 500 pasos) | 54,02 |

Dentro de la comparación de pares de la serie:

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---|---|---|---|
| OpenWebText, con 64 pozos Poisson | 532,5M | PMX 54,63 | FO-b-PMX (este modelo) 54,02 | −1,1% |
| OpenWebText, sin pozos | 532,5M | SR2 58,32 | FO-b-OWT 61,16 | +4,9% |
| OpenWebText, con 16 pozos | 532,5M | PMX-K16 54,24 | FO-b-PMX-K16 53,73 | −0,9% |
| OpenWebText, con 2 pozos | 532,5M | PM2-PMX16 54,71 | FO-b-PM2-PMX16 53,81 | −1,6% |
| TinyStories, sin pozos | 315M | SO-TS 5,16 | FO-TS 5,13 | −0,6% |
| TinyStories, primer orden verdadero sin pozos | 315M | SO-TS 5,16 | FO-b-TS 5,28 | +2,3% |
| TinyStories, con 2 pozos | 315M | PM2-TS 4,99 | FO-b-PM2-TS 4,96 | −0,5% |
| Código Python, primer orden sin pozos | 315M | SO-CODE 6,00 | FO-b-CODE 6,55 | +9,2% |
| Código Python, con 2 pozos | 315M | PM2-CODE 5,71 | FO-b-PM2-CODE 5,62 | −1,6% |

El mejor valor registrado para este modelo fue 52,18 en el paso 31.000. Las predicciones pre-registradas FBX1 (segundo orden al menos 3% por delante con pozos) y FBX2 (la brecha con pozos supera en 2 puntos a la brecha sin pozos) se registraron como fallos (MISS).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con un repositorio de 0,3 GB, la inferencia en precisión completa cabe holgadamente en menos de 2 GB, y en cuantizaciones de 8 o 4 bits en torno a 0,2-0,4 GB (estimación orientativa, no publicada).
- GPU recomendadas: cualquier GPU consumer moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada con suficiente memoria puede ejecutarlo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: al ser un modelo PyTorch no transformer, no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma estándar; requiere el código de inferencia propio del proyecto (integrador BAOAB y dinámica conservativa).
- Latencia y throughput estimados: no disponibles; la memoria constante por diseño sugiere un coste de memoria independiente de la longitud, pero no se publican cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

No hay modelos de propósito general directamente comparables, ya que se trata de una arquitectura de investigación sin atención. La comparación relevante es interna a la serie del autor:

| Modelo | Arquitectura | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FO-b-PMX) | Conservativa, primer orden, 64 pozos | 512 | 54,02 | CC-BY-4.0 | Hugging Face |
| PMX (segundo orden, 64 pozos) | Conservativa, segundo orden, 64 pozos | 512 | 54,63 | CC-BY-4.0 | Hugging Face |
| FO-b-OWT (primer orden, sin pozos) | Conservativa, primer orden | 512 | 61,16 | CC-BY-4.0 | Hugging Face |
| SR2 (segundo orden, sin pozos) | Conservativa, segundo orden | 512 | 58,32 | CC-BY-4.0 | Hugging Face |

Frente a transformers pequeños de tamaño comparable (por ejemplo, GPT-2 small), no se han publicado comparaciones directas en la información disponible, por lo que la comparación con modelos de la corriente principal queda como no disponible.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: no está pensado para producción ni para uso en aplicaciones de usuario final.
- Solo inglés; no hay soporte multilingüe.
- Contexto muy limitado: 512 tokens, insuficiente para conversaciones largas o documentos extensos.
- Riesgo de alucinación y de generación incoherente: la perplejidad de 54,02 en OpenWebText es alta en términos absolutos y refleja un modelo pequeño y de dominio general.
- Sesgos: al entrenarse sobre OpenWebText, hereda los sesgos de ese corpus (texto web en inglés), sin que se documenten mitigaciones.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no hay garantías ni soporte del autor.
- Compatibilidad: al no ser un transformer, no funciona con las herramientas estándar de despliegue (vLLM, llama.cpp, Ollama, TGI); requiere código propio.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- No dispone de tool calling, agentes, visión ni modo de pensamiento.
- El resultado central del estudio es un empate estadístico; no debe interpretarse como una mejora de rendimiento frente a su gemelo de segundo orden.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob
- Gemelo de segundo orden (PMX): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (CFC, BAOAB, live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas del estudio pre-registrado: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
