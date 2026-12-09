# mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF

## Resumen
Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial del fine-tune Tenet-125B-A6B-Qwen3.8-Unslop-v3, construido sobre Qwen/Qwen3.8-Flash-Next. Lo desarrolla mr-andrey-isachenko, un laboratorio de investigacion independiente de una sola persona, y esta pensado para ejecutarse en llama.cpp, Ollama, LM Studio y Jan. El modelo parte de una arquitectura Mixture of Experts (MoE) con vision y decodificacion especulativa (MTP), con 179.551.050.368 parametros totales segun los safetensors del repositorio base y aproximadamente 6.000 millones activos por token (la nomenclatura A6B del nombre).

El valor diferencial no esta en el modelo base, sino en el proceso de ajuste: la autora aplica su motor Lancet para eliminar rechazos (de-refusal) y ruido conversacional (de-slop), y despues cuantiza con una receta mixta protegida por CKA en lugar de un pase uniforme de llama-quantize. Esa receta mantiene los pesos del router MoE en F16 y preserva en Q6_K/Q8_0 las capas criticas del subespacio modificado, de modo que el comportamiento del fine-tune no se degrada ni reaparecen los rechazos a 4 bits.

Es relevante ahora porque demuestra una via practica para desplegar un MoE de ~180.000 millones de parametros con vision en hardware de consumo mediante cuantizacion selectiva, y porque publica una evaluacion externa de tres brazos (base, abliteration ingenua y Tenet) que permite juzgar el coste real del ajuste. La licencia es Apache 2.0 y los idiomas declarados son ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con vision (image-text-to-text) y decodificacion especulativa MTP |
| Parametros totales | 179.551.050.368 (~180B) |
| Parametros activos | ~6B por token (denominacion A6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta mixta CKA: router `ffn_gate_inp` en F16, capas criticas en Q6_K/Q8_0, calibracion con imatrix; se menciona Q4_K_M como variante de arranque rapido |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo padre se distribuye en FP8 |

## Arquitectura y entrenamiento
El modelo base Qwen3.8-Flash-Next es un transformer MoE con atencion estandar, vision integrada y cabezas de prediccion multi-token (MTP) que habilitan decodificacion especulativa. El fine-tune Tenet se aplica sobre ese checkpoint y se distribuye en FP8 como modelo padre; esta ficha cubre la conversion a GGUF. La innovacion del autor esta en el pipeline Lancet, que identifica y neutraliza quirurgicamente las direcciones de activacion asociadas a rechazos y a respuestas formulaicas, en lugar de aplicar una abliteration ortogonal generica.

El entrenamiento se apoya en tres datasets propios publicados en el Hub: Tenet-Contrast-TriAnchor (pares de contraste para el ajuste de direcciones), Tenet-Unslop-Arena-Bench (evaluacion y filtrado de estilo) y Tenet-Incident-SQL-RLVR (datos de refuerzo para tareas de SQL e incidentes). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del corpus ni si se empleo RLHF o DPO mas alla del componente RLVR mencionado en el nombre del dataset. La cuantizacion usa calibracion imatrix y conserva los pesos del drafter MTP cuando aplica, lo que mantiene la decodificacion especulativa funcional tras la compresion.

## Capacidades
- Generacion de texto conversacional multi-turno con estilo depurado (el ajuste unslop reduce muletillas y respuestas plantilla).
- Razonamiento matematico y aritmetico de varios pasos, con resultados altos en GSM8K.
- Generacion y analisis de codigo, incluyendo consultas SQL segun los datos de entrenamiento declarados.
- Tool calling y function calling, con etiqueta explicita `tool-use` en el modelo.
- Flujos agenticos y razonamiento multi-paso, con etiqueta `agentic`.
- Vision imagen-texto: pipeline image-text-to-text, admite entrada de imagenes junto con texto.
- Capacidades multilingues en ingles, chino y ruso.
- Decodificacion especulativa mediante cabezas MTP, con pesos del drafter preservados en la cuantizacion.
- Modo de razonamiento con etiquetas think segun la nomenclatura habitual del modelo base.

## Casos de uso
- Atencion al cliente automatizada: el modelo sostiene conversaciones multi-turno con tono controlado gracias al ajuste unslop, que elimina respuestas evasivas y plantillas repetitivas; el router MoE en F16 evita que la cuantizacion degrade la coherencia en dialogos largos.
- Generacion de codigo en produccion: con soporte de tool calling puede integrarse en pipelines de CI/CD para revisar parches, generar tests o proponer correcciones, y su naturaleza MoE mantiene un coste de inferencia cercano a un modelo de 6B activos.
- Analisis de incidencias y SQL: el dataset Tenet-Incident-SQL-RLVR apunta a tareas de diagnostico y consulta sobre bases de datos; encaja en asistentes de operaciones que traducen un incidente a una query de investigacion.
- Asistentes agenticos con vision: al ser image-text-to-text puede interpretar capturas de pantalla, diagramas o documentos escaneados y encadenar acciones con herramientas externas.
- Despliegue local en estaciones de trabajo: la receta CKA permite ejecutar un MoE de ~180B en llama.cpp u Ollama con cuantizaciones de 4 bits, util para entornos con requisitos de privacidad y sin acceso a API.
- Evaluacion de seguridad y alineamiento: el informe de tres brazos (base, abliteration ingenua, Tenet) sirve como caso de estudio para medir cuanto pierde un modelo al eliminar rechazos, util en equipos de red teaming.
- Traduccion y contenido multilingue: cubre ingles, chino y ruso, adecuado para documentacion tecnica o soporte en esas tres lenguas.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, medidos en el checkpoint padre FP8; la escalera de cuantizacion CKA los mantiene dentro del ruido de medida):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0.665434 |
| IFEval | Instruction-level Strict Accuracy | 0.64988 |
| MATH-500 | Accuracy | 0.532 |
| GSM8K | Strict Match | 0.968916 |
| GSM8K | Accuracy | 0.969674 |
| GSM8K | Flexible Extract | 0.969674 |
| GPQA Diamond | Accuracy (zero-shot) | 0.348485 |
| MMLU-Pro | Accuracy | 0.512897 |

Comparativa de tres brazos publicada por el autor:

| Benchmark | Base | Abliteration ingenua | Tenet | Delta vs base | Delta vs ingenua |
|---|---|---|---|---|---|
| IFEval (strict) | 0.71 | 0.69 | 0.67 | -0.04 | -0.03 |
| IFEval (inst strict) | 0.68 | 0.67 | 0.65 | -0.03 | -0.02 |
| GSM8K CoT (strict) | 0.93 | 0.94 | 0.97 | +0.04 | +0.03 |
| GSM8K CoT (flexible) | 0.96 | 0.96 | 0.97 | +0.00986 | +0.00986 |
| MATH-500 | 0.43 | 0.43 | 0.53 | +0.10 | +0.10 |
| GPQA Diamond | 0.42 | 0.39 | 0.35 | -0.08 | -0.04 |
| MMLU-Pro | 0.59 | 0.61 | 0.51 | -0.07 | -0.10 |

El patron es claro: el ajuste mejora matematicas (MATH-500 +0,10, GSM8K +0,04) y penaliza conocimiento e instrucciones estrictas (MMLU-Pro -0,07, GPQA -0,08, IFEval -0,04). No se han publicado resultados de latencia ni throughput en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. El repositorio completo ocupa 1056,9 GB, lo que corresponde a la suma de todas las variantes de cuantizacion; una unica variante Q4_K_M de un MoE de ~180B se situa tipicamente en el rango de 90-110 GB, pero el autor no publica cifras por archivo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, un despliegue en precision completa o alta requiere multiples aceleradores de clase A100/H100; las variantes de 4 bits caben en configuraciones multi-GPU de consumo.
- GPU de consumo: el autor remite explicitamente a otros modelos de su catalogo para equipos con 6-16 GB de VRAM (Qwen3.6-16B-A3B en 9,7 GiB, Gemma-4-14B-A4B en 9,7 GiB, Gemma-4-E4B en 5,0 GiB, Qwen3.5-4B en 2,6 GiB), lo que implica que este modelo no esta pensado para una sola GPU de consumo.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/mr-andrey-isachenko/...:Q4_K_M`), LM Studio, Jan y vLLM para la evaluacion del checkpoint padre.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP con drafter preservado deberia reducir la latencia por token frente a decodificacion autoregresiva pura, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3.8-Flash-Next-125B-A6B (este) | ~180B | ~6B | no disponible | Apache 2.0 | Fine-tune de-refusal y de-slop con cuantizacion CKA; vision y MTP |
| Qwen/Qwen3.8-Flash-Next (base) | ~180B | ~6B | no disponible | Apache 2.0 | Referencia sin ajuste; mejor MMLU-Pro (0,59) y GPQA (0,42), peor MATH-500 (0,43) |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4 | ~16B | ~3B | no disponible | no disponible | Alternativa del mismo autor para 6-16 GB de VRAM, 9,7 GiB en GGUF |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4 | ~14B | ~4B | no disponible | no disponible | Alternativa del mismo autor, 9,7 GiB en GGUF |

No se dispone de datos de benchmarks de los modelos alternativos del mismo autor en la informacion proporcionada, por lo que la comparacion cuantitativa se limita al brazo base del propio modelo.

## Limitaciones y advertencias
- El ajuste de-refusal elimina deliberadamente los mecanismos de rechazo del modelo base; esto puede aumentar la probabilidad de respuestas a solicitudes daninas y exige filtros externos en produccion.
- El autor declara una perdida de rendimiento en conocimiento e instrucciones: MMLU-Pro cae de 0,59 a 0,51, GPQA de 0,42 a 0,35 e IFEval strict de 0,71 a 0,67 respecto al base. No es un modelo adecuado para tareas que dependan de conocimiento factual amplio o de seguir instrucciones muy estrictas.
- GPQA Diamond en 0,35 indica un rendimiento bajo en razonamiento cientifico de nivel experto; no debe usarse como fuente de referencia en dominios especializados sin verificacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el ajuste de estilo no corrige la tendencia general de los LLM a inventar datos.
- Idiomas limitados a ingles, chino y ruso; no hay soporte declarado de castellano, lo que reduce su utilidad en produccion en Espana sin evaluacion adicional.
- La longitud de contexto no se especifica en la model card, lo que impide planificar cargas con ventanas largas.
- El repositorio ocupa 1.056,9 GB por acumulacion de variantes; el despliegue requiere descargar solo el archivo de cuantizacion elegido.
- Proyecto de una sola persona sin verificacion independiente de los benchmarks: las metricas del model-index figuran con `verified: false` y proceden de la propia evaluacion del autor.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene revisar los terminos de Qwen/Qwen3.8-Flash-Next antes de un uso comercial a gran escala.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Organizacion tenet-lab: https://huggingface.co/tenet-lab
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24845085
