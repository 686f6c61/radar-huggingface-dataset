# dimitarpg13/semsimula-ladder-live-owt-d384-l4-none

## Resumen

semsimula-ladder-live-owt-d384-l4-none es un modelo de lenguaje experimental desarrollado por el usuario dimitarpg13 dentro del programa de investigación semsimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana (Fock-PARFLM), con potencial escalar aprendido, sin bloque de atención, y con integración numérica de tipo BAOAB/CFC. Tiene 76,8 millones de parámetros y se entrenó sobre OpenWebText en inglés.

El modelo pertenece a la generación 3 del programa de ablaciones "ladder" y su rasgo distintivo es que todos los caminos de gradiente están activos ("live gradients"): el gradiente de la pérdida alcanza los tokens anteriores tanto a través de Vφ (fuentes de pares) como a través de ξ (canales de contexto). Su variante gemela de generación 2, idéntica en arquitectura pero con fuentes desconectadas, obtuvo una perplejidad de 71,75; esta versión baja a 50,10 en el mismo presupuesto de tokens.

Es relevante ahora porque demuestra que una arquitectura no-transformer de 76,8 M de parámetros puede alcanzar paridad práctica con un GPT-2 emparejado en presupuesto de tokens (50,10 frente a 49,81, con un rebote de evaluación de 1–3 PPL), y porque elimina la inversión de profundidad observada en la generación 2. Es un modelo estrictamente de investigación, no un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (modelo de lenguaje conservativo con potencial escalar, sin bloque de atención; integración CFC/BAOAB) |
| Parametros totales | 76,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | bloque de 512 tokens (configuración de evaluación y entrenamiento); ventana máxima no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería pytorch); formato exacto de fichero no disponible |
| Profundidad (L) | 4 |
| Dimensión de modelo (d384) | 384 |
| Presupuesto de entrenamiento | 532.480.000 tokens (32.500 pasos × 32 × 512) |
| Dataset de entrenamiento | Skylion007/openwebtext |
| Tamaño del repo | 0,6 GB |
| Descargas / likes | 778 / 0 |

## Arquitectura y entrenamiento

El modelo es un Fock-PARFLM con el "reverse channel" activado y sin campo de intercambio ("no exchange field"), a profundidad L=4. La arquitectura es física-informada: no hay bloques de atención; en su lugar, la dinámica del texto se modela mediante un potencial escalar Vθ(ξ, h) + Vφ en un espacio con registros virtuales, métrica de Jacobi (geometría riemanniana) y potencial gaussiano anisotrópico. La integración numérica usa CFC (clasificador libre de correlación, en terminología del autor) y BAOAB (integrador de dinámica de Langevin), con decodificación tipo "parflm" y espacio de Fock.

La generación 3 se distingue de su gemela de generación 2 (run 4, mismo modelo con fuentes desconectadas) exclusivamente en la convención de gradiente: los parámetros `vphi_grad_path='live'` y `xi_grad_path='live'` del fichero `model_parf_multixi.py` hacen que Vφ use tensores vivos como fuentes y que el gradiente de la pérdida llegue a los tokens anteriores como pares y como canales de contexto. Con fuentes desconectadas (gen 2), la profundidad L=4 era peor que L=2 (71,75 frente a 66,98); con gradientes vivos, L=4 queda por debajo de todos los modelos L=2 del programa (50,10 frente a 52,90–57,76). No hay información disponible sobre RLHF, DPO o datos de preferencia; el entrenamiento es de lenguaje autorregresivo estándar sobre OpenWebText con un presupuesto idéntico de 532.480.000 tokens para todos los brazos comparados.

## Capacidades

- Generación de texto en inglés mediante pipeline `text-generation`.
- Modelado autorregresivo a nivel de token con bloque de 512 tokens.
- Modelado de contexto a largo alcance a través de los canales ξ y los registros virtuales del reverse channel, con propagación de gradiente hacia tokens anteriores.
- Sin capacidades de tool calling, function calling, agentes ni razonamiento multi-paso: no disponible.
- Sin capacidades multimodales (visión, audio) ni modo de pensamiento: no disponible.
- Sin cobertura multilingüe declarada: solo inglés.
- Capacidad predictiva medida exclusivamente como perplejidad sobre OpenWebText; no se declaran otras tareas.

## Casos de uso

- Estudio académico de modelos de lenguaje no-transformer: el modelo permite reproducir y auditar las ablaciones del programa semsimula (gradientes vivos frente a desconectados, L=2 frente a L=4, campo de intercambio activo o no) con presupuesto de tokens fijo y pre-registro público.
- Evaluación de arquitecturas física-informadas: sirve como punto de referencia para comparar la perplejidad de un modelo conservativo con un GPT-2 emparejado en presupuesto de tokens, con la advertencia de que el emparejamiento de parámetros no se ha realizado.
- Investigación sobre inversión de profundidad en arquitecturas sin atención: al comparar esta variante L=4 con los brazos L=2 de la colección Gen 3, se puede estudiar por qué la propagación de gradiente altera el escalado con la profundidad.
- Docencia y divulgación técnica: el modelo es pequeño (0,6 GB de repo) y puede cargarse en PyTorch para ilustrar la dinámica lagrangiana en modelos de lenguaje en un cuaderno de investigación.
- Reproducción de resultados pre-registrados: el autor fija bandas de perplejidad antes de la extensión del entrenamiento (punto 57, banda 52–63, congelado en el paso 3.000), lo que permite replicar el análisis estadístico del programa.
- Comparativa con cuantizaciones y despliegue: no disponible; no se han publicado cuantizaciones ni pipelines de servicio para este modelo.

## Benchmarks y rendimiento

| Modelo | PPL settled (OpenWebText val) | Frente a este modelo | Ratio vs GPT-2 | Parámetros |
|---|---:|---:|---:|---:|
| este modelo (Gen 3, L=4, live) | 50,10 | — | 1,006× | 76,8 M |
| Fock-PARFLM live, L=2 (Gen 3) | 53,12 | −5,7 % | 1,066× | 76,8 M |
| attention_potential, todo live, L=2 (Gen 3) | 54,21 | −7,6 % | 1,088× | 77,4 M |
| attention_potential con routing rfqk, todo live, L=2 (Gen 3) | 52,90 | −5,3 % | 1,062× | 77,4 M |
| conservative-only, live, L=2 (Gen 3) | 57,76 | −13,3 % | 1,160× | 76,6 M |
| attention_potential, campo de intercambio live, L=2 (Gen 2) | 61,11 | −18,0 % | 1,227× | 77,4 M |
| brazo attention, L=2 (Gen 2) | 63,51 | −21,1 % | 1,275× | 77,4 M |
| brazo no-exchange, L=2 (Gen 2) | 66,98 | −25,2 % | 1,345× | 76,8 M |
| run 4, mismo modelo con fuentes desconectadas, L=4 (Gen 2) | 71,75 | −30,2 % | 1,440× | 76,8 M |
| gpt2-matched (baseline no ajustado, L=8) | 49,81 | +0,6 % | 1,000× | 33,7 M |

Notas del autor: "settled" es la media de las tres últimas evaluaciones (50,05 / 50,77 / 49,48); el mejor y el final son 49,48 en el paso 32.500, y el entrenamiento seguía mejorando. En el paso 3.000 la PPL era 119,77 frente a 138,94 del run 4 (−13,8 %). El modelo mejora al run 4 en 30,2 % solo por la convención de gradiente, y al modelo L=2 de Gen 3 en 13,3 %. La paridad con gpt2-matched se da dentro del ruido de evaluación (rebote de 1–3 PPL), pero el número de parámetros no está emparejado (2,3×; unos 19 M de diferencia corresponden a la cabeza de salida no atada), el baseline está sin ajustar y es el doble de profundo (L=8), y solo hay una semilla; no se ha ejecutado un baseline con parámetros emparejados. La profundidad L=4 cuesta 1,9× por paso (3,12 frente a 1,64 s/paso). Salud del entrenamiento: 0 watchdog, 0 picos, 0,5 % de clip-hit (3 de 650 pasos registrados, norma máxima 1,96), reanudado desde el paso 27.000 con estado del optimizador.

Todos los resultados proceden del `model-index` declarado por el autor y están marcados como no verificados.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El tamaño del repositorio (0,6 GB) es coherente con pesos de precisión completa o mixta de 76,8 M de parámetros, pero no se publican medidas de VRAM en tiempo de ejecución.
- GPU recomendadas: no disponible. El autor indica que el entrenamiento se realizó en dos sesiones de Google Colab, lo que sugiere ejecución viable en GPU de consumo o Colab, sin concretar modelo.
- Cabe en GPU consumer: no confirmado explícitamente; por el tamaño del repositorio es plausible en GPU con 8–16 GB, pero no hay dato publicado.
- Opciones de despliegue: solo librería PyTorch (`library_name: pytorch`). No se han publicado planes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; solo se publican tiempos de entrenamiento (3,12 s/paso para L=4 frente a 1,64 s/paso para L=2).
- Cuantizaciones: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL OpenWebText | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| semsimula-ladder-live-owt-d384-l4-none (este) | 76,8 M | bloque 512 | 50,10 | cc-by-4.0 | HF, 778 descargas |
| semsimula-ladder-live-owt-d384-l2-none | 76,8 M | bloque 512 | 53,12 | cc-by-4.0 | HF |
| semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk | 77,4 M | bloque 512 | 52,90 | cc-by-4.0 | HF |
| semsimula-ladder-owt-d384-l2-gpt2-matched | 33,7 M | bloque 512 | 49,81 | cc-by-4.0 | HF |
| GPT-2 (referencia general) | 124 M (versión base estándar) | 1024 | ratio 1,006× declarado por el autor | MIT (modelo original) | amplia disponibilidad |

La comparativa se limita a los brazos del propio programa semsimula y al baseline GPT-2 emparejado en tokens; no hay comparación con modelos no-transformer equivalentes publicados.

## Limitaciones y advertencias

- Es un modelo de investigación, no destinado a producción: la model card forma parte de un programa de ablaciones pre-registrado, con una sola semilla por brazo.
- La paridad con GPT-2 se declara en tokens, no en parámetros: este modelo tiene 2,3× más parámetros que el baseline (76,8 M frente a 33,7 M), y no se ha ejecutado un baseline con parámetros emparejados.
- Solo inglés; sin capacidades multilingües declaradas.
- La longitud de contexto evaluada es de 512 tokens; no hay datos de extrapolación más allá de ese bloque.
- Riesgo de alucinación no evaluado; no hay benchmarks de veracidad, matemáticas ni código.
- La licencia CC-BY 4.0 permite uso comercial con atribución, pero el modelo está marcado como "research" y no incluye garantías ni medidas de seguridad de alineamiento.
- No se han publicado cuantizaciones, ni requisitos de VRAM, ni scripts de despliegue; la integración en sistemas existentes exige cargar código PyTorch propio del autor (`model_parf_multixi.py` y dependencias del programa semsimula), cuya disponibilidad en el repo no está confirmada en la información disponible.
- El resultado de 50,10 es una media de tres evaluaciones con rebote de 1–3 PPL; las diferencias pequeñas frente a otros brazos (por ejemplo, 0,29 PPL frente a gpt2-matched) están dentro del ruido.
- La pre-registración apuntaba a 57 (banda 52–63) y el resultado real fue 50,10: el autor lo describe como un "miss on the good side", lo que indica que la magnitud del efecto superó la predicción y debe tomarse como evidencia preliminar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Colección Gen 3 (live-gradient ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Brazo L=2 Fock-PARFLM live (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo attention_potential todo live (Gen 3, L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Brazo attention_potential con routing rfqk (Gen 3, L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Brazo conservative-only (Gen 3, L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Brazo attention_potential con campo de intercambio live (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo attention (Gen 2, L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo no-exchange (Gen 2, L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Baseline gpt2-matched (L=8): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
