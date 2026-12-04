# DuoNeural/RMSN-42M-Omega12-mw72-Z3Bracket-Topology102

## Resumen

RMSN-42M-Omega12-mw72-Z3Bracket-Topology102 es un modelo de lenguaje de 42,1 millones de parametros desarrollado por DuoNeural Research, un equipo que publica bajo el paraguas de su "Topological Phase Map", un estudio sistematico de variantes de su arquitectura propietaria RMSN (Resonant Metriplectic Sheaf Network). El modelo se presenta como una entrada mas de ese barrido topologico, en concreto la numero 102, caracterizada por una configuracion de "Z_3 Transition Bracket" con Ω (Arnold Tongue) igual a 1/2 y un ancho de ranura M_w de 72.

La propuesta se aleja de las arquitecturas transformer convencionales y se enmarca en un lenguaje de investigacion fisico-matematico (solitones, haces, variedades metriplecticas, ley de Hamming TS) que no viene acompanado de una descripcion funcional estandar ni de resultados de evaluacion reconocibles. El unico dato de rendimiento reportado es una perplejidad de validacion de 114,56 y un exponente de Lyapunov de -0,0019, etiquetado por el autor como "True Silent".

Por su tamano y su naturaleza experimental, el modelo no esta pensado para uso en produccion ni para tareas de generacion de texto convencionales: se trata de un artefacto de investigacion publicado con licencia Apache 2.0, sin pipeline declarado, sin idiomas especificados y sin descargas ni interacciones en el momento de redactar esta ficha. Su relevancia es, por tanto, exclusivamente academica o exploratoria dentro de la linea de trabajo del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network) |
| Parametros totales | 42,1 M |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos como checkpoint PyTorch `.pt`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`rmsn_best.pt`, pesos en `ckpt['model']`) |

Parametros estructurales adicionales declarados en la model card:

| Parametro | Valor |
|---|---|
| Dimension (D) | 432 |
| Profundidad (L) | 12 |
| Ancho de ranura (M_w) | 72 |
| Ω (Arnold Tongue) | 1/2 |
| M_eff (haces de fibra) | 2 |
| Capas soliton | [L2, L3, L5] |
| Topologia | #102, Direct TS (no cascade), Z_3 Transition Bracket |
| val_ppl | 114,56 |
| val_lyap | -0,0019 ("True Silent") |

## Arquitectura y entrenamiento

La arquitectura RMSN se describe en la model card como una red de haces metriplecticos resonantes, con un vocabulario tecnico que remite a sistemas dinamicos y topologia algebraica (solitones, haces de fibra, cosets Z_3, condicion de resonancia de Arnold Tongue). El modelo concreto tiene D=432, L=12 y M_w=72, con capas soliton en las posiciones L2, L3 y L5, que segun el autor "bracketean" L/3=4 en lugar de aislar el coset Z_3. Se declara M_eff=2 haces de fibra.

No se proporciona informacion sobre el corpus de entrenamiento: no hay numero de tokens, composicion del dataset, ni mencion a tecnicas de alineacion como RLHF, DPO o SFT. Tampoco se documenta el objetivo de entrenamiento ni el tokenizador. La unica innovacion tecnica descrita es la propia clasificacion topologica ("Z_3 Transition Bracket") y la observacion de una emergencia gradual de D_min a lo largo de la serie (D=288, 360, 432, 504, 576), con una tendencia de perplejidad reportada de 124 → 126 → 115 → 93 → 93. Estos datos deben interpretarse como afirmaciones del autor, no como resultados replicados de forma independiente.

## Capacidades

- Generacion de texto: no se documenta explicitamente; el modelo se etiqueta como `language-model`, pero la model card no describe tareas de generacion, razonamiento, codigo ni matematicas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declara ningun idioma).
- Capacidades especiales declaradas: comportamiento "True Silent" (val_lyap=-0,0019), topologia Z_3 Transition Bracket y pertenencia al barrido Topological Phase Map del autor. No se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Investigacion en arquitecturas alternativas: el modelo puede servir como punto de datos en estudios comparativos sobre redes no transformer, siempre que se trate como artefacto experimental y no como sistema listo para uso.
- Reproduccion de resultados del autor: dado que la model card publica val_ppl y val_lyap concretos, un investigador puede intentar reproducir esas metricas cargando el checkpoint y evaluando sobre el mismo conjunto (no especificado).
- Analisis de dinamica de entrenamiento: el exponente de Lyapunov reportado (-0,0019) permite estudiar la estabilidad del proceso de optimizacion en esta configuracion topologica concreta.
- Estudio de la serie D_min: al existir variantes con D=288, 360, 432, 504 y 576, el modelo es util para analizar la emergencia gradual de la dimension minima descrita por el autor.
- Docencia y divulgacion: como ejemplo de nomenclatura y metodologia de investigacion heterodoxa en redes neuronales, util en seminarios sobre critica de arquitecturas.
- Pruebas de infraestructura de carga de checkpoints PyTorch: el formato `.pt` con pesos en `ckpt['model']` permite validar pipelines de carga y serializacion, aunque no se recomienda para cargas de trabajo reales.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| val_ppl | 114,56 | Perplejidad de validacion declarada por el autor |
| val_lyap | -0,0019 | Exponente de Lyapunov, etiquetado "True Silent" |
| Tendencia PPL en la serie | 124 → 126 → 115 → 93 → 93 | Para D=288, 360, 432, 504, 576 respectivamente |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos numericos son los reportados por el propio autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: con 42,1 M de parametros, en FP32 el checkpoint ocupa aproximadamente 168 MB; en FP16 unos 84 MB; en cuantizacion de 8 bits unos 42 MB. El repositorio ocupa 0,5 GB, lo que sugiere pesos en FP32 mas posibles artefactos adicionales.
- GPU recomendadas: cualquier GPU consumer moderna es sobradamente suficiente; una RTX 3060, RTX 4060 o incluso una GTX 1650 pueden alojar el modelo. Tambien es viable en CPU.
- Cabe en GPU consumer: si, con amplio margen, en practicamente cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: la model card solo documenta carga via `torch.load`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al no ser un transformer estandar, es probable que estas herramientas no lo soporten sin adaptacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La arquitectura RMSN no es directamente comparable con transformers de tamano similar (por ejemplo, GPT-2 small de 124 M o TinyLlama de 1,1 B) porque no comparte familia arquitectonica, no publica benchmarks estandar y no declara contexto ni idiomas. Cualquier comparacion cuantitativa seria especulativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks estandar: no hay datos de MMLU, HumanEval, GSM8K ni de ninguna tarea reconocible, por lo que no es posible evaluar su calidad funcional.
- Model card no convencional: la descripcion usa terminologia fisico-matematica no estandar y no documenta tokenizador, corpus, objetivo de entrenamiento ni proceso de alineacion.
- Riesgo de alucinacion: no evaluado; sin datos de entrenamiento ni de evaluacion, el riesgo es desconocido pero no puede descartarse.
- Idiomas: no se declara ningun idioma soportado, lo que impide garantizar un comportamiento correcto en castellano o en cualquier otra lengua.
- Contexto: no se especifica longitud de contexto, lo que impide planificar su uso en conversaciones multi-turno o documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero al no existir evaluacion funcional, su uso en produccion no esta justificado tecnicamente.
- Trazabilidad: cero descargas y cero likes en el momento de la ficha; no hay evidencia de uso o validacion por parte de la comunidad.
- Formato de pesos: el checkpoint `.pt` requiere `torch.load`, lo que implica riesgos de seguridad si el fichero no proviene de una fuente de confianza (posible ejecucion de codigo al deserializar).
- Naturaleza experimental: debe tratarse como artefacto de investigacion, no como modelo listo para despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-42M-Omega12-mw72-Z3Bracket-Topology102
- Repositorio del autor en Hugging Face: https://huggingface.co/DuoNeural
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
