# mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1

## Resumen

Tenet-3B-Qwen2.5-Unslop-v1 es un ajuste fino del modelo Qwen2.5-3B-Instruct desarrollado por el investigador independiente mr-andrey-isachenko (laboratorio Tenet). El modelo aplica una tecnica propia denominada Lancet, descrita como cirugia de subespacios con doble proyeccion y preservacion de norma, orientada a eliminar comportamientos de rechazo y el estilo de respuesta generico (denominado "slop") del modelo base. El resultado se finaliza con un entrenamiento GRPO con compuertas y se exporta en FP8 (E4M3) listo para proveedores de inferencia.

El modelo resuelve un problema concreto: obtener un modelo de 3.085.938.688 parametros que responda de forma directa y sin rechazos innecesarios, manteniendo capacidad de tool calling, uso agentico y generacion de codigo, y que pueda desplegarse sin codigo personalizado ni `trust_remote_code`. Es relevante porque combina un tamano pequeno (apto para GPU de consumo) con un formato de pesos listo para vLLM, OpenRouter, GGUF y MLX.

La arquitectura subyacente es la del transformer decoder de Qwen2.5-3B-Instruct, con licencia Apache 2.0. La model card declara soporte para ingles, chino y ruso, y el autor publica cuantizaciones GGUF oficiales en un repositorio complementario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2), ajuste fino del base Qwen2.5-3B-Instruct |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 (E4M3) en el repo principal; GGUF oficiales IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 en repositorio complementario |
| Idiomas soportados | en, zh, ru (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder denso de 3.085.938.688 parametros. Sobre esa base se aplica el motor Lancet, que el autor describe como cirugia de subespacios bi-proyectada con preservacion de norma: se identifica una direccion de rechazo y se proyecta fuera del espacio de activaciones sin degradar la norma de los pesos, a diferencia de la ablacion ingenua. Posteriormente se realiza un ajuste con GRPO con compuertas (gated unslop GRPO), orientado a reducir respuestas de rechazo y estilo generico.

El autor menciona tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset. El checkpoint final se exporta en FP8 (E4M3) sin codigo personalizado, sin `auto_map` y sin necesidad de `trust_remote_code`, lo que facilita su integracion directa en vLLM y en proveedores de OpenRouter. La model card advierte que las cuantizaciones uniformes de terceros pueden degradar la ortogonalidad del subespacio Lancet y recomienda usar los GGUF oficiales protegidos por CKA.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y generacion de codigo, con etiquetas propias de la familia Qwen para instrucciones.
- Tool calling y function calling, segun las etiquetas del repositorio (tool-use, agentic).
- Soporte de flujos agenticos y razonamiento multi-paso.
- Capacidades multilingues en ingles, chino y ruso.
- Reduccion de rechazos y de estilo generico ("unslop"), con una tasa declarada de slop y rechazo del 0 % en EQ-Bench Creative Writing & Slop.
- Exportacion FP8 lista para vLLM y proveedores de inferencia.
- Compatibilidad con llama.cpp, Ollama y LM Studio mediante los GGUF oficiales.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con un tono directo y sin rechazos innecesarios, adecuado para flujos de soporte donde el modelo base tenderia a derivar al usuario a un humano de forma prematura.
- Generacion de codigo en produccion: al soportar tool calling y estar disponible en FP8 para vLLM, puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias con baja latencia.
- Agentes automatizados: sus capacidades agenticas y de razonamiento multi-paso permiten encadenar llamadas a herramientas en tareas de automatizacion de back-office, como consultas a bases de datos o gestion de tickets.
- Asistencia en SQL e incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en consultas SQL y resolucion de incidentes, util para asistentes de operaciones o analitica interna.
- Despliegue en GPU de consumo: con cuantizaciones GGUF de 4 a 8 bits, el modelo cabe en tarjetas de 8-16 GB, lo que permite prototipado local en estaciones de trabajo sin infraestructura dedicada.
- Generacion creativa y redaccion: la tasa declarada de slop y rechazo del 0 % en EQ-Bench lo hace util para tareas de escritura donde se busca un estilo menos formulaico.
- Procesamiento multilingue en ingles, chino y ruso: adecuado para equipos que necesitan un unico modelo pequeno para contenido en esos tres idiomas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente), evaluados con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,6 |
| IFEval | Instruction-level Strict Accuracy | 0,666667 |
| GSM8K | Strict Match | 0,0 |
| GSM8K | Accuracy | 0,0 |
| GSM8K | Flexible Extract | 0,45 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,0 |

El autor tambien cita una evaluacion de terceros (Model Fight, Card 16, 2026-11-20) en la que el modelo queda primero de su division con 90 HP, 22/22 artefactos clasificables, 21/22 escapes de House y 4/4 escapes APEX, por delante de Qwen3-0.6B, Llama-3.2-1B, Gemma-3-4B, DeepSeek-R1-1.5B y SmolLM3-3B. Estos resultados no estan verificados de forma independiente en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en FP8, aproximadamente 3,1 GB de pesos mas overhead de activaciones y KV cache; en Q4_K_M, alrededor de 2 GB de pesos; en Q8_0, unos 3,3 GB. El repo completo ocupa 8,3 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en vLLM con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en FP8 o GGUF.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando GGUF Q4_K_M o Q5_K_M; en 16 GB con margen para contexto amplio.
- Opciones de despliegue: vLLM (formato FP8), llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF:Q4_K_M`), LM Studio, MLX y proveedores de OpenRouter.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-3B-Qwen2.5-Unslop-v1 | 3.085.938.688 | no disponible | Apache 2.0 | Ajuste con de-rechazo y de-slop, FP8 y GGUF oficiales |
| Qwen2.5-3B-Instruct (base) | 3.085.938.688 | no disponible | Apache 2.0 | Modelo original sin cirugia Lancet; referencia directa |
| Llama-3.2-1B-Instruct | ~1.240 millones | no disponible | Llama 3.2 Community License | Menor tamano, citado como ancla en la evaluacion del autor |
| SmolLM3-3B | ~3.000 millones | no disponible | Apache 2.0 | Tamano comparable, citado como ancla en la evaluacion del autor |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; deben tomarse con cautela.
- El rendimiento en matematicas es bajo: GSM8K strict match y accuracy son 0,0, con solo 0,45 en extraccion flexible. No es adecuado para tareas aritmeticas o de razonamiento cuantitativo.
- La cirugia de de-rechazo puede aumentar el riesgo de generar contenido que el modelo base rechazaria; conviene evaluar el comportamiento en dominios sensibles antes de produccion.
- Riesgo de alucinacion inherente a un modelo de 3B; no se han publicado evaluaciones de factualidad.
- La longitud de contexto no esta documentada en la informacion disponible; no asumir la ventana del base sin verificarla.
- Los idiomas declarados son ingles, chino y ruso; el soporte de castellano no esta garantizado.
- Las cuantizaciones uniformes de terceros pueden degradar el subespacio Lancet; el autor recomienda usar los GGUF oficiales.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo tras la modificacion.
- Proyecto de un solo investigador, con un unico like y sin validacion externa amplia; la madurez del ecosistema es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Space de auditoria FP8 y abliteration: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Coleccion Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Model Fight Card 16: https://onlymodels.gg/cards/2026-11-20.html
- Datos de la tarjeta: https://onlymodels.gg/data/card-2026-11-20.json
- Discusion con tabla de benchmarks: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1/discussions/1
- DOI: https://doi.org/10.5281/zenodo.24845085
