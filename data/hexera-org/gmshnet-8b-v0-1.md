# hexera-org/GmshNet-8B-v0.1

## Resumen

GmshNet-8B-v0.1 es un modelo de razonamiento de 8.000 millones de parametros especializado en generar scripts completos de Python para la API de Gmsh 5, la herramienta de codigo abierto de generacion de mallas de elementos finitos. Lo desarrolla hexera-org y se obtiene por ajuste fino supervisado (SFT) de Ministral-3-8B-Reasoning-2512 sobre el dataset GmshNet-SFT-193k, de 193.000 ejemplos.

El modelo resuelve un cuello de botella concreto del preprocesado en CAE: traducir una descripcion en lenguaje natural de una geometria y unos requisitos de malla (tamanos, refinamiento local, capas limite, grupos fisicos) en un script ejecutable que produce un fichero `mesh.msh` valido. Emite primero un bloque de razonamiento con etiquetas think, despues un plan breve y un unico script, y es capaz de corregir su propia salida a partir de los mensajes de error de Gmsh.

Su relevancia en el momento actual es doble: por un lado cubre un nicho de "IA para ciencia e ingenieria" (FEA, CFD, FEM/FVM) poco atendido por modelos generalistas; por otro, al estar construido sobre Ministral 3 hereda una arquitectura multimodal con codificador de vision, aunque la model card indica que en GmshNet v0.1 solo se utiliza la parte de texto. La licencia Apache 2.0 y la publicacion de pesos en safetensors y GGUF facilitan tanto el despliegue en servidor como en estaciones de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Ministral 3 (mistral3), con codificador de vision en el modelo base; en esta variante solo se usa la parte de texto |
| Parametros totales | 8.000 millones (nomenclatura 8B; recuento no verificado) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (pesos publicados); versiones GGUF en el repositorio GmshNet-8B-v0.1-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

Otros datos relevantes: ID `hexera-org/GmshNet-8B-v0.1`, pipeline `text-generation`, tamano del repositorio 33,1 GB, libreria `transformers` (se recomienda `transformers>=5`), `mistral-common` y `accelerate`.

## Arquitectura y entrenamiento

GmshNet-8B-v0.1 es un ajuste fino de Ministral-3-8B-Reasoning-2512, un modelo de la familia Mistral con encoder de vision. El autor indica que, aunque se carga con `AutoModelForImageTextToText`, unicamente se emplea el componente de texto. El modelo conserva el esquema de razonamiento del base: genera una traza de cadena de pensamiento dentro de etiquetas think, seguida de un plan corto y de un unico script de Python.

El entrenamiento es supervisado (SFT), realizado con LoRA/PEFT sobre el dataset hexera-org/GmshNet-SFT-193k, compuesto por 193.000 ejemplos de peticiones de mallado y sus scripts correspondientes. No se publican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases adicionales de RLHF o DPO. La model card si describe el prompt de sistema con el que fue entrenado, distribuido como fichero `SYSTEM_PROMPT.txt` en el repositorio, que debe usarse para obtener el formato de salida esperado. El autor afirma que el modelo puede reparar sus scripts a partir de los mensajes de error de Gmsh, lo que sugiere inclusión de ejemplos de trazas de error y correcciones en el dataset.

## Capacidades

- Generacion de scripts completos de Python contra la API de Gmsh 5, orientados a producir `mesh.msh`.
- Razonamiento explicito mediante etiquetas think antes de emitir el plan y el codigo.
- Geometria 2D y 3D: superficies y volumenes, mallas tetraedricas, hexaedricas, triangulares y cuadrangulares.
- Control de tamanos de malla: campos de tamano, refinamiento local, capas limite.
- Uso del kernel OCC/OpenCascade: creacion de primitivas, operaciones booleanas como `cut`, definicion de grupos fisicos.
- Soporte declarado para preprocesado de solvers: OpenFOAM, FEniCS, DOLFINx, SU2, Elmer FEM, CalculiX y Code_Aster.
- Reparacion y depuracion de codigo a partir de mensajes de error y tracebacks.
- Generacion de codigo Python y de scripts parametricos.
- Idiomas: solo ingles.

## Casos de uso

- Generacion automatica de mallas para analisis de tensiones: el modelo convierte una descripcion de una placa con taladro y refinamiento alrededor de la discontinuidad en un script que crea la geometria, aplica un campo de distancia y exporta el `.msh`, listo para CalculiX o Code_Aster.
- Preprocesado para CFD en OpenFOAM: a partir de la descripcion de un volumen fluido, generaria un script con grupos fisicos para entradas, salidas y paredes, y capas limite en las paredes, reduciendo el tiempo de puesta a punto de cada caso.
- Scripting parametrico y studies de sensibilidad: el modelo puede producir un script con parametros en variables de cabecera que se recorre en bucle para barrer dimensiones o tamanos de elemento sin reescribir el codigo.
- Reparacion de scripts fallidos en pipelines de CI: dado el traceback de Gmsh, el modelo propone y aplica correcciones, lo que permite integrarlo como paso de autocorreccion en un flujo de validacion de mallas.
- Migracion de scripts .geo heredados a `.geo_unrolled` (Python de Gmsh 5) en el flujo de trabajo documentado por Gmsh.
- Docencia y prototipado en ingenieria: generar ejemplos didacticos de campos de tamano, refinamiento local o generacion de mallas estructuradas con el kernel built-in para ensenar conceptos de mallado.
- Generacion de geometria CAD-to-mesh: describir una pieza con cotas en lenguaje natural y obtener el script OCC que la construye y la malla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un ejemplo cualitativo completo (placa de 100 mm x 60 mm con taladro de 10 mm de radio, refinamiento alrededor del taladro y grupos fisicos para contorno exterior y taladro), con traza de razonamiento de unas 520 palabras, pero no cifras de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 16-18 GB para los pesos, mas la cache KV; el repo ocupa 33,1 GB en disco.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para servicio; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden cargar el modelo en bfloat16, y tarjetas de 16-24 GB pueden usar las versiones GGUF cuantizadas del repositorio GmshNet-8B-v0.1-GGUF.
- Despliegue: `transformers>=5` con `mistral-common` y `accelerate` (via oficial en la model card), vLLM o TGI para servidor si la arquitectura ministral3 esta soportada por esas herramientas (no confirmado en la informacion disponible), llama.cpp/Ollama con los GGUF para local.
- Latencia y throughput: no disponibles. La generacion de ejemplo usa `max_new_tokens=12000`, `temperature=0.7` y `top_p=0.95`, lo que indica respuestas largas y coste de generacion alto por peticion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan comparar rendimiento. Comparativa cualitativa con alternativas plausibles:

| Modelo | Parametros | Contexto | Especialidad | Licencia |
|---|---|---|---|---|
| GmshNet-8B-v0.1 | 8B | no disponible | Gmsh 5, mallas FEA/CFD | Apache 2.0 |
| Ministral-3-8B-Reasoning-2512 | 8B | no disponible | Razonamiento general, multimodal | no disponible en la informacion |
| Modelos de codigo generalistas de 7-8B | ~7-8B | no disponible | Codigo generico, sin conocimiento nativo de la API de Gmsh | variable segun modelo |

La diferencia principal frente a un modelo generico de codigo es el conocimiento especifico de la API de Gmsh 5, los campos de tamano, los grupos fisicos y el formato `.msh`, ademas del flujo de correccion ante errores de Gmsh. No hay datos publicados que cuantifiquen la mejora.

## Limitaciones y advertencias

- Solo ingles: las peticiones en castellano no estan contempladas por el entrenamiento y degradarian la calidad.
- Riesgo de alucinacion de metodos de la API de Gmsh: no hay evaluacion publicada de exactitud, por lo que todo script debe ejecutarse y validarse antes de usarse en produccion.
- Las etiquetas think forman parte del formato de salida; hay que parsearlas antes de extraer el codigo.
- Sin longitud de contexto publicada: no se pueden garantizar peticiones con especificaciones extremadamente largas.
- Idiomas y dominio acotados: no es un modelo de proposito general y su uso fuera de mallado, geometria y scripting de Gmsh resulta desaconsejado.
- Modelo base multimodal del que no se aprovecha el encoder de vision: se carga como `AutoModelForImageTextToText` aunque no se use la parte visual, lo que anade complejidad al despliegue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las limitaciones y sesgos del base, no auditados en esta ficha.
- Los numeros de parametros no estan verificados y no deben usarse para inferir tamanos de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hexera-org/GmshNet-8B-v0.1
- Versiones GGUF: https://huggingface.co/hexera-org/GmshNet-8B-v0.1-GGUF
- Dataset de SFT: https://huggingface.co/datasets/hexera-org/GmshNet-SFT-193k
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- DOI: 10.57967/hf/9191
