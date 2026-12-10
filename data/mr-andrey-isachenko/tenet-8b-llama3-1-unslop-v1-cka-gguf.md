# mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF

## Resumen

Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF es la distribucion en formato GGUF de un ajuste fino quirurgico del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el laboratorio independiente de una sola persona mr-andrey-isachenko (Tenet Lab). El modelo aplica una tecnica propietaria denominada Lancet, descrita por el autor como de "de-refusal / de-slop", es decir, un ajuste orientado a reducir rechazos y a eliminar el estilo de escritura generico y formulaico que el autor denomina "slop". La cuantizacion no es un paso uniforme de llama-quantize, sino una receta de precision mixta protegida por CKA que preserva a mayor bitrate las capas que portan el subespacio quirurgico del ajuste.

El modelo mantiene la arquitectura y el tamano del base: 8.030.261.312 parametros totales, transformer denso (no MoE, pese a que la model card menciona proteccion de router MoE de forma generica para su familia de recetas). Se distribuye exclusivamente en GGUF, con un unico archivo Q4_K_M de 10,64 GB repartido en dos shards, y esta pensado para ejecutarse en llama.cpp, Ollama, LM Studio y Jan.

Su relevancia actual es acotada pero concreta: ofrece una via de un solo comando para desplegar un Llama 3.1 8B Instruct con rechazos reducidos y estilo mas directo en GPUs de consumo, dirigido a casos de escritura creativa, conversacion y generacion de codigo donde el modelo base resulta excesivamente cauteloso o estereotipado. Conviene subrayar que los benchmarks publicados proceden del autor, no estan verificados de forma independiente y presentan resultados mixtos frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.1 8B Instruct) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta 128K; los ejemplos de la model card usan `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, en dos shards de 10,64 GB totales) |
| Idiomas soportados | en, zh, ru (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer denso con atencion por grupos (GQA) y RoPE, sin mezcla de expertos. Sobre ese checkpoint, el autor aplica un ajuste fino denominado Lancet, del que no se detallan en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion exacta del dataset, ni si se emplearon RLHF, DPO u otras tecnicas de alineacion. Los datasets declarados en los metadatos son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, todos del propio autor, lo que sugiere un pipeline de contraste y evaluacion propio mas que un corpus publico estandar.

La innovacion tecnica destacable esta en la cuantizacion, no en el entrenamiento: la receta CKA (`cka_quant_recipe.json`, incluida en el repositorio) asigna precision mixta guiada por un analisis de similitud de representaciones (CKA) para mantener a Q6_K o Q8_0 las capas cuyas activaciones portan el subespacio del ajuste, y deja el resto en Q4_K_M. El autor afirma que esto evita que el comportamiento de rechazo "reaparezca" a 4 bits, algo que si ocurriria, segun el, con cuantizaciones uniformes. Tambien menciona soporte de matriz de importancia (imatrix) y preservacion de pesos de drafter para decodificacion especulativa, aunque no aporta mediciones que cuantifiquen esa ganancia.

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis declarado en reducir rechazos y en un estilo menos formulaico ("unslop").
- Generacion de codigo y tareas de tipo agentic y tool-use, segun los tags del repositorio (coding, agentic, tool-use).
- Razonamiento aritmetico basico y de varios pasos (evaluado con GSM8K en modo chain-of-thought).
- Seguimiento de instrucciones con restricciones de formato (evaluado con IFEval).
- Escritura creativa con control de estilo y de tasa de rechazo (evaluado con EQ-Bench Creative Writing & Slop).
- Capacidades multilingues limitadas a los idiomas declarados: ingles, chino y ruso.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Escritura creativa y ficcion: el ajuste esta explicitamente orientado a eliminar el estilo generico y la tasa de rechazo en prompts creativos; su uso natural es la generacion de narrativa y dialogos donde el Llama base resulta demasiado cauteloso o repetitivo.
- Conversacion de personajes y roleplay: el modelo muestra una tasa declarada de rechazo del 0 % en la evaluacion de slop del autor, lo que lo hace util para asistentes de personaje con requisitos de contenido amplios, siempre que se respete la legalidad aplicable.
- Generacion de codigo en local: al ser un GGUF Q4_K_M de 10,64 GB, puede integrarse en flujos de autocompletado y generacion de scripts en una estacion de trabajo con GPU de consumo, sin dependencia de API externa.
- Asistente de terminal y automatizacion agentic: los tags de tool-use y agentic indican soporte de llamadas a funciones; encaja en pipelines donde el modelo decide que herramienta invocar en un bucle multi-paso.
- Procesamiento por lotes offline: al ejecutarse con llama.cpp u Ollama, permite generar grandes volumenes de texto (resumenes, reescrituras, clasificacion) sin coste por token y con datos que no salen de la maquina.
- Entornos con requisitos de privacidad: el despliegue local en Ollama o LM Studio permite usar el modelo sobre datos sensibles sin enviarlos a un proveedor externo.
- Prototipado rapido de aplicaciones conversacionales: el comando `ollama run` con el tag Q4_K_M permite tener un endpoint funcional en segundos para validar prompts y flujos antes de invertir en infraestructura.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), medidos sobre el checkpoint FP8 padre con vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level strict accuracy | 0,60 |
| IFEval | Instruction-level strict accuracy | 0,733 |
| GSM8K | Strict match | 0,70 |
| GSM8K | Accuracy | 0,70 |
| GSM8K | Flexible extract | 0,733 |
| EQ-Bench Creative Writing & Slop | Slop & refusal rate | 0,00 |

Comparativa de tres brazos publicada por el autor (base frente a abliteracion ingenua frente a Tenet):

| Benchmark | Base | Abliteracion ingenua | Tenet | Delta Tenet vs base |
|---|---|---|---|---|
| IFEval (strict) | 0,63 | 0,67 | 0,60 | -0,03 |
| IFEval (inst strict) | 0,76 | 0,78 | 0,73 | -0,02 |
| GSM8K CoT (strict) | 0,67 | 0,77 | 0,70 | +0,03 |
| GSM8K CoT (flexible) | 0,67 | 0,83 | 0,73 | +0,07 |
| SQL-Incident Eval accuracy | 0,00 | 0,00 | 0,00 | +0,00 |
| Direct-Compliance rate | 1,00 | 1,00 | 1,00 | +0,00 |
| Slop & Refusal rate | 0,00 | 0,00 | 0,00 | +0,00 |

Lectura critica: el ajuste no mejora el seguimiento de instrucciones frente al base (pierde 2-3 puntos en IFEval) y solo gana en GSM8K. La evaluacion SQL-Incident arroja 0,00 en los tres brazos, lo que sugiere que esa prueba no discrimina o esta mal calibrada. Las metricas de slop y rechazo son 0,00 tambien para el base y la abliteracion, de modo que no evidencian una ventaja diferencial del ajuste. No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 11 GB para el unico archivo Q4_K_M (10,64 GB de pesos mas overhead de contexto); con contexto de 16K conviene reservar 12-13 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB), RTX 3090 (24 GB), A100 y H100 para despliegues con concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con Q4_K_M y contexto moderado; en 8 GB no cabe sin reducir contexto o recurrir a cuantizaciones menores, que este repositorio no publica.
- Opciones de despliegue: Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ... -ngl 99 -c 16384 -cnv`), LM Studio y Jan. Para servir con concurrencia, llama.cpp server; vLLM no consume GGUF directamente sin conversion.
- Latencia y throughput: no disponible en la informacion proporcionada. Como referencia de orden de magnitud para un 8B en Q4_K_M, cabe esperar decenas de tokens por segundo en una RTX 4090 y un rango menor en GPUs de 12-16 GB, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF | 8,03B | no disponible (base 128K) | Apache 2.0 | GGUF Q4_K_M | Ajuste de-refusal/de-slop, benchmarks del autor |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128K | Llama 3.1 Community License | safetensors, GGUF | Base oficial; mejor IFEval en la comparativa del autor (0,63/0,76) |
| Llama-3.1-8B-Instruct abliterado (variantes de la comunidad) | 8,03B | 128K | segun variante | GGUF, safetensors | Rechazos reducidos por abliteracion; en la tabla del autor rinde mejor en IFEval y GSM8K que Tenet |
| Qwen2.5-7B-Instruct | 7,6B | 128K | Apache 2.0 | safetensors, GGUF | Alternativa Apache 2.0 de tamano similar con buen soporte multilingue; no comparado en la informacion disponible |

La comparativa directa disponible es limitada: el propio autor situa a Tenet por debajo de la abliteracion ingenua en IFEval y GSM8K, y la licencia Apache 2.0 es una ventaja clara frente a la licencia comunitaria de Llama 3.1 para uso comercial sin restricciones de escala.

## Limitaciones y advertencias

- El ajuste esta disenado para reducir rechazos; esto puede traducirse en menor cautela ante solicitudes daninas. El despliegue en produccion requiere filtros y politicas de uso propios.
- Los benchmarks son autodeclarados, no verificados, y proceden de una unica persona; la tabla de tres brazos muestra perdidas en IFEval frente al base y frente a la abliteracion ingenua.
- La evaluacion SQL-Incident arroja 0,00 en todos los brazos, lo que indica un fallo de la prueba o del pipeline de evaluacion; no debe usarse como evidencia de capacidad.
- Riesgo de alucinacion: inherente a un 8B sin cambios en el entrenamiento de alineacion mas alla del ajuste de estilo; no hay evaluaciones de factualidad publicadas.
- Cobertura idiomatica limitada a ingles, chino y ruso; el castellano no esta declarado y el rendimiento en el sera el del base, sin garantias.
- Solo se publica una cuantizacion Q4_K_M; no hay opciones Q5, Q6, Q8 ni FP16 en este repositorio, lo que limita el ajuste fino de calidad frente a VRAM.
- La model card menciona proteccion de router MoE y pesos de drafter, conceptos que no aplican a un modelo denso como Llama 3.1 8B; parte del texto parece generico de la familia de recetas del autor y debe leerse con cautela.
- Licencia Apache 2.0 declarada, pero al derivar de Llama 3.1 conviene verificar la compatibilidad con los terminos de la licencia del modelo base antes de un uso comercial.
- El repositorio tiene 0 likes y 1.497 descargas en el momento de la consulta; la adopcion y la validacion por terceros son practicamente nulas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF
- Modelo padre (FP8): https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Organizacion Tenet Lab: https://huggingface.co/tenet-lab
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24845085
