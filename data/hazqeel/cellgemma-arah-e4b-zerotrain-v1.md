# Hazqeel/CellGemma-Arah-E4B-ZeroTrain-v1

## Resumen

CellGemma-Arah-E4B-ZeroTrain-v1 es un adaptador de extraccion de caracteristicas para el modelo biologico google/cellgemma-e4b, publicado por el autor independiente Hazqeel. No es un modelo generativo al uso: se trata de un conjunto de cabezas de lectura (readout heads) resueltas en forma cerrada sobre el backbone congelado de CellGemma, orientadas a la prediccion de transcriptomica de perturbaciones en celulas individuales. La propuesta central es sustituir la decodificacion autorregresiva por una pasada unica de inferencia analitica, sin entrenamiento por descenso de gradiente.

El modelo combina 29 expertos de promediado bayesiano de modelos (BMA) con kernels RKHS (linear, rbf, laplace) que integran vistas de grafo de prompt propias de CellGemma y flujos neuronales intermedios no colapsados. Los pesos se resuelven en precision float64, mientras que el backbone permanece congelado en bfloat16. El autor reporta certificados Lean 4 para verificar desigualdades matematicas y estadisticas bajo supuestos declarados, no resultados empiricos.

Es relevante porque aborda un problema concreto de la biologia computacional: la prediccion de respuestas transcripcionales a perturbaciones geneticas (virtual cell) con latencias muy inferiores a la decodificacion autoregresiva. El repositorio es pequeno en descargas (30) y carece de validacion independiente, por lo que debe tratarse como una propuesta tecnica a evaluar, no como un estandar consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabezas BMA RKHS de forma cerrada sobre backbone congelado (CellGemma E4B) |
| Parametros totales | 1.174.984 en model.safetensors (F32); 244.614.473 en cellgemma_arah_fp64_heads.safetensors (F64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el backbone base CellGemma E4B define el contexto; no se especifica) |
| Tipos de cuantizacion | Pesos F32 (wrapper) y F64 (cabezas); no se documentan GGUF ni cuantizaciones de 4/8 bits |
| Idiomas soportados | No disponible (modelo orientado a datos biologicos, no a lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (0 archivos pickle) |

## Arquitectura y entrenamiento

El modelo envuelve el backbone google/cellgemma-e4b, que permanece completamente congelado en bfloat16. Sobre el se montan tres cabezas resueltas en forma cerrada en float64: un modo bypass (flagship) con 29 expertos de BMA RKHS que unen vistas de grafo de prompt (cooc_tfidf, kg1, kg2, PPR de 4 saltos) y flujos neuronales de las capas L17, L23, L29 y L35, con residualizacion contrastiva por gen y shrinkage de James-Stein; un modo pure_neural sin matriz de conocimiento explicito; y un modo early_exit_l23 que corta en la capa 23 de 42.

No hay entrenamiento por SGD ni retropropagacion: todos los pesos de las cabezas se resuelven analiticamente (cero pasos de gradiente). El autor documenta tres patologias del decoding autoregresivo nativo que motivan el diseno: truncamiento por ventana deslizante de 512 en 35 de 42 capas, colapso de representacion en la capa 41 (caida del 45,2% en R^2 y del Participation Ratio en 50,2x) y alucinacion autorregresiva en perturbaciones debiles (ICC = 0,9653). Incluye 35 certificados Lean 4 que verifican desigualdades matematicas bajo supuestos declarados, no resultados de benchmark.

## Capacidades

- Extraccion de caracteristicas transcriptomicas para prediccion de perturbaciones en celulas individuales (virtual cell).
- Prediccion de respuesta a perturbaciones geneticas con una unica pasada de inferencia (sin generacion autoregresiva).
- Modo bypass con integracion de conocimiento biologico explicito (STRING PPI, grafos de co-ocurrencia, PPR de 4 saltos).
- Modo pure_neural sin conocimiento explicito, que el autor situa como segunda opcion en su ranking interno.
- Modo early_exit_l23 con carving de capas KV-shared (reduccion de 15,46 a 4,96 GB en BF16).
- Inferencia standalone sin dependencias de arah ni cellgemma_arah (subproceso verificado).
- Soporte de carga via transformers.AutoModel con trust_remote_code.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso general; no es un modelo de lenguaje conversacional.

## Casos de uso

- Prediccion de expresion genica tras knockouts: el modelo estima el perfil transcriptomico de una celula perturbada a partir de un prompt de perturbacion y contexto de linea celular, adecuado por su pasada unica de inferencia.
- Priorizacion de dianas terapeuticas: dado un conjunto de perturbaciones candidatas, el modo bypass integra conocimiento de PPI para ordenar respuestas plausibles antes de validacion experimental.
- Analisis de lineas celulares en cribado: con soporte para K562, HepG2, RPE1 y Jurkat, permite comparar respuestas entre lineas en estudios de farmacogenomica.
- Extraccion de embeddings para downstream: la salida de feature-extraction puede alimentar clasificadores o modelos de regresion aguas abajo sin reentrenar el backbone.
- Aceleracion de pipelines de biologia computacional: la latencia reportada (~0,76 s/perturbacion en RTX 3090) frente a 15,56 s/perturbacion en decoding batcheado hace viable el barrido de miles de perturbaciones.
- Analisis exploratorio de perturbaciones debiles: el diseno evita la alucinacion autoregresiva en perturbaciones con menos de 200 DEGs, util en estudios de efectos sutiles.
- Despliegue en hardware limitado: el modo early_exit_l23 reduce el consumo a ~4,96 GB en BF16, permitiendo ejecucion en GPU de consumo.

## Benchmarks y rendimiento

El autor reporta resultados en su propia particion gene-disjoint de 5.330 perturbaciones en cuatro lineas celulares (K562, HepG2, RPE1, Jurkat), con 1.067 en holdout. Se presentan como datos de la model card, sin validacion independiente.

| Metrica reportada | Valor |
|---|---|
| Victorias puntuales vs ahlmann_eltze_kg_linear | 36/36 (33/36 con p_holm < 0,05; 0 perdidas) |
| Victorias zero-shot doble-ciego | 27/27 (p_holm <= 0,042) |
| Composite score Demotic (24 ejes) | 1,0000 (IC 95% [1, 1]); pure_neural 0,7417 (#2) |
| Latencia por perturbacion (RTX 3090) | ~0,76 s vs 15,56 s batcheado a 2.048 tokens vs 296,4 s sin batch a 8.192 tokens |
| Aceleracion vs decoding autoregresivo | 20,4x a 388x |
| R^2 LOO en capa 23 | 0,2049 (pico); capa 41: 0,1123 |
| ICC multi-seed (T=0,7) | 0,9653 (worth_sampling = False) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y no serian aplicables a este dominio.

## Requisitos de hardware

- VRAM estimada: las cabezas F64 (1,96 GB) se cargan en CPU de forma lazy para no consumir VRAM de GPU; el wrapper F32 ocupa ~4,70 MB.
- Backbone CellGemma E4B: no se especifica su huella exacta; el modo early_exit_l23 reporta 4,96 GB en BF16 frente a 15,46 GB del modelo completo.
- GPU recomendadas: RTX 3090 verificada por el autor; se espera compatibilidad con A100, H100 y RTX 4090 para el backbone completo.
- Cabe en GPU de consumo en modo early_exit_l23 (~4,96 GB BF16); el modo completo requiere ~15,46 GB BF16.
- Opciones de despliegue: transformers con trust_remote_code; no se documentan vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo autoregresivo).
- Latencia reportada: ~0,76 s/perturbacion en RTX 3090 en pasada unica; throughput no documentado de forma agregada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellGemma-Arah-E4B-ZeroTrain-v1 | 1,17M (wrapper) + 244,6M (cabezas F64) | No disponible | Cabezas BMA RKHS de forma cerrada sobre CellGemma | Apache 2.0 | Hugging Face (30 descargas) |
| google/cellgemma-e4b (base) | No disponible en la informacion | No disponible | Transformer biologico generativo | No disponible en la informacion | Hugging Face |
| ahlmann_eltze_kg_linear | No disponible | No disponible | Baseline lineal con knowledge graph | No disponible | Referenciado en la model card |

No se dispone de datos suficientes para comparar parametros y contexto de las alternativas; la comparativa se limita al enfoque y a los resultados internos reportados por el autor.

## Limitaciones y advertencias

- Validacion independiente inexistente: todos los benchmarks provienen del propio autor y de su plataforma demotic; no hay replicacion externa.
- Los certificados Lean 4 verifican desigualdades bajo supuestos declarados, no la validez empirica ni la ausencia de solapamiento con el pretraining del backbone.
- Riesgo de sobreajuste al particionado: la particion gene-disjoint y las metricas son disenadas por el autor; el rendimiento en datos externos no esta contrastado.
- Sesgos biologicos: entrenado sobre lineas celulares humanas concretas (K562, HepG2, RPE1, Jurkat); la generalizacion a otros tejidos, especies o condiciones no esta documentada.
- El backbone CellGemma E4B puede contener solapamiento con los datos de evaluacion; el autor no lo descarta explicitamente.
- No es un modelo de lenguaje: no debe usarse para generacion de texto, codigo, tool calling ni tareas conversacionales.
- Requiere trust_remote_code, lo que implica ejecutar codigo del autor; auditar antes de usar en produccion.
- Precision float64 en las cabezas: cualquier casteo a float32 o bfloat16 puede degradar resultados silenciosamente.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la validez biologica de las predicciones recae en el usuario.
- Repositorio con 30 descargas y 0 likes: madurez y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Hazqeel/CellGemma-Arah-E4B-ZeroTrain-v1
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Framework arah: https://github.com/Hazqeel09/arah
- Plataforma demotic: no disponible como enlace publico en la informacion proporcionada
