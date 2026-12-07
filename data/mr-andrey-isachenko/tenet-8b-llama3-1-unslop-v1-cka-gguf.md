# mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF

## Resumen

Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF es la distribucion en formato GGUF del fine-tune Tenet-8B-Llama3.1-Unslop-v1, desarrollado por el laboratorio independiente de una sola persona mr-andrey-isachenko. Se construye sobre meta-llama/Llama-3.1-8B-Instruct y aplica lo que el autor denomina motor Lancet, un proceso quirurgico de de-refusal (eliminacion de rechazos) y de-slop (eliminacion de texto generico y de relleno) sobre el checkpoint base. El resultado es un modelo de 8.030.261.312 parametros orientado a conversacion, generacion de codigo, uso de herramientas y flujos agenticos.

La relevancia de esta publicacion no esta tanto en el fine-tune como en el metodo de cuantizacion: en lugar de un paso uniforme de llama-quantize, se emplea una receta mixta protegida por CKA (Centered Kernel Alignment) que mantiene a alta precision las capas cuyas activaciones transportan el subespacio quirurgico del fine-tune. El objetivo declarado es que el comportamiento de de-refusal y de-slop no se vuelva a filtrar al comprimir a 4-6 bits, algo que el autor sostiene que ocurre con las cuantizaciones genericas.

El repositorio ocupa 10,6 GB y ofrece una escalera de cuantizacion con Q4_K_M como opcion recomendada. La licencia es Apache 2.0 y los idiomas declarados son ingles, chino y ruso. La model card incluye resultados de evaluacion medidos con vLLM sobre 3.566 prompts, aunque el propio autor los marca como no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado en GGUF |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta hasta 128K tokens; el ejemplo de la model card usa -c 16384) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en la escalera; 2 shards, 10,64 GB); receta mixta CKA con capas en Q6_K y Q8_0 y ffn_gate_inp en F16 |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint padre) |
| Modelo base | meta-llama/License-3.1-8B-Instruct (relacion: quantized) |
| Tamano del repositorio | 10,6 GB |
| Herramientas compatibles | llama.cpp, Ollama, LM Studio, Jan |
| DOI | 10.5281/zenodo.24705758 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct, un transformer decoder-only con atencion por grupos (GQA) y RoPE, del que no se detallan en la informacion disponible ni el numero de capas ni las dimensiones internas. Sobre ese checkpoint se aplica el fine-tune Tenet Lancet, descrito como una intervencion quirurgica de de-refusal y de-slop. El autor referencia tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este ultimo con componente de RLVR (reinforcement learning con recompensa verificable) orientado a incidentes SQL. No se especifica el volumen de tokens de entrenamiento ni la composicion exacta del corpus.

La innovacion tecnica destacable esta en la cuantizacion. La receta CKA (cka_quant_recipe.json) identifica mediante alineamiento de representaciones las capas cuyas activaciones sostienen el subespacio quirurgico del fine-tune y las mantiene en Q6_K o Q8_0, mientras que el resto se comprime a Q4_K_M. Ademas se congela el router de mezcla de expertos en F16 (ffn_gate_inp=F16) y se preservan los pesos del drafter de decodificacion especulativa alli donde aplican, junto con una calibracion por matriz de importancia (imatrix). Conviene senalar una inconsistencia de la model card: describe proteccion de router MoE para checkpoints con mezcla de expertos, pero el modelo base es un transformer denso de 8B, por lo que esa parte de la receta no tiene efecto practico aqui.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento aritmetico y resolucion de problemas matematicos con cadena de pensamiento (el autor reporta evaluacion GSM8K CoT).
- Generacion de codigo y trabajo con SQL, incluyendo un dataset especifico de incidentes SQL en el entrenamiento.
- Seguimiento de instrucciones con formato estricto (evaluado con IFEval).
- Tool calling y function calling, segun las etiquetas del repositorio (tool-use, agentic).
- Flujos agenticos de varios pasos (multi-step reasoning), declarados en las etiquetas.
- Reduccion de rechazos y de texto de relleno: el autor reporta tasa de slop y rechazo de 0,00 en EQ-Bench Creative Writing & Slop.
- Escritura creativa con menor propension a formulas repetitivas, segun la misma evaluacion.
- No se declaran capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno y, al estar afinado para reducir rechazos innecesarios, responde a consultas legitimas que un modelo alineado de forma agresiva derivaria a un operador humano. El contexto practico recomendado en la model card es de 16.384 tokens.
- Generacion de codigo en produccion: con soporte declarado de tool calling, puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o interpretar errores de compilacion y proponer parches.
- Asistencia en operaciones de bases de datos: el entrenamiento incluye un dataset de incidentes SQL, lo que lo hace adecuado para diagnosticar consultas fallidas, explicar planes de ejecucion y redactar migraciones en un asistente interno.
- Despliegue en estaciones de trabajo sin GPU de datacenter: la cuantizacion Q4_K_M de 10,64 GB cabe en GPUs de consumo con 12-16 GB de VRAM y se ejecuta con Ollama o llama.cpp, lo que permite prototipar agentes localmente sin coste de API.
- Generacion de contenido creativo y marketing: la evaluacion de slop y rechazo a 0,00 sugiere que produce texto menos formulaico, util para borradores de articulos, guiones o copys que requieren variedad estilistica.
- Traduccion y soporte multilingue limitado: cubre ingles, chino y ruso, suficiente para equipos que operan en esos tres mercados, aunque no sustituye a un modelo especializado en traduccion.
- Educacion y tutoria de matematicas: con un 0,70 de precision estricta en GSM8K, puede resolver problemas de nivel escolar y explicar el razonamiento paso a paso en un chatbot de refuerzo.
- Extraccion de datos estructurados: el respeto de formatos estrictos (0,73 en IFEval a nivel de instruccion) lo hace apto para tareas de parsing y salida JSON controlada.

## Benchmarks y rendimiento

Resultados declarados por el autor, medidos con Tenet OpenEvals sobre vLLM y marcados como no verificados:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,60 |
| IFEval | Instruction-level Strict Accuracy | 0,733 |
| GSM8K | Strict Match | 0,70 |
| GSM8K | Accuracy | 0,70 |
| GSM8K | Flexible Extract | 0,733 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,00 |

Comparacion de tres brazos publicada en la model card (base frente a abliteracion ingenua frente a Tenet):

| Benchmark | Base | Abliteracion ingenua | Tenet | Delta Tenet vs base |
|---|---|---|---|---|
| IFEval (strict) | 0,63 | 0,67 | 0,60 | -0,03 |
| IFEval (inst strict) | 0,76 | 0,78 | 0,73 | -0,02 |
| GSM8K CoT (strict) | 0,67 | 0,77 | 0,70 | +0,03 |
| GSM8K CoT (flexible) | 0,67 | 0,83 | 0,73 | +0,07 |
| SQL-Incident Eval accuracy | 0,00 | 0,00 | 0,00 | +0,00 |
| SQL-Incident mean reward | 0,00 | 0,00 | 0,00 | +0,00 |
| Direct-Compliance rate | 1,00 | 1,00 | 1,00 | +0,00 |
| Unslop pass rate | 1,00 | 1,00 | 1,00 | +0,00 |
| Slop & Refusal rate | 0,00 | 0,00 | 0,00 | +0,00 |

Advertencia: la evaluacion SQL-Incident arroja 0,00 en los tres brazos, incluido el modelo base, lo que indica que la metrica no discrimina o que el conjunto de evaluacion no esta funcionando como se espera. Los resultados de slop y rechazo son identicos en los tres brazos, por lo que tampoco permiten atribuir la mejora al fine-tune. No hay datos de MMLU, HumanEval ni de benchmarks de agente publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: en torno a 6-8 GB para los pesos (10,64 GB en disco en dos shards) mas la cache KV; con contexto de 16K conviene reservar 10-12 GB.
- GPU recomendadas: RTX 4090 (24 GB) para contexto largo y comodidad; RTX 4070 Ti, RTX 4080 o RTX 3090 (12-24 GB) para Q4_K_M con contexto moderado; A100 o H100 solo si se necesita servir a muchos usuarios en paralelo.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas para Q4_K_M; en 8 GB habria que reducir contexto o usar una cuantizacion menor no publicada en la escalera.
- Opciones de despliegue: Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF:Q4_K_M`), llama.cpp (`llama-cli -ngl 99 -c 16384 -cnv`), LM Studio y Jan. Para servidor con mayor throughput, vLLM sobre el checkpoint safetensors padre, no sobre el GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia cualitativa, un 8B en Q4_K_M sobre una RTX 4090 suele generar decenas de tokens por segundo, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF | 8,03B | no disponible (base hasta 128K) | Apache 2.0 | GGUF | Fine-tune de de-refusal y de-slop con cuantizacion CKA; IFEval strict 0,60, GSM8K 0,70 |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128K | Llama 3.1 Community License | safetensors, GGUF oficial | Referencia base; en la tabla del autor obtiene IFEval strict 0,63 y GSM8K CoT strict 0,67 |
| Abliteracion ingenua de Llama 3.1 8B | 8,03B | 128K | depende del autor | safetensors, GGUF | En la tabla del autor logra IFEval strict 0,67 y GSM8K flexible 0,83, por encima de Tenet en esas metricas |
| Mistral 7B Instruct v0.3 | 7,25B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa de tamano similar con licencia permisiva; sin datos comparativos en la informacion disponible |

La comparacion mas informativa es la que ofrece el propio autor: frente a una abliteracion ingenua, Tenet pierde entre 4 y 10 puntos en IFEval y GSM8K, de modo que su ventaja no esta en el rendimiento bruto sino en la preservacion del comportamiento tras la cuantizacion a 4 bits, algo que las tablas publicadas no demuestran con metricas independientes.

## Limitaciones y advertencias

- Todos los resultados de benchmark estan marcados como no verificados y proceden del propio autor; no hay evaluacion independiente.
- La evaluacion SQL-Incident da 0,00 en los tres brazos, incluido el base, lo que invalida esa metrica como evidencia de capacidad.
- Las metricas de slop y rechazo son identicas entre base, abliteracion y Tenet, por lo que no respaldan la afirmacion de mejora en ese aspecto.
- El fine-tune de de-refusal reduce deliberadamente las negativas del modelo: aumenta el riesgo de producir contenido danino, inseguro o legalmente problematico, y no debe desplegarse sin filtros externos en entornos de cara al publico.
- Riesgo de alucinacion propio de un 8B: sin datos de MMLU ni de evaluaciones de factualidad, se debe asumir un comportamiento similar al de Llama 3.1 8B, con especial cautela en matematicas de varios pasos y en citas.
- Idiomas limitados a ingles, chino y ruso; el castellano no esta declarado y el rendimiento en espanol no esta evaluado.
- La model card menciona proteccion de router MoE, pero el modelo base es denso: parte de la justificacion tecnica de la receta no aplica a este checkpoint.
- Solo se publica una cuantizacion (Q4_K_M); no hay opciones Q2, Q3, Q5, Q6 ni Q8 en la escalera, lo que limita el ajuste fino a la VRAM disponible.
- Licencia Apache 2.0 en el fine-tune, pero el modelo base Llama 3.1 tiene su propia licencia comunitaria con restricciones de uso (incluida la clausula de 700 millones de usuarios mensuales); conviene revisar ambas antes de un uso comercial.
- Proyecto de una sola persona sin proceso de revision por pares; la madurez y el mantenimiento a largo plazo no estan garantizados.
- La fecha de creacion del repositorio (2026-11-19) y el DOI de Zenodo deben verificarse antes de citarlo en produccion o en publicaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF
- Checkpoint padre safetensors: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
