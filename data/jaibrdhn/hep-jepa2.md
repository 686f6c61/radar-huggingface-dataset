# jaibrdhn/hep-jepa2

## Resumen

HEP-JEPA2 es una familia de codificadores (encoders) preentrenados y clasificadores (taggers) afinados para jets de partículas en física de colisionadores, publicada por Cyrin Neeraj, Jai Bardhan, Abhiram Tilak y Subhadip Mitra en el artículo *HEP-JEPA2: Dissecting Self-supervised Latent Prediction for Collider Physics*. El modelo aplica aprendizaje autosupervisado del tipo JEPA (Joint Embedding Predictive Architecture) sobre datos de simulación de colisiones generados con Pythia y Delphes, con el objetivo de aprender representaciones latentes de jets sin necesidad de etiquetas.

El repositorio de Hugging Face (jaibrdhn/hep-jepa2) distribuye los pesos en formato safetensors, con variantes de tamaño S, S-distilled, W y D, tanto para codificadores congelados con sus sondas lineales como para taggers afinados sobre el conjunto JetClass (con y sin información de masas de partículas). El paquete `hepjepa2` actúa como cargador, descargando los ficheros directamente desde el repositorio.

Es relevante porque propone un enfoque autosupervisado específico para física de altas energías que puede reducir la dependencia de etiquetas en tareas de etiquetado de jets, un problema central en los análisis de colisionadores. No obstante, el modelo está recién publicado (creado el 30 de diciembre de 2026), sin descargas ni likes registrados, y con documentación técnica limitada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint Embedding Predictive Architecture), red neuronal en PyTorch; detalles internos no disponibles |
| Parametros totales | no disponible (variantes S, S-distilled, W y D; cifras concretas no publicadas) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada basada en constituyentes de jets, no texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se mencionan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de física de partículas, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (un fichero por red, con metadatos de configuración y tipo) |

## Arquitectura y entrenamiento

HEP-JEPA2 se basa en el paradigma JEPA de aprendizaje autosupervisado, en el que el modelo predice representaciones latentes de partes enmascaradas o contexto futuro en lugar de reconstruir la entrada. Los pesos publicados se dividen en dos tipos de red: codificadores preentrenados (con sus sondas lineales) y taggers afinados para clasificación de jets sobre JetClass. Existen variantes con y sin información de masas de partículas, y una versión *S-distilled* que sugiere destilación de conocimiento desde un modelo mayor.

Todos los modelos fueron entrenados sobre el conjunto de datos JetClass, cuyos datos provienen de simulación con Pythia y Delphes. La model card no detalla el número de tokens/eventos de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicable en este dominio). Tampoco se especifican innovaciones técnicas concretas más allá del propio enfoque JEPA aplicado a jets, ni detalles de decodificación especulativa o atención lineal.

## Capacidades

- Aprendizaje de representaciones latentes de jets de partículas mediante autosupervisión.
- Clasificación (tagging) de jets sobre el conjunto JetClass, con versiones entrenadas con y sin masas de partículas.
- Sondas lineales para evaluar la calidad de las representaciones aprendidas.
- Predicción de características cinemáticas (variantes `-kin`).
- Extracción de características para tareas posteriores de física de colisionadores.
- No es un modelo de lenguaje: no genera texto, diálogo, código ni matemáticas, y no ofrece tool calling ni capacidades de agentes.
- No se reportan capacidades multilingües, visión ni audio.

## Casos de uso

- Tagging de jets en análisis de física de colisionadores: usar las variantes `-jetclass` o `-jetclass-mass` para clasificar jets simulados o reales en categorías de interés, aprovechando el preentrenamiento JEPA.
- Extracción de características para entrenamiento de clasificadores ligeros: emplear los codificadores congelados (`hepjepa2-D`, `hepjepa2-W`, etc.) y añadir sondas lineales o cabezales pequeños para nuevas tareas con menos datos etiquetados.
- Estudio de aprendizaje autosupervisado en física de altas energías: comparar representaciones de codificadores con y sin información de masas para analizar su impacto en la clasificación de jets.
- Predicción de propiedades cinemáticas: usar las variantes `-kin` para estimar variables cinemáticas de jets y elaborar análisis sustitutivos (surrogate models) en simulaciones.
- Benchmarking de métodos JEPA frente a enfoques supervisados: emplear los codificadores S, W y D (y la variante destilada S-distilled) para comparar escalado y eficiencia de representaciones.
- Integración en pipelines de análisis offline con PyTorch: cargar los pesos mediante el paquete `hepjepa2` y ejecutar el tagger dentro de flujos de reconstrucción y selección de eventos.
- Docencia y reproducción de resultados: reutilizar los pesos y el código del repositorio de GitHub para reproducir los experimentos del artículo en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. El repositorio completo ocupa 0,9 GB; cada variante individual es un fichero safetensors de menor tamaño, pero no se indican cifras por variante.
- GPU recomendadas: no disponible. Al ser redes pequeñas de física de partículas, es plausible que quepan en GPU de consumo, pero la model card no lo confirma.
- Opciones de despliegue: carga mediante el paquete `hepjepa2` (PyTorch) y ficheros safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| HEP-JEPA2 | JEPA autosupervisado | Jets de partículas (JetClass) | MIT | Hugging Face (0 descargas) |
| Otros taggers supervisados de JetClass | Supervisado | Jets de partículas | no disponible | no disponible |
| Pelikan/PELICAN (si se compara) | Supervisado sobre constituyentes | Jets de partículas | no disponible | no disponible |

No hay información suficiente en la documentación proporcionada para establecer una comparativa numérica fiable con modelos similares; los datos de parámetros, contexto y rendimiento de HEP-JEPA2 no están disponibles.

## Limitaciones y advertencias

- Modelo específico de física de partículas: no es un modelo de lenguaje ni sirve para tareas de texto, código o diálogo.
- Documentación técnica escasa en la model card: no se detallan arquitectura interna, número de parámetros ni hiperparámetros.
- Sin benchmarks publicados en la información disponible, por lo que no se puede evaluar su rendimiento frente a alternativas.
- Entrenado únicamente con datos simulados (Pythia y Delphes): puede existir brecha de dominio frente a datos reales de colisionadores.
- Repositorio recién creado (0 descargas, 0 likes): ecosistema de soporte y validación por la comunidad todavía inexistente.
- Licencia MIT: permite uso comercial, pero conviene revisar los términos del artículo y del código asociado.
- Riesgo de sobreajuste a las características del conjunto JetClass; las sondas lineales publicadas solo son válidas para las tareas originales.
- No se indica si los pesos están verificados más allá de los checksums SHA256SUMS del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/jaibrdhn/hep-jepa2
- Project page: https://hep-jepa.github.io/
- Código y loader: https://github.com/Jai2500/hep-jepa2
- Artículo (arXiv link pendiente en la model card): arXiv:26XX.XXXXX (no disponible el identificador definitivo)
