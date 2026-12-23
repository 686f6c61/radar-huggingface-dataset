# dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc

## Resumen

`semsimula-ladder-owt-d384-l2-none-norc` es un modelo de lenguaje de investigación de tipo *energy-based* y "conservative-language-model", desarrollado por el usuario de Hugging Face dimitarpg13 dentro del proyecto SemSimula. No es un transformer: carece de bloque de atención y se formula como un sistema físico-conservativo con potencial escalar, mecánica lagrangiana y geometría riemanniana (métricas de Jacobi, geodésicas riemannianas), integrado numéricamente con esquemas BAOAB y CFC.

Pertenece a la "Generación 2" del *mechanism ladder* de SemSimula sobre OpenWebText con dimensión d=384 y L=2 capas. Esta variante concreta es el brazo de control "conservative-only": elimina el mecanismo de Fock (la ruta registro-a-token) respecto a los otros brazos de la escalera. Todos los brazos se entrenaron con exactamente 532.480.000 tokens (32.500 pasos × 32 × 512), mismo corpus, tokenizador y lotes de validación, de modo que las diferencias de perplejidad aíslan mecanismos por construcción y no presupuesto de entrenamiento.

Su relevancia es metodológica: es un control pre-registrado que sirve para medir el coste de componentes arquitectónicos alternativos al transformer. La propia model card advierte de que esta generación está superada: los modelos se entrenaron con las fuentes de Vφ y ξ desconectadas del grafo de gradientes, y la Generación 3 (con gradientes vivos) mejora esta variante de 87,93 a 57,76 de perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; modelo de lenguaje conservativo (energy-based, potencial escalar, mecánica lagrangiana, geometría riemanniana); sin bloque de atención; integrador BAOAB/CFC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); repo de 0,6 GB |
| Dimensiones declaradas | d=384, L=2 |
| Dataset de entrenamiento | Skylion007/openwebtext |
| Presupuesto de entrenamiento | 532.480.000 tokens (32.500 pasos × 32 × 512) |

## Arquitectura y entrenamiento

El modelo sustituye el bloque de atención del transformer por una formulación física: un potencial escalar anisotrópico gaussiano del que se derivan fuerzas conservativas, con dinámica lagrangiana sobre una variedad riemanniana dotada de métrica de Jacobi y seguimiento de geodésicas. La integración temporal se realiza con esquemas BAOAB y CFC. El espacio de estados se describe en términos de espacio de Fock, y el brazo "none-norc" es precisamente el que desactiva el mecanismo de Fock (la ruta de registro a token), conservando solo la parte conservativa.

El entrenamiento se hizo sobre OpenWebText con 532.480.000 tokens exactos, idénticos para todos los brazos de la escalera, con predicciones pre-registradas antes de la ejecución. Un caveat crítico documentado por el autor: en esta Generación 2 las fuentes de Vφ y ξ se entrenaron desconectadas (detached), de modo que ningún gradiente de pérdida alcanzaba un token anterior a través de esos canales. El autor retira las lecturas de perplejidad como "precio de la conservatividad" o "precio del mecanismo de Fock" y remite a la Generación 3 con gradientes vivos.

## Capacidades

- Generación de texto autoregresiva en inglés, con pipeline `text-generation`.
- Modelado de lenguaje medido por perplejidad sobre OpenWebText (validación, bloques de 512).
- Arquitectura sin atención: no hay mecanismo de atención estándar ni ventana de contexto documentada.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento explícito (thinking), visión, audio ni otras modalidades.
- Multilingüismo: no disponible; la model card declara únicamente inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como brazo de control en una escalera de ablación pre-registrada, permitiendo aislar el efecto del mecanismo de Fock comparando su perplejidad (87,93) con la del brazo sin campo de intercambio (66,98) y con el baseline GPT-2 emparejado (49,81).
- Reproducción de experimentos de física computacional aplicada a LM: el código y la formulación (BAOAB, CFC, métrica de Jacobi, geodésicas riemannianas) permiten reproducir la integración de la dinámica conservativa y estudiar su estabilidad numérica.
- Estudio de modelos basados en energía: útil para comparar la formulación de potencial escalar anisotrópico gaussiano frente a modelos de energía clásicos en tareas de modelado de lenguaje.
- Análisis de patologías de entrenamiento: el caso documentado de "gradient starvation" (fuentes detached) convierte este modelo en un ejemplo práctico para estudiar cómo la desconexión de gradientes degrada la perplejidad (87,93 frente a 57,76 con gradientes vivos).
- Docencia y formación: como ejemplo didáctico de arquitectura no-transformer con formulación lagrangiana, adecuado para cursos de machine learning avanzado o física computacional.
- Benchmarking metodológico de ablaciones: al compartir corpus, tokenizador, lotes de validación y presupuesto exacto de tokens con los demás brazos, permite comparaciones controladas sin confusión por presupuesto.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Mecanismo eliminado | PPL (OpenWebText val, bloque 512, settled) | vs GPT-2 |
|---|---|---:|---:|
| Matched GPT-2 baseline | arquitectura de referencia | 49,81 | 1,000× |
| Fock-PARFLM, exchange field on | el transformer | 63,51 | 1,275× |
| Fock-PARFLM, exchange field as potential | parte no conservativa del campo | 80,90 | 1,624× |
| Fock-PARFLM, no exchange field | el campo de intercambio | 66,98 | 1,345× |
| **Conservative-only control (este modelo)** | mecanismo de Fock (ruta registro-a-token) | **87,93** | 1,765× |

La métrica de este modelo es la perplejidad de validación en bloque 512, "settled" (media de las tres últimas evaluaciones de 500 pasos en bloque 512). Gaps medidos por el autor: baseline GPT-2 → exchange field on: +13,70 PPL (+27,5%); exchange field on → exchange field as potential: +17,39 PPL (+27,4%, lectura retirada); exchange field on → no exchange field: +3,47 PPL (+5,5%); no exchange field → exchange field as potential: +13,92 PPL (+20,8%). El autor indica que la lectura del gap no-exchange → conservative-only como "precio del mecanismo de Fock" queda retirada tras el hallazgo de gradient starvation.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,6 GB, lo que sugiere que los pesos en precisión nativa caben holgadamente en GPUs de consumo, pero no se documenta el tamaño exacto de parámetros.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado explícitamente; por tamaño de repo (0,6 GB) es plausible en RTX 3060/4060 o superiores, pero es una inferencia no documentada.
- Opciones de despliegue: la librería declarada es PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Al ser una arquitectura no-transformer y sin GGUF, el despliegue estándar no está garantizado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | PPL (OWT val) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| semsimula-ladder-owt-d384-l2-none-norc (este) | conservativa, sin atención, Fock off | no disponible | 87,93 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-none | Fock-PARFLM sin campo de intercambio | no disponible | 66,98 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-attention | Fock-PARFLM con campo de intercambio | no disponible | 63,51 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched | GPT-2 emparejado (referencia) | no disponible | 49,81 | no disponible | Hugging Face |

La comparación más informativa es interna a la escalera SemSimula, ya que todos los brazos comparten corpus, tokenizador y presupuesto de tokens. Frente a modelos de propósito general de tamaño similar, no hay datos comparables publicados en la información disponible.

## Limitaciones y advertencias

- Generación superada: la model card indica explícitamente que es la Generación 2 de 3, conservada como control emparejado; los modelos vigentes son la colección Gen 3.
- Gradient starvation: entrenado con fuentes de Vφ y ξ detached, por lo que ningún gradiente de pérdida llegaba a tokens anteriores por esos canales; las lecturas de perplejidad como coste de mecanismos están retiradas por el autor.
- Perplejidad elevada: 87,93 frente a 49,81 del baseline GPT-2 emparejado (1,765×), lo que lo hace inadecuado para aplicaciones de producción.
- Idioma: solo inglés; sin capacidades multilingües documentadas.
- Contexto: no se documenta longitud de contexto; las evaluaciones usan bloques de 512 tokens.
- Sin soporte documentado de tool calling, agentes, visión ni audio.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de investigación con PPL alta, el riesgo es previsiblemente elevado.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de calidad.
- Despliegue: al no ser transformer, las herramientas estándar (vLLM, llama.cpp, Ollama) pueden no soportarlo; requiere código PyTorch específico del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Brazo attention_potential: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Sonda de gradientes (attention_potential): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo no-exchange: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Baseline GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Brazo attention: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Gen 3 no-exchange (gradientes vivos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Gen 3 attention_potential (gradientes vivos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Gen 3 conservative-only (gradientes vivos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas sobre gradient starvation: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
