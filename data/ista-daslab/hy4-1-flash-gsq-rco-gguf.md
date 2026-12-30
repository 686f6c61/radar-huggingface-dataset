# ISTA-DASLab/Hy4.1-flash-GSQ-RCO-GGUF

## Resumen

Hy4.1-flash-GSQ-RCO-GGUF es una familia de cuantizaciones GGUF no uniformes del modelo Hy4.1-flash de Tencent, un modelo de mezcla de expertos (MoE) dispersa de 220.000 millones de parametros con unos 12.000 millones activos por token, entrada de imagen y una ventana de contexto de 1 millon de tokens. El repositorio lo publica ISTA-DASLab (Deep Algorithms and Systems Lab, Institute of Science and Technology Austria) y aplica dos tecnicas propias: GSQ (Gumbel-Softmax Quantization) para cuantizacion escalar de bajo bit y RCO (Riemannian Constrained Optimization) para asignar un tipo de cuantizacion distinto a cada tensor bajo un presupuesto de tamano.

La relevancia practica es que permite desplegar un modelo de 220.000 millones de parametros en GPUs de gama alta para consumo o en un unico nodo, con ficheros que van de 44,41 GB (2,25 bits por peso) a 68,67 GB (3,50 bits por peso), manteniendo el formato GGUF estandar y compatibilidad con llama.cpp. El repositorio incluye ademas el modulo Engram en BF16 (tabla de lookup de n-gramas, 63.400 millones de parametros), el proyector de vision y un modelo borrador DFly2.1 para decodificacion especulativa.

El modelo base es de Tencent y se distribuye bajo la licencia Tencent Hy, por lo que las restricciones de uso comercial del modelo original se heredan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa con atencion mixta (12 capas de atencion dispersa, 30 de ventana deslizante), modulo Engram y proyector de vision |
| Parametros totales | 220.000 millones (155.600 millones en el backbone de lenguaje, 63.500 millones en Engram) |
| Parametros activos | ~12.000 millones por token |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | GGUF no uniforme por tensor: IQ2_XXS (2,25 bpw), IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), Q3_K_S (3,50 bpw); Engram en BF16; proyector de vision en BF16 o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Other) |
| Formato de pesos | GGUF (mas ficheros auxiliares GGUF para Engram, proyector de vision y borrador DFly2.1) |

Tamano del repositorio: 357,3 GB. Descargas: 250.120. Likes: 161.

## Arquitectura y entrenamiento

El backbone de lenguaje tiene 155.600 millones de parametros repartidos en 42 capas. Doce capas emplean atencion dispersa y treinta atencion de ventana deslizante. Cuarenta y una capas incorporan una red feed-forward MoE con 512 expertos enrutados, de los que se activan 16 por token, mas un experto compartido. Los 63.500 millones de parametros restantes corresponden al modulo Engram, casi todos en una tabla de lookup de embeddings de bigramas y trigramas que se almacena sin cuantizar en BF16 (126,72 GB).

Sobre el modelo base, ISTA-DASLab aplica dos metodos de cuantizacion post-entrenamiento. GSQ aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion de Gumbel-Softmax, cerrando buena parte de la brecha entre cuantizacion escalar y vectorial en el rango de 2 a 3 bits. RCO asigna uno de K tipos de cuantizacion a cada uno de los N tensores bajo un presupuesto total de tamano, reformulando la restriccion como una variedad riemanniana suave en el espacio de logits para optimizar directamente sobre la perdida de tarea. El resultado es una asignacion por tensor (y por capa en los expertos enrutados, ya que GGUF no puede expresar tipos distintos por experto) que concentra la precision en los tensores mas sensibles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en contexto largo, con ventana de hasta 1.000.000 de tokens.
- Entrada de imagen (pipeline image-text-to-text) mediante proyector de vision en BF16 o Q8_0.
- Razonamiento de multiples pasos y uso en modo conversacional.
- Decodificacion especulativa mediante borrador DFly2.1 incluido en el repositorio (mejora de latencia en generacion).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible explicitamente en la informacion proporcionada.
- Modo de pensamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1M de tokens de contexto, el modelo puede ingerir manuales tecnicos, expedientes o repositorios completos y responder preguntas sobre ellos sin troceado ni recuperacion externa.
- Atencion al cliente automatizada: las conversaciones multi-turno con historial largo caben en la ventana, y la cuantizacion Q2_K_XL o Q3_K_S permite servir el modelo en un nodo de GPUs de 80 GB.
- Procesamiento de imagenes y documentos escaneados: gracias al proyector de vision, puede extraer informacion de capturas, formularios o diagramas combinados con texto.
- Generacion y revision de codigo en pipelines de CI/CD: el modelo base esta orientado a tareas de codigo (los benchmarks del autor incluyen LiveCodeBench y Terminal-Bench), y los builds GGUF se integran con llama.cpp en entornos automatizados.
- Razonamiento matematico y cientifico asistido: los benchmarks del autor (AIME25, GPQA-Diamond) indican capacidad de resolucion de problemas complejos; util como asistente en entornos de investigacion.
- Despliegue en hardware de consumo o estaciones de trabajo: el build IQ2_XXS (44,41 GB en GPU) cabe en configuraciones con 48 GB de VRAM, lo que permite ejecutar un MoE de 220.000 millones de parametros en local.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio sirve como referencia reproducible para investigadores que comparan cuantizacion uniforme frente a GSQ-RCO en tareas de razonamiento.

## Benchmarks y rendimiento

El autor incluye una grafica comparativa del modelo base frente a las cuantizaciones GSQ-RCO en AIME25, GPQA-Diamond, LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1, pero no se proporcionan los valores numericos en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos en GPU (con `-ngl 99`, sin embedding ni contexto): 43,66 GB (IQ2_XXS), 53,36 GB (IQ2_S), 58,19 GB (Q2_K_XL), 67,92 GB (Q3_K_S).
- El fichero de embedding (0,74 GB) y el contexto adicional consumen memoria extra; el modulo Engram BF16 (126,72 GB) debe estar accesible, con `--ple` en llama.cpp.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para los builds mayores; el build IQ2_XXS cabe en una GPU de 48 GB (por ejemplo, RTX 6000 Ada o A6000) con margen limitado para contexto.
- En GPU de consumo (RTX 4090, 24 GB) no cabe el modelo completo; seria necesario descargar capas a CPU o usar configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (con soporte `--ple` para Engram y `-ngl` para offload), Ollama y otros runners compatibles con GGUF; el repositorio incluye borrador DFly2.1 para decodificacion especulativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Hy4.1-flash-GSQ-RCO (este) | 220.000 M | ~12.000 M | 1M | tencent-hy-license | GGUF no uniforme |
| Hy4.1-flash (base, Tencent) | 220.000 M | ~12.000 M | 1M | tencent-hy-license | checkpoint original |
| Modelos MoE de ~200B con cuantizacion uniforme GGUF | no disponible | no disponible | no disponible | no disponible | GGUF |

No se dispone de datos de benchmarks comparativos numericos en la informacion proporcionada para establecer diferencias de rendimiento frente a alternativas.

## Limitaciones y advertencias

- La licencia tencent-hy-license impone restricciones que deben revisarse antes de cualquier uso comercial; el repositorio se etiqueta como `license: other`.
- Los builds de 2,25 y 2,75 bits por peso degradan la precision respecto al modelo base; el autor solo muestra graficas sin valores numericos, por lo que conviene validar la calidad en la tarea concreta.
- El modulo Engram en BF16 ocupa 126,72 GB y es obligatorio para todos los builds; esto eleva considerablemente los requisitos de almacenamiento y memoria respecto a lo que sugiere el tamano del fichero de modelo.
- La cuantizacion se asigna por capa en los expertos enrutados, no por experto, por limitacion de GGUF; puede haber perdida de precision desigual entre expertos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos publicados sobre tasas de alucinacion.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue sin verificacion.
- El contexto de 1M de tokens requiere memoria adicional significativa; en configuraciones ajustadas de VRAM habra que reducir la ventana efectiva.
- Los datos de fecha del repositorio (creado en diciembre de 2026) y los identificadores arXiv deben verificarse antes de citarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ISTA-DASLab/Hy4.1-flash-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion DASLab: https://github.com/IST-DASLab
