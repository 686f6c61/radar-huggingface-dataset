# KrynexAI/KrynexAI-1.2-25M-Mobile-TFLite

## Resumen

KrynexAI-1.2-25M-Mobile-TFLite es un modelo de lenguaje conversacional compacto de 24,48 millones de parametros publicado por KrynexAI. Se trata de un ajuste fino por SFT del modelo base basically-ai/Pebble-25M, orientado a generacion de texto en ingles y distribuido bajo licencia Apache 2.0. Su rasgo diferencial es una arquitectura hibrida que combina bloques Mamba2 (state-space) con bloques de atencion, reduciendo el coste computacional frente a un transformer puro del mismo tamano.

El modelo emplea un patron de bloques de 3 Mamba2 por cada bloque de atencion, con 8 capas en total (6 Mamba2 y 2 de atencion), dimension oculta de 608 y un vocabulario de solo 2.048 tokens mediante BPE a nivel de byte. La ventana de contexto es de 2.048 tokens y el entrenamiento cubre aproximadamente 25.000 millones de tokens en preentrenamiento mas 250 millones en SFT.

Es relevante ahora porque demuestra que es posible obtener un modelo conversacional funcional en un rango de parametros muy bajo (25M), lo que permite despliegues en dispositivos con recursos limitados, y porque el autor publica una variante etiquetada como Mobile-TFLite junto a pesos safetensors con codigo personalizado para transformers. El numero de descargas es todavia bajo (65) y el modelo no cuenta con likes, por lo que debe considerarse un lanzamiento muy reciente (creado el 27 de diciembre de 2026) y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 / Transformer (patron 3 bloques Mamba2 : 1 bloque de atencion, repetido) |
| Parametros totales | 24.486.710 (según metadatos del Hub; la model card indica ~25M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos safetensors en precision completa; el nombre sugiere una variante TFLite no descrita en la card) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

Datos adicionales declarados en la model card:

| Parametro | Valor |
|---|---|
| Dimension oculta | 608 |
| Capas | 8 (6 Mamba2, 2 de atencion) |
| Vocabulario | 2.048 (BPE a nivel de byte personalizado) |
| Tokens de preentrenamiento | ~25.000 millones |
| Tokens de SFT | ~250 millones |
| Optimizador | Muon (pesos 2D ocultos) + AdamW (embeddings, normas y escalares) |
| Precision | pesos maestros fp32 con autocast bf16 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es hibrida entre Mamba2 y atencion transformer, con un patron de 3 bloques Mamba2 seguidos de 1 bloque de atencion, repetido a lo largo de 8 capas (6 Mamba2 y 2 de atencion). La dimension oculta es de 608 y el tokenizador emplea un vocabulario muy reducido de 2.048 tokens con BPE a nivel de byte. El entrenamiento usa un esquema de optimizacion dividido: Muon para los pesos 2D de las capas ocultas y AdamW para embeddings, normalizaciones y escalares, con pesos maestros en fp32 y autocast en bf16.

El preentrenamiento del modelo base (Pebble-25M) se realizo sobre aproximadamente 25.000 millones de tokens extraidos de seis fuentes:

| Dataset | Tokens | Porcentaje |
|---|---|---|
| FineWeb-Edu | 7.500 millones | 30% |
| DCLM | 5.000 millones | 20% |
| Cosmopedia-v2 | 3.750 millones | 15% |
| FineMath-4+ | 3.750 millones | 15% |
| FinePhrase | 3.000 millones | 12% |
| NPset | 2.000 millones | 8% |

Posteriormente se aplico un ajuste fino supervisado (SFT) de aproximadamente 250 millones de tokens para convertir el modelo base en un modelo conversacional. No se menciona el uso de RLHF, DPO ni otras tecnicas de alineacion por preferencias en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles, con formato conversacional (chat) tras el SFT.
- Razonamiento basico y resolucion de tareas sencillas, condicionado al escaso presupuesto de parametros (25M).
- Exposicion a contenido matematico y cientifico en el preentrenamiento (FineMath-4+ y Cosmopedia-v2 representan el 30% del corpus), lo que puede favorecer tareas aritmeticas o de razonamiento elemental.
- Capacidad multilingue limitada al ingles, segun el campo `language` del Hub y de la model card.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso estructurado.
- No se documenta modo de pensamiento (etiquetas think), vision, audio ni otras modalidades.
- Ventana de contexto de 2.048 tokens, adecuada para conversaciones cortas o prompts de instrucciones breves.

## Casos de uso

- Asistentes embebidos en dispositivos con recursos limitados: el modelo ocupa apenas 0,1 GB en el repositorio y tiene 24,48M de parametros, por lo que puede integrarse en aplicaciones moviles o sistemas empotrados que necesiten generacion de texto en ingles sin acceso a la nube.
- Prototipado rapido de pipelines de generacion de texto: al requerir solo una GPU Ampere o superior y cargarse via transformers, sirve para validar integraciones de inferencia y tokenizacion en entornos de desarrollo antes de escalar a modelos mayores.
- Experimentacion academica con arquitecturas hibridas Mamba2/Transformer: el codigo personalizado y el patron 3:1 de bloques lo convierten en un banco de pruebas ligero para comparar el comportamiento de SSM frente a atencion en tareas de lenguaje.
- Generacion de texto corto en aplicaciones de autocompletado o sugerencia de frases en ingles, donde la ventana de 2.048 tokens es suficiente para el contexto de una interfaz o formulario.
- Chatbots de dominio acotado y bajo volumen: el SFT sobre 250 millones de tokens permite mantener conversaciones sencillas de una o dos interacciones dentro de un contexto de 2.048 tokens, apto para FAQ o asistencia basica.
- Filtrado o clasificacion generativa de textos breves: el modelo puede utilizarse para producir etiquetas o respuestas cortas en tareas de moderacion o anotacion asistida, siempre con validacion humana dada su baja capacidad.
- Investigacion sobre cuantizacion y despliegue movil: la nomenclatura "Mobile-TFLite" sugiere experimentos de despliegue en dispositivos, aunque la card no documenta el conversor ni los artefactos TFLite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 24,48M de parametros en bf16 se necesita aproximadamente 0,05 GB para pesos, mas overhead de activaciones y estado Mamba; en la practica cabe en cualquier GPU moderna con muy poco consumo de memoria. No hay cifras oficiales de VRAM.
- GPU recomendadas: la model card indica que la implementacion de Mamba2 depende de kernels CUDA/Triton y que se recomiendan GPU de clase Ampere o superiores (por ejemplo, RTX 30/40, A100, H100).
- Cabe en GPU consumer: si, en cualquier GPU NVIDIA Ampere o posterior; no se garantiza en GPU sin soporte CUDA/Triton ni en CPU, ya que la card especifica que el modelo "is intended to run on a CUDA-enabled GPU".
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al tratarse de una arquitectura personalizada, el soporte en esos motores no esta garantizado.
- Latencia y throughput estimados: no disponible. No se publican mediciones de velocidad ni de generacion de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disp. |
|---|---|---|---|---|---|
| KrynexAI-1.2-25M-Mobile-TFLite | 24,48M | 2.048 | Hibrida Mamba2/Transformer | Apache 2.0 | Hub, descargas muy bajas |
| basically-ai/Pebble-25M (base) | ~25M | no disponible | no disponible | no disponible | Modelo base declarado |
| SmolLM2-135M | 135M | 8.192 | Transformer | Apache 2.0 | Muy extendido |
| Qwen2.5-0.5B | 0,5B | 32.768 | Transformer | Apache 2.0 (variantes) | Muy extendido |

Los dos ultimos son referencias de la misma categoria (modelos pequenos de generacion de texto) y sus datos se incluyen solo como orientacion general; no se disponen de cifras comparativas oficiales frente a KrynexAI, por lo que la comparativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Capacidad muy limitada por el tamano (24,48M de parametros): es esperable razonamiento debil, mayor tasa de alucinacion y menor coherencia en contextos largos que en modelos de cientos de millones de parametros.
- Sesgos conocidos: no se documentan analisis de sesgo en la model card; el corpus (FineWeb-Edu, DCLM, Cosmopedia, FineMath, FinePhrase, NPset) puede introducir sesgos propios de datos web.
- Sesgo de idioma: solo entrenado y evaluado para ingles; no se garantiza calidad en castellano u otros idiomas.
- Ventana de contexto de 2.048 tokens: insuficiente para documentos largos o conversaciones extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero requiere atribucion y mantener el aviso de licencia; el modelo se basa en trabajo original de los desarrolladores de Pebble.
- Dependencia de codigo personalizado: es obligatorio usar `trust_remote_code=True`, lo que implica ejecutar codigo del autor al cargar el modelo; revisar el codigo antes en entornos de produccion.
- Compatibilidad: la implementacion de Mamba2 requiere CUDA/Triton y GPU Ampere o superior; no se documenta ejecucion en CPU ni en TFLite, pese al nombre "Mobile-TFLite" del repositorio.
- Madurez: el modelo se publico el 27 de diciembre de 2026, con 65 descargas y 0 likes; no hay evidencia de validacion externa.
- No se documentan datos de benchmark, latencia ni evaluaciones de seguridad, por lo que cualquier uso en produccion requiere evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexAI/KrynexAI-1.2-25M-Mobile-TFLite
- Modelo base: basically-ai/Pebble-25M (referenciado en la model card; enlace no incluido en la informacion disponible)
- Otros enlaces (paper, blog, repositorio o demo): no disponibles
