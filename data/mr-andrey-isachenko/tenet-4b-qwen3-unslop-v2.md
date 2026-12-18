# mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2

## Resumen

Tenet-4B-Qwen3-Unslop-v2 es un ajuste fino del modelo Qwen/Qwen3-4B desarrollado por mr-andrey-isachenko dentro del proyecto Tenet Lab. Se presenta como un modelo de 4.022 millones de parametros orientado a generacion de texto, razonamiento con modo thinking, uso de herramientas (tool calling) y tareas de codigo y SQL, con enfasis declarado en la reduccion de "slop" (texto de relleno) y de rechazos innecesarios.

El modelo se distribuye bajo licencia Apache-2.0 en formatos safetensors y GGUF, con variantes cuantizadas en FP8 y Q4_K_M, y esta preparado para servirse con vLLM o transformers. Su relevancia actual radica en que ofrece una alternativa pequena (4B) y desplegable en GPU de consumo para flujos agenticos, con soporte declarado de etiquetas think para razonamiento explicito y compatibilidad con endpoints tipo OpenRouter y text-generation-inference.

La ficha se basa en los metadatos del Hub y en los resultados declarados por el autor en el model-index; estos datos no estan verificados por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 (E4M3), GGUF Q4_K_M (i1-CKA-Q4_K_M), safetensors |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de aproximadamente 4.022 millones de parametros. Sobre esa base, el autor aplica un proceso que denomina "Tri-Anchor Lancet surgery", segmentado por fases, con anclas de auto-correccion en cadena de pensamiento (etiquetas think), anclas de razonamiento y anclas de herramientas/SQL. El ajuste se complementa con GRPO con ventana dual y calibracion de longitud ("Dual-Window Length-Calibrated Gated GRPO"), segun la model card.

Los datasets citados en los metadatos son mr-andrey-isachenko/Tenet-Contrast-TriAnchor, mr-andrey-isachenko/Tenet-Unslop-Arena-Bench y mr-andrey-isachenko/Tenet-Incident-SQL-RLVR. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset. La model card declara metricas internas de control como integridad de etiquetas think del 100 %, 0,0 % de colapso de longitud, 0,0 % de slop/rechazo, 6/6 en SQL de solo lectura, 2,49 % de re-filtracion en subespacio FP8 E4M3 y un "Row Crest-Factor" de 3,18 (umbral < 25,0). Estos valores proceden de la evaluacion del propio autor y no de una verificacion independiente.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento con modo thinking explicito mediante etiquetas think.
- Razonamiento matematico y resolucion de problemas aritmeticos (GSM8K, MATH-500).
- Generacion y analisis de codigo, orientada a tareas de SQL y consultas de solo lectura.
- Tool calling y function calling, con enfasis declarado en flujos agenticos.
- Razonamiento multi-paso y uso de agentes.
- Reduccion de texto de relleno y de rechazos ("unslop"), segun el autor.
- Compatibilidad con text-generation-inference y endpoints tipo OpenRouter.
- No se declaran capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno en ingles, chino o ruso, con un modo thinking que permite razonar antes de responder; la ventana de contexto exacta debe confirmarse en la configuracion de Qwen3-4B, ya que no se detalla en la ficha.
- Generacion de codigo y SQL en produccion: su ajuste con el dataset Tenet-Incident-SQL-RLVR y el soporte de tool calling lo hacen adecuado para asistentes que generan consultas de solo lectura o revisan esquemas, integrandose en pipelines de CI/CD mediante vLLM.
- Agentes autonomos de varios pasos: la combinacion de tool calling y etiquetas think permite planificar, invocar herramientas y corregirse antes de emitir la respuesta final.
- Asistente de analisis matematico: con un 70,2 % en MATH-500 y 78,0 % de exactitud en GSM8K (datos del autor), es util para tutoria o resolucion de problemas de nivel escolar y preuniversitario.
- Evaluacion de instrucciones en entornos controlados: su 80,6 % de precision estricta a nivel de prompt en IFEval lo hace apto para tareas que exigen seguir formatos estrictos (JSON, plantillas, restricciones de longitud).
- Despliegue en GPU de consumo: al tratarse de un modelo de 4B con variantes GGUF Q4_K_M, puede ejecutarse en equipos con 8-16 GB de VRAM para prototipado, demos o entornos de desarrollo local.
- Filtrado de respuestas verbosas: el ajuste "unslop" apunta a reducir relleno y rechazos, util en pipelines donde se requiere concision y baja tasa de negativas injustificadas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros), evaluados con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,805915 |
| IFEval | Instruction-level Strict Accuracy | 0,859712 |
| MATH-500 | Accuracy | 0,702 |
| GSM8K | Strict Match | 0,88931 |
| GSM8K | Accuracy (math_acc) | 0,780136 |
| GSM8K | Flexible Extract | 0,780136 |
| GPQA Diamond | Accuracy | 0,343434 |
| GPQA Diamond | Zero-shot Accuracy | 0,343434 |
| MMLU-Pro | Accuracy | 0,563492 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni datos de HumanEval, MBPP u otros benchmarks de codigo.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 8-10 GB (4.022 M de parametros mas overhead de contexto); en FP8 E4M3, alrededor de 4-6 GB; en GGUF Q4_K_M, aproximadamente 2,5-3,5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para FP16 y despliegues de mayor concurrencia; RTX 3090/4080 o GPUs con 12-16 GB para FP8.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizacion Q4_K_M o FP8; en 6 GB con cuantizaciones menores no documentadas.
- Opciones de despliegue: vLLM (soporte declarado y usado en las evaluaciones), transformers, llama.cpp/Ollama mediante los GGUF publicados, y text-generation-inference.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-4B-Qwen3-Unslop-v2 | 4,02 B | no disponible | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3-4B (base) | ~4 B | no disponible | Apache-2.0 | Hugging Face |
| Llama 3.2 3B Instruct | ~3,2 B | no disponible | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B Instruct | ~2,6 B | no disponible | Gemma Terms of Use | Hugging Face |

La comparativa se limita a parametros, licencia y disponibilidad porque no hay datos de contexto ni benchmarks comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks proceden del model-index del autor y no estan verificados por terceros; deben interpretarse con cautela.
- GPQA Diamond con 34,3 % de exactitud y MMLU-Pro con 56,3 % indican un rendimiento limitado en razonamiento cientifico y conocimiento avanzado, coherente con un modelo de 4B.
- El soporte multilingue declarado se restringe a ingles, chino y ruso; no hay evidencia de rendimiento en castellano.
- La longitud de contexto no se detalla en la informacion proporcionada; debe consultarse la configuracion del modelo base Qwen3-4B.
- Riesgo de alucinacion propio de modelos de 4B, especialmente en tareas de conocimiento factual y SQL complejo.
- La licencia Apache-2.0 permite uso comercial, pero los datasets de ajuste y las afirmaciones de la model card (por ejemplo, "0,0 % de slop") no han sido auditados de forma independiente.
- La model card incluye enlaces promocionales y de pago (AppSec Pro Pack, creditos Foundry); no afectan a la licencia del modelo, pero conviene separar el contenido tecnico del comercial.
- El modelo esta especializado en reducir rechazos ("unslop"); en entornos sensibles puede ser necesario anadir capas de moderacion externas.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
