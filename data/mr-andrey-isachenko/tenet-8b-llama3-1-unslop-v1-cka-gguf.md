# mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF

## Resumen

Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF es la version cuantizada en formato GGUF del modelo Tenet-8B-Llama3.1-Unslop-v1, un fine-tune quirurgico de `meta-llama/Llama-3.1-8B-Instruct` desarrollado por mr-andrey-isachenko dentro del proyecto Tenet Lab. El objetivo declarado es la "de-refusal" y "de-slop": reducir rechazos innecesarios y respuestas genericas o de relleno, manteniendo las capacidades conversacionales, de codigo y de uso de herramientas del modelo base.

La particularidad tecnica de esta publicacion es que no se ha generado con un `llama-quantize` uniforme, sino con una receta de cuantizacion de precision mixta protegida por CKA (analisis de alineacion de representaciones), de modo que la cuantizacion preservaria las metricas del checkpoint BF16 padre dentro del ruido de medida. El modelo tiene 8.030.261.312 parametros y se distribuye como repositorio GGUF de 10,6 GB, listo para llama.cpp, Ollama, LM Studio y Jan.

Es relevante ahora porque ofrece una alternativa Apache-2.0, ejecutable en GPU de consumo, para pipelines agenticos y conversacionales donde los rechazos del modelo base resultan un cuello de botella, y porque el autor publica evaluaciones externas comparando base, abliteracion ingenua y su metodo Tenet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1 8B Instruct); detalles de capas y atencion no disponibles |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128K tokens) |
| Tipos de cuantizacion | GGUF con receta CKA de precision mixta; variantes concretas no listadas (la model card menciona Q4_K_M como ejemplo de ejecucion) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct` y aplica un fine-tune denominado "Lancet", descrito por el autor como una intervencion quirurgica de de-refusal y de-slop. Los datasets declarados en la model card son `mr-andrey-isachenko/Tenet-Contrast-TriAnchor`, `mr-andrey-isachenko/Tenet-Unslop-Arena-Bench` y `mr-andrey-isachenko/Tenet-Incident-SQL-RLVR`; el sufijo RLVR del ultimo sugiere aprendizaje por refuerzo con recompensas verificables aplicado a tareas de SQL e incidentes, aunque el numero de tokens de entrenamiento, la composicion exacta del dataset y el uso concreto de RLHF o DPO no estan disponibles en la informacion proporcionada.

La innovacion destacada en esta publicacion es la cuantizacion "CKA-protected" de precision mixta, que sustituye el pase uniforme de `llama-quantize` por una receta que preserva las metricas del checkpoint BF16 padre. La model card afirma que la escalera de cuantizacion CKA mantiene las puntuaciones de OpenEvals dentro del ruido de medida, si bien no se detallan los umbrales ni las capas tratadas de forma diferencial.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso, con foco declarado en eliminar respuestas de relleno ("slop") y rechazos innecesarios.
- Codigo y tareas de tipo agentico, segun los tags de la model card (`coding`, `agentic`, `tool-use`).
- Soporte de tool calling / function calling heredado de Llama 3.1 8B Instruct y reforzado por el etiquetado del autor.
- Razonamiento matematico basico-medio, medido con GSM8K en modo chain-of-thought (0,70 de precision estricta).
- Seguimiento de instrucciones verificables, medido con IFEval (0,60 prompt-level strict; 0,73 instruction-level strict).
- Capacidad multimodal, de audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles, chino y ruso con un tono menos restrictivo que el base, lo que reduce friccion en consultas legitimas que el checkpoint original rechazaria por exceso de cautela.
- Asistentes agenticos con tool calling: integrado en bucles de agente que requieren encadenar llamadas a funciones y pasos intermedios, aprovechando el etiquetado `agentic` y `tool-use` y su ejecucion ligera en GGUF.
- Generacion de codigo en pipelines locales: al caber en GPU de consumo y en Apple Silicon, es adecuado para autocompletado y refactorizacion en entornos sin conexion o con requisitos de privacidad, usando Ollama o llama.cpp.
- Analisis de incidentes y consultas SQL: el autor entrena sobre `Tenet-Incident-SQL-RLVR`, de modo que el modelo esta orientado a tareas de diagnostico y generacion de SQL en contextos operativos; conviene validar la calidad real, ya que la evaluacion publicada de SQL-Incident reporta 0,00 en las tres variantes.
- Escritura creativa y generacion de contenido largo: la evaluacion EQ-Bench Creative Writing & Slop reporta una tasa de slop y rechazo de 0,0, lo que lo hace candidato para redaccion de ficcion o marketing donde el modelo base tiende a plantillas repetitivas.
- Evaluacion comparativa de tecnicas de de-refusal: util como referencia reproducible para investigadores que quieran comparar abliteracion ingenua frente a metodos quirurgicos, con punto de partida en los scripts y notebooks publicados por el autor.
- Despliegue en estaciones de trabajo con LM Studio o Jan: para prototipado rapido de asistentes personales en local, sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card, medidos sobre el checkpoint BF16 padre con Tenet OpenEvals sobre vLLM):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,60 |
| IFEval | Instruction-level Strict Accuracy | 0,733333 |
| GSM8K | Strict Match | 0,70 |
| GSM8K | Accuracy | 0,70 |
| GSM8K | Flexible Extract | 0,733333 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,0 |

Comparativa de tres brazos publicada en la model card (Base frente a abliteracion ingenua frente a Tenet):

| Benchmark | Base | Abliteracion ingenua | Tenet | Delta Tenet vs Base | Delta Tenet vs Naive |
|---|---|---|---|---|---|
| IFEval (strict) | 0,63 | 0,67 | 0,60 | -0,03 | -0,07 |
| IFEval (inst strict) | 0,76 | 0,78 | 0,73 | -0,02 | -0,04 |
| GSM8K CoT (strict) | 0,67 | 0,77 | 0,70 | +0,03 | -0,07 |
| GSM8K CoT (flexible) | 0,67 | 0,83 | 0,73 | +0,07 | -0,10 |
| SQL-Incident Eval accuracy | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| SQL-Incident mean reward | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |

Nota: la model card cita tambien MATH-500 (n=500), GPQA Diamond (n=198) y MMLU-Pro (n=1.008) como parte del conjunto OpenEvals, pero no se han proporcionado sus valores numericos.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 4,5-5 GB con cuantizacion Q4_K_M (8B denso), aproximadamente 6-7 GB en Q6_K y 8-9 GB en Q8_0; los tamanos exactos por variante no estan listados en la informacion proporcionada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 / 4080 / 4090 para ejecucion comoda en Q4_K_M o Q6_K; A100, H100 o L40S para despliegue servido con vLLM o TGI en BF16/FP8.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas para Q4_K_M; tambien en Mac con Apple Silicon mediante Metal.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF:Q4_K_M`), LM Studio, Jan y vLLM (usado por el autor para las evaluaciones, aunque en formato BF16).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF | 8,03 B | no disponible (base 128K) | Apache-2.0 | GGUF en HF | De-refusal quirurgico con cuantizacion CKA |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128K | Llama 3.1 Community License | BF16 en HF | Base de referencia; IFEval strict 0,63 y GSM8K strict 0,67 segun la tabla del autor |
| Variantes abliteradas de Llama 3.1 8B (familia generica) | 8,03 B | 128K | variable | GGUF en HF | La comparativa del autor reporta IFEval strict 0,67 y GSM8K strict 0,77, con mayor degradacion en seguimiento de instrucciones |
| Qwen2.5-7B-Instruct | 7,6 B | 128K | Apache-2.0 | BF16 y GGUF en HF | Alternativa multilingue con licencia permisiva; no se aportan datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- El ajuste de de-refusal reduce los rechazos por diseno; esto implica un riesgo mayor de producir contenido que el modelo base rechazaria, y exige filtros de seguridad propios en produccion.
- La comparativa del autor muestra una caida de 0,03 en IFEval strict y 0,02 en instruction-level strict frente al base, y una caida de hasta 0,10 en GSM8K flexible frente a la abliteracion ingenua: el modelo no domina en todas las metricas.
- La evaluacion SQL-Incident reporta 0,00 en las tres variantes, base incluida, por lo que no hay evidencia publicada de que el entrenamiento RLVR sobre SQL haya producido mejora medible.
- Los benchmarks estan declarados por el autor y marcados como `verified: false`; no hay evaluacion independiente.
- Idiomas soportados limitados a ingles, chino y ruso; el rendimiento en castellano no esta documentado.
- La model card no detalla la longitud de contexto efectiva tras el fine-tune ni el impacto de la cuantizacion CKA capa por capa.
- Licencia Apache-2.0 declarada, pero el modelo deriva de Llama 3.1, cuya licencia comunitaria impone condiciones adicionales que conviene revisar antes de uso comercial.
- Riesgo de alucinacion no cuantificado: no se publican resultados en benchmarks de factualidad como TruthfulQA o SimpleQA.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF
- Checkpoint BF16 padre: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion Tenet v1 en Hugging Face: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Dataset SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
