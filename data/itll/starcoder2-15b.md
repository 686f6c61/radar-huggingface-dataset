# ITLL/starcoder2-15b

## Resumen

StarCoder2-15B es un modelo de lenguaje especializado en generacion de codigo desarrollado por el proyecto BigCode (colaboracion entre Hugging Face y ServiceNow), con una variante redistribuida en el Hub bajo el identificador ITLL/starcoder2-15b. Se trata de un transformer decoder-only de 15.957.889.024 parametros entrenado sobre mas de 600 lenguajes de programacion extraidos de The Stack v2, con peticiones de opt-out excluidas. Resuelve el problema de la generacion y completado de codigo en contextos de repositorio, incluyendo la capacidad de rellenar huecos (fill-in-the-middle) en medio de un fichero.

La arquitectura incorpora Grouped Query Attention, una ventana de contexto de 16.384 tokens con sliding window attention de 4.096 tokens y entrenamiento con objetivo FIM sobre mas de 4 billones de tokens. El modelo fue entrenado con el framework NVIDIA NeMo sobre el supercomputador NVIDIA Eos (DGX H100), lo que lo situa en la gama de modelos de codigo de tamano medio-alto con requisitos de hardware considerables.

Es relevante ahora porque representa una de las pocas familias de modelos de codigo con licencia abierta (BigCode OpenRAIL-M) que cubre un espectro amplio de lenguajes, y porque su ventana de 16K tokens permite tareas de completado en contexto de repositorio que modelos mas pequenos no abordan. No obstante, es un modelo base: no ha sido ajustado por instrucciones, por lo que su uso directo como asistente conversacional requiere fine-tuning o prompting cuidadoso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Grouped Query Attention (GQA) |
| Parametros totales | 15.957.889.024 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (sliding window attention de 4.096 tokens) |
| Tipos de cuantizacion | bfloat16, float16, int8 (bitsandbytes), int4 (bitsandbytes) |
| Idiomas soportados | 600+ lenguajes de programacion; idiomas naturales no especificados |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors (repo de 63,8 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con Grouped Query Attention, una eleccion que reduce el coste de memoria de la KV-cache frente a multi-head attention clasica y facilita el despliegue con contextos largos. La ventana de contexto es de 16.384 tokens, pero la atencion utiliza sliding window de 4.096 tokens, de modo que cada token atiende solo a los 4.096 anteriores. Esta combinacion permite procesar secuencias largas con coste de atencion acotado, a costa de perder dependencias mas alla de la ventana deslizante.

El entrenamiento se realizo sobre mas de 4 billones de tokens de The Stack v2, un corpus filtrado por licencias permisivas y codigo sin licencia, con peticiones de opt-out excluidas. Se empleo el objetivo Fill-in-the-Middle (FIM), que entrena al modelo a predecir el contenido intermedio entre un prefijo y un sufijo, habilitando tareas de completado en el centro de un fichero. El entrenamiento se ejecuto con el framework NVIDIA NeMo sobre el supercomputador NVIDIA Eos, construido con sistemas DGX H100. No se documenta en la informacion disponible el uso de RLHF, DPO ni fases de alineacion por instrucciones; se trata, por tanto, de un modelo base.

## Capacidades

- Generacion de codigo en mas de 600 lenguajes de programacion, con especial cobertura de Python, JavaScript, TypeScript, Java, C++, Go, Rust y SQL.
- Completado de codigo en contexto de repositorio gracias a la ventana de 16.384 tokens.
- Fill-in-the-Middle: relleno de huecos entre prefijo y sufijo, util para autocompletado en editores.
- Razonamiento sobre codigo: inferencia de salida esperada (CruxEval-I) y comprension de fragmentos.
- Generacion de codigo para ciencia de datos y librerias (DS-1000).
- Razonamiento matematico asistido por programa (GSM8K con PAL).
- No soporta tool calling ni function calling de forma nativa (modelo base sin ajuste por instrucciones).
- No soporta agentes multi-paso ni modo thinking de forma nativa.
- Capacidades multilingues en lenguajes naturales: no disponibles en la informacion proporcionada.

## Casos de uso

- Autocompletado en editores de codigo: integrado como motor de FIM en plugins tipo VS Code o Neovim, el modelo rellena el hueco entre el prefijo y el sufijo del fichero, aprovechando la ventana de 4.096 tokens de sliding attention para mantener coherencia local.
- Completado de funciones a nivel de repositorio: con 16K tokens de contexto, el modelo puede recibir varios ficheros relevantes y generar una funcion que respete las firmas y tipos existentes, util para tareas de refactorizacion asistida.
- Generacion de tests unitarios: dado un modulo Python o JavaScript, el modelo produce casos de prueba siguiendo el estilo del repositorio, lo que acelera la cobertura en proyectos con poca disciplina de testing.
- Traduccion entre lenguajes de programacion: al haber sido entrenado sobre mas de 600 lenguajes, puede convertir fragmentos entre Python, Java, Go o Rust, aunque requiere revision humana por posibles errores idiomaticos.
- Generacion de codigo para analisis de datos: el modelo rinde en DS-1000 (33,8 pass@1), por lo que es adecuado para producir scripts de pandas, numpy o matplotlib a partir de descripciones o de fragmentos existentes.
- Fine-tuning especifico de dominio: al ser un modelo base con licencia OpenRAIL-M, se puede ajustar sobre un corpus interno (por ejemplo, codigo de una empresa) para crear un asistente especializado, usando el script de fine-tuning del repositorio oficial de StarCoder2.
- Relleno de documentacion tecnica y docstrings: el modelo puede generar docstrings y comentarios a partir del codigo, integrable en pipelines de CI para mantener documentacion actualizada.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| HumanEval | pass@1 | 46,3 |
| HumanEval+ | pass@1 | 37,8 |
| CruxEval-I | pass@1 | 48,1 |
| DS-1000 | pass@1 | 33,8 |
| GSM8K (PAL) | accuracy | 65,1 |
| RepoBench-v1.1 | edit-similarity | 74,08 |

## Requisitos de hardware

- VRAM en bfloat16: aproximadamente 32,3 GB (footprint reportado de 32.251,33 MB), por lo que no cabe en GPUs consumer de 24 GB sin cuantizar.
- VRAM en int8 (bitsandbytes): aproximadamente 16,9 GB, cabe en una RTX 4090 de 24 GB.
- VRAM en int4 (bitsandbytes): aproximadamente 9,2 GB, cabe en GPUs consumer de 12 GB o superiores.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB para precision completa; RTX 4090 (24 GB) para int8; RTX 3090/4080 para int4.
- Despliegue: transformers con accelerate y device_map="auto", bitsandbytes para cuantizacion, text-generation-inference (TGI) segun los tags del Hub, y llama.cpp/Ollama para formatos GGUF si se convierten los pesos (no se distribuye GGUF en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StarCoder2-15B (ITLL) | 15,96 B | 16.384 | 46,3 | bigcode-openrail-m | Hugging Face |
| StarCoder2-7B | 7 B | 16.384 | no disponible en la informacion | bigcode-openrail-m | Hugging Face |
| StarCoder2-3B | 3 B | 16.384 | no disponible en la informacion | bigcode-openrail-m | Hugging Face |
| CodeLlama-13B | 13 B | 16.384 | no disponible en la informacion | Llama 2 custom | Hugging Face |

La comparativa se limita a la familia StarCoder2 y a CodeLlama por ser los modelos de codigo abiertos de tamano comparable mas extendidos; no se dispone en la informacion proporcionada de resultados de HumanEval para las variantes 7B y 3B ni para CodeLlama-13B, por lo que no se incluyen cifras no verificadas.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: comandos como "escribe una funcion que calcule la raiz cuadrada" no funcionan bien sin fine-tuning o prompting few-shot.
- Riesgo de alucinacion de APIs, funciones y librerias inexistentes, especialmente en lenguajes poco representados en el corpus.
- Puede reproducir codigo verbatim del dataset de entrenamiento; la licencia del codigo generado puede exigir atribucion u otros requisitos que deben respetarse.
- La sliding window attention de 4.096 tokens limita la coherencia efectiva a esa ventana, aunque el contexto nominal sea de 16.384 tokens.
- Sesgos derivados del corpus de GitHub: infrarepresentacion de lenguajes minoritarios, dominancia de patrones de codigo de proyectos populares y posibles sesgos de estilo.
- Licencia BigCode OpenRAIL-M: permite uso comercial con restricciones de uso (prohibicion de usos daninos descritos en el anexo de la licencia); requiere revision legal antes de despliegue en produccion.
- No se documentan capacidades multilingues en lenguajes naturales ni soporte de vision, audio o tool calling.
- El repositorio ITLL/starcoder2-15b no registra descargas ni likes en el momento de la consulta, por lo que su mantenimiento y procedencia de los pesos conviene verificarlos frente al repositorio oficial bigcode/starcoder2-15b.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ITLL/starcoder2-15b
- Modelo oficial: https://huggingface.co/bigcode/starcoder2-15b
- Paper: https://huggingface.co/papers/2402.19173
- Proyecto BigCode: https://www.bigcode-project.org
- Dataset The Stack v2: https://huggingface.co/datasets/bigcode/the-stack-v2-train
- Repositorio GitHub de StarCoder2: https://github.com/bigcode-project/starcoder2
- Paper Grouped Query Attention: https://arxiv.org/abs/2305.13245
- Paper contexto largo: https://arxiv.org/abs/2205.14135
- Paper sliding window attention: https://arxiv.org/abs/2004.05150v2
- Paper Fill-in-the-Middle: https://arxiv.org/abs/2207.14255
- NVIDIA NeMo Framework: https://www.nvidia.com/en-us/ai-data-science/generative-ai/nemo-framework/
- NVIDIA Eos Supercomputer: https://blogs.nvidia.com/blog/eos/
- NVIDIA DGX H100: https://www.nvidia.com/en-us/data-center/dgx-h100/
- Contacto: contact@bigcode-project.org
