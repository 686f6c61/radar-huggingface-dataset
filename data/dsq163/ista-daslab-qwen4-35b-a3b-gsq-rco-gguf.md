# dsq163/ISTA-DASLab-Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF no uniformes de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) dispersa de 35.000 millones de parametros con 3.000 millones activos por token, desarrollado originalmente por Qwen y cuantizado aqui por dsq163 con los metodos GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization) del DASLab del Institute of Science and Technology Austria. El objetivo es reducir el peso del modelo a entre 2,75 y 4,50 bits por peso manteniendo la calidad del checkpoint original, algo especialmente relevante para un MoE cuyos expertos enrutados concentran 32.200 millones de los 34.500 millones de pesos sobre los que se mide el ancho de bits.

La arquitectura combina 40 capas con dos tipos de atencion: 30 capas de atencion lineal Gated DeltaNet y 10 de Qwen Sparse Attention, en un patron repetido de tres capas lineales seguidas de una dispersa. Cada capa aloja 256 expertos enrutados (8 activos por token) mas un experto compartido, y el modelo incorpora ademas un embedding de n-gramas de 20.000 millones de parametros. La ventana de contexto declarada alcanza 1 millon de tokens y el pipeline es image-text-to-text, por lo que el modelo base soporta entrada multimodal.

Su relevancia practica reside en que permite desplegar un MoE de 35B con contexto de 1M en hardware de consumo o en nodos con memoria limitada, con ocho variantes que cubren desde IQ2_S (2,75 bpw) hasta Q4_K_S (4,50 bpw), todas en formato GGUF estandar y compatibles con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa con atencion hibrida: 30 capas Gated DeltaNet (atencion lineal) + 10 capas Qwen Sparse Attention, patron 3:1; 40 capas en total |
| Parametros totales | 35B (34,5B medidos para el ancho de bits; 20.480.458.752 parametros en metadatos del Hub) |
| Parametros activos | 3B por token (8 de 256 expertos enrutados + 1 experto compartido por capa) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00), IQ3_XXS (3,25), IQ3_S (3,50), Q3_K_XXS (3,00), Q3_K (3,50), Q3_K_XL (4,00), Q4_K_S (4,50); asignacion por tensor mediante GSQ + RCO |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos por build: modelo + tabla de n-gramas) |

Datos adicionales relevantes: el embedding de tokens se mantiene en BF16 en todas las variantes; la tabla de n-gramas se distribuye como archivo aparte compartido entre builds, en BF16 o Q8_0. El tamano del repositorio es de 194,9 GB.

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion hibrida. De sus 40 capas, 30 emplean Gated DeltaNet, una atencion lineal recurrente que reduce el coste computacional y de memoria frente a la atencion completa, y 10 emplean Qwen Sparse Attention, dispuestas en un patron repetido de tres capas lineales por cada capa dispersa. Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token, mas un experto compartido, lo que da los 3B de parametros activos sobre un total de 35B. El modelo anade un embedding de n-gramas de 20B de parametros y una capa MTP (multi-token prediction), segun se menciona en la model card.

El entrenamiento del modelo base no se detalla en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO: no disponible). Lo que si se documenta es el proceso de cuantizacion post-entrenamiento: GSQ aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion Gumbel-Softmax, cerrando buena parte de la brecha entre cuantizacion escalar y vectorial en el rango de 2 a 3 bits; RCO asigna uno de K tipos de cuantizacion a cada uno de los N tensores bajo una restriccion de presupuesto total de tamano, reformulada como una variedad riemanniana suave en el espacio de logits que permite optimizar directamente sobre la perdida de tarea. El resultado es una asignacion de precision por tensor (no por experto, algo que GGUF no puede expresar), separada para las proyecciones gate, up y down, con la mayor parte del presupuesto invertida en los expertos enrutados.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 1M de tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), segun el modelo base.
- Razonamiento matematico y de codigo, evaluado en los benchmarks del autor sobre AIME25, GPQA-Diamond, LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; Terminal-Bench 2.1 y DeepSWE 1.1 sugieren evaluacion en tareas agente, pero no se confirma soporte nativo.
- Capacidades multilingues: no disponible.
- Prediccion multi-token (capa MTP) presente en la arquitectura del modelo base.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Despliegue en hardware de consumo: la variante Q3_K (3,50 bpw) es la recomendada por el autor por su equilibrio entre velocidad y calidad, y permite ejecutar un MoE de 35B con llama.cpp en GPUs consumer con 24 GB o menos, manteniendo el embedding de tokens en memoria del sistema y la tabla de n-gramas en SSD.
- Atencion al cliente con contexto largo: la ventana de 1M tokens permite gestionar conversaciones multi-turno con historial extenso o documentacion de producto adjunta sin truncado agresivo.
- Generacion de codigo en produccion: el modelo se evalua en LiveCodeBench v6 y Terminal-Bench 2.1, y su formato GGUF se integra en pipelines locales de CI/CD o asistentes de codigo en IDE mediante llama.cpp.
- Analisis de documentos e imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados combinados con texto.
- Investigacion sobre cuantizacion: las ocho variantes con asignacion por tensor permiten estudiar el compromiso entre ancho de bits y calidad en MoE, comparando familias IQ frente a escalares K sobre el mismo modelo base.
- Servidores de alta concurrencia: el autor recomienda las variantes escalares junto con el motor Strata para cargas con alta concurrencia, donde el menor coste de dequantizacion de los tipos escalares reduce la latencia por peticion.
- Entornos con memoria muy ajustada: las variantes IQ, hasta IQ2_S (2,75 bpw), ofrecen el menor tamano de archivo para despliegues en nodos con VRAM limitada.

## Benchmarks y rendimiento

La model card referencia graficas comparativas entre el modelo base y las cuantizaciones GSQ-RCO (variantes IQ sobre AIME25, GPQA-Diamond, LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1; variantes escalares sobre AIME25, GPQA-Diamond, LiveCodeBench v6 y DeepSWE 1.1), pero no se proporcionan cifras numericas en la informacion disponible. El autor afirma que no hay diferencias significativas entre Q3_K y los builds mayores Q3_K_XL y Q4_K_S.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la variante. Con 34,53B de pesos medidos, IQ2_S (2,75 bpw) ronda los 12 GB de pesos; Q3_K (3,50 bpw) unos 15 GB; Q4_K_S (4,50 bpw) unos 19-20 GB. A esto se suma la cache KV, cuyo coste es reducido gracias a las 30 capas de atencion lineal, aunque crece con el contexto usado.
- El embedding de tokens (BF16) se mantiene en memoria del sistema en llama.cpp y la tabla de n-gramas se lee desde SSD, por lo que ninguno de los dos ocupa VRAM.
- GPU recomendadas: no disponible de forma explicita. Por tamano, las variantes IQ y Q3_K caben en GPUs consumer de 24 GB (RTX 4090, RTX 3090) y en GPUs profesionales como A100 40/80 GB o H100 para contextos largos y alta concurrencia.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de 24 GB con las variantes IQ2_S a Q3_K; las variantes Q4_K_S quedan mas ajustadas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y otros runners compatibles con GGUF; el autor menciona el motor Strata para cargas de alta concurrencia con las variantes escalares.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B | 3B | 1M | Apache 2.0 | safetensors (no confirmado) | Checkpoint original en BF16; referencia de calidad |
| Este repo (GSQ-RCO GGUF) | 35B | 3B | 1M | Apache 2.0 | GGUF, 2,75-4,50 bpw | Cuantizacion no uniforme por tensor; 8 variantes |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Alucinacion: como cualquier modelo de lenguaje, el modelo base puede generar contenido plausible pero incorrecto; la cuantizacion agresiva (IQ2_S, 2,75 bpw) puede incrementar el riesgo en tareas sensibles a precision.
- La cuantizacion es post-entrenamiento y no uniforme: aunque GSQ y RCO buscan preservar la calidad, las variantes de menor bpw degradan el rendimiento en mayor medida que las mayores, y el autor solo garantiza equivalencia practica entre Q3_K, Q3_K_XL y Q4_K_S.
- La asignacion de precision es por capa, no por experto, porque GGUF no puede expresar granularidad por experto; esto limita la optimizacion posible dentro de los expertos enrutados.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue mas alla de lo que ofrezca el modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen4-35B-A3B, ya que el repo declara herencia de la misma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 23 de diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- El despliegue requiere dos archivos GGUF por build (modelo y tabla de n-gramas) colocados con el nombre correcto junto al modelo; un error en este paso impide la carga.
- No se han publicado cifras numericas de benchmarks en la informacion disponible, por lo que las afirmaciones de calidad del autor no pueden verificarse con datos concretos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dsq163/ISTA-DASLab-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion DASLab: https://github.com/IST-DASLab
