# Minachist/Qwen4-35B-A3B-W4A16-EfficientQAT

## Resumen

Qwen4-35B-A3B-W4A16-EfficientQAT es una version cuantizada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Minachist. Se trata de una cuantizacion de precision mixta a 4,61 bits por peso de media (W4A16: pesos en INT4, activaciones en 16 bits) obtenida mediante EfficientQAT, una tecnica de entrenamiento consciente de cuantizacion que combina Block-AP y un ajuste posterior de escalas. El objetivo es claro: hacer que un modelo MoE de 45.800 millones de parametros totales con capacidad de vision y un contexto de hasta 1.048.576 tokens quepa en una unica GPU de 24 GB (RTX 3090 en las mediciones del autor) delegando la mayor parte de la cache KV en RAM del sistema.

El modelo base es un transformer disperso (Mixture of Experts) con 256 expertos del que se activan 8 por token, y con un router especialmente sensible: el autor documenta que los expertos 8.º y 9.º empatan en el 32% de los tokens incluso en BF16. Esa sensibilidad condiciona como deben interpretarse las metricas de divergencia KL publicadas. La relevancia practica esta en el binomio capacidad/despliegue: contexto de un millon de tokens y entrada de imagen en hardware de consumo, algo historicamente reservado a clústeres multi-GPU.

La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face. No hay informacion sobre el proceso de entrenamiento del modelo base, la composicion del dataset original ni los idiomas soportados mas alla de lo que se deduce de la evaluacion (japones, ingles general, matematicas y codigo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 45.806.845.503 (~45,8 mil millones) |
| Parametros activos | 8 de 256 expertos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens (texto y por defecto con imagenes hasta 2048x2048); 229.376 tokens con imagenes a resolucion completa |
| Tipos de cuantizacion | W4A16, precision mixta a 4,61 bits por peso de media (INT4 con tensores selectivos sin cuantizar) |
| Idiomas soportados | no disponible (la evaluacion cubre japones, ingles general, matematicas y codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors); requiere parches propios de vLLM incluidos en `vllm-patch/` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos y enrutamiento top-8, lo que explica la diferencia entre 45,8 mil millones de parametros totales y el subconjunto activo por token. La capa de vision permite entrada image-text-to-text. El autor senala que el router opera en 40 capas y que su sensibilidad numerica es alta: ejecutar el router en BF16 en lugar de FP32 cambia la eleccion de experto en aproximadamente el 20% de los tokens por capa, y dos implementaciones BF16 correctas (el forward de `transformers` y el codigo de entrenamiento) difieren con una KL de 0,020.

La cuantizacion se entreno con EfficientQAT en dos fases: primero Block-AP (aproximacion bloque a bloque) y despues un entrenamiento end-to-end de las escalas, sobre conversaciones generadas por el propio modelo. La KL frente al BF16 original, medida en 987 conversaciones de test con thinking activado (246-247 por dominio: japones, general, codigo y matematicas), es de 0,0421 de media, frente a 0,0456 de Block-AP solo y 0,0647 de RTN sin entrenamiento al mismo ancho de bits. Segun el autor, EfficientQAT reduce la KL un 35% respecto a RTN (IC 95%: 34-36%) y la fase de escalas aporta un 8% adicional. El modelo incluye decodificacion especulativa MTP (multi-token prediction) con 3 tokens borrador por paso, y el despliegue recomendado usa una tabla n-gram en RAM de host.

## Capacidades

- Generacion de texto y razonamiento con modo thinking y esfuerzo de razonamiento configurable (la evaluacion usa el esfuerzo por defecto).
- Entrada de imagenes (image-text-to-text), con soporte hasta 2048x2048 por defecto y resolucion completa en modo dedicado.
- Codigo y matematicas: dominios incluidos explicitamente en la evaluacion de cuantizacion.
- Contexto ultralargo: hasta 1.048.576 tokens en una sola peticion con la configuracion por defecto.
- Decodificacion especulativa MTP integrada en el despliegue vLLM (3 tokens borrador por paso).
- Soporte multilingue: no disponible como lista cerrada; la evaluacion incluye japones e ingles.
- Tool calling y uso agentico: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto se puede cargar un arbol de codigo entero y hacer preguntas transversales (dependencias, duplicacion, deuda tecnica) sin trocear el material. El rendimiento de prefill medido (3.800 tok/s hasta 1M) hace viable la carga inicial en una sola GPU.
- Procesamiento de documentacion tecnica extensa con imagenes: manuales con diagramas, planos o capturas se pueden pasar como entrada multimodal junto a decenas de miles de tokens de texto, manteniendo coherencia entre figura y prosa.
- Transcripcion y analisis de conversaciones largas: la cache KV en RAM de host permite mantener hilos de conversacion de cientos de miles de tokens con decodificacion sostenida (203 tok/s tras un prompt de 1M), util para analisis de historiales o auditoria de chats.
- Asistente de codigo en produccion sobre una unica RTX 3090/4090: el modelo cabe en 18,7 GiB de VRAM de pesos, lo que deja margen para cache y permite desplegar un servicio de autocompletado y revision de codigo en hardware de consumo o de gama media profesional.
- Evaluacion de razonamiento cientifico: el resultado de GPQA Diamond (87,1 de media en 4 ejecuciones) lo situa como candidato para tareas de fisica y quimica de nivel experto, con la salvedad de que biologia rinde bastante peor (68,4).
- Procesamiento por lotes de imagenes y texto en investigacion: la combinacion de vision, contexto largo y licencia Apache 2.0 permite usarlo en pipelines de extraccion de informacion de documentos escaneados sin coste de licencia.
- Despliegue en entornos con RAM abundante y GPU modesta: 49 GiB de RAM de host y 24 GB de VRAM bastan para el modo por defecto, lo que habilita prototipado en estaciones de trabajo sin aceleradores de datacenter.

## Benchmarks y rendimiento

Evaluacion de calidad (GPQA Diamond, 198 preguntas, thinking activado, muestreo recomendado por Qwen, 4 ejecuciones con semillas fijas):

| Modelo | Precision GPQA Diamond |
|---|---|
| Este modelo (media de 4 ejecuciones) | 87,1 (86,4 / 87,4 / 86,9 / 87,9) |
| Qwen4-35B-A3B (BF16), puntuacion de Qwen | 86,9 |

El autor advierte que la diferencia esta dentro de la variacion aleatoria (error estandar de ~2,1 puntos con 198 preguntas). Por materia: fisica 94,2, quimica 84,4, biologia 68,4.

Divergencia KL frente al BF16 original (987 conversaciones de test, thinking activado):

| Modelo | Global | Japones | General | Codigo | Matematicas |
|---|---|---|---|---|---|
| Este modelo | 0,0421 | 0,0960 | 0,0456 | 0,0147 | 0,0120 |
| Block-AP solo | 0,0456 | 0,1037 | 0,0504 | 0,0159 | 0,0125 |
| RTN, mismos bits | 0,0647 | 0,1397 | 0,0699 | 0,0277 | 0,0214 |

Rendimiento medido en una RTX 3090 con 125 GiB de RAM de sistema:

| Metrica | Con MTP (por defecto) | Sin MTP |
|---|---|---|
| Decodificacion, 1 peticion | 244 tok/s | 156 tok/s |
| Decodificacion tras prompt de 32k / 1M | 244 / 203 tok/s | 156 / 129 tok/s |
| Prefill 0-32k | 7.900 tok/s | - |
| Prefill 0-128k | 6.600 tok/s | - |
| Prefill 0-512k | 4.700 tok/s | - |
| Prefill 0-1M | 3.800 tok/s | - |

El autor advierte explicitamente de que las KL solo sirven para comparar versiones cuantizadas de este mismo modelo entre si, no contra otros modelos, porque la sensibilidad del router domina la metrica.

## Requisitos de hardware

- VRAM para pesos: 18,7 GiB en modo por defecto (imagenes hasta 2048x2048) y 18,6 GiB en modo solo texto. Cabe en GPUs de 24 GB.
- RAM de host: 49 GiB en modo por defecto (tabla n-gram y cache KV en memoria del sistema), 47 GiB en solo texto y 31 GiB con imagenes a resolucion completa.
- Cache KV: 1.095.348 tokens en GPU + host en modo por defecto; 238.072 tokens con imagenes a resolucion completa.
- GPU validadas: RTX 3090 (mediciones del autor). Otras GPUs de 24 GB (RTX 4090, A10G, L4 de 24 GB) son compatibles por VRAM, pero no hay mediciones publicadas.
- Despliegue: exclusivamente vLLM con los parches incluidos en `vllm-patch/` (instrucciones de compilacion y arranque en `vllm-patch/README.md`). No se menciona soporte para llama.cpp, Ollama ni TGI.
- Descarga: 58 GiB.
- Throughput y latencia: ver tabla de benchmarks (244 tok/s en decodificacion con MTP; 3.800-7.900 tok/s de prefill segun longitud).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue en 24 GB | Rendimiento publicado |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B W4A16) | 45,8B totales, MoE top-8 de 256 | 1.048.576 tokens | Apache 2.0 | Si, con vLLM parcheado y 49 GiB de RAM | GPQA Diamond 87,1; KL 0,0421 vs BF16 |
| Qwen4-35B-A3B (BF16) | 45,8B totales, MoE top-8 de 256 | no disponible en la informacion | Apache 2.0 | No: pesos en BF16 exceden 24 GB | GPQA Diamond 86,9 |
| Block-AP solo (misma cuantizacion, sin escalas) | 45,8B totales | no disponible | Apache 2.0 | Si | KL 0,0456 |
| RTN INT4 al mismo ancho de bits | 45,8B totales | no disponible | Apache 2.0 | Si | KL 0,0647 |

No se dispone de datos de otros modelos de la misma categoria (por ejemplo, alternativas MoE multimodales de otros fabricantes) en la informacion proporcionada.

## Limitaciones y advertencias

- Sensibilidad extrema del router: los expertos 8.º y 9.º empatan en el 32% de los tokens en BF16, y el router en BF16 frente a FP32 cambia la eleccion en ~20% de tokens por capa. Dos ejecuciones identicas en vLLM con la misma semilla difieren con una KL de ~0,020, comparable a la diferencia entre implementaciones BF16 correctas. La reproducibilidad exacta no esta garantizada.
- Las metricas KL no son comparables con las de otros modelos; el autor lo advierte de forma explicita. La calidad debe juzgarse con resultados de tarea.
- Dependencia de parches propios de vLLM: el modelo no funciona con vLLM estandar ni con otros runtimes sin trabajo de portabilidad. Esto es un riesgo de mantenimiento en produccion.
- Requisito de RAM de host elevado (49 GiB en modo por defecto). En un servidor con poca memoria el contexto maximo se reduce drasticamente.
- Con imagenes a resolucion completa el contexto cae a 229.376 tokens y la cache KV a 238.072 tokens.
- GPQA Diamond tiene solo 198 preguntas (error estandar ~2,1 puntos) y el rendimiento en biologia (68,4) es notablemente inferior al de fisica (94,2).
- Idiomas soportados no documentados; la evaluacion cubre japones e ingles, sin datos sobre castellano ni otras lenguas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los parches de vLLM deben verificarse por separado antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Minachist/Qwen4-35B-A3B-W4A16-EfficientQAT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Instrucciones de despliegue: `vllm-patch/README.md` dentro del repositorio del modelo
- Paper o blog de EfficientQAT: no disponible en la informacion proporcionada
- Repositorio de vLLM: no disponible en la informacion proporcionada
- Demos: no disponibles en la informacion proporcionada
