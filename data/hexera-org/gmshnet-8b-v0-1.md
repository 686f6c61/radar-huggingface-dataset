# hexera-org/GmshNet-8B-v0.1

## Resumen

GmshNet-8B-v0.1 es un modelo de lenguaje denso, decoder-only, de aproximadamente 7.615 millones de parámetros, desarrollado por hexera-org y publicado bajo licencia Apache 2.0. Está especializado en la generación de scripts de mallado para Gmsh 4.x, la herramienta de código abierto para generación de mallas en geometría computacional, análisis por elementos finitos (FEA) y dinámica de fluidos computacional (CFD). El modelo parte de la familia Qwen2 y ha sido afinado específicamente para producir scripts Gmsh estructurados, con análisis previo mediante razonamiento paso a paso.

La propuesta de valor es concreta: convertir una descripción en lenguaje natural de una geometría y unos requisitos de mallado en un script Gmsh ejecutable, con justificación del enfoque de mallado. Esto cubre un nicho real en ingeniería computacional, donde la escritura manual de scripts `.geo` es propensa a errores y requiere conocimiento experto de la API de Gmsh. El modelo emplea etiquetas think para exponer su razonamiento antes de emitir el script final, y espera la entrada envuelta en la etiqueta `gmsh_instruction`.

El modelo es de uso conversacional, está entrenado únicamente en inglés y se distribuye en formato safetensors con un tamaño de repositorio de 15,2 GB. Su adopción es todavía muy incipiente (34 descargas, 2 likes en el momento de la consulta), lo que refleja un proyecto de nicho orientado a un dominio muy específico más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; pesos publicados en safetensors (fp16/bf16 presumiblemente) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

GmshNet-8B-v0.1 es un transformer decoder-only denso de 8B parámetros construido sobre la arquitectura Qwen2, según indican los tags del repositorio (`qwen2`). El modelo incorpora una plantilla de chat propia (`chat_template.jinja`) y sigue el formato de conversación con tokens especiales estilo ChatML (`<|im_start|>`, `<|im_end|>`). La entrada se estructura envolviendo la petición del usuario en la etiqueta `gmsh_instruction`, y el modelo genera primero un bloque de razonamiento delimitado por etiquetas think y después un bloque de respuesta con el script completo.

La model card describe el modelo como afinado (fine-tuned) para generación de código, razonamiento y tareas de mallado, pero no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica la longitud de contexto nativa. La innovación principal declarada es el razonamiento en cadena (chain-of-thought) aplicado a la descomposición de tareas de mallado: análisis de requisitos geométricos, elección de estrategia de mallado, definición de campos de tamaño y generación del script Gmsh.

## Capacidades

- Generación de scripts Gmsh 4.x completos y ejecutables (geometría, line loops, superficies, campos de malla, grupos físicos).
- Razonamiento estructurado en cadena antes de emitir la respuesta final, con etiquetas think.
- Análisis de requisitos geométricos y de mallado a partir de descripciones en lenguaje natural.
- Aplicación de estrategias de refinamiento de malla mediante campos de tamaño (Distance, Threshold, Attractor).
- Definición de grupos físicos para su uso posterior en análisis FEM/CFD.
- Generación de código en el dominio específico de Gmsh; los tags indican también capacidades generales de code-generation.
- Modo conversacional multi-turno mediante plantilla de chat ChatML.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Automatización de mallado en preprocesado FEA: el modelo traduce una descripción de geometría (por ejemplo, una placa con taladro) en un script `.geo` con grupos físicos listos para exportar a un solver, reduciendo el tiempo de preparación manual.
- Generación de plantillas parametrizadas: a partir de una petición genérica, el modelo produce scripts con variables de geometría y tamaño de malla al principio, fáciles de reutilizar y modificar por lotes.
- Docencia y formación en Gmsh: el bloque de razonamiento explica paso a paso por qué se elige una estrategia de mallado, lo que sirve como material didáctico para ingenieros que aprenden la API de Gmsh.
- Prototipado rápido de casos CFD: para geometrías sencillas (conductos, perfiles, cavidades), el modelo genera mallas 2D con refinamiento localizado que pueden validarse y ajustarse antes de escalar a 3D.
- Asistente en entornos de ingeniería asistida: integrado en un chat interno, ayuda a ingenieros a escribir o depurar scripts Gmsh sin consultar la documentación completa de la API.
- Estandarización de scripts en equipos: el modelo puede generar scripts homogéneos siguiendo convenciones internas de nombrado de grupos físicos y parámetros de malla, si se le indica en la petición.
- Generación de casos de test de mallado: útil para crear variantes de una geometría con distintos niveles de refinamiento y comparar convergencia en pipelines de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 15-16 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 20-24 GB de VRAM.
- En cuantización de 8 bits: aproximadamente 8-9 GB de VRAM para pesos; en 4 bits, en torno a 4,5-5 GB, aunque la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en producción con contexto largo y concurrencia; RTX 4090 (24 GB) para fp16 en una sola GPU con lotes pequeños.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 con cuidado en la longitud de contexto, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (el quickstart oficial usa `AutoModelForCausalLM` con `torch_dtype=torch.float16` y `device_map="auto"`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente vLLM por compatibilidad con arquitectura Qwen2. No se documenta soporte oficial de llama.cpp u Ollama, aunque la arquitectura Qwen2 suele ser convertible a GGUF.
- Latencia y throughput: no disponibles; la generación de scripts completos con `max_new_tokens=2000` implica respuestas largas y, por tanto, mayor tiempo de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GmshNet-8B-v0.1 | ~7,6 B | No disponible | Scripts Gmsh / mallado | Apache 2.0 | Hugging Face (hexera-org) |
| Qwen2.5-Coder-7B | ~7,6 B | 32k (128k en variantes) | Código general | Apache 2.0 | Hugging Face (Qwen) |
| CodeLlama-7B | ~6,7 B | 16k | Código general | Llama 2 custom | Hugging Face (Meta) |
| DeepSeek-Coder-6.7B | ~6,7 B | 16k | Código general | DeepSeek license | Hugging Face (deepseek-ai) |

La comparación es aproximada: no existen benchmarks públicos de GmshNet-8B-v0.1 frente a estos modelos en tareas de mallado. Los modelos de código general probablemente generan scripts Gmsh plausibles pero sin el razonamiento estructurado ni la especialización en campos de malla y grupos físicos que declara GmshNet. A cambio, GmshNet está limitado al inglés y a un dominio muy estrecho.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinación en la API de Gmsh: puede generar comandos inexistentes, sintaxis obsoleta o parámetros inconsistentes; todo script debe validarse ejecutándolo con Gmsh antes de usarlo en producción.
- No se documenta la longitud de contexto; scripts largos o conversaciones multi-turno extensas pueden truncarse.
- No hay información sobre sesgos, datos de entrenamiento ni procesos de alineación (RLHF/DPO), lo que dificulta evaluar riesgos.
- La adopción es mínima (34 descargas), por lo que no existe una comunidad amplia que haya validado el modelo en producción.
- Aunque la licencia Apache 2.0 permite uso comercial, la responsabilidad de validar la corrección de los scripts generados recae en el usuario.
- Requiere cargar la plantilla de chat desde `chat_template.jinja` y usar `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene revisarlo antes en entornos sensibles.
- El formato de entrada esperado (`<gmsh_instruction>...</gmsh_instruction>`) es específico y debe respetarse para obtener resultados representativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hexera-org/GmshNet-8B-v0.1
- DOI asociado: https://doi.org/10.57967/hf/9191
- Gmsh (herramienta objetivo): https://gmsh.info/
- Documentación de Gmsh: https://gmsh.info/doc/texinfo/gmsh.html
