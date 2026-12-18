# LITVA2006/Weight

## Resumen

Weight es un generador de pesos neuronales desarrollado por el usuario LITVA2006. No es un modelo de lenguaje al uso: recibe como entrada la descripcion de una arquitectura (un "graph ID") o ruido aleatorio y produce como salida un checkpoint completo de una red neuronal pequena, denominada Nano, sin cargar ningun checkpoint profesor durante la generacion. El checkpoint principal, WeightStable (Global2, semilla 91823), tiene 22,21 millones de parametros y genera todos los tensores de una Nano de aproximadamente 4,7 a 5,1 millones de parametros.

El proyecto se enmarca en la investigacion sobre hiperredes y generacion de pesos para inicializacion de redes neuronales. Su relevancia actual es experimental: demuestra que un generador entrenado puede reproducir bit a bit los tensores de una red generada y reducir pasos de entrenamiento en un experimento de warm-start (80 frente a 150 pasos medianos hasta la misma perdida en nueve ejecuciones emparejadas). No es un modelo listo para produccion ni un reemplazo de modelos de lenguaje; requiere un runtime de investigacion propio y no dispone de auto-loader de Transformers ni de interfaz de chat alojada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiperred (hypernetwork) de generacion de pesos con condicionamiento por arquitectura; produce checkpoints de tipo transformer pequeno (Nano) |
| Parametros totales | 22.211.522 (WeightStable / Global2); 9,75 M en Weight10M-Direct; 5,06 M en Nano v81 generada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan formatos cuantizados) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

Weight es una hiperred que mapea una especificacion de arquitectura (graph ID) o una muestra de ruido a todos los tensores de una red objetivo. La rama Global2 se entreno con el dataset TinyStories y genera redes Nano de entre 4,7 y 5,1 millones de parametros; el graph ID selecciona la arquitectura concreta. La rama Direct (Weight10M-Direct) muestrea ruido y produce un checkpoint completo de forma Pythia de 30,49 millones de parametros; se entreno con seis checkpoints de pesos de Pythia-31M, aunque en tiempo de generacion no parte de ningun checkpoint de Pythia. Ninguno de los generadores es un fine-tune ni una mezcla de Pythia.

No se documenta el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO. Como innovacion tecnica destacable, el generador reproduce bit a bit los tensores de Nano v81 a partir del graph 4 en la configuracion CUDA de referencia, y en un experimento separado de warm-start la inicializacion generada alcanza la perdida objetivo en 80 pasos medianos frente a 150 con pesos medios, sin contar el coste de entrenar Weight.

## Capacidades

- Generacion de pesos completos de redes neuronales a partir de un graph ID o de ruido aleatorio.
- Condicionamiento por arquitectura: el graph ID determina la arquitectura de la red generada.
- Reproduccion determinista: regeneracion bit a bit de los tensores de una Nano concreta.
- Inferencia de la Nano generada para prediccion de siguiente byte (next-byte prediction).
- Ejecucion local sin checkpoint profesor en el momento de la generacion.
- Ramas diferenciadas: Global2 (generacion condicionada por grafo, en CUDA) y Direct (generacion desde ruido, tambien en CPU).
- No dispone de tool calling, soporte de agentes, modo de razonamiento, vision ni audio.

## Casos de uso

- Investigacion en inicializacion de redes: usar Weight para generar pesos iniciales de una Nano y comparar la convergencia frente a inicializaciones aleatorias o de pesos medios en experimentos controlados.
- Warm-start de entrenamiento: emplear la inicializacion generada para reducir el numero de pasos hasta una perdida objetivo, como en el experimento documentado (80 frente a 150 pasos medianos).
- Reproducibilidad de experimentos: regenerar bit a bit los tensores de Nano v81 desde el graph 4 para validar pipelines de entrenamiento o de evaluacion.
- Estudio de hiperredes: analizar como una red de 22,21 M de parametros mapea especificaciones de arquitectura a checkpoints completos de 4,7 a 5,1 M de parametros.
- Generacion de redes desde ruido: usar la rama Direct para producir checkpoints de forma Pythia de 30,49 M de parametros y estudiar la calidad de redes generadas sin datos de entrada.
- Evaluacion de modelos generados: ejecutar la Nano resultante con `weight_forge_infer.py` para medir bits por byte en corpus como TinyStories o WikiText-2.
- Docencia y prototipado: ilustrar el concepto de generacion de pesos con checkpoints pequenos (20 a 89 MB) que caben en cualquier GPU consumer.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Evaluacion | Dataset | Metrica | WeightStable / Global2 | Referencia |
|---|---|---|---|---|
| Generated Nano next-byte prediction | TinyStories held-out probe (64 ventanas, 4 arquitecturas nuevas) | bits per byte (menor es mejor) | 1,614456 | 1,530 (entrenamiento ordinario) |
| Generated Nano next-byte prediction | WikiText-2 raw test probe (64 ventanas, 4 arquitecturas nuevas) | bits per byte (menor es mejor) | 4,609564 | 4,905 (entrenamiento ordinario) |
| Direct prototype vs profesor | 40 sondas de texto fijas | cross-entropy de siguiente token | 8,318 | 3,296 (Pythia de referencia) |

Notas del autor: la direccion de la diferencia depende del corpus y estas cifras son sondas acotadas, no puntuaciones de leaderboard. En el experimento de warm-start, la inicializacion de Weight alcanzo la perdida objetivo en 80 pasos medianos frente a 150 con pesos medios, sobre nueve ejecuciones emparejadas y excluyendo el coste de entrenar Weight.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint principal ocupa 89 MB (22,21 M de parametros) y la Nano generada 20 MB (5,06 M de parametros), por lo que el uso de memoria es muy reducido.
- GPU recomendadas: la generacion con Global2 y el muestreo de Nano requieren CUDA; la rama Direct (Pythia-shaped) tambien funciona en CPU. No se especifican modelos de GPU concretos.
- Cabe en cualquier GPU consumer con soporte CUDA, dado el tamano de los checkpoints (20 a 89 MB).
- Opciones de despliegue: runtime de investigacion propio incluido en el repositorio (`forge/generate.py`, `forge/weight_forge_infer.py`, `pythia31-direct/weight10m_direct.py`); no hay soporte de vLLM, llama.cpp, Ollama, TGI ni auto-loader de Transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de generacion de pesos con la que construir una comparativa fiable. El propio autor menciona Pythia-31M como referencia de la rama Direct, pero Weight no es un modelo de lenguaje comparable: es un generador de checkpoints. Por tanto, la comparativa con alternativas de la misma categoria se considera no disponible.

## Limitaciones y advertencias

- Soporta un conjunto acotado de grafos de arquitectura; no genera redes arbitrarias.
- No es un modelo de lenguaje: no tiene interfaz de chat, ni auto-loader de Transformers, ni pipeline estandar del Hub.
- La rama Direct queda lejos de su profesor (8,318 frente a 3,296 de cross-entropy) y es un experimento, no un reemplazo de Pythia.
- Los resultados de bits por byte son sondas acotadas de 64 ventanas y no puntuaciones de leaderboard; la direccion de la mejora varia segun el corpus.
- El experimento de warm-start excluye el coste de entrenar Weight.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idioma limitado al ingles segun la model card.
- Sesgos conocidos y riesgo de alucinacion: no disponibles (no es un modelo generativo de texto).
- Requiere el runtime de investigacion incluido en el repositorio; no hay garantia de compatibilidad con herramientas estandar de despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LITVA2006/Weight
- Checkpoint principal (WeightStable): https://huggingface.co/LITVA2006/Weight/resolve/main/model.safetensors
- Global2, segunda semilla: https://huggingface.co/LITVA2006/Weight/resolve/main/forge/global2_73291.safetensors
- Weight10M-Direct: https://huggingface.co/LITVA2006/Weight/resolve/main/pythia31-direct/weight10m_direct.safetensors
- Nano v81: https://huggingface.co/LITVA2006/Weight/resolve/main/forge/nano-v81.safetensors
- Notas del experimento WeightForge Blocks: https://huggingface.co/LITVA2006/Weight/blob/main/evaluation/forge-blocks.md
- Notas de reproducibilidad: https://huggingface.co/LITVA2006/Weight/blob/main/docs/REPRODUCIBILITY.md
- Articulo (PDF): https://huggingface.co/LITVA2006/Weight/blob/main/paper/Weight_Article_Expanded.pdf
- README en ruso: https://huggingface.co/LITVA2006/Weight/blob/main/README.ru.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Pythia-31M (referencia): https://huggingface.co/EleutherAI/pythia-31m-seed1
