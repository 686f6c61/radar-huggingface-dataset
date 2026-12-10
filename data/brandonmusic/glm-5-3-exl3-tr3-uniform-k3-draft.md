# brandonmusic/GLM-5.3-EXL3-TR3-uniform-K3-draft

## Resumen

GLM-5.3-EXL3-TR3-uniform-K3-draft es una cuantización del modelo zai-org/GLM-5.3-BF16, publicada por el usuario brandonmusic bajo el identificador brandonmusic/GLM-5.3-EXL3-TR3-uniform-K3-draft. No se trata de un modelo entrenado desde cero, sino de una reconstrucción de los pesos del modelo base con los 57.600 expertos enrutados (capas 3 a 77, 256 expertos por capa, matrices gate/up/down) reemplazados por reconstrucciones uniformes de 3 bits (uniform-K3, aproximadamente 3,0 bits por peso en la parte enrutada) mediante el códec EXL3/TR3. La cabeza de salida y el resto de componentes no enrutados se mantienen en BF16 (head_bits: 16).

El interés de esta publicación no reside en capacidades nuevas, sino en la metodología de medición de fidelidad de la cuantización: el autor reporta dos mediciones de divergencia KL frente a la referencia BF16, sobre conjuntos de ventanas disjuntos, y reconcilia sus cifras con las de otra cuantización comparable (davidsyoung/GLM-5.3-EXL3-TR3-3.25bpw) evaluando sobre exactamente las mismas ventanas publicadas. El modelo se etiqueta explícitamente como DRAFT.

La relevancia es por tanto para investigadores en compresión de modelos que necesiten evaluar el impacto de una asignación plana de 3 bits frente a asignaciones mixtas o por niveles, con evidencia reproducible (scripts de captura de logits, comparación en float64 y cálculo de cuantiles incluidos en el repositorio). El tamaño del repositorio, 457,1 GB, y sus 13 descargas indican un uso experimental más que de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); cuantizacion de expertos enrutados EXL3/TR3 uniform-K3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion usa ventanas de 2048 tokens) |
| Tipos de cuantizacion | Uniform-K3 (~3,0 bpw) en las 57.600 matrices de expertos enrutados (capas 3-77 x 256 expertos x gate/up/down); cabezas y resto en BF16 (head_bits: 16) |
| Idiomas soportados | no disponible |
| Licencia | shapleymcg-license-1.0 (licencia propia, enlazada en el repositorio del autor) |
| Formato de pesos | safetensors (repositorio de 457,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos: la model card detalla que las capas 3 a 77 contienen 256 expertos cada una, con matrices gate, up y down, sumando 57.600 matrices de expertos enrutados. La cuantizacion sustituye in situ cada una de esas matrices por su reconstruccion uniform-K3 autenticada; cada decodificacion pasa una comprobacion de cierre SHA-256 (codec-fp16 mas bf16 almacenado) antes de la instalacion. El vocabulario del modelo base es de 154.880 tokens.

No hay entrenamiento ni ajuste por preferencias en esta publicacion: es una cuantizacion post-entrenamiento del checkpoint zai-org/GLM-5.3-BF16 (revision 304b8051cfb2b260b61ce0cbe330e02a98e73639). La innovacion tecnica destacable es el protocolo de evaluacion de fidelidad: reenvio forzado por profesor (teacher-forced) sobre ventanas completas de 2048 tokens, ejecucion en bfloat16 con sdpa y paralelismo de tensor TP8, sin cuantizacion de KV y sin muestreo; los logits se almacenan en float32 sobre el vocabulario completo y la puntuacion KL se calcula en float64 con log-softmax sobre todo el vocabulario almacenado. Se incluye una canaria de cargador que exige KL exactamente 0,0 al puntuar cada ventana del profesor contra si misma, superada en las cuatro ventanas antes de puntuar al estudiante.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base GLM-5.3-BF16, aunque la model card no las enumera.
- Codigo y matematicas: no documentadas en la informacion disponible; dependen del modelo base.
- Vision, audio u otras modalidades: no disponible.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking o etiquetas think: no disponible.
- Capacidad especifica de esta publicacion: servir como artefacto de evaluacion de fidelidad de cuantizacion, con scripts reproducibles para captura de logits, comparacion KL en float64 y calculo de cuantiles y acuerdos top-k.

## Casos de uso

- Investigacion en cuantizacion de MoE: comparar una asignacion plana de 3 bits (este repositorio) con asignaciones mixtas o por niveles (por ejemplo, 3,42 bpw efectivos) sobre exactamente las mismas ventanas de evaluacion, aislando el efecto de la asignacion de bits del efecto de la composicion del conjunto de ventanas.
- Auditoria de fidelidad de distribucion: reproducir las mediciones de KL con los scripts de evidence/ (kld_student_capture.py, kld_compare.py, kld_axes.py) para verificar de forma independiente las cifras declaradas por el autor, que aparecen como no verificadas en el model-index.
- Seleccion de checkpoint para despliegue con memoria restringida: usar la variante de 3,0 bpw enrutados como candidata cuando el presupuesto de VRAM no permita BF16, aceptando el coste de fidelidad documentado (KL media de 0,0375 en el panel publicado y 0,0979 en el panel sellado).
- Analisis de colas de error: estudiar la firma de la cuantizacion plana, con mediana de KL de 0,0071 frente a media de 0,0979 y maximo de 8,256, para identificar que tipos de texto (ventanas enciclopedicas, con KL de 0,21 a 0,25) degradan mas la distribucion.
- Docencia y divulgacion tecnica: ilustrar con un caso real y reproducible por que dos cifras de KL no son comparables si se miden sobre conjuntos de ventanas sin solapamiento de SHA de tokens.
- Base para destilacion o decodificacion especulativa: por su naturaleza de draft y su licencia propia, puede servir como punto de partida experimental, siempre que la licencia shapleymcg-license-1.0 lo permita tras su revision.
- Evaluacion de infraestructura: probar cargas de 457,1 GB y reenvios TP8 en bfloat16 con sdpa para validar pipelines de inferencia a gran escala.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados). La metrica es divergencia KL media token a token entre referencia y candidato, en nats, menor es mejor, estimada en float64 sobre el vocabulario completo.

| Medicion | Conjunto de evaluacion | KL media | Otras metricas |
|---|---|---|---|
| Medicion 1 | Panel sellado propio (bf16-nonfinal), 16 ventanas, 32.752 posiciones puntuadas | 0,097893 | Top-1 agreement 91,79 %; mediana 0,007149; p90 0,186; p95 0,501; p99 1,752; maximo 8,256; solapamiento top-8 84,28 % |
| Medicion 2 | Ventanas de confirmacion publicadas panel-v1 (reference-full-panel), 4 ventanas, 8.188 posiciones puntuadas | 0,037544 | no disponible en el model-index |

Desglose por ventana de la medicion 2, frente a davidsyoung/GLM-5.3-EXL3-TR3-3.25bpw (3,42 bpw efectivos, servido con cache KV en fp8):

| Ventana | Este quant (replay bf16 limpio) | davidsyoung 3,42 bpw |
|---|---|---|
| confirmation-0000 | 0,02234 | 0,0148 |
| confirmation-0001 | 0,08992 | 0,0542 |
| confirmation-0002 | 0,02010 | 0,0135 |
| confirmation-0003 | 0,01782 | 0,0134 |
| Media | 0,03754 | 0,0240 |

El autor senala que la comparacion no es estrictamente simetrica: sus cifras se midieron a traves de un runtime de servicio con cache KV en fp8, mientras que las de este repositorio son un replay teacher-forced en bf16 sin cuantizacion de KV. La relacion sobre texto identico es de aproximadamente 1,56x a favor de la asignacion mixta de 3,42 bpw.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 457,1 GB, por lo que la carga completa en BF16 parcial mas expertos a 3 bits excede con holgura una GPU de consumo.
- GPU recomendadas: no disponibles en la informacion proporcionada; la evaluacion del autor se ejecuto con Transformers en TP8 y bfloat16, lo que implica un despliegue multi-GPU de gama profesional.
- Cabe en GPU de consumo: no disponible; por el tamano del repositorio, no es viable en una unica GPU de consumo sin tecnicas adicionales no documentadas.
- Opciones de despliegue: Transformers con paralelismo de tensor (TP8) es el unico runtime documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato EXL3/TR3 requiere el codec especifico del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad (KL media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-EXL3-TR3-uniform-K3-draft (este) | no disponible (MoE, 57.600 matrices de expertos) | no disponible | 0,0979 en panel sellado; 0,0375 en panel publicado | shapleymcg-license-1.0 | Hugging Face, 13 descargas |
| davidsyoung/GLM-5.3-EXL3-TR3-3.25bpw | mismo modelo base | no disponible | 0,0240 en su propio panel publicado | no disponible | Hugging Face |
| zai-org/GLM-5.3-BF16 (referencia) | no disponible | no disponible | 0,0 (referencia) | no disponible | Hugging Face |

La comparacion relevante es de regimen de cuantizacion: 3,0 bpw planos frente a 3,42 bpw mixtos sobre el mismo modelo base. La diferencia de KL en ventanas identicas es de aproximadamente 1,56x, atribuible por el autor a los 0,42 bpw adicionales y a la asignacion por niveles ausente en esta variante.

## Limitaciones y advertencias

- Estado DRAFT explicito: el autor etiqueta la publicacion como borrador, por lo que no debe tratarse como un artefacto estable de produccion.
- Fidelidad limitada en la cola: aunque la mediana de KL es baja (0,0071), la media (0,0979) y el maximo (8,256) revelan un subconjunto de expertos gravemente degradados; las ventanas enciclopedicas alcanzan KL de 0,21 a 0,25.
- Metricas no verificadas: el model-index marca los resultados como verified: false y la medicion procede del propio autor (measured_by: first-party).
- Comparaciones no directamente equivalentes: las cifras frente a otras cuantizaciones pueden incluir error de cache KV en fp8 en el otro lado; el autor lo advierte y aporta el desglose por ventana para mitigarlo.
- Alcance de la medicion restringido: la fidelidad se mide solo sobre expertos enrutados (scope: routed_experts_only), con cabezas en 16 bits; no cubre el comportamiento completo del modelo en generacion libre.
- Idiomas, contexto y capacidades del modelo base no documentados en esta ficha; cualquier uso multilingue o de contexto largo debe validarse contra la documentacion de zai-org/GLM-5.3-BF16.
- Licencia propia shapleymcg-license-1.0: es una licencia "other" no estandar; es imprescindible revisar sus terminos antes de cualquier uso comercial, ya que las restricciones no se detallan en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser una cuantizacion, hereda los del modelo base y anade la degradacion de distribucion medida.
- Requisitos de infraestructura elevados: 457,1 GB de repositorio y necesidad de TP8 en la evaluacion, lo que limita su uso a entornos con multiples GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brandonmusic/GLM-5.3-EXL3-TR3-uniform-K3-draft
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-BF16
- Dataset de logits de referencia: https://huggingface.co/datasets/brandonmusic/GLM-5.3-BF16-full-logits
- Licencia shapleymcg-license-1.0: https://github.com/brandonmmusic-max/shapleymcg/blob/main/LICENSE
- Especificacion de anotacion de fidelidad: https://github.com/malaiwah/glm53-flash-fidelity-suite/blob/main/docs/CARD-ANNOTATION-SPEC.md
- Cuantizacion comparable (davidsyoung, 3,42 bpw): https://huggingface.co/davidsyoung/GLM-5.3-EXL3-TR3-3.25bpw
