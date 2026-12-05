# d9beuD/Qwen4-35B-A3B-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-oQ6h-mtp es una cuantizacion MLX del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen y adaptado para su ejecucion en hardware Apple Silicon. La cuantizacion la firma el usuario d9beuD mediante la herramienta oQh (oMLX v0.8.5), que aplica una rotacion de Hadamard junto con una calibracion por matriz de importancia (imatrix) para preservar la precision en las proyecciones de los expertos enrutados.

El modelo resuelve el problema de ejecutar un MoE de gran tamano (31.389 millones de parametros reales en safetensors, ~35B nominales) en un Mac con memoria unificada, manteniendo una precision efectiva de aproximadamente 6,85 bits por peso y un peso total de unos 49 GB. Conserva la cabeza de prediccion multi-token (MTP) para decodificacion especulativa, el codificador de vision y la tabla de embeddings N-gram, lo que lo hace apto para tareas multimodales image-text-to-text.

Es relevante porque demuestra la viabilidad de cuantizaciones mixtas de 6/8 bits con rotacion Hadamard en arquitecturas MoE con vision, aunque su uso queda restringido al runtime oMLX, ya que ni mlx-lm ni mlx-vlm estandar soportan todavia la arquitectura qwen4_moe ni los tensores oQh.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador de vision y cabeza MTP |
| Parametros totales | 31.389.186.707 (dato real de safetensors) |
| Parametros activos | no disponible (el nombre indica ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 6: 6 bits por defecto (88,3% de parametros), 8 bits (11,7%); grupo 64 (algunos modulos 32 o 128); efectivo ~6,85 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (qwen4_moe) con 31.389 millones de parametros reales, codificador de vision integrado para entrada image-text-to-text, tabla de embeddings N-gram y una cabeza de prediccion multi-token (MTP) de una capa oculta (`mtp_num_hidden_layers: 1`) destinada a decodificacion especulativa. El modelo base es Qwen/Qwen4-35B-A3B, del que esta version hereda pesos, tokenizer y plantilla de chat.

El proceso de cuantizacion es el elemento diferencial: se aplico una rotacion de Walsh-Hadamard con signos aleatorios fijos sobre bloques de 256 canales de entrada en 120 proyecciones de expertos enrutados (`switch_mlp` gate/up/down de cada capa del decoder), con codigos uniformes de 6/8 bits y escalas de grupo de 128 entradas rotadas. La calibracion uso el conjunto `oqe_code_multilingual` (1.024 muestras x 512 tokens, adaptativo entre 128 y 1.024 muestras en 8 rondas), transmitido capa a capa desde el checkpoint bf16 sin modelo proxy, con cobertura de 31.476 de 31.488 expertos enrutados (99,96%). La cuantizacion se realizo contra la matriz Gram de entrada de calibracion (estilo GPTQ), con un error ponderado por Hessian un 22,7% inferior al redondeo simple en los tensores rotados. No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento en el modelo base (no cuantificado a nivel de funcionalidad, pero sujeto a la perdida propia de la cuantizacion de 6 bits).
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text), gracias al codificador de vision incluido.
- Decodificacion especulativa mediante la cabeza MTP conservada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el conjunto de calibracion se denomina `oqe_code_multilingual`, lo que sugiere cobertura multilingue y de codigo, pero no se detallan los idiomas soportados.
- Tokenizer oficial Qwen4 con codificacion de chat propia (`tokenization_qwen4.py`, `encoding_qwen4.py`, `tiktoken.model`), que requiere `trust_remote_code=True`.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo puede ejecutarse en un equipo Apple Silicon con 64 GB o mas de memoria unificada a traves de oMLX v0.8.5, lo que permite disponer de un MoE de ~35B sin depender de GPU dedicada.
- Prototipado de asistentes multimodales: la combinacion de codificador de vision y generacion de texto permite construir demos de descripcion de imagenes, respuesta a preguntas sobre documentos escaneados o analisis de capturas, siempre que el runtime soporte la entrada de imagen.
- Decodificacion especulativa en produccion ligera: la cabeza MTP conservada acelera la generacion en oMLX mediante prediccion multi-token, util para reducir latencia en aplicaciones interactivas de escritorio.
- Evaluacion de tecnicas de cuantizacion: el modelo sirve como banco de pruebas para comparar oQh (con rotacion Hadamard) frente a oQe (sin rotacion) y oQ estandar, todos del mismo autor y nivel, midiendo el impacto en calidad y velocidad.
- Desarrollo de herramientas para Apple Silicon: al requerir kernels oQh especificos, es un caso de referencia para quien integre o extienda oMLX con soporte de MoE cuantizado y vision.
- Investigacion sobre preservacion de expertos en cuantizacion: la cobertura del 99,96% de expertos enrutados y el informe `oq_imatrix_report.json` permiten estudiar como se distribuye el error entre expertos y proyecciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 49 GB de pesos, por lo que se necesita un Mac con mas de 49 GB de memoria unificada (el autor sugiere 64 GB).
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente; no aplica a GPU NVIDIA/AMD con el runtime MLX.
- Cabe en consumer GPU: no en el sentido convencional (no hay soporte CUDA); en Apple Silicon, modelos con 64 GB o mas de memoria unificada.
- Opciones de despliegue: exclusivamente oMLX v0.8.5 o superior, que sirve `qwen4_moe` mediante su motor Qwen4 (texto, imagen y decodificacion especulativa MTP). mlx-lm y mlx-vlm estandar no soportan esta arquitectura; otros cargadores rechazan los tensores oQh (`.oqh_scales`, `.oqh_signs`) por diseno.
- Latencia y throughput: no disponibles; el autor advierte que en oMLX v0.8.5 los tensores oQh aun no usan los kernels fusionados de decodificacion MoE, por lo que la decodificacion puede ser algo mas lenta que la version oQe del mismo nivel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6h-mtp (este) | 31,39B reales | no disponible | 6/8 bits, ~6,85 bits/peso, 49 GB | Apache 2.0 | oMLX v0.8.5+ |
| Qwen4-35B-A3B-oQ6e-mtp | mismo tamano | no disponible | 6 bits sin rotacion, mismo tamano | Apache 2.0 | oMLX v0.8.5+ |
| Qwen4-35B-A3B-oQ6-mtp | mismo tamano | no disponible | oQ estandar | Apache 2.0 | oMLX v0.8.5+ |
| Qwen/Qwen4-35B-A3B (bf16) | ~35B nominales | no disponible | bf16 sin cuantizar | Apache 2.0 | segun runtime oficial Qwen |

Las tres variantes cuantizadas comparten tamano (~49 GB) y nivel; la diferencia esta en la rotacion Hadamard (oQh) y en el esquema de escalas, que en oQh compra bits extra para las proyecciones con mayor error. No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva de oMLX: no funciona con mlx-lm, mlx-vlm ni otros cargadores; los tensores oQh son rechazados por diseno fuera de oMLX.
- Rendimiento de decodificacion potencialmente inferior al de la variante oQe por falta de kernels fusionados de MoE para oQh en oMLX v0.8.5.
- Requiere `trust_remote_code=True` para cargar el tokenizer oficial Qwen4; el directorio `tokenizer-compat/` solo ofrece compatibilidad hacia atras con herramientas que no ejecutan el encoder Python.
- Perdida de precision inherente a la cuantizacion de 6 bits: aunque el error ponderado por Hessian se reduce un 22,7% frente al redondeo simple en los tensores rotados, no se han publicado evaluaciones de calidad (benchmarks) que cuantifiquen el impacto real.
- Doce expertos enrutados no recibieron tokens de calibracion, lo que puede afectar su fidelidad en dominios poco representados por `oqe_code_multilingual`.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, longitud de contexto ni idiomas soportados del modelo base en la documentacion proporcionada.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial; conviene revisar el LICENSE del repositorio para confirmar terminos y atribuciones.
- El modelo esta pensado para inferencia local en Apple Silicon; no es una opcion para despliegues en GPU NVIDIA con vLLM, TGI o llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQe (sin rotacion): https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6e-mtp
- Variante oQ estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6-mtp
- Herramienta oQh / oMLX: https://github.com/jundot/omlx
- Informe de imatrix: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6h-mtp/blob/main/oq_imatrix_report.json
- Notas del tokenizer: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6h-mtp/blob/main/README-tokenizer.md
- Directorio de compatibilidad del tokenizer: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6h-mtp/tree/main/tokenizer-compat
