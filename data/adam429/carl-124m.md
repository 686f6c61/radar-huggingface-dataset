# Adam429/carl-124m

## Resumen

Carl-124M es un modelo de lenguaje causal entrenado desde cero por el autor independiente Adam429 y publicado en Hugging Face como archivo de investigacion y reproducibilidad (denominado "E036"). Se trata de un transformer denso de 124.278.528 parametros con 14 bloques unicos, 22 aplicaciones de atencion, 768 unidades ocultas, 12 cabezas de atencion y un vocabulario de 32.768 tokens con pesos atados (tied embeddings).

El modelo es un checkpoint base puro: predice continuaciones de texto y no ha pasado por ajuste de instrucciones ni por alineamiento de preferencias. El ultimo paso aceptado es el 1.052.858, equivalente a 20.000 millones de posiciones de entrenamiento. El repositorio incluye el estado bruto de PyTorch, el inventario de ficheros con hashes SHA-256, metadatos de validacion, metadatos de los shards R3 y el corpus empaquetado.

Es relevante ahora por su caracter de registro reproducible de bajo coste: expone la configuracion exacta, el plan de entrenamiento, la procedencia de los datos y las comprobaciones de integridad necesarias para replicar el entrenamiento de un LM de ~124M en un entorno de investigacion, algo poco habitual en repositorios de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (PyTorch), 14 bloques unicos, 22 aplicaciones de atencion, 768 unidades ocultas, 12 cabezas de atencion |
| Parametros totales | 124.278.528 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens en los checkpoints hasta n=70; 8192 tokens desde n=71 (con RoPE escalado) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en precision de entrenamiento del state dict original) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | PyTorch state dict (.pt), cargable con `torch.load` en mmap |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal autoregresivo denso: 14 bloques unicos, 22 aplicaciones de atencion en total, dimension de modelo de 768, 12 cabezas y vocabulario de 32.768 tokens con embedding y capa de salida atados. La longitud de contexto cambia segun el checkpoint: 2048 tokens en los pasos indexados hasta n=70 y 8192 a partir de n=71, donde el script de carga reconstruye una matriz de codificacion rotatoria (RoPE) con frecuencias base 10000^(-i/64) multiplicadas por un factor de escala 0,25 + 0,75 * clamp(...) sobre el rango de 31 senales.

El entrenamiento alcanzo el paso 1.052.858, equivalente a 20.000 millones de posiciones procesadas. Las mezclas de entrada incluyen texto educativo en chino e ingles, Wikipedia, FineWeb-Edu, TinyStories, Chinese Cosmopedia, ChineseWebText, FineMath, UltraData-Math, UltraData-Code y ejemplos generados programaticamente. No consta RLHF, DPO ni ningun tipo de ajuste por preferencias. El repositorio guarda 200 checkpoints muestreados en el primer paso aceptado que cruza cada frontera de 100 millones de posiciones, ademas del checkpoint de inicializacion en el paso cero. El tokenizador operativo es `tokenizer.json`; el tokenizador T3 es prospectivo y no corresponde a este modelo.

## Capacidades

- Generacion de texto autoregresiva: continuacion de prefijos en chino e ingles.
- Modelado de lenguaje base: util para evaluar perplejidad y perdida en corpus de dominio.
- Aprendizaje de datos educativos y cientificos (FineWeb-Edu, FineMath) y de codigo (UltraData-Code) por composicion del corpus.
- Conocimiento de dominio general procedente de Wikipedia y ChineseWebText.
- Capacidad de modelar texto estructurado a partir de ejemplos programaticos del corpus.
- Reproducibilidad: cada checkpoint se valida contra tamano y SHA-256 registrados en `records/plan.json`.
- Sin soporte de tool calling, function calling ni agentes: es un modelo base sin ajuste de instrucciones.
- Sin modo de pensamiento ni etiquetas think, al no haber entrenamiento de razonamiento explicito.
- Sin capacidades de vision ni audio.
- Contexto hasta 8192 tokens solo en los checkpoints posteriores a n=70.

## Casos de uso

- Replicacion de entrenamiento de un LM de ~124M: el repositorio ofrece configuracion, inventario con hashes, metadatos de validacion y el corpus empaquetado, de modo que un equipo de investigacion puede reentrenar el modelo y comparar curvas de perdida con las registradas.
- Estudio de escalado y curriculum de datos: las carpetas de checkpoints cada 100 millones de posiciones permiten medir como evoluciona la perdida en funcion de un subconjunto de datos (Wikipedia, FineMath, codigo) y analizar el efecto de las mezclas.
- Evaluacion de tokenizadores: al separar el tokenizador original del T3 prospectivo, el repositorio sirve para comparar eficiencia de tokenizacion sobre el mismo corpus y medir el impacto en perdida por token.
- Investigacion sobre ajuste de la longitud de contexto: los checkpoints con ventana de 2048 y 8192 y el script de reconstruccion de RoPE permiten estudiar la extension de contexto con sin ajuste adicional.
- Fine-tuning experimental de bajo presupuesto: con 124M parametros y pesos atados, un fine-tuning LoRA sobre los 14 bloques unicos cabe en una GPU de consumo y sirve para tareas de clasificacion o generacion de dominio cerrado.
- Deteccion de problemas de repeticion y alucinacion en modelos base: el autor advierte explicitamente de salidas incorrectas o repetitivas, lo que convierte estos checkpoints en un caso de estudio practico sobre patologias de decodificacion en modelos sin alineamiento.
- Auditoria de datos y derechos: los ficheros de procedencia (`sources/downloads.json`, `records/metadata.tar.zst`) permiten rastrear la procedencia de cada shard del corpus y verificar los derechos aplicables a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision de entrenamiento del state dict (fp32 aparente, 124,28M de parametros): aproximadamente 0,5 GB solo de pesos, mas activaciones y cache KV; con contexto de 8192 y batch moderado, entre 1 y 2 GB.
- Fine-tuning completo: los mismos ~0,5 GB de pesos mas estados de optimizador y gradientes, del orden de 2 a 3 GB en fp32, o entre 4 y 8 GB usando Adam en fp32 sobre fp16.
- GPU recomendadas: cualquiera con al menos 8 GB de VRAM; en la practica resulta compatible con RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 y H100, donde el cuello de botella sera el lanzamiento de kernels y el ancho de banda de memoria mas que la capacidad.
- Cabe holgadamente en GPU de consumo: si, en practicamente todas las RTX con 8 GB o mas.
- Opciones de despliegue: el repositorio no distribuye GGUF ni pesos compatibles con Transformers; la carga se hace con los dos ficheros Python de `model/` (`arch_model.ArchitectureLM`) y `torch.load` en mmap. No hay configuracion publicada para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- El repositorio ocupa 81,8 GB, pero ese volumen corresponde al corpus empaquetado y al historico de checkpoints; las necesidades de inferencia son las de un modelo de 124M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Carl-124M | 124.278.528 | 2048 (checkpoints <=70) / 8192 (>70) | no disponible | Hugging Face `Adam429/carl-124m` | Archivo de investigacion, sin ajuste de instrucciones |
| GPT-2 (124M) | ~124M | 1024 | MIT | Hugging Face / OpenAI | Modelo base de referencia con amplio ecosistema de despliegue |
| Pythia-160M | ~162M | 2048 | Apache 2.0 | Hugging Face (EleutherAI) | Suite con checkpoints intermedios para estudios de escalado |
| TinyLlama-1.1B | ~1,1B | 2048 | Apache 2.0 | Hugging Face | Escala superior; usable como base tras ajuste de instrucciones |

No se han publicado metricas de Carl-124M que permitan una comparacion cuantitativa de rendimiento con estos modelos.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones ni de preferencias: no debe esperarse capacidad de seguimiento de instrucciones ni de conversacion.
- El propio autor advierte de que puede generar texto incorrecto o repetitivo y que el repositorio no constituye una afirmacion de capacidad de razonamiento general.
- La licencia no aparece indicada en la informacion disponible; no se debe asumir permiso de uso comercial ni de redistribucion.
- El corpus de entrenamiento esta sujeto a las licencias de sus fuentes originales: el autor aclara que no se implica licencia alguna para redistribuir el corpus.
- El tokenizado de los shards no equivale a anonimizacion; los derechos del contenido subyacente siguen siendo de sus creadores.
- El tokenizador T3 es prospectivo y no corresponde a este modelo: usarlo con estos pesos produce resultados invalidos. Ha de emplearse el `tokenizer.json` original.
- Los checkpoints de prueba y los estados de optimizador de otros pasos no deben mezclarse con la ejecucion formal.
- En `records/plan.json` puede figurar inventario aun no subido; hay que comprobar el arbol del repositorio antes de descargar.
- Riesgo de alucinacion y de sesgos derivado de mezclas de datos de fuentes multiples (Wikipedia, FineWeb-Edu, texto web chino y ejemplos programaticos), sin filtrado de sesgo documentado en la informacion disponible.
- Soporte limitado a chino e ingles; no hay datos de calidad declarados para otros idiomas.
- Artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta: sin comunidad ni mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Adam429/carl-124m
- Repositorio de la ficha, archivo principal de pesos: `checkpoints/200/step-1052858.pt` dentro del repositorio de Hugging Face
- Inventario y hashes: `records/plan.json` dentro del repositorio
- Metadatos de validacion y metricas: `records/metadata.tar.zst` dentro del repositorio
- Metadatos de shards R3 y protocolos experimentales: `records/research.tar.gz` dentro del repositorio
- Codigo de carga: `model/arch_model.py` dentro del repositorio
- Procedencia de fuentes: `sources/downloads.json` dentro del repositorio
- Paper, blog o demo publicos: no disponible
