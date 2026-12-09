# mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF de la familia Tenet, derivada del modelo base zai-org/GLM-4.7-Flash. La desarrolla mr-andrey-isachenko, un laboratorio de investigacion independiente de una sola persona, mediante su motor Lancet, que aplica un ajuste fino quirurgico orientado a eliminar rechazos (de-refusal) y a reducir el estilo verboso o "slop" de las respuestas. El resultado se distribuye como cuantizaciones oficiales para llama.cpp, Ollama, LM Studio y Jan.

El modelo conserva la arquitectura del GLM-4.7-Flash original, un transformer con mezcla de expertos (MoE) de aproximadamente 31.200 millones de parametros totales, de los cuales unos 3.000 millones estan activos por token (indicado por el sufijo A3B). Incorpora pesos de cabecera MTP (multi-token prediction) para decodificacion especulativa, lo que acelera la inferencia en llama.cpp.

La relevancia actual radica en dos factores. Por un lado, ofrece una receta de cuantizacion no uniforme que protege los enrutadores MoE en F16 y las capas quirurgicas en Q6_K/Q8_0, evitando que las restricciones de seguridad reaparezcan a 4 bits. Por otro, mantiene soporte de tool calling, uso agentico y decodificacion especulativa en un paquete que cabe en GPU de consumo con cuantizaciones de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y cabeceras MTP; derivado de GLM-4.7-Flash |
| Parametros totales | 31.221.488.576 (aprox. 31,2 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones por token (sufijo A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-cli usa -c 16384) |
| Tipos de cuantizacion | GGUF mixta: F16 en enrutadores MoE (ffn_gate_inp), Q6_K/Q8_0 en capas quirurgicas protegidas por CKA, calibrada con imatrix; escalera completa de cuantizaciones (incluye Q4_K_M) |
| Idiomas soportados | Ingles, chino y ruso (en, zh, ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); existe una variante MLX 4-bit para Apple Silicon en un repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de zai-org/GLM-4.7-Flash, un transformer con mezcla de expertos de 31.200 millones de parametros totales y unos 3.000 millones activos por token. Sobre esa base, el autor aplica un ajuste fino con el motor Lancet, descrito como una intervencion quirurgica de de-refusal y de-slop: se modifican subespacios concretos del modelo para reducir rechazos y verbosidad sin reentrenar la totalidad de los pesos. Los conjuntos de datos asociados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, segun los metadatos del repositorio.

La cuantizacion no es un pase uniforme de llama-quantize, sino una receta mixta protegida por CKA: los pesos de enrutamiento de expertos (ffn_gate_inp) se mantienen en F16 para no degradar la seleccion de expertos, las capas quirurgicas se conservan en Q6_K o Q8_0 y el resto se calibra con una matriz de importancia (imatrix). Se preservan ademas los pesos del drafter MTP, lo que permite decodificacion especulativa en llama.cpp. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento matematico y resolucion de problemas tipo GSM8K y MATH-500.
- Generacion de codigo y tareas de programacion (etiqueta coding en el repositorio).
- Tool calling y function calling, segun las etiquetas agentic y tool-use.
- Flujos agenticos de varios pasos, incluido el uso en pipelines de SQL e incidentes (dataset Tenet-Incident-SQL-RLVR).
- Decodificacion especulativa mediante cabeceras MTP, con soporte en llama.cpp.
- Estilo de respuesta mas directo y menos verboso que el modelo base, por el ajuste de-slop.
- Reduccion de rechazos en consultas que el modelo base declinaria, por el ajuste de-refusal.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno con contexto amplio (el ejemplo oficial usa 16.384 tokens) y su ajuste de-slop produce respuestas mas concisas, adecuadas para interfaces de chat con latencia ajustada.
- Generacion de codigo en produccion: las etiquetas coding y tool-use indican soporte para integrarse en pipelines de CI/CD como generador de parches o revisor de codigo, invocando herramientas externas mediante function calling.
- Agentes de operaciones SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento orientado a diagnosticar y resolver incidentes de bases de datos; el modelo puede usarse como agente que inspecciona esquemas y propone consultas correctivas.
- Asistencia matematica y analisis cuantitativo: con un 72,2 por ciento en MATH-500 y un 85 por ciento en GSM8K, es util para tutoria de problemas y verificacion de calculos en entornos educativos o financieros.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M permiten ejecutarlo con Ollama o LM Studio en GPU de consumo, lo que facilita prototipos sin conexion y entornos con requisitos de privacidad.
- Procesamiento multilingue en ingles, chino y ruso: util para localizacion de contenidos, resumen de documentacion tecnica o soporte en esos tres idiomas.
- Evaluacion de robustez y red teaming: al ser un modelo con rechazos reducidos, sirve como sujeto de prueba en estudios de seguridad de modelos y en la construccion de clasificadores de contenido.

## Benchmarks y rendimiento

Resultados declarados por el autor, medidos sobre el checkpoint FP8 padre con Tenet OpenEvals (vLLM) y no verificados de forma independiente:

| Benchmark | Metrica | Resultado |
|---|---|---|
| IFEval | Precision estricta a nivel de prompt | 0,7763 |
| IFEval | Precision estricta a nivel de instruccion | 0,8429 |
| MATH-500 | Precision | 0,7220 |
| GSM8K | CoT estricto (strict match) | 0,8476 |
| GSM8K | Precision matematica | 0,8499 |
| GPQA Diamond | Precision zero-shot | 0,3131 |
| MMLU-Pro | Precision | 0,5833 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta por cuantizacion en la informacion proporcionada. Como referencia, un modelo MoE de 31.200 millones de parametros en Q4_K_M ocupa del orden de 18-20 GB en disco y requiere VRAM similar para cargar todos los pesos, aunque solo active 3.000 millones por token.
- GPU recomendadas: para cuantizaciones de 4 bits, tarjetas con 24 GB o mas (RTX 4090, RTX 3090, A10G, L40S). Para FP16 o cuantizaciones altas, A100 80 GB o H100.
- GPU de consumo: si cabe en RTX 4090 y RTX 3090 con Q4_K_M; en tarjetas de 16 GB puede requerir offload parcial a CPU o cuantizaciones mas agresivas.
- Apple Silicon: existe una variante MLX 4-bit oficial con enrutadores MoE y torre de vision congelados y capas quirurgicas en 6 bits.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (ollama run con el tag Q4_K_M), LM Studio, Jan y vLLM para el checkpoint padre FP8.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con MTP deberia reducir la latencia respecto a una decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks destacados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-GLM-4.7-Flash-30B-A3B-Unslop-v3 (este) | 31,2 B totales / ~3 B activos | No disponible | IFEval 0,78; GSM8K 0,85; MMLU-Pro 0,58 | Apache-2.0 | GGUF en Hugging Face; MLX 4-bit |
| zai-org/GLM-4.7-Flash (base) | 31,2 B totales / ~3 B activos | No disponible | No disponible en esta ficha | Apache-2.0 | Pesos originales en Hugging Face |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4 | 16 B totales / ~3 B activos | No disponible | No disponible | No disponible | GGUF (~9,7 GiB) |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4 | 14 B totales / ~4 B activos | No disponible | No disponible | No disponible | GGUF (~9,7 GiB) |

La comparativa se limita a los modelos de la misma familia Tenet citados en la model card; no se dispone de datos de benchmarks de las alternativas para una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- El ajuste de de-refusal reduce deliberadamente los rechazos del modelo base; esto puede aumentar la probabilidad de generar contenido inapropiado o danino y exige filtros adicionales en produccion.
- Los benchmarks estan declarados por el autor y no han sido verificados de forma independiente (campo verified: false en el model-index).
- GPQA Diamond con 0,31 y MMLU-Pro con 0,58 indican un rendimiento moderado en conocimiento cientifico avanzado y razonamiento multidisciplinar; no es adecuado como fuente de verdad en dominios especializados.
- El soporte de idiomas se limita a ingles, chino y ruso; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La longitud de contexto no se especifica en la informacion disponible; el ejemplo oficial usa 16.384 tokens, pero no debe asumirse como maximo.
- Aunque la licencia es Apache-2.0, el modelo base y los datos de ajuste pueden imponer condiciones adicionales; conviene revisar la licencia del GLM-4.7-Flash original antes de un uso comercial.
- El repositorio ocupa 252,2 GB y contiene multiples cuantizaciones; la descarga completa no es necesaria, pero conviene seleccionar el archivo concreto.
- La cuantizacion GGUF puede introducir degradaciones adicionales respecto al checkpoint FP8 padre, especialmente en cuantizaciones de 4 bits, aunque la receta CKA mitiga parte del efecto.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante MLX 4-bit: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Perfil del laboratorio: https://huggingface.co/tenet-lab
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24845085
