# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential

## Resumen

`semsimula-ladder-live-owt-d384-l2-attention-potential` es un modelo de lenguaje de investigación desarrollado por el autor de Hugging Face `dimitarpg13` dentro de la familia Fock-PARFLM (generación 3 de su estudio escalonado o "ladder study"). No es un transformer: se describe como un modelo de lenguaje "conservativo" de tipo energy-based, con un campo de intercambio escalar tratado como potencial lagrangiano (de ahí el nombre "attention-potential") sobre una formulación en espacio de Fock con registros virtuales y "reverse channel". El modelo tiene 77,4 millones de parámetros y está entrenado únicamente en inglés sobre OpenWebText.

Su relevancia es experimental más que de producto: sirve para medir, con presupuesto de tokens idéntico y pre-registro público, si un campo de interacción conservativo de naturaleza tipo atención aporta algo frente a una variante sin ese campo. La respuesta del propio autor es negativa: el modelo queda un 2,1 % peor que su gemelo sin campo de intercambio (PPL 54,21 frente a 53,12), aunque mejora un 33,0 % respecto a su gemelo de generación 2 con gradientes desconectados (PPL 80,90). La ventana de contexto evaluada es de 512 tokens y la licencia es CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM no-transformer, energy-based / conservative language model con campo de intercambio escalar (potencial lagrangiano); sin bloque de atención clásico |
| Parametros totales | 77,4 M |
| Parametros activos | no disponible (no es MoE; el autor cita "registros virtuales" en espacio de Fock sin detallar parámetros activos) |
| Longitud de contexto | 512 tokens (bloque de evaluación; no se declara contexto máximo mayor) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; tamaño de repo 0,6 GB); no se declara GGUF ni safetensors |
| Tamano del repo | 0,6 GB |
| Dataset de entrenamiento | Skylion007/openwebtext |
| Presupuesto de entrenamiento | 532.480.000 tokens (32.500 pasos × 32 × 512) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 ("Gen 3, live gradients") del estudio Fock-PARFLM del autor. La arquitectura no es un transformer ni emplea un bloque de atención convencional: se describe como un modelo de lenguaje conservativo con un campo de intercambio ("conservative exchange field") escrito como potencial, es decir, una interacción de tipo atención expresada como gradiente de una función escalar. Sobre esa base se añaden mecanismos propios del trabajo: canales reversos ("reverse channel"), registros virtuales y una formulación en espacio de Fock. El autor etiqueta el diseño como *parflm*, *scalar-potential*, *lagrangian-mechanics*, *physics-informed* y *non-transformer*.

El cambio clave respecto a la generación 2 es el paso hacia atrás: en esta versión los tres caminos de gradiente (`relax_grad_path`, `vphi_grad_path` y `xi_grad_path`, todos en modo `'live'` en `model_parf_multixi.py`) propagan el gradiente de la pérdida hasta tokens anteriores a través del potencial, del campo y de las fuentes y el enrutado del campo de intercambio. En la generación 2 esos tres caminos estaban desconectados. El entrenamiento se realizó sobre OpenWebText con exactamente 532.480.000 tokens, el mismo presupuesto, corpus, tokenizador y lotes de validación que el resto de brazos del estudio y que el GPT-2 emparejado, con un único ejecución en una sesión de Colab a 1,68 s/paso y tasa de aprendizaje constante seguida de decaimiento. El estudio es pre-registrado: el autor fijó antes del entrenamiento un punto de 51 y una banda de 46–56, y el valor real (54,21) cayó dentro de la banda, aunque no se cumplió la hipótesis clave de superar en más de un 2 % al modelo sin campo de intercambio. Salud del entrenamiento declarada: 0 activaciones de watchdog, 0 picos de pérdida y un 1,4 % de recortes de gradiente (9 de 650 pasos registrados, norma máxima 1,14).

## Capacidades

- Generación de texto autoregresiva en inglés, con ventana de 512 tokens.
- Modelo de investigación: su propósito declarado es la ablación controlada de mecanismos, no la producción.
- Etiquetado como `text-generation` en Hugging Face; no se declaran capacidades de razonamiento multietapa, matemáticas ni código evaluadas.
- No se documenta soporte de *tool calling* ni de *function calling*.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe no disponible: solo se declara inglés.
- No se documentan capacidades de visión, audio ni modo "thinking".
- No se documenta decodificación especulativa ni otras optimizaciones de inferencia.

## Casos de uso

- Reproducción de ablaciones de arquitectura: el modelo está diseñado para compararse con sus hermanos de la misma serie (mismo presupuesto de 532,48 M de tokens) y aislar el efecto de un campo de interacción conservativo con gradientes activos. Es su uso principal y el más realista.
- Investigación en modelos de lenguaje basados en energía: sirve como base para estudiar si formulaciones lagrangianas o "conservativas" pueden sustituir a la atención convencional en modelos de 77 M de parámetros.
- Validación de estudios pre-registrados: al publicar el pre-registro, la banda esperada y el resultado, el modelo puede usarse como caso de auditoría metodológica sobre cómo se reportan resultados negativos en investigación de LLM.
- Experimentos de formación en recursos limitados: el entrenamiento completo cabe en una sesión de Colab a 1,68 s/paso, por lo que el setup sirve de plantilla para experimentos de ablación con presupuesto ajustado.
- Evaluación comparativa de perplejidad en OpenWebText: ofrece una referencia reproducible con PPL de validación de 54,21 (bloque 512, media de las últimas tres evaluaciones de 500 pasos).
- Generación de texto exploratoria en inglés: puede usarse para inspeccionar cualitativamente la fluidez de un modelo no-transformer entrenado con 0,53 B de tokens, aunque sin garantías de calidad frente a un transformer del mismo tamaño.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Valor | Detalle |
|---|---|---|
| Perplejidad de validación (OpenWebText, bloque 512) | 54,21 | Media de las últimas tres evaluaciones de 500 pasos: 54,17, 54,35, 54,12; mejor 52,44 en el paso 31.000; final 54,12 |

Comparativa declarada por el autor dentro de su serie (todos con el mismo presupuesto de tokens):

| Modelo | PPL asentada | Diferencia frente a este | vs GPT-2 | Parametros |
|---|---:|---:|---:|---:|
| Este modelo (L=2, Gen 3) | 54,21 | — | 1,088× | 77,4 M |
| Sin intercambio, mecanismo Fock activo, gradientes vivos, L=4 (Gen 3) | 50,10 | +8,2 % | 1,006× | 76,8 M |
| Sin intercambio, gradientes vivos, L=2 (Gen 3) | 53,12 | +2,1 % | 1,066× | 76,8 M |
| Solo conservativo, gradientes vivos, L=2 (Gen 3) | 57,76 | −6,1 % | 1,160× | 76,6 M |
| `attention_potential` con enrutado endurecido, todo vivo, L=2 (Gen 3) | 52,90 | +2,5 % | 1,062× | 77,4 M |
| `attention_potential`, solo campo de intercambio vivo (sonda Gen 2, L=2) | 61,11 | −11,3 % | 1,227× | 77,4 M |
| Brazo `attention` (Gen 2, L=2) | 63,51 | −14,6 % | 1,275× | 77,4 M |
| Brazo `attention_potential` con todas las fuentes desconectadas (Gen 2, L=2) | 80,90 | −33,0 % | 1,624× | 77,4 M |
| Brazo `gpt2-matched` (L=8) | 49,81 | +8,8 % | 1,000× | 33,7 M |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 77,4 M de parámetros, los pesos en fp32 ocupan aproximadamente 0,31 GB y en fp16 unos 0,15 GB; el repo pesa 0,6 GB. En inferencia real habría que sumar los estados del espacio de Fock y los registros virtuales, cuyo coste de memoria no se documenta.
- GPU recomendadas: no disponible. El autor entrenó el modelo en una única sesión de Colab, lo que indica que la inferencia y el entrenamiento caben en una GPU de consumo o en la GPU gratuita de Colab.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; la GPU concreta no se declara.
- Opciones de despliegue: librería `pytorch`; código propio (`model_parf_multixi.py`), no se declara soporte de vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: no disponibles para inferencia. Durante el entrenamiento se registra 1,68 s/paso con lotes de 32 × 512 tokens, lo que equivale a unos 9.750 tokens por segundo de proceso de entrenamiento en Colab.
- Salud del entrenamiento: 0 activaciones de watchdog, 0 picos de pérdida, 1,4 % de recortes de gradiente, norma global de gradiente entre 0,43 y 0,91 según fase.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText (val.) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `semsimula-ladder-live-owt-d384-l2-attention-potential` (este) | 77,4 M | 512 | 54,21 | CC-BY-4.0 | Hugging Face |
| `semsimula-ladder-live-owt-d384-l2-none` (sin campo de intercambio) | 76,8 M | 512 | 53,12 | CC-BY-4.0 | Hugging Face |
| `semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk` (enrutado endurecido) | 77,4 M | 512 | 52,90 | CC-BY-4.0 | Hugging Face |
| `semsimula-ladder-live-owt-d384-l4-none` (L=4) | 76,8 M | no disponible | 50,10 | CC-BY-4.0 | Hugging Face |
| `semsimula-ladder-owt-d384-l2-gpt2-matched` | 33,7 M | no disponible | 49,81 | no disponible en la información | Hugging Face |

La comparación con modelos externos a la serie no está disponible: no se aportan referencias a GPT-2 original, Pythia, OPT u otros modelos del mismo rango de tamaño con resultados medidos sobre el mismo corpus y tokenizador.

## Limitaciones y advertencias

- Resultado negativo declarado por el propio autor: el campo de intercambio conservativo no aporta nada medible una vez corregido el enrutado (la variante endurecida queda a 0,4 % del modelo sin campo, dentro del ruido de evaluación).
- La distancia de 8,8 % en perplejidad frente al `gpt2-matched` implica que, con igual presupuesto de tokens, esta arquitectura no-transformer rinde peor que el transformer emparejado.
- El precio de la conservatividad no está medido: requiere reentrenar el brazo `attention` no conservativo con gradientes vivos.
- El modelo solo está entrenado y evaluado en inglés y con una ventana de 512 tokens, insuficiente para tareas que requieran contexto largo.
- Riesgo de alucinación: no evaluado; con 0,53 B de tokens de entrenamiento y 77 M de parámetros, la fiabilidad factual es baja.
- Sesgos: no documentados; el corpus es OpenWebText, con los sesgos propios de texto web filtrado de Reddit.
- Capacidades de instrucciones, alineamiento (RLHF/DPO), tool calling y agentes no declaradas: no debe usarse como asistente en producción.
- Un punto del pre-registro no se cumplió: el valor mediano de ω·dt en la banda L=2 [3,3; 4,2] fue de 2,07.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se aportan avisos sobre uso responsable ni sobre el corpus subyacente.
- Formato de pesos solo PyTorch y código propio: no hay integración con motores de inferencia estándar, lo que dificulta el despliegue en producción.
- Tamaño de repo de 0,6 GB para 77,4 M de parámetros: probablemente incluye estados de optimizador u otros artefactos, aunque no se detalla.
- Investigación no verificada: el autor marca las métricas como `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Colección Gen 3 (live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Gemelo Gen 2 `attention_potential`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Gen 3 sin campo de intercambio L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Gen 3 sin campo de intercambio L=4: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Gen 3 solo conservativo L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Gen 3 `attention_potential` con enrutado endurecido: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Sonda Gen 2 `attention_potential` con solo el campo vivo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo `attention` Gen 2 L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo `gpt2-matched` L=8: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
