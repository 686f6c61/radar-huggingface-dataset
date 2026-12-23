# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia SemSimula. No es un transformer: se define como un modelo de energía basado en mecánica lagrangiana, con potencial escalar, geometría riemanniana (métrica de Jacobi) y un núcleo de pozos de modo de Poisson (PM2) con 16 modos (PMX16). El modelo se entrena sobre Python de CodeParrot y forma parte de un estudio de ablación pre-registrado ("ladder study") de tercera generación que compara dinámicas de primer orden frente a segundo orden.

Su relevancia es fundamentalmente investigadora: sirve para responder si el núcleo conservativo de Semantic Simulation necesita dinámica de segundo orden (velocidad e inercia) o si un flujo de gradiente de primer orden entrenado igual rinde de forma comparable. En este caso concreto, el modelo de primer orden supera en un 1,6 % a su gemelo de segundo orden en perplejidad de validación sobre código Python (5,62 frente a 5,71), con un presupuesto de entrenamiento idéntico de 315 392 000 tokens.

El repositorio ocupa 0,3 GB, está implementado en PyTorch, se distribuye bajo licencia CC-BY-4.0 y declara únicamente inglés como idioma, aunque su dominio de entrenamiento es código fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; modelo de lenguaje conservativo basado en potencial escalar, mecánica lagrangiana, geometría riemanniana (geodésicas de Jacobi) y pozos de modo de Poisson (PM2, 16 modos). Sin bloque de atención |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones se realizan con bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés); dominio de entrenamiento: código Python |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; formato concreto de fichero no disponible) |

## Arquitectura y entrenamiento

El modelo pertenece a la línea "Semantic Simulation" y se describe en la model card como un "conservative language model" con potencial escalar, formulación lagrangiana, geometría riemanniana mediante geodésicas de Jacobi y un mecanismo de "poisson-mode registers" (PM2 con 16 modos, PMX16). La variante `fob` corresponde a un flujo de gradiente de primer orden ("true first-order gradient flow"): el muelle congelado de los pozos y los modos rígidos se relajan de forma exacta y no existe variable de velocidad en ninguna parte del modelo. El tag `no-attention-block` confirma que no emplea bloques de atención. Otros componentes citados en las etiquetas son potencial gaussiano anisotrópico, integrador BAOAB, espacio de Fock y "parflm".

El entrenamiento se realizó sobre `codeparrot/codeparrot-clean-train` con exactamente 315 392 000 tokens (19 250 pasos × 32 × 512) en una sola sesión: el schedule WSD de la escalera durante 16 250 pasos y después 3 000 pasos a la tasa de aprendizaje mínima. Los cuatro modelos de código de la comparativa parten del paso 0 con semilla 0 y sobre los mismos lotes, de modo que las evaluaciones están emparejadas paso a paso (la correlación de cambios entre pasos de este par es de 0,987). La validación se hace sobre los primeros 2 millones de tokens de los ficheros de validación de CodeParrot, con partición a nivel de fichero para evitar fuga de datos. No se menciona RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Generación de texto autoregresiva en inglés y, en la práctica, generación de código Python, que es el dominio de entrenamiento.
- Modelado de lenguaje puro: no se documentan capacidades de razonamiento explícito, matemáticas avanzadas ni visión.
- Sin soporte declarado de tool calling ni function calling.
- Sin soporte declarado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés declarado; el resto de idiomas no está cubierto.
- No dispone de modo "thinking" ni de etiquetas think en la model card.
- El interés principal no es la utilidad de producto, sino servir como punto de medida en un estudio de ablación de mecanismos (primer orden frente a segundo orden, con y sin pozos de Poisson).

## Casos de uso

- Investigación en arquitecturas no transformer: el modelo sirve como referencia experimental para medir si la dinámica de primer orden basta en modelos conservativos, comparando su perplejidad emparejada paso a paso con la de su gemelo de segundo orden.
- Estudio de ablación de mecanismos: permite aislar el efecto de los pozos de Poisson (PM2, 16 modos) frente a la variante sin pozos, con una mejora documentada del 14,2 % en perplejidad sobre el modelo de primer orden sin pozos.
- Reproducción de experimentos pre-registrados: el entrenamiento está fijado a 315 392 000 tokens, semilla 0 y schedule WSD, lo que facilita replicar la curva de validación y verificar los resultados publicados.
- Evaluación de modelado de código en dominios acotados: con perplejidad de validación de 5,62 sobre Python de CodeParrot, puede usarse como línea base para comparar modelos pequeños entrenados con presupuestos de tokens idénticos.
- Docencia y divulgación sobre modelos basados en energía: la formulación con potencial escalar, integrador BAOAB y métrica de Jacobi es un caso didáctico de física computacional aplicada a lenguaje.
- Experimentos de eficiencia sin atención: al no incluir bloque de atención, el modelo es un candidato para estudiar costes de inferencia y escalado alternativos a la atención cuadrática, aunque no hay datos publicados de latencia.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | CodeParrot clean (Python), validation | Perplejidad de validación en bloque 512, asentada (media de las tres evaluaciones de 500 pasos en bloque 512) | 5,6209 |

Resultados de la comparativa emparejada publicada en la model card (perplejidad de validación, bloque 512):

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---|---|---|---|
| OpenWebText, sin pozos | 532,5M | SR2: 58,32 | FO-b-OWT: 61,16 | +4,9 % |
| OpenWebText, con 2 pozos de modo de Poisson | 532,5M | PM2-PMX16: 54,71 | FO-b-PM2-PMX16: 53,81 | −1,6 % |
| TinyStories, sin pozos | 315M | SO-TS: 5,16 | FO-b-TS: 5,28 | +2,3 % |
| TinyStories, con 2 pozos | 315M | PM2-TS: 4,99 | FO-b-PM2-TS: 4,96 | −0,5 % |
| Python, sin pozos | 315M | SO-CODE: 6,00 | FO-b-CODE: 6,55 | +9,2 % |
| Python, con 2 pozos | 315M | PM2-CODE: 5,71 | FO-b-PM2-CODE (este modelo): 5,62 | −1,6 % |

Detalle de este modelo: perplejidad asentada 5,62 (media de las evaluaciones en los pasos 18 000, 18 500 y 19 000: 5,52, 5,63 y 5,71); mejor valor 5,52 en el paso 18 000. Frente al mismo modelo sin pozos (FO-b-CODE, 6,55) la mejora es del 14,2 %. La comparación contra un GPT-2 emparejado (d = 384, L = 8) aparece truncada en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,3 GB, lo que sugiere un modelo pequeño, pero no se publica el número de parámetros ni el desglose de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio (0,3 GB) es plausible que quepa en GPUs de consumo, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: la librería declarada es PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer es poco probable que las herramientas estándar lo soporten sin adaptación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Perplejidad (Python, bloque 512) | Licencia |
|---|---|---|---|---|---|
| Este modelo (FO-b-PM2-CODE) | Conservativa, primer orden, PM2-PMX16, sin atención | no disponible | no disponible | 5,62 | CC-BY-4.0 |
| PM2-CODE (segundo orden) | Conservativa, segundo orden, PM2-PMX16 | no disponible | no disponible | 5,71 | CC-BY-4.0 |
| FO-b-CODE (primer orden, sin pozos) | Conservativa, primer orden, sin pozos | no disponible | no disponible | 6,55 | CC-BY-4.0 |
| SO-CODE (segundo orden, sin pozos) | Conservativa, segundo orden, sin pozos | no disponible | no disponible | 6,00 | CC-BY-4.0 |
| GPT-2 emparejado (d = 384, L = 8) | Transformer | no disponible | no disponible | dato truncado en la información disponible | no disponible |

No se dispone de comparación con modelos de código de propósito general (por ejemplo, CodeGen o StarCoder) en la información proporcionada.

## Limitaciones y advertencias

- Modelo estrictamente de investigación: no está pensado para uso en producción ni se documentan evaluaciones de calidad generativa más allá de la perplejidad.
- Sesgos conocidos: no documentados; el entrenamiento se limita a Python de CodeParrot, con los sesgos y la distribución de ese corpus.
- Riesgo de alucinación: alto en cualquier uso generativo, ya que no hay ajuste por instrucciones, RLHF ni DPO documentados.
- Cobertura lingüística: solo inglés declarado y dominio de código; no hay evidencia de buen rendimiento en otros idiomas o en texto general.
- Longitud de contexto: no se especifica; las evaluaciones usan bloques de 512 tokens, por lo que no hay garantía de comportamiento fiable más allá de esa longitud.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de idoneidad.
- Métricas no verificadas: el resultado de perplejidad está marcado como `verified: false` en el model-index, y la comparación contra GPT-2 está truncada en la información disponible.
- Al no ser un transformer y no usar bloques de atención, es esperable incompatibilidad con el ecosistema estándar de inferencia (vLLM, llama.cpp, Ollama); requiere código propio del autor.
- Los números de la comparativa son de un único entrenamiento por configuración, con semilla 0; no se reportan intervalos de confianza más allá de la dispersión de 0,14 % citada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Gemelo de segundo orden (PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Variante con mezcla de pares (FO-b-PM2-CODE-mix): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob-vfmix
- Variante sin fuerza de pares (FO-b-PM2-CODE-NP): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-nophi-pm2-pmx16-sr2-fob
- Colección primer orden frente a segundo orden (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección de fuerza de pares de campo medio (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Referencias de la comparativa: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2, https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob, https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2, https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob, https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2, https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob, https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2, https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob, https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2, https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
