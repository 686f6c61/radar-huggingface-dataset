# abhimanyu12/cellgemma-pairing-qc

## Resumen

CellGemma pairing QC adapter es un adaptador LoRA desarrollado por el usuario abhimanyu12 (equipo liderado por @Abm32) para el modelo base google/cellgemma-e4b, un modelo de lenguaje especializado en biología celular. El adaptador resuelve un problema muy concreto de control de calidad en datos de secuenciación de célula única: detectar registros de ARN y de proteína de superficie que han sido unidos a la célula equivocada en experimentos CITE-seq. Dado el perfil de expresión de ARN de una célula (sus 128 genes más abundantes), el adaptador genera los cuartiles esperados de un panel de 17 anticuerpos, y un revisor puntúa cada unión existente según lo improbable que resultan los cuartiles de proteína observados bajo esa predicción.

El modelo es relevante porque aborda un fallo silencioso y difícil de detectar en pipelines de célula única: las uniones erróneas entre modalidades que sobreviven cuando las claves de identificación (códigos de barras) se pierden o transforman. En la evaluación sobre células reservadas, el adaptador detectó 62 de 144 intercambios plantados, frente a 0 del modelo base con el mismo prompt y 19 de una regresión Ridge completa, con un AP medio de 0,431. Se trata de un adaptador de investigación, entrenado con la herramienta Halo 1.3.0 sobre un único donante de PBMC de 10x Genomics, con licencia Apache 2.0 y un tamaño de repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32, α=64) sobre transformer google/cellgemma-e4b |
| Parametros totales | no disponible (adaptador LoRA; el modelo base cellgemma-e4b no detalla recuento en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea es generacion de cuartiles de proteinas, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones q, k, v, o, gate, up y down del modelo base google/cellgemma-e4b. Se entrenó con Halo 1.3.0 en modo SFT (supervised fine-tuning) sobre una GPU H200 durante 1.301 segundos. La configuración incluye 1.600 pasos, batch de 8 × 2, learning rate 2e-4 con decaimiento coseno, 20 pasos de warmup, longitud máxima de 2.048 tokens y semilla 44. La pérdida se calcula únicamente sobre la respuesta, usando el formato de turnos propio de CellGemma con `eos_token: <turn|>` para que el modelo aprenda el token de parada.

Los datos de entrenamiento consisten en 4.954 filas, una por célula de entrenamiento, procedentes del dataset abhimanyu12/cellgemma-pairing-qc-data. Los bordes de los cuartiles se ajustaron exclusivamente sobre células de entrenamiento para evitar fuga de información. La tarea aprendida es generar, a partir de los 128 genes de ARN más abundantes en orden descendente, los cuartiles (0-3) de un panel de 17 anticuerpos en el formato `CD3=2 CD19=0 ... CD15=1`. Para puntuar una unión se aplica teacher forcing sobre los cuartiles del registro observado y se suma el logaritmo negativo de la probabilidad de cada dígito, normalizado sobre los valores 0-3.

## Capacidades

- Generación de cuartiles de proteínas de superficie a partir del perfil de ARN de una célula (tarea principal del adaptador).
- Puntuación de verosimilitud de uniones ARN-proteína mediante teacher forcing y suma de log-probabilidades negativas.
- Detección de uniones erróneas en datasets CITE-seq cuando las claves de identificación se han perdido o transformado.
- Conservación parcial de la capacidad nativa de CellGemma: en 32 prompts de perturbación propios del modelo base (fármacos Tahoe, knockdowns K562), el adaptador mantiene una distribución de siguiente token cercana a la del base, con KL media de 0,010 (Tahoe) y 0,020 (K562) nats por token y coincidencia de token greedy del 86% y 89%.
- No soporta tool calling ni function calling de forma documentada.
- No se documentan capacidades multilingües, de visión ni de audio.
- No se documenta un modo de razonamiento explícito (thinking mode).

## Casos de uso

- Control de calidad en pipelines CITE-seq: el adaptador se integra como paso de revisión tras el emparejamiento de modalidades; dado el perfil de ARN de cada célula, genera los cuartiles esperados y permite ordenar las uniones por improbabilidad para que un revisor abra solo el 1% más sospechoso.
- Auditoría de datasets públicos de célula única: cuando se reutiliza un dataset CITE-seq sin los códigos de barras originales, el adaptador sirve para detectar uniones que pudieron corromperse en la transformación o en la publicación.
- Priorización de revisiones manuales: en lugar de revisar todas las uniones, el equipo abre solo las que el adaptador marca como menos verosímiles, reduciendo el coste de inspección a un presupuesto acotado (17 registros de 1.652 en la evaluación).
- Detección de intercambios por bloques: el adaptador capturó 34 de 48 intercambios de tipo block-shifted, útil cuando un lote de células se desplaza entre grupos computacionales.
- Validación de nuevos paneles de anticuerpos: el formato de salida en orden de panel permite adaptar el flujo a paneles distintos, siempre que se reentrene el adaptador con los cuartiles correspondientes.
- Investigación metodológica en emparejamiento multimodal: sirve como referencia para comparar enfoques estadísticos (Ridge, regresión logística) frente a modelos de lenguaje en tareas de control de calidad.
- Combinación con métodos clásicos: el adaptador puede ponderarse con una regresión Ridge (0,8/0,2 validado) para elevar la detección a 67 de 144 intercambios, integrándose en un ensemble de control de calidad.

## Benchmarks y rendimiento

Resultados sobre 1.652 células de test reservadas, 16 intercambios plantados por ensayo, 17 registros revisados (1%), 3 semillas de permutación × 3 tipos de intercambio = 9 ensayos, 144 intercambios plantados en total:

| Metodo | Detectados (de 144) | AP medio | Alertas en celulas limpias (de 1.652) |
|---|---:|---:|---:|
| CellGemma base, mismo prompt y puntuacion | 0 | 0,012 | 18 |
| Ridge, residuo ARN → proteina completo | 19 | 0,138 | 23 |
| Ridge sobre la vista ARN del modelo → cuartiles | 48 | 0,285 | 12 |
| Regresion logistica sobre la vista ARN → NLL de cuartil | 50 | 0,346 | 19 |
| **Este adaptador** | **62** | **0,431** | 23 |
| Este adaptador + ridge, ponderado por validacion (0,8 / 0,2) | 67 | 0,461 | 22 |

Por tipo de intercambio, el adaptador detectó 23/48 aleatorios, 34/48 block-shifted y 5/48 dentro de clúster. Los intercambios dentro de clúster (mismo grupo computacional) resultan difíciles para todos los métodos. Tres semillas de entrenamiento a 1.600 pasos detectaron 60, 61 y 62 intercambios (AP medio de test 0,421 ± 0,009); el checkpoint publicado (semilla 44) tuvo el mayor AP de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 0,1 GB y se suma al modelo base cellgemma-e4b, cuyo tamaño en VRAM no se detalla en la información.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200; para inferencia se requiere una GPU capaz de alojar el modelo base, sin datos concretos publicados.
- Cabe en GPU de consumo: no disponible (depende del modelo base, no especificado).
- Opciones de despliegue: PEFT + Transformers (carga mediante `PeftModel.from_pretrained` sobre el base con revisión fijada `6212145e0131d3744171739ea5232afc6aaa7c76`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento consumió 1.301 s en una H200.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Deteccion (de 144) | AP medio | Licencia |
|---|---|---|---:|---:|---:|---|
| Este adaptador (LoRA sobre CellGemma) | Adaptador PEFT | no disponible | 2.048 | 62 | 0,431 | Apache 2.0 |
| Ridge sobre vista ARN → cuartiles | Modelo lineal | no aplica | no aplica | 48 | 0,285 | no disponible |
| Regresion logistica sobre vista ARN | Modelo lineal | no aplica | no aplica | 50 | 0,346 | no disponible |
| CellGemma base con mismo prompt | LLM biologico | no disponible | no disponible | 0 | 0,012 | Apache 2.0 |

No se dispone de comparación con otros adaptadores LoRA de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los resultados proceden de un único donante, un único ensayo y únicamente intercambios plantados; no demuestran transferencia a otros donantes, paneles o química, ni estiman la tasa real de uniones fallidas.
- Las tres semillas de test reutilizan las mismas 1.652 células, por lo que su dispersión refleja solo la sensibilidad a la permutación.
- En el umbral del percentil 99 de validación, el adaptador genera 23 alertas sobre 1.652 células intactas, igual que la regresión Ridge completa; su uso previsto es la ordenación por presupuesto de revisión, no la clasificación binaria.
- Cuando los códigos de barras sobreviven en ambos lados de una unión, comprobarlos es el método de primera línea; este adaptador está pensado para uniones cuyas claves se perdieron o transformaron.
- Los intercambios dentro de clúster son difíciles: solo 5 de 48 fueron detectados.
- Uso exclusivamente de investigación; no apto para decisiones clínicas.
- No se documentan sesgos, riesgos de alucinación en lenguaje natural ni limitaciones idiomáticas, dado que la tarea es numérica y acotada.
- Licencia Apache 2.0 permite uso comercial, pero la limitación de uso de investigación y la falta de validación clínica desaconsejan producción sanitaria.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/abhimanyu12/cellgemma-pairing-qc
- Dataset de entrenamiento: https://huggingface.co/datasets/abhimanyu12/cellgemma-pairing-qc-data
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Herramienta Halo: https://github.com/whitecircle/halo
- Competición White Circle Halo: no disponible (no se proporciona URL directa)
- Paper: no disponible
- Demo: no disponible
- Repositorio de código con `assay.py` y `regression.py`: no disponible (mencionado en la model card sin URL)
