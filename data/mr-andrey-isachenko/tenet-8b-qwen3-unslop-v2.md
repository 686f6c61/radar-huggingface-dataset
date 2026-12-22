# mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2

## Resumen

Tenet-8B-Qwen3-Unslop-v2 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-8B publicado por el usuario mr-andrey-isachenko dentro de su linea experimental Tenet v2. El modelo parte de los 8.190.735.360 parametros del Qwen3-8B original y aplica una tecnica que el autor denomina "Tri-Anchor Lancet surgery", orientada a reforzar la integridad de las etiquetas think, la autopuntuacion del razonamiento y el uso de herramientas y SQL, combinada con un entrenamiento de refuerzo tipo GRPO calibrado por longitud (Dual-Window Length-Calibrated Gated GRPO).

El objetivo declarado es reducir el "slop" (respuestas genericas o de relleno) y los rechazos innecesarios, manteniendo el modo de razonamiento del Qwen3 base, y ofrecer variantes cuantizadas en GGUF y FP8 para despliegue en vLLM, llama.cpp, Ollama o LM Studio. Resulta relevante para desarrolladores que quieran un modelo de 8B con soporte de tool calling y razonamiento dentro de un ecosistema Apache-2.0, aunque se trata de un proyecto de un unico autor con benchmarks no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3-8B; detalles internos no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3), GGUF (incluye Q4_K_M con calibracion de dominio i1-CKA) |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-8B, un transformer decoder-only denso de aproximadamente 8,19 mil millones de parametros. Sobre esa base, el autor aplica lo que describe como "phase-segmented Tri-Anchor Lancet surgery", una intervencion sobre los pesos o sobre el proceso de ajuste que ancla tres comportamientos: la autocorreccion dentro del bloque de razonamiento (etiquetas think), el razonamiento en sentido amplio y el uso de herramientas y SQL. El ajuste se complementa con GRPO (Group Relative Policy Optimization) con puerta calibrada por longitud y doble ventana.

Los datasets citados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, todos del propio autor. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del GRPO mencionado. El autor reporta metricas internas de control como 100% de integridad de etiquetas think, 0,0% de colapso de longitud, 0,0% de slop o rechazo, 6/6 en SQL de solo lectura, 100% de tasa de exito "unslop", 2,72% de re-filtracion de subespacio FP8 E4M3 y un crest-factor de fila de 4,37 (umbral 25,0). Se trata de metricas declaradas por el autor y no verificadas de forma independiente.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Modo de razonamiento con etiquetas think, con autocorreccion dentro del bloque de razonamiento.
- Razonamiento matematico y resolucion de problemas de varios pasos (GSM8K, MATH-500 evaluados).
- Generacion de codigo y consultas SQL (el autor reporta 6/6 en una prueba de SQL de solo lectura).
- Soporte de tool calling y function calling, orientado a flujos agenticos.
- Capacidad de seguir instrucciones con formato estricto (IFEval).
- Reduccion declarada de respuestas de relleno ("unslop") y de rechazos innecesarios.
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno y reducir respuestas genericas o evasivas gracias al ajuste "unslop"; conviene validar la longitud de contexto real antes de desplegarlo.
- Generacion de codigo en produccion: su soporte de tool calling y su entrenamiento orientado a agentes permiten integrarlo en pipelines de CI/CD para generar parches, explicar errores o invocar herramientas de build.
- Analisis de datos y SQL: el entrenamiento con Tenet-Incident-SQL-RLVR y el resultado declarado de 6/6 en SQL de solo lectura lo hacen adecuado para asistentes que generan consultas de lectura sobre bases de datos.
- Agentes multi-paso: el modo de razonamiento con etiquetas think y la autocorreccion interna facilitan tareas que requieren planificar y revisar pasos intermedios.
- Tutoria matematica: los resultados declarados en GSM8K (89,3% strict match) y MATH-500 (72,2%) lo sitúan como candidato para asistentes de resolucion de problemas paso a paso.
- Evaluacion de instrucciones complejas: su rendimiento en IFEval (80,8% prompt-level strict) permite usarlo en tareas de formateo estricto, extraccion estructurada y generacion con restricciones.
- Despliegue en entornos con recursos limitados: las variantes GGUF (incluida Q4_K_M) permiten ejecutarlo en GPU de consumo o en Apple Silicon mediante llama.cpp, Ollama o LM Studio.
- Servicio de inferencia en produccion: la disponibilidad de pesos en FP8 y su compatibilidad con vLLM facilitan el despliegue en servidores con GPU modernas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,807763 |
| IFEval | Instruction-level Strict Accuracy | 0,868106 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,893101 |
| GSM8K | Accuracy | 0,909022 |
| GSM8K | Flexible Extract | 0,909022 |
| GPQA Diamond | Accuracy | 0,40404 |
| GPQA Diamond | Zero-shot Accuracy | 0,40404 |
| MMLU-Pro | Accuracy | 0,597222 |

Todas las mediciones provienen de "Tenet OpenEvals (vLLM)" y figuran con el campo verified a false en el model-index. No se han publicado comparaciones directas con el Qwen3-8B base en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16-17 GB solo para pesos, mas overhead de contexto y KV cache; en la practica se recomienda al menos 24 GB.
- VRAM estimada en FP8: aproximadamente 8-9 GB para pesos, con overhead adicional; encaja en GPU de 16 GB o superiores.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 5-6 GB para pesos, apto para GPU de consumo de 8 GB o Apple Silicon con memoria unificada.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para BF16/FP8; RTX 4080, 4070 Ti o superiores para cuantizaciones GGUF.
- Cabe en GPU de consumo: si, en formato GGUF Q4_K_M o similar; en BF16 no cabe en GPU de 16 GB.
- Opciones de despliegue: vLLM (mencionado explicitamente en los tags y en la evaluacion), llama.cpp, Ollama y LM Studio mediante los GGUF del repositorio complementario; tambien transformers y text-generation-inference.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-8B-Qwen3-Unslop-v2 | 8,19B | no disponible | Apache-2.0 | Fine-tune de Qwen3-8B con GRPO y ajuste "unslop"; benchmarks declarados por el autor |
| Qwen/Qwen3-8B | 8,19B | no disponible en esta ficha | Apache-2.0 | Modelo base oficial; referencia natural para comparar |
| Llama 3.1 8B Instruct | 8,03B | 128K (segun documentacion publica de Meta) | Llama 3.1 Community License | Alternativa popular de 8B con licencia no Apache |
| Mistral 7B Instruct | 7,24B | 32K (segun documentacion publica de Mistral) | Apache-2.0 | Alternativa de tamano similar con licencia permisiva |

No se dispone de comparativas oficiales del autor frente a estos modelos; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Los benchmarks estan declarados por el autor y marcados como no verificados; deben tomarse con cautela hasta una evaluacion independiente.
- El proyecto procede de un unico autor y de una linea experimental ("Tenet v2"); la documentacion y el mantenimiento a largo plazo no estan garantizados.
- Las metricas internas de control (integridad de etiquetas think, 0% de slop, etc.) son autoinformadas y no han sido auditadas externamente.
- No se especifica la longitud de contexto soportada; conviene verificarla antes de usarlo en tareas de contexto largo.
- Los idiomas declarados son solo ingles, chino y ruso; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Aunque la licencia es Apache-2.0, el modelo deriva de Qwen3-8B, por lo que conviene revisar tambien las condiciones del modelo base.
- Riesgo de alucinacion inherente a un modelo de 8B, especialmente en GPQA Diamond (40,4%) y MMLU-Pro (59,7%), donde los resultados son moderados.
- El ajuste "unslop" y la modificacion de pesos pueden introducir sesgos o comportamientos no documentados que no aparecen en los benchmarks publicados.
- No hay informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web oficial: https://tenet-lab.org
- Coleccion Tenet v2 en Hugging Face: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
- Repositorio GGUF complementario: https://huggingface.co/mr-a (enlace truncado en la informacion disponible; la model card lo cita como Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF)
