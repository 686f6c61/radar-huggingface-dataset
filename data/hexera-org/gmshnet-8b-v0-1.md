# hexera-org/GmshNet-8B-v0.1

## Resumen

GmshNet-8B-v0.1 es un modelo de lenguaje de 8.918.026.240 parametros (~8,9B) publicado por la organizacion hexera-org, obtenido mediante ajuste fino de Ministral-3-8B-Reasoning-2512 de Mistral AI sobre el dataset GmshNet-SFT-193k. Su tarea concreta es generar scripts completos de Python para la API de Gmsh 5, la suite de generacion de mallas por elementos finitos mas utilizada en ingenieria computacional. El modelo razona la peticion mediante etiquetas think, expone un plan corto y entrega un unico script que escribe un fichero `mesh.msh`, ademas de corregir sus propios scripts a partir de los mensajes de error que devuelve Gmsh.

El modelo parte de una arquitectura Mistral 3 multimodal (image-text-to-text), pero solo se emplea la parte textual en la inferencia. Su relevancia practica radica en que automatiza una tarea de nicho con alta barrera de entrada: la construccion de geometrias CAD, la definicion de campos de refinado de malla y la asignacion de grupos fisicos para analisis por elementos finitos (FEA) o dinamica de fluidos computacional (CFD). Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y una version GGUF publicada en un repositorio aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 3 (transformers, multimodal image-text-to-text; en este modelo solo se usa la parte de texto) |
| Parametros totales | 8.918.026.240 (~8,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existe repositorio GGUF aparte (hexera-org/GmshNet-8B-v0.1-GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; repo de 33,1 GB) |

## Arquitectura y entrenamiento

El modelo se basa en Ministral-3-8B-Reasoning-2512 de Mistral AI, una arquitectura Mistral 3 de tipo transformer con codificador de vision integrado que la model card indica que se carga como modelo de imagen-texto mediante `AutoModelForImageTextToText`, aunque explicitamente "solo se usa la parte de texto". El ajuste fino se realizo sobre el dataset GmshNet-SFT-193k (193.000 ejemplos SFT, segun el nombre del dataset), orientado a generacion de codigo, refinado de mallas, geometria computacional, analisis por elementos finitos, CFD y computacion cientifica.

El entrenamiento introduce un flujo de razonamiento explicito con etiquetas think seguido de un plan breve y un unico script de Gmsh 5 que genera `mesh.msh`. El modelo se distribuye con un fichero `SYSTEM_PROMPT.txt` que reproduce el prompt de sistema empleado durante el ajuste, lo que sugiere un entrenamiento con plantilla de chat dedicada. No se dispone de informacion sobre numero total de tokens de entrenamiento, composicion del dataset, ni sobre tecnicas de alineacion adicionales (RLHF, DPO) mas alla del ajuste supervisado.

## Capacidades

- Generacion de codigo Python para la API de Gmsh 5, incluyendo creacion de geometrias 2D y 3D con el kernel OpenCASCADE.
- Razonamiento explicito mediante etiquetas think antes de emitir la respuesta.
- Planificacion en lenguaje natural seguida de un unico script ejecutable que escribe `mesh.msh`.
- Refinado de malla localizado (campos Distance, Threshold, Box, etc.) para capturar gradientes, como el caso de concentracion de tensiones alrededor de un agujero.
- Definicion de grupos fisicos (`addPhysicalGroup`) en dimensiones 1 y 2 para fronteras y dominios.
- Correccion iterativa del script a partir de los mensajes de error de Gmsh.
- Generacion de texto conversacional y de codigo general, heredada del modelo base.
- Capacidad multilingual limitada al ingles segun los metadatos del Hub.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso fuera del bucle de correccion de errores descrito.

## Casos de uso

- Generacion automatica de mallas FEA para ensayos de concentracion de tensiones: el modelo recibe la geometria (placa con agujero, redondeo, entalla) y devuelve un script Gmsh que crea el dominio, refina alrededor de la entalla con un campo Threshold y define grupos fisicos para aplicar cargas y condiciones de contorno en un solver externo.
- Preparacion de mallas CFD para simlaciones de flujo externo o interno: el modelo define la geometria, inserta capas limite o refinado en paredes y exporta `mesh.msh` listo para OpenFOAM, SU2 o CalculiX.
- Asistencia en scripts parametricos de ingenieria: el usuario describe una familia de geometrias (conductos, intercambiadores, alas) y el modelo produce codigo parametrizable con variables, facilitando barridos de parametros en pipelines de simulacion.
- Automatizacion de estudios de sensibilidad de malla: el modelo genera variantes del script con distintos tamanos caracteristicos (`MeshSizeMin`, `MeshSizeMax`) para comparar convergencia de resultados entre refinados.
- Depuracion de scripts Gmsh existentes: dado un script y el mensaje de error de Gmsh 5, el modelo identifica la causa (por ejemplo, curvas mal identificadas tras un corte booleano) y propone una version corregida.
- Integracion en pipelines de CI/CD para simulacion computacional: un bot que recibe una especificacion de geometria en formato textual o YAML, llama a GmshNet-8B y ejecuta el script generado como paso previo a la validacion de mallas.
- Docencia y formacion en metodos numericos: el modelo produce scripts comentados y con plan explicito, utiles como material didactico para aprender la API de Gmsh 5 sin partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, el modelo de 8,9B parametros requiere aproximadamente 18-20 GB de VRAM. En cuantizacion GGUF de 8 bits, en torno a 10-11 GB; en 4 bits, aproximadamente 6-7 GB (estimaciones derivadas del tamano de parametros, no publicadas por el autor).
- GPUs recomendadas para precision completa: NVIDIA A100, H100, L40S o dos RTX 4090.
- Cabe en GPU de consumo en cuantizacion: si, una RTX 4090 (24 GB) ejecuta el modelo en bfloat16 sin problemas; una RTX 3090 o 4080 tambien en bfloat16; una RTX 4090/3080 Ti de 16-24 GB o una RTX 4060 Ti de 16 GB puede ejecutar versiones GGUF de 8 o 4 bits.
- Opciones de despliegue: transformers (con `AutoModelForImageTextToText` y `dtype=torch.bfloat16`), llama.cpp, Ollama y cualquier servidor compatible con GGUF. Los endpoints de Hugging Face estan marcados como compatibles (`endpoints_compatible`). No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. La generacion tipica puede requerir hasta 12.000 tokens nuevos (`max_new_tokens=12000` en el ejemplo de la model card), por lo que la latencia dependera fuertemente de la longitud del razonamiento generado.

## Comparativa con modelos similares

No hay benchmarks publicados que permitan comparar directamente a GmshNet-8B-v0.1 con alternativas. La tabla siguiente recoge datos estructurales del modelo frente a su base y a configuraciones equivalentes.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| GmshNet-8B-v0.1 | 8,9B | no disponible | Apache 2.0 | Generacion de scripts Gmsh 5 y mallas |
| Ministral-3-8B-Reasoning-2512 (base) | ~8,9B | no disponible | segun Mistral AI | Razonamiento general multimodal |
| Modelos generalistas de ~8B (p. ej. Llama 3 8B, Qwen 2.5 7B) | 7-9B | 8k-128k segun modelo | Apache 2.0 / libre con condiciones | Proposito general; generacion de codigo sin especializacion en Gmsh |

No se dispone de datos de rendimiento que permitan ordenar estos modelos en tareas de generacion de mallas.

## Limitaciones y advertencias

- Idioma: los metadatos solo declaran ingles; las peticiones en castellano pueden producir respuestas inconsistentes o scripts con comentarios en ingles.
- Alucinacion de API: el modelo puede invocar metodos de Gmsh inexistentes o firmas incorrectas; es recomendable ejecutar siempre el script generado y usar el bucle de correccion de errores.
- Longitud de contexto no publicada: scripts muy largos o geometrias complejas pueden exceder la ventana efectiva.
- Salida de hasta 12.000 tokens: el ejemplo oficial reserva ese margen, lo que implica alto consumo de memoria en cache KV y latencia elevada en generacion sin decodificacion especulativa.
- Licencia Apache 2.0: sin restricciones conocidas para uso comercial, pero el modelo base de Mistral AI puede tener sus propias condiciones que conviene verificar.
- Incidentes de seguridad y sesgos: no se documentan analisis de sesgos ni de robustez frente a prompts adversarios.
- Uso de la vision: aunque la arquitectura es multimodal, la model card indica que solo se usa la parte de texto; no se garantiza el comportamiento del codificador de vision.
- Prompt de sistema: la model card recomienda cargar `SYSTEM_PROMPT.txt`; usar otro prompt puede degradar el formato de salida esperado.
- Correccion de errores: el mecanismo de auto-correccion descrito depende de recibir el mensaje de error de Gmsh; no es un bucle agentico autonomo comprobado y el autor no publica metricas de tasa de exito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hexera-org/GmshNet-8B-v0.1
- Repositorio GGUF: https://huggingface.co/hexera-org/GmshNet-8B-v0.1-GGUF
- Dataset de ajuste fino: https://huggingface.co/datasets/hexera-org/GmshNet-SFT-193k
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- DOI del modelo: https://doi.org/10.57967/hf/9191
