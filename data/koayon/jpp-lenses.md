# koayon/jpp-lenses

## Resumen

J++ Lenses es un conjunto de artefactos de interpretabilidad, no un modelo generativo. Lo publica Kola Ayonrinde (usuario `koayon`) junto a Jack Lindsey y acompaña al artículo *J++ Lens: Jacobian Filtering Enables More Faithful Workspace Lenses* (LessWrong, 2026). Cada fichero `lens.pt` contiene, por capa, un mapa lineal que transporta la activación del flujo residual de un modelo base hasta el bloque final, de modo que puede decodificarse con el unembedding del propio modelo. El resultado es una "workspace lens": una lectura de qué tokens está dispuesto a decir el modelo en una capa intermedia concreta.

El paquete cubre seis modelos base de distintas familias y escalas: Qwen3.6-27B, Qwen3.5-9B, Gemma 4 31B, Olmo 3 1125 32B, Qwen3.5-122B-A10B (MoE con 122.000 millones de parámetros totales y 10.000 millones activos) y DeepSeek-V4-Flash. Los ficheros van de 1,8 GB a 6,8 GB en fp32 y el repositorio completo ocupa 33,8 GB. La innovación central es el "Jacobian Filtering": en lugar de ajustar un único jacobiano por capa, se entrena un router k-means que asigna cada posición a uno de ocho clústeres y se promedia un jacobiano experto por clúster.

Es relevante ahora porque ofrece una herramienta práctica para auditar el estado interno de modelos de frontera abiertos, con métricas de fidelidad (recall@10 entre el 48,4 % y el 61,4 %) y con soporte explícito para arquitecturas MoE con reglas de retropropagación LRP adaptadas. La licencia Apache 2.0 facilita su reutilización en investigación y en pipelines de evaluación de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas jacobianos lineales por capa (una matriz de 5120x5120 por capa) sobre el flujo residual de un transformer; no es un modelo generativo |
| Parametros totales | No aplica (artefacto de interpretabilidad); el modelo base principal, Qwen3.6-27B, tiene 27.000 millones |
| Parametros activos | No disponible (el modelo base Qwen3.5-122B-A10B es MoE con 10.000 millones activos) |
| Longitud de contexto | No aplica al artefacto; los jacobianos se ajustan con prompts de 128 tokens |
| Tipos de cuantizacion | No disponible (los ficheros se distribuyen en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (depende del modelo base; en el ejemplo de la model card aparece una lectura en chino, 心脏) |
| Licencia | Apache 2.0 |
| Formato de pesos | `lens.pt` (diccionario serializado con `torch.save`, cargable con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

Cada lente es un conjunto de mapas lineales `J_ℓ` que llevan la activación residual de la capa ℓ hasta el bloque final del modelo. La lectura se obtiene como `logits = unembed(J_ℓ @ h)`, donde `unembed` aplica la normalización final y la cabeza LM del modelo base. Los jacobianos se calculan mediante una pasada hacia atrás de LRP (Layer-wise Relevance Propagation) con la regla LN sobre las RMSNorm del flujo residual, y las reglas identidad y mitad sobre los MLP con compuertas. Para los dos modelos MoE se extienden las reglas: en Qwen3.5-122B-A10B se aplican identidad y mitad dentro de los expertos enrutados, se desconectan el router y la compuerta del experto compartido, y se aplica un factor x4 solo en la retropropagación de la rama del experto compartido; en DeepSeek-V4-Flash se usan las banderas publicadas de R-Lens (identidad y mitad en expertos enrutados, router e hyper-connections desconectados, x4 en la salida del experto compartido).

El ajuste usa los primeros 64 registros de WikiText-103 (raw, train) con al menos 600 caracteres, truncados a 128 tokens, descartando las primeras 16 posiciones y la posición final como fuentes y objetivos. El Jacobian Filtering entrena un router k-means (norma unitaria, PCA a 64 dimensiones, E = 8 clústeres, ajustado sobre 1.000 registros de WikiText-103) que asigna cada posición fuente a un clúster; se promedia un jacobiano experto por clúster y, si un experto tiene menos de 50 posiciones, se recurre al jacobiano agrupado de la capa. Los ocho expertos de cada capa se combinan con pesos con signo (norma L2 unitaria) que maximizan un sustituto del recall@10 sobre los ítems etiquetados del artículo. El método se apoya en el jacobian lens de Gurnee et al. (2026) y en R-Lens de Camila Blank y Agam Bhatia.

## Capacidades

- Lectura de activaciones intermedias como distribución de tokens candidatos, capa a capa, sin generar texto.
- Transporte de residuales de cualquier capa hasta el bloque final mediante un mapa lineal dedicado por capa.
- Soporte de seis modelos base: Qwen3.6-27B (capas 0 a 62, objetivo 63), Qwen3.5-9B (0 a 30, objetivo 31), Gemma 4 31B (0 a 58, objetivo 59), Olmo 3 1125 32B (0 a 62, objetivo 63), Qwen3.5-122B-A10B (0 a 46, objetivo 47) y DeepSeek-V4-Flash (0 a 41, objetivo 42).
- Manejo específico de arquitecturas MoE mediante reglas LRP extendidas para expertos enrutados y expertos compartidos.
- Readout Filtering: eliminación de tokens sin letras ni dígitos del ranking de lecturas.
- Lectura multilingüe heredada del modelo base (el ejemplo de la model card muestra "heart", "cardiac" y 心脏 a partir de la capa 24 en Qwen3.6-27B).
- Inspección en siete profundidades fijas por modelo, a k/8 de la profundidad (por ejemplo, capas 4, 8, 12, 16, 20, 24 y 28 en Qwen3.5-9B).
- Integración con `transformers` a través de `get_hf_model` y de la clase `BaseLens` del paquete `workspace_lens`.

## Casos de uso

- Auditoría de fidelidad interna: comparar lo que el modelo "lee" en capas intermedias con lo que finalmente responde, como en el ejemplo del artículo donde la lente lee "heart" desde la capa 24 mientras el modelo contesta "4".
- Investigación en interpretabilidad mecanicista: estudiar cómo se forma una representación conceptual a lo largo de las capas y en qué profundidad aparece por primera vez un token candidato.
- Evaluación de seguridad y alineamiento: detectar disposiciones latentes hacia ciertos tokens antes de que se materialicen en la salida, útil para analizar jailbreaks y comportamientos no deseados.
- Análisis comparativo entre arquitecturas: el mismo método aplicado a densos (Qwen3.6-27B, Gemma 4 31B) y a MoE (Qwen3.5-122B-A10B, DeepSeek-V4-Flash) permite contrastar cómo se distribuye la información entre expertos.
- Docencia y divulgación: el script `scripts/quickstart.py` imprime las lecturas principales por capa para un prompt dado, lo que facilita demostraciones reproducibles en cursos de interpretabilidad.
- Diagnóstico de modelos multilingües: verificar en qué capa emerge la representación en un idioma distinto del de la pregunta, como el caso de 心脏 en una consulta en inglés.
- Desarrollo de sondas y clasificadores internos: usar los jacobianos como capa de proyección previa para entrenar clasificadores ligeros sobre el flujo residual sin necesidad de reentrenar el modelo completo.

## Benchmarks y rendimiento

La model card publica la métrica de fidelidad recall@10 de cada lente:

| Modelo base | Capas (objetivo) | Tamano | Recall@10 |
|---|---|---|---|
| Qwen3.6-27B | 0 a 62 (63) | 6,6 GB | 55,2 % |
| Qwen3.5-9B | 0 a 30 (31) | 2,1 GB | 55,0 % |
| Gemma 4 31B | 0 a 58 (59) | 6,8 GB | 58 %* |
| Olmo 3 1125 32B | 0 a 62 (63) | 6,6 GB | 50,0 % |
| Qwen3.5-122B-A10B | 0 a 46 (47) | 1,8 GB | 48,4 % |
| DeepSeek-V4-Flash | 0 a 41 (42) | 2,8 GB | 61,4 % |

*En Gemma 4 31B se descarta la tarea de poesía porque solo 1 de sus 98 ítems supera el filtro de corrección.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el artefacto no es un modelo generativo evaluable con esas pruebas.

## Requisitos de hardware

- VRAM para cargar la lente: entre 1,8 GB y 6,8 GB en fp32 según el modelo; debe sumarse a la memoria necesaria para el modelo base.
- Modelo base Qwen3.5-9B: inferencia viable en GPUs de consumo con 16-24 GB de VRAM en cuantización de 8 o 4 bits; en fp16 requiere aproximadamente 18 GB.
- Modelo base Qwen3.6-27B y Gemma 4 31B: requieren 24 GB o más en cuantización agresiva; en fp16 necesitan del orden de 54-62 GB, por lo que se recomienda A100 80 GB o H100.
- Modelo base Olmo 3 1125 32B: similar a los anteriores, A100 80 GB o H100 para fp16.
- Modelo base Qwen3.5-122B-A10B: MoE con 122.000 millones totales y 10.000 millones activos; el peso completo no cabe en GPUs de consumo, pero el cómputo por token es contenido, lo que permite servir en nodos multi-GPU (varias A100/H100) con vLLM.
- Modelo base DeepSeek-V4-Flash: el más exigente del conjunto; requiere despliegue multi-GPU en centro de datos.
- Opciones de despliegue del modelo base: `transformers` (la model card usa `attn_implementation="sdpa"`), vLLM y TGI para servidores; llama.cpp y Ollama solo para los modelos base pequeños en cuantización GGUF, ya que los ficheros de la lente son `torch.save` y no tienen equivalente GGUF.
- Latencia y throughput: no disponibles; la lente añade una multiplicación matricial de 5120x5120 por capa leída, coste despreciable frente a la pasada del modelo base.

## Comparativa con modelos similares

| Artefacto | Autor | Modelos cubiertos | Metrica de fidelidad | Licencia |
|---|---|---|---|---|
| J++ Lenses | koayon (Ayonrinde y Lindsey) | 6 modelos (Qwen, Gemma, Olmo, DeepSeek) | Recall@10 entre 48,4 % y 61,4 % | Apache 2.0 |
| Jacobian lens (Gurnee et al., 2026) | Equipo de Gurnee et al. | No disponible en la informacion | No disponible | No disponible |
| R-Lens | Camila Blank y Agam Bhatia | No disponible en la informacion | No disponible | No disponible |

No se dispone de datos públicos de parámetros, contexto o rendimiento de los dos métodos predecesores en la información proporcionada; J++ Lenses se presenta explícitamente como una extensión de ambos mediante Jacobian Filtering y reglas LRP adaptadas a MoE.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para producir texto, código ni respuestas; requiere siempre un modelo base compatible y el código del repositorio `koayon/jpp_lens`.
- Los jacobianos se ajustan con solo 64 registros de WikiText-103 truncados a 128 tokens, lo que limita la cobertura de dominios y de contextos largos.
- La fidelidad es imperfecta incluso en el mejor caso (61,4 % de recall@10 en DeepSeek-V4-Flash); las lecturas pueden omitir el token correcto o priorizar candidatos plausibles pero erróneos.
- El resultado en Gemma 4 31B está sesgado por el descarte de la tarea de poesía, donde solo 1 de 98 ítems pasó el filtro de corrección.
- Las reglas LRP para MoE son adaptaciones específicas (desconexión del router, factores x4 en el experto compartido) que pueden no generalizar a otras arquitecturas MoE.
- La lente está acoplada a la versión exacta del modelo base y a su tokenizador y unembedding; cambios de checkpoint o de revisión invalidan los mapas.
- El repositorio pesa 33,8 GB y los ficheros están en fp32, sin variantes cuantizadas documentadas, lo que encarece el almacenamiento y la carga.
- La licencia Apache 2.0 cubre los artefactos, pero el uso de cada modelo base queda sujeto a su propia licencia (por ejemplo, los términos de Gemma).
- No se documentan sesgos específicos del artefacto; los sesgos heredados son los del modelo base sobre el que se aplica.
- El artículo se publica en LessWrong y no consta revisión por pares en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/koayon/jpp-lenses
- Código del método: https://github.com/koayon/jpp_lens
- Script de inicio rápido: https://github.com/koayon/jpp_lens/blob/main/scripts/quickstart.py
- Artículo: https://www.lesswrong.com/posts/nc9dHfcB22JdMzGbr/j-lens-jacobian-filtering-enables-more-faithful-workspace
- Modelo base Qwen3.6-27B: https://huggingface.co/Qwen/Qwen3.6-27B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Gemma 4 31B: https://huggingface.co/google/gemma-4-31B
- Modelo base Olmo 3 1125 32B: https://huggingface.co/allenai/Olmo-3-1125-32B
- Modelo base Qwen3.5-122B-A10B: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Modelo base DeepSeek-V4-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
