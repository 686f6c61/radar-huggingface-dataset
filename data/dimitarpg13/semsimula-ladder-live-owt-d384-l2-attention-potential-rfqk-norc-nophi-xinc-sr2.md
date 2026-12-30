# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc-nophi-xinc-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc-nophi-xinc-sr2` es un modelo de lenguaje de investigación de 76,8 millones de parámetros publicado por el usuario dimitarpg13 en Hugging Face, perteneciente a la familia "semsimula" de modelos conservativos (basados en mecánica lagrangiana y campos de potencial) estudiados en una "ladder study" pre-registrada sobre OpenWebText. No es un transformer: carece de bloque de atención convencional y sustituye el mecanismo por un integrador físico con potencial gaussiano anisótropo, canales de contexto de media móvil sin término de contenido y un "campo de intercambio" que actúa como atención conservativa en la ranura de pares.

Resuelve un problema de investigación concreto: medir qué aporta una atención direccionada por contenido dentro de una arquitectura puramente conservativa, comparándola con variantes del mismo presupuesto de tokens (SR2-NP, SR2, SR2-NC y un brazo transformer "gpt2-matched"). Es relevante ahora porque documenta una ablación pública, reproducible y con métricas verificables (perplejidad de validación de 58,78 frente a 58,51 de la variante sin campo) que permite evaluar si un mecanismo no-transformer puede competir con atención clásica en un régimen de entrenamiento muy acotado.

Arquitectura de dos capas, dimensión 384, entrenada exactamente con 532,48 millones de tokens en 32.500 pasos, en una única sesión de 6,9 horas sobre una A100 de 40 GB. El contexto de entrenamiento es de bloques de 512 tokens, y el modelo está etiquetado para generación de texto en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer; modelo lagrangiano conservativo con integrador BAOAB, potencial gaussiano anisótropo, canales de contexto de media móvil y campo de intercambio (atención conservativa, 8 cabezas); 2 capas, dimensión 384 |
| Parametros totales | 76.839.819 |
| Parametros activos | No aplica (no es MoE; no disponible información sobre mezcla de expertos) |
| Longitud de contexto | 512 tokens (bloques de entrenamiento y evaluación); no se documenta ventana mayor |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch; no se indica safetensors ni GGUF); tamaño del repositorio 0,3 GB |
| Dataset de entrenamiento | Skylion007/openwebtext (532.480.000 tokens) |
| Tarea (pipeline) | text-generation |
| Año de publicación | 2026 |

## Arquitectura y entrenamiento

El modelo forma parte de la "Generación 3" de la familia semsimula, descrita por el autor como un estudio escalonado ("ladder") pre-registrado y con gradientes vivos. No contiene un bloque de atención estándar: la dinámica del estado del token se modela con un potencial escalar anisótropo (etiquetado como RFQK, con forma gaussiana anisótropa) y un integrador BAOAB, una integración de dinámica de Langevin típica de simulación molecular. Token y contexto se tratan como un espacio de Fock y se aplica geometría riemanniana con geodésicas de Jacobi, según las etiquetas de la model card.

Respecto de su antecesor SR2-NP hay dos cambios. Primero, los cinco canales de contexto son medias móviles con decay entrenado y sin término de contenido ("no-content term"): no leen el contenido de tokens anteriores de forma direccional. Segundo, la ranura de pares, antes vacía, contiene el "campo de intercambio": una atención conservativa que, por cabeza, aplica softmax de query contra key sobre los tokens anteriores y empuja el token como una fuerza dentro del paso del integrador; con los pesos congelados, esa fuerza es menos el gradiente de un potencial en el estado del propio token. Es la única lectura de tokens anteriores direccionada por contenido en el modelo.

El entrenamiento usó 532.480.000 tokens (32.500 pasos × lote 32 × bloque 512), el mismo calendario WSD de la ladder, con la misma semilla, datos y lotes que SR2-NP, aunque no parten de los mismos pesos iniciales. La model card reporta salud de entrenamiento: ningún paso saltado, ninguna norma de gradiente por encima de 1,0 (máximo 0,89) en los 650 pasos registrados, y pérdidas iniciales prácticamente idénticas a SR2-NP (7,6059 frente a 7,6010 en el paso 50; 7,4387 frente a 7,4381 en el paso 100). No se menciona RLHF, DPO ni ajuste por instrucciones; es un modelo de preentrenamiento base de investigación.

## Capacidades

- Generación de texto autoregresiva en inglés, condicionada a bloques de hasta 512 tokens.
- Copia de secuencias aleatorias repetidas: según el autor, copia una secuencia aleatoria repetida mejor que SR2 y SR2-NP, lo que sugiere capacidad de recuperación por contenido dentro de la ventana.
- Recuperación de tokens lejanos: apagar el campo de intercambio cuesta 1,58 nats por token lejano recuperado, y tres cabezas de su segunda capa apuntan al token recuperado (evidencia interna reportada por el autor).
- Capacidad direccional por contenido limitada a la ventana de 512 tokens y al alcance del campo de intercambio.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas avanzadas, visión, audio ni modo "thinking".
- No dispone de instrucciones de chat ni de plantilla de conversación documentada: es un modelo base de laboratorio.
- En las etiquetas del repositorio figuran "conservative-language-model", "energy-based-model", "physics-informed", "riemannian-geometry" y "fock-space", que describen más el enfoque que capacidades adicionales.

## Casos de uso

- Investigación sobre mecanismos de atención alternativa: el modelo está diseñado como ablación controlada (mismo presupuesto de tokens y misma semilla que SR2-NP) para estudiar si un campo de fuerza conservativo direccionado por contenido puede sustituir a la atención convencional. Su uso natural es reproducir y extender la comparación.
- Estudio de la recursión en secuencias repetidas: por su mejor rendimiento reportado en copiar una secuencia aleatoria repetida, sirve como banco de pruebas para analizar cómo se implementa la recuperación de tokens en una arquitectura sin atención.
- Interpretabilidad de cabezas en modelos no-transformer: las ocho cabezas del campo de intercambio permiten inspeccionar qué tokens anteriores reciben peso, y el autor ya reporta tres cabezas de la segunda capa apuntando al token recordado.
- Experimentos de dinámica de integración: al usar BAOAB y geodésicas riemannianas, el modelo es útil para probar esquemas de integración en modelos de lenguaje (por ejemplo, variantes de paso y de metric).
- Benchmarking a pequeña escala de transiciones de fase en entrenamiento: con 32.500 pasos y 6,9 horas en A100 de 40 GB, es un entorno barato para ejecutar ablaciones completas de una sola semilla.
- Enseñanza y divulgación de modelos físicos (energy-based, lagrangianos): el modelo y sus métricas de ejecución documentadas (0,76 s/paso, pico de 15,9 GB) permiten reproducir el entrenamiento en un entorno de aula con una GPU de 40 GB.
- No se recomienda para aplicaciones de producción en atención al cliente, generación de código, RAG ni asistentes conversacionales: no hay ajuste instructivo, el idioma es solo inglés y el contexto está limitado a 512 tokens.

## Benchmarks y rendimiento

Resultado declarado por el autor (no verificado):

| Benchmarks | Resultado |
|---|---|
| Perplejidad de validación (OpenWebText, split validation, bloque 512, media de las tres últimas evaluaciones de 500 pasos) | 58,78 |

Comparativa del autor, con la perplejidad asentada ("settled") de cada variante y la diferencia porcentual de este modelo respecto de cada una:

| Modelo | Canales de contexto | Ranura de pares | Parámetros | Perplejidad asentada | Este modelo frente a él |
|---|---|---|---|---:|---:|
| Este modelo | medias móviles sin término de contenido | campo de intercambio (atención conservativa, 8 cabezas) | 76.839.819 | 58,78 | — |
| SR2-NP | con término de contenido | vacía | 76.434.307 | 58,51 | +0,5% |
| SR2 | con término de contenido | fuerza de par enrutada (16 tokens anteriores) | 76.572.110 | 58,32 | +0,8% |
| SR2-NC | medias móviles sin término de contenido | fuerza de par enrutada (16 tokens anteriores) | 76.387.790 | 75,54 | −22,2% |
| gpt2-matched (transformer, L=8) | — | — | no disponible | 49,81 | +18,0% |

Detalles de la medición, según el autor: la media asentada procede de las evaluaciones en los pasos 31.500 (58,76), 32.000 (58,94) y 32.500 (58,64). El mejor valor fue 56,71 en el paso 31.000, una evaluación baja aislada (0,027 y 0,036 nats por debajo de las evaluaciones adyacentes); SR2-NP obtiene 56,71 en el mismo paso. El autor también señala que este modelo supera a SR2-NP hasta en 0,152 nats al principio del entrenamiento y que SR2-NP lo alcanza bajo la tasa de aprendizaje constante. No hay datos de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Entrenamiento documentado: una A100 de 40 GB (Colab), lote 16 × 2, pico de 15,9 GB, 0,76 s/paso con evaluaciones, 6,9 horas para 32.500 pasos. SR2-NP v1 usa 0,74 s/paso con pico de 19,4 GB; este modelo es un 4% más lento por paso.
- Inferencia: no hay datos publicados de VRAM de inferencia ni de latencia. Estimación sólo orientativa a partir del tamaño (repo de 0,3 GB en pesos de precisión nativa): en fp16/bf16 el modelo necesita del orden de 150–200 MB de pesos, y en fp32 unos 300 MB, más memoria de activaciones y caché, muy dependiente de la implementación.
- Cabe con holgura en GPU de consumo (por ejemplo RTX 4090, 4080 o incluso tarjetas de 8 GB) en términos de pesos; la restricción práctica es la compatibilidad del código no-transformer, no el tamaño.
- No se ha documentado soporte para motores estándar de despliegue: no hay pesos GGUF, no se menciona llama.cpp, Ollama, vLLM ni TGI, y la librería declarada es pytorch con código de modelo específico de investigación. La inferencia previsible requiere el código del autor.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc-nophi-xinc-sr2 | Conservativa no-transformer, 2 capas | 76.839.819 | 512 | 58,78 | CC-BY-4.0 | Hugging Face (pesos PyTorch) |
| SR2-NP | Conservativa no-transformer, 2 capas | 76.434.307 | 512 | 58,51 | No indicada en la información disponible | Hugging Face |
| SR2 | Conservativa no-transformer, 2 capas | 76.572.110 | 512 | 58,32 | No indicada en la información disponible | Hugging Face |
| SR2-NC | Conservativa no-transformer, 2 capas | 76.387.790 | 512 | 75,54 | No indicada en la información disponible | Hugging Face |
| gpt2-matched | Transformer, 8 capas | No disponible | No disponible | 49,81 | No indicada en la información disponible | Hugging Face |

Los cuatro modelos de la familia semsimula comparten datos, calendario, lotes y semilla; las diferencias de perplejidad (0,27 nats entre este modelo y SR2-NP, 0,46%) están, según el autor, dentro de lo que una sola semilla puede resolver. El brazo transformer equiparable queda 18% por debajo en perplejidad.

## Limitaciones y advertencias

- Una sola semilla: el autor advierte explícitamente de que las diferencias con SR2-NP (0,46%) no son distinguibles con un único entrenamiento.
- Sólo dos capas y 532,48 millones de tokens: el escalado a ocho capas está configurado pero no se ha ejecutado; la extensión de las conclusiones es incierta.
- El gemelo sin ninguna ruta (SR2-NP-NC) no se ha ejecutado, de modo que el valor del campo sin término de contenido no está medido.
- Riesgo de alucinación: siendo un modelo base de 76,8 millones de parámetros entrenado en 532 millones de tokens y con perplejidad de validación de 58,78, la probabilidad de texto incoherente o inventado es alta; no está diseñado para exigencia factual. No hay datos cuantitativos de alucinación.
- Idioma: sólo inglés. No hay evidencia de capacidades multilingües.
- Contexto máximo de 512 tokens, lo que descarta tareas con documentos largos o conversaciones extensas.
- No hay ajuste por instrucciones, RLHF ni DPO: no seguirá instrucciones de forma fiable sin una etapa de ajuste inexistente.
- Licencia CC-BY-4.0: permite uso comercial y modificaciones con atribución, sin garantías; procede revisar la licencia de OpenWebText como origen de los datos.
- Sesgos: no se documenta ningún análisis de sesgos; el corpus OpenWebText es contenido web de la comunidad de Reddit, con los sesgos conocidos de ese origen.
- En producción: los motores estándar no soportan esta arquitectura; el coste de integración real es el código de investigación personalizado, no la memoria.
- Las métricas del model-index tienen "verified: false" y proceden del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc-nophi-xinc-sr2
- Colección Gen 3 (canales sin término de contenido): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-channels-without-content-term-6b333f885bd22c6b4909f619
- SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- SR2-NC: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-xinc-sr2
- Brazo transformer gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
- El único resultado de búsqueda web recibido (artículo sobre Shorts, TikTok y Reels en el blog de LittleDot Studios) no guarda relación con el modelo y se descarta como referencia.
