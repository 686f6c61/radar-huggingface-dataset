# mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit

## Resumen

Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit es una conversión a 4 bits en formato MLX del fine-tune Tenet-35B-A3B-Qwen3.6-Unslop-v3, desarrollado por mr-andrey-isachenko (proyecto Tenet Lab) sobre el modelo base Qwen/Qwen3.6-35B-A3B. Se trata de una variante de tipo MoE con 35.107.181.936 parámetros totales, afinada con la técnica que el autor denomina "Lancet" para eliminar comportamientos de rechazo (de-refusal) y reducir el estilo redundante o "slop" en las respuestas, manteniendo el pipeline image-text-to-text.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un fine-tune quirúrgico sobre un MoE de gran tamaño, una receta de cuantización mixta propia (Strata-MLX) en lugar de una conversión uniforme a 4 bits con mlx_lm.convert, y un conjunto de benchmarks declarados por el autor (IFEval, MATH-500, GSM8K, GPQA Diamond, MMLU-Pro) medidos con su propio arnés Tenet OpenEvals. El resultado es un checkpoint de 22,4 GB pensado para ejecutarse de forma nativa en Apple Silicon mediante mlx, mlx-lm y mlx-vlm, con soporte declarado de decodificación especulativa (MTP) y capacidades de visión.

La licencia es Apache-2.0 y los idiomas declarados son inglés, chino y ruso. El modelo acumula 316 descargas y 0 likes en el momento de la consulta, y fue creado el 29 de noviembre de 2026 y actualizado el 11 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (tag qwen3_5_moe), con MTP y decodificacion especulativa |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX con receta mixta Strata-MLX (no uniforme) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 22,4 GB |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de Qwen3.6-35B-A3B, con 35.107 millones de parametros totales y una nomenclatura A3B que en la familia Qwen indica del orden de 3.000 millones de parametros activos por token, aunque este dato no se confirma explicitamente en la informacion disponible. Incluye soporte de MTP (multi-token prediction) y decodificacion especulativa, segun las etiquetas del repositorio, lo que permite acelerar la generacion en hardware Apple Silicon.

El entrenamiento parte del checkpoint Qwen/Qwen3.6-35B-A3B y aplica el pipeline "Lancet" del autor para de-refusal y de-slop, apoyado en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El tercero sugiere un componente de RLVR (reinforcement learning with verifiable rewards) orientado a tareas de SQL e incidentes. La cuantizacion se realiza con la receta Strata-MLX de precision mixta, que asigna bits de forma no uniforme por capas en lugar de aplicar un 4-bit plano. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO mas alla del RLVR mencionado.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento matematico y resolucion de problemas de varios pasos (resultados declarados en GSM8K y MATH-500).
- Seguimiento de instrucciones complejas (IFEval prompt-level e instruction-level).
- Capacidades de vision e image-text-to-text (pipeline_tag image-text-to-text, tag vision, mlx-vlm).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Razonamiento agente multi-paso: no confirmado explicitamente; el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento en tareas de SQL e incidentes.
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el checkpoint MLX 4-bit de 22,4 GB se ejecuta con mlx-lm en equipos Apple Silicon con memoria unificada suficiente, sin necesidad de GPU dedicada, lo que lo hace adecuado para prototipos y demos offline.
- Razonamiento matematico asistido: con un 94,4% de strict match en GSM8K y un 82,4% en MATH-500 declarados, puede emplearse para resolver problemas aritmeticos y algebraicos de nivel escolar y competicion en herramientas educativas.
- Generacion y explicacion de SQL: el dataset Tenet-Incident-SQL-RLVR apunta a un entrenamiento especifico en consultas SQL y analisis de incidentes, util para asistentes de bases de datos y triaje de incidencias tecnicas.
- Procesamiento de documentos con imagen: al soportar image-text-to-text mediante mlx-vlm, puede extraer y describir contenido de capturas, diagramas o formularios en flujos de digitalizacion.
- Evaluacion de instrucciones y prompts: su rendimiento en IFEval lo hace util como modelo de referencia para comparar calidad de seguimiento de instrucciones en pipelines de evaluacion internos.
- Desarrollo de agentes experimentales: la decodificacion especulativa con MTP reduce la latencia en generaciones largas, lo que facilita su uso en bucles de agente con multiples llamadas.
- Investigacion sobre de-refusal y alineacion: al ser un fine-tune "abliterated" y "unslop", sirve como caso de estudio para medir el impacto de estas tecnicas en benchmarks estandar.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals, ejecutado con vLLM; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,828096 |
| IFEval | Instruction-level Strict Accuracy | 0,882494 |
| MATH-500 | Accuracy | 0,824 |
| GSM8K | Strict Match | 0,943897 |
| GSM8K | Accuracy | 0,943139 |
| GSM8K | Flexible Extract | 0,943139 |
| GPQA Diamond | Accuracy / Zero-shot | 0,434343 |
| MMLU-Pro | Accuracy | 0,746032 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 22,4 GB en safetensors 4-bit MLX; en Apple Silicon se necesita memoria unificada disponible superior a esa cifra, recomendable 32 GB o mas para dejar margen al contexto y a la cache KV.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1 a M4, con ventaja en M-Pro y M-Max por ancho de banda). No es un checkpoint para CUDA.
- Cabe en GPU consumer: en el ecosistema Apple, si en equipos con 32 GB o 64 GB de memoria unificada; no aplica a RTX 4090 ni A100 sin reconversion a otro formato.
- Opciones de despliegue: mlx, mlx-lm y mlx-vlm de forma nativa; LM Studio (tag lmstudio); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con MTP deberia reducirlos frente a una generacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit | 35,1B totales | no disponible | Apache-2.0 | MLX safetensors 4-bit | Fine-tune de-refusal/de-slop sobre Qwen3.6-35B-A3B |
| Qwen/Qwen3.6-35B-A3B (base) | 35,1B totales | no disponible | Apache-2.0 (segun base) | safetensors | Modelo original sin fine-tune Tenet |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | ~16B (REAP compact) | no disponible | no disponible | GGUF (CKA-Q4_K_M, CKA-IQ3_M) | Version v4 mas pequena (9,74 GiB) del mismo autor, con retencion declarada del 96,5% en coding y math |
| Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF | ~4B | no disponible | no disponible | GGUF | Alternativa ligera del mismo autor (2,6 GiB) para GPUs pequenas |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo verified: false en la model-index).
- El fine-tune "abliterated" y "unslop" elimina deliberadamente comportamientos de rechazo, lo que puede aumentar el riesgo de generar contenido inapropiado o inseguro en produccion; requiere filtros y politicas adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el 43,4% en GPQA Diamond sugiere limitaciones notables en razonamiento cientifico de nivel experto.
- Idiomas cubiertos solo en, zh y ru; el castellano no esta declarado como soportado.
- Longitud de contexto no disponible, lo que impide dimensionar casos de uso con documentos largos.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en infraestructura CUDA sin conversion.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base Qwen3.6-35B-A3B y de los datasets propios del autor antes de un uso comercial.
- El ecosistema del autor incluye enlaces de venta (AppSec Pro Pack) y creditos promocionales; la ficha tecnica no debe interpretarse como aval de esos servicios.
- No hay confirmacion explicita de soporte de tool calling ni de modo thinking, por lo que no deben asumirse en produccion sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Fine-tune de referencia: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
