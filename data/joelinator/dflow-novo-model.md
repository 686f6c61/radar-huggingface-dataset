# joelinator/dflow-novo-model

## Resumen
DFlowNovo es un modelo de secuenciación de novo de péptidos a partir de espectros de masas MS/MS, desarrollado por Joël Gédéon Asa (usuario `joelinator`). A diferencia de los enfoques autoregresivos habituales en la tarea, combina un backbone de flow matching discreto con procesos de Markov en tiempo continuo (CTMC) de 59,50 M de parámetros con un esquema de guiado por masa (`Flow-PMC`, 5 pasos de desenmascarado + `KnapsackDP` secuencial y un decodificador Top-4 Viterbi Knapsack en CUDA). El sistema completo suma 75,6 M de parámetros activos tras incorporar un verificador espectral simétrico forward–inverse (14,36 M) y un reranker contrastivo Set Transformer + GBDT (1,78 M).

Lo relevante es la eficiencia en pocos pasos: con tan solo 5 pasos de flujo alcanza 68,08 % de precisión exacta de péptido (convención `I=L`) y 82,04 % de F1 bidireccional de aminoácidos sobre los 111 029 espectros de *S. cerevisiae* del benchmark de nueve especies, a 185,2 espectros/s sobre una H100. El modelo se entrenó desde cero con 28,5 M de espectros MS/MS humanos de MassIVE-KB sin exposición a las especies del benchmark, lo que refuerza su capacidad de generalización. La licencia MIT y los pesos públicos lo hacen directamente evaluable para despliegues en proteómica experimental.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching discreto (CTMC) + guiado por masa (`Flow-PMC`) con `KnapsackDP` y Viterbi Top-4; verificador espectral forward–inverse y reranker Set Transformer + GBDT |
| Parametros totales | 75,6 M activos en el sistema completo: 59,50 M backbone generativo + 14,36 M verificador espectral + 1,78 M reranker (1 220 árboles); variante ligera con reranker de 0,68 M |
| Parametros activos | 75,6 M (no es MoE; suma de componentes) |
| Longitud de contexto | Péptidos de longitud 1 ≤ L ≤ 50 aminoácidos; hasta 400 picos por espectro (`P <= 400`) |
| Tipos de cuantizacion | No disponible (no se documentan formatos cuantizados) |
| Idiomas soportados | No disponible (tarea multimodal científica sobre espectros; la model card declara `en` para documentación) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoints `.ckpt` / `.pt` (cargados con `weights_only=True`) |

## Arquitectura y entrenamiento
El backbone generativo es un flow matching discreto con procesos de Markov en tiempo continuo (CTMC), entrenado desde cero sobre 28,5 M de espectros MS/MS humanos de MassIVE-KB (MSV000081142). Sobre ese backbone se aplica `Flow-PMC`, un procedimiento de inferencia de 5 pasos que combina desenmascarado de flujo a través de una única trayectoria, programación dinámica tipo `KnapsackDP` secuencial dentro de cada paso y un decodificador Viterbi Top-4 implementado en CUDA para imponer restricciones de masa del precursor (`Knapsack Precursor Mass Control`). A ello se añade una actualización de Gibbs Leave-One-Out (`t → 1`) de un paso para resolver isómeros.

Sobre la salida del backbone se aplican dos módulos adicionales: un verificador espectral `SpectralPeptideVerifier` simétrico candidato–espectro (14,36 M de parámetros) con 5 escalares de calibración LOO Gibbs, y un reranker contrastivo de 49 características (1,78 M + 1 220 árboles GBDT) que combina un Set Transformer con un GBDT. Existe una variante ligera de 39 características (0,68 M, sin verificador) y una variante opcional con prior triptico. El entrenamiento no utilizó ninguno de los espectros del benchmark de nueve especies, lo que hace que los resultados de test representen generalización fuera de dominio hacia *S. cerevisiae*.

## Capacidades
- Secuenciación de novo de péptidos a partir de espectros MS/MS, con control explícito de la masa del precursor (99,93 % de cumplimiento).
- Decodificación en 5 pasos de flujo con guiado por masa, lo que reduce el coste frente a decodificadores autoregresivos profundos.
- Verificación espectral forward–inverse candidato–espectro para filtrar y puntuar candidatos.
- Reranker contrastivo sobre 49 (o 39) características que combina set transformer y GBDT.
- Corrección de isómeros mediante actualización de Gibbs Leave-One-Out en un paso (`t → 1`).
- Procesamiento por lotes con rendimiento de 185,2 espectros/s en H100 (variantes disponibles a 230,8 spec/s para el reranker ligero).
- Tarea definida sobre proteómica y espectrometría de masas; no es un modelo de lenguaje general, no soporta generación de texto libre, tool calling ni razonamiento multi-turno.

## Casos de uso
- Reanálisis de bases de datos de proteómica: aplicar DFlowNovo sobre conjuntos MS/MS almacenados (por ejemplo MassIVE-KB) para generar identificaciones sin necesidad de una librería espectral anotada, aprovechando los 5 pasos de flujo para escanear millones de espectros en horas.
- Identificación de péptidos en organismos no modelo: dado que el modelo no fue entrenado con las especies del benchmark de nueve especies, puede usarse directamente para anotación de novo en proteomas poco estudiados donde faltan bases de datos de referencia.
- Validación de candidatos en pipelines de descubrimiento de fármacos: el verificador espectral simétrico y el reranker permiten priorizar candidatos generados por el backbone antes de validación experimental por MS/MS.
- Control de calidad en proteómica clínica: el 99,93 % de cumplimiento de masa del precursor y el 69,67 % de coincidencia a 0,1 Da permiten usar el modelo como filtro previo a la revisión manual de identificaciones.
- Integración en pipelines de cómputo distribuido: la disponibilidad de variantes de reranker (49 y 39 características) permite ajustar el equilibrio entre precisión (68,08 %) y velocidad (hasta 230,8 spec/s) según el presupuesto de cómputo.
- Investigación metodológica en flow matching discreto: los pesos `weights_only=True` y los scripts de construcción de modelos permiten reproducir y extender los experimentos sobre `KnapsackDP` y la actualización LOO Gibbs.

## Benchmarks y rendimiento
La model card reporta resultados sobre los 111 029 espectros de *S. cerevisiae* del benchmark Nine-Species (InstaDeepAI/ms_ninespecies_benchmark), con una sola NVIDIA H100 80GB y sin exposición previa a las especies de test:

| Metrica | DFlowNovo (5 pasos) |
|---|---|
| Precisión exacta de péptido (`I=L`) | 68,08 % |
| Coincidencia de masa a 0,1 Da | 69,67 % |
| F1 bidireccional de aminoácidos | 82,04 % (el más alto entre los modelos evaluados) |
| Cumplimiento de masa del precursor | 99,93 % |
| Rendimiento | 185,2 espectros/s |
| Variante de reranker ligero (39 características, sin verificador) | 66,89 % a 230,8 spec/s |

No se han publicado tablas comparativas detalladas con otros modelos de secuenciación de novo en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el sistema completo (75,6 M de parámetros activos en precisión completa) ocupa aproximadamente 0,3 GB de pesos, más overhead de activaciones y de los 1 220 árboles GBDT; cabe holgadamente en cualquier GPU de consumo con ≥ 8 GB (por ejemplo RTX 3060, RTX 4090), y probablemente también en CPU aunque con latencia mayor.
- GPU recomendadas: NVIDIA H100 80GB (la configuración usada por el autor para los benchmarks). Por tamaño, cualquier A100, L40S, RTX 4090 o superior es adecuada.
- Cabe en consumer GPU: sí; por debajo de 1 GB de pesos en precisión completa, no se anticipan limitaciones de memoria en RTX 40-series ni en GPUs con ≥ 8 GB.
- Opciones de despliegue: inferencia vía PyTorch (el autor proporciona scripts `train.factory`, `inference.reranker`), integración con `huggingface_hub`; no se documentan conversiones a GGUF, vLLM, TGI u Ollama.
- Latencia y throughput estimados: 185,2 espectros/s en H100 con el sistema completo (5 pasos de flujo); 230,8 spec/s con la variante ligera de reranker.

## Comparativa con modelos similares
No se han publicado comparativas cuantitativas con otros modelos de secuenciación de novo en la información disponible. El propio autor reporta que el F1 bidireccional de aminoácidos (82,04 %) es el más alto entre los modelos evaluados en el benchmark Nine-Species, aunque sin enumerar los modelos de referencia.

## Limitaciones y advertencias
- No es un modelo de propósito general: no admite chat, razonamiento textual, ni generación de código. Su único dominio de uso es la espectrometría de masas y la secuenciación de péptidos.
- Longitud máxima de péptido limitada a 50 aminoácidos y 400 picos por espectro; los péptidos más largos o espectros con más picos requieren recorte o procesamiento externo.
- Los resultados reportados están sobre *S. cerevisiae* del Nine-Species benchmark; no se han publicado métricas en otros organismos, tejidos o condiciones experimentales de espectrometría.
- Precisiones de ~68 % en identificación exacta implican un 32 % de péptidos no exactamente identificados; en producción conviene umbralizar y validar con puntuaciones del verificador y del reranker.
- No se ha documentado comportamiento en espectros de baja calidad o de baja señal; el control por masa del precursor reduce falsos positivos, pero no elimina sustituciones de isómeros.
- Licencia MIT: uso comercial, modificación y redistribución permitidos, siempre que se conserve el aviso de copyright y la atribución; no hay restricciones adicionales documentadas.
- Modelo muy reciente (creado en septiembre de 2026) y con pocas descargas (0) y 2 likes en Hugging Face; el ecosistema de herramientas y la validación por terceros son escasos.
- La model card no especifica idiomas en el sentido lingüístico; el campo `en` se refiere a la documentación. No se han identificado consideraciones de sesgo lingüístico aplicables.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/joelinator/dflow-novo-model
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/joelinator/dflow-novo
- Repositorio GitHub: https://github.com/joelinator/JoelResearch
- Preprint (PDF): https://huggingface.co/joelinator/dflow-novo-model/blob/main/paper.pdf
- Dataset de evaluación: https://huggingface.co/datasets/InstaDeepAI/ms_ninespecies_benchmark
- Espectros MS/MS de entrenamiento (MassIVE-KB): MSV000081142
