# hexera-org/GmshNet-8B-v0.1

## Resumen

GmshNet-8B-v0.1 es un modelo de razonamiento de 8B parámetros desarrollado por hexera-org, especializado en generar scripts completos de Python para la API de Gmsh 5, la librería open source de generación de mallas para elementos finitos y CFD. Está fine-tuneado a partir del modelo multimodal Ministral-3-8B-Reasoning-2512 de Mistral AI sobre el dataset GmshNet-SFT-193k, en el que cada respuesta de entrenamiento fue ejecutada y verificada en Gmsh 5.

El modelo resuelve un problema concreto y poco cubierto por los LLM generalistas: traducir descripciones en lenguaje natural de geometrías y requisitos de mallado (refinamiento local, grupos físicos, condiciones de contorno) en código ejecutable y correcto de Gmsh. Es relevante porque combina razonamiento explícito mediante etiquetas think con generación de código verificado, y porque puede corregir sus propios scripts a partir de los mensajes de error de Gmsh.

Arquitectura transformer derivada de Mistral 3, con 8.918.026.240 parámetros totales, licencia Apache 2.0 y soporte únicamente de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3, derivado de Ministral-3-8B-Reasoning-2512) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; existe repo GGUF separado (GmshNet-8B-v0.1-GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); GGUF disponible en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512, un modelo de Mistral AI con arquitectura transformer y codificador de visión incluido (se carga con `AutoModelForImageTextToText`, aunque solo se usa la parte textual). El fine-tuning se realizó sobre GmshNet-SFT-193k, un dataset de aproximadamente 193.000 ejemplos de instrucción específicos de Gmsh 5. La model card indica que cada respuesta de entrenamiento fue ejecutada y comprobada en Gmsh 5, lo que actúa como filtro de calidad y verificación de ejecutabilidad del código generado.

La innovación principal es el formato de salida estructurado: el modelo razona primero dentro de etiquetas think, después emite un plan breve y a continuación un único script de Python que escribe `mesh.msh`. Además, está entrenado para reparar su propio script a partir de los mensajes de error de Gmsh. El modelo se distribuye con un archivo `SYSTEM_PROMPT.txt` que contiene el prompt de sistema con el que fue entrenado y que conviene usar en producción para reproducir el comportamiento esperado.

## Capacidades

- Generación de scripts completos de Python para la API de Gmsh 5 (geometría, mallado, grupos físicos, campos de tamaño).
- Razonamiento explícito previo a la respuesta mediante etiquetas think.
- Generación de código con verificación de ejecutabilidad (el dataset de SFT se validó ejecutando cada respuesta en Gmsh 5).
- Auto-corrección de scripts a partir de mensajes de error de Gmsh.
- Planificación de mallas: refinamiento local, campos Distance y Threshold, recombine, tamaños de elemento.
- Definición de grupos físicos para condiciones de contorno en análisis por elementos finitos y CFD.
- Capacidad conversacional multi-turno heredada del modelo base.
- Capacidades multilingües: solo inglés.
- Capacidades de visión: el modelo base incluye codificador de visión, pero la model card indica que solo se usa la parte textual.

## Casos de uso

- Generación automática de mallas para análisis de elementos finitos: el modelo traduce una descripción de geometría (placas, agujeros, dominios) en un script Gmsh ejecutable que produce `mesh.msh`, listo para solvers como CalculiX, Code_Aster o FEniCS.
- Refinamiento local de malla en zonas de gradiente: el modelo genera campos Distance y Threshold con SizeMin, SizeMax, DistMin y DistMax, como en el ejemplo de placa con agujero para capturar concentración de tensiones.
- Preprocesado para CFD: creación de dominios, definición de grupos físicos para entradas, salidas y paredes, con tamaños de malla adaptados a la física del problema.
- Automatización de pipelines de simulación científica: el modelo puede integrarse en un flujo donde un usuario describe un caso y el script generado se ejecuta directamente, reduciendo el tiempo de configuración de mallas.
- Reparación de scripts existentes: dado un script Gmsh que falla y su mensaje de error, el modelo propone una versión corregida, útil en mantenimiento de código científico.
- Asistencia en docencia e investigación: generación de ejemplos didácticos de mallado para cursos de métodos numéricos, con plan razonado y script comentado.
- Prototipado rápido de geometrías paramétricas: el modelo puede producir scripts con parámetros que el usuario ajusta para distintas dimensiones sin reescribir el código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 18 GB de pesos más overhead de activaciones y KV cache; en cuantización GGUF de 4 bits, en torno a 5-6 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; para cuantizaciones GGUF de 4 bits son suficientes GPUs consumer de 8-12 GB.
- Cabe en GPU consumer: sí, en RTX 4090/4080/3090 con bfloat16, y en GPUs de 8-12 GB con cuantización GGUF.
- Opciones de despliegue: transformers (>=5) con `AutoModelForImageTextToText`, llama.cpp u Ollama mediante el repo GGUF, y servidores compatibles con la API de Hugging Face (el tag `endpoints_compatible` está presente).
- Latencia y throughput estimados: no disponible en la información proporcionada.
- El ejemplo de la model card usa `max_new_tokens=12000`, `temperature=0.7` y `top_p=0.95`, lo que indica generaciones largas por el razonamiento previo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia |
|---|---|---|---|---|
| GmshNet-8B-v0.1 | 8.9B | No disponible | Gmsh 5, mallado FEM/CFD | Apache 2.0 |
| Ministral-3-8B-Reasoning-2512 | 8B | No disponible | Razonamiento general (modelo base) | No disponible |
| Modelos de código generalistas (p. ej. Qwen-Coder, DeepSeek-Coder) | 7-8B | No disponible | Código general, sin dominio Gmsh | Variable |

La comparativa directa con modelos de la misma categoría (especializados en mallado Gmsh) no está disponible en la información proporcionada. Frente al modelo base, GmshNet añade el dominio Gmsh 5, el formato think + plan + script, y la capacidad de reparación a partir de errores.

## Limitaciones y advertencias

- Solo soporta inglés; las peticiones en castellano pueden degradar la calidad del código generado.
- Riesgo de alucinación en nombres de funciones o parámetros de la API de Gmsh 5 si la petición se aleja de los patrones del dataset de SFT.
- El modelo requiere usar el `SYSTEM_PROMPT.txt` incluido para reproducir el comportamiento entrenado; sin él, la calidad puede caer.
- La longitud de contexto no está documentada, lo que dificulta planificar entradas largas con muchas restricciones geométricas.
- El modelo base incluye codificador de visión, pero la model card indica que solo se usa la parte textual; no debe asumirse soporte real de imagen.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y el estado del modelo base Ministral-3-8B-Reasoning-2512.
- El código generado debe ejecutarse y validarse en Gmsh 5 antes de usarlo en producción; el modelo no garantiza ejecutabilidad en todos los casos.
- El número de descargas (94) y likes (2) es bajo, lo que sugiere poca validación comunitaria todavía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hexera-org/GmshNet-8B-v0.1
- Repo GGUF: https://huggingface.co/hexera-org/GmshNet-8B-v0.1-GGUF
- Dataset de SFT: https://huggingface.co/datasets/hexera-org/GmshNet-SFT-193k
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- DOI: doi:10.57967/hf/9191
