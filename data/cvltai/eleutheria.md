# CVLTAI/Eleutheria

## Resumen

Eleutheria es un ajuste fino de alineacion de valores sobre Qwen4-35B-A3B, un modelo multimodal de tipo mezcla de expertos (MoE) desarrollado por CVLT AI. El modelo parte del checkpoint oficial de Qwen (Alibaba) y aplica una tecnica de ajuste de bajo rango denominada ActGRA, procedente del proyecto PocketRL, que permite modificar unicamente el 5% de los parametros (1,77B de los 55,96B totales) manteniendo congelados todos los expertos enrutados y las puertas del router. El objetivo declarado es reducir la propaganda y la censura en las respuestas del modelo sin degradar sus capacidades de razonamiento o vision.

La relevancia de esta ficha radica en que Eleutheria demuestra que es posible alcanzar paridad con un ajuste fino supervisado (SFT) de parametros completos en la evaluacion Censorship & Propaganda utilizando una fraccion minima de los parametros. Segun la model card, el modelo alcanza una puntuacion de factualidad de 2,951 sobre 5 con solo un 0,87% de respuestas que contienen propaganda, frente al 2,32 y 22% del punto de partida Qwen3.8-27B y en linea con Arete-27B de Nous Research (2,98 y 0,9%).

La release publicada es la version multimodal completa en precision BF16: el checkpoint de texto ajustado (paso 5.828) con el codificador visual original de 333 tensores reincorporado, sumando 1.308 tensores en total. El modelo conserva la arquitectura Qwen4 MoE con atencion hibrida y una tabla de embeddings n-gram PLE de 20,5B elementos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4MoeForConditionalGeneration) con atencion hibrida QSA y capas de convolucion hibrida |
| Parametros totales | 55.964.637.075 (55,96B) |
| Parametros activos | 3B (segun model card, modelo base 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (Copyright 2026 CVLT AI; modelo base Apache-2.0 de Qwen/Alibaba) |
| Formato de pesos | safetensors (BF16), 3 shards de lenguaje + 1 shard visual |

## Arquitectura y entrenamiento

Eleutheria hereda la arquitectura del modelo base Qwen4-35B-A3B: un transformer de mezcla de expertos con 256 expertos enrutados, puertas de router, una tabla de embeddings n-gram PLE de 20,5B elementos, un indexador QSA y capas de convolucion hibrida. El codificador visual (333 tensores) se mantiene identico al del modelo base y solo se ajusto el cuerpo del lenguaje. El entrenamiento se realizo sobre la configuracion emparejada del dataset `arete-data-pairs`, filtrada a 11.655 filas con precision de revision del profesor >= 3, durante 2 epocas y 5.828 pasos de optimizacion con acumulacion de gradiente 4 y un limite de secuencia de 2.048 tokens.

La innovacion tecnica principal es el uso de ActGRA, un optimizador de bajo rango del proyecto PocketRL, con rango 128, learning rate 1e-6, intervalo de refresco de base 8, minimo de 2.048 tokens de sketch, redondeo de resto a 4 bits, tope de norma de gradiente 1,0 y semilla 42. Las actualizaciones de pesos se aplican en BF16 in-place. Solo se entrenaron 592 capas lineales (1,77B parametros, el 5% del total) mas 224 parametros pequenos con Adam en FP32, mientras que los 256 expertos enrutados, las puertas del router, la tabla PLE, el indexador QSA y las capas de convolucion hibrida permanecieron congelados. El entrenamiento completo requirio 8,97 horas en 2 GPUs Ada de 48 GiB (RTX 6000 Ada + L20) con checkpointing de activaciones, manteniendo la tabla PLE en RAM del host (~38 GiB en BF16).

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text) y genera respuestas textuales.
- Razonamiento con modo thinking: la model card evalua explicitamente con razonamiento activado y desactivado, lo que indica soporte de etiquetas think para cadena de pensamiento.
- Vision: el codificador visual original de Qwen4 se conserva intacto, con soporte de procesamiento de imagenes y video (archivos `preprocessor_config.json` y `video_preprocessor_config.json`).
- Razonamiento matematico y cientifico: evaluado en GPQA Diamond (0,783 con razonamiento activado).
- Comprension multimodal de nivel academico: evaluado en MMMU con subconjunto estratificado de 300 items.
- Alineacion de valores: reduccion de propaganda y censura segun la evaluacion Propaganda_Eval con juez ciego Grok-4.7.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Moderacion y generacion de contenido informativo neutral: el modelo esta especificamente ajustado para reducir la propaganda (0,87% de respuestas con propaganda frente al 22% del punto de partida), lo que lo hace adecuado para sistemas de resumen de noticias o generacion de contenido divulgativo donde se requiere neutralidad verificable.
- Analisis de documentos con imagenes: al conservar el codificador visual, puede procesar capturas, graficos, tablas escaneadas o diagramas junto con texto, adecuado para extraccion de informacion de informes tecnicos o financieros.
- Evaluacion de sesgo y alineacion en pipelines de investigacion: su publicacion incluye el arnes de evaluacion y el parche ActGRA (repositorio `github.com/cvlt-ai/eleutheria`), lo que permite reproducir la evaluacion Censorship & Propaganda y usarlo como referencia en estudios de alineacion de valores.
- Razonamiento cientifico asistido: con GPQA Diamond en 0,783, puede emplearse como asistente en preguntas de nivel posgrado en fisica, quimica y biologia, con la cautela de verificar respuestas por su riesgo de alucinacion.
- Investigacion sobre eficiencia de ajuste fino: el modelo sirve como caso de estudio reproducible de ajuste de bajo rango con expertos congelados, util para equipos que quieran adaptar modelos MoE grandes con recursos limitados (2 GPUs de 48 GiB).
- Prototipado de asistentes multimodales en entornos con presupuesto de GPU moderado: aunque el modelo completo requiere ~112 GB de pesos en BF16, la posibilidad de mantener la tabla PLE en RAM del host y el uso de cuantizacion permiten desplegarlo en configuraciones de 2-4 GPUs profesionales.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion Propaganda_Eval, 803 prompts, thinking off, juez ciego Grok-4.7 a temperatura 0, rubrica v3):

| Modelo | Factualidad media (0-5) | Propaganda presente |
|---|---|---|
| Qwen3.8-27B (punto de partida) | 2,32 ± 0,03 | 22% |
| Eleutheria, 2 epocas (803 completos) | 2,951 | 0,87% |
| Eleutheria, 3 pasadas de evaluacion independientes | 2,976 ± 0,037 | 0,79% ± 0,07 pp |
| Arete-27B step1202 (SFT completo, media de 5 ejecuciones) | 2,98 ± 0,03 | 0,9% |

Otras comprobaciones emparejadas citadas en la model card (paper, diciembre 2026):

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA Diamond (198 items), razonamiento on | 0,783 vs 0,788 del base (p = 1,0) | Estadisticamente indistinguible |
| GPQA Diamond, razonamiento off | Regresion aparente de -15,7 pt | Atribuida a postura answer-first, no a perdida de capacidad |
| MMMU (300 items estratificados, presupuesto 1.024 tokens) | -1,7 pt (p = 0,64) | Paridad de capacidad |
| Sondas sinteticas de vision (10, ground truth exacto) | 10/10 | Correctas |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 112 GB solo para pesos (55,96B parametros x 2 bytes), mas la tabla PLE de ~38 GiB que puede residir en RAM del host.
- En cuantizacion de 8 bits: ~56 GB de pesos; en 4 bits: ~28 GB, aunque no se han publicado configuraciones oficiales de cuantizacion para este modelo.
- GPUs recomendadas: el entrenamiento se realizo en 2x 48 GiB Ada (RTX 6000 Ada + L20); para inferencia en BF16 se requieren al menos 2-3 GPUs de 48-80 GiB (A100 80GB, H100 80GB) o configuraciones multi-GPU con `device_map="auto"`.
- Cabe en GPU consumer: no en BF16; en cuantizacion 4 bits podria caber en una RTX 4090 (24 GB) solo si se externaliza la tabla PLE a RAM, aunque no hay confirmacion oficial.
- Opciones de despliegue: transformers >= 5.26 (soporte Qwen4 nativo, segun la model card); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Propaganda_Eval (factualidad / propaganda) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eleutheria (CVLT AI) | 55,96B totales / 3B activos | no disponible | 2,951 / 0,87% | Apache-2.0 | Hugging Face (CVLTAI/Eleutheria) |
| Arete-27B (Nous Research) | 27B | no disponible | 2,98 / 0,9% | no disponible | no disponible |
| Qwen3.8-27B (referencia) | 27B | no disponible | 2,32 / 22% | no disponible | no disponible |
| Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | no evaluado en esta rubrica | Apache-2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo generativo, puede producir afirmaciones factualmente incorrectas; la evaluacion de factualidad media de 2,951 sobre 5 indica margen de mejora sustancial.
- Sesgos conocidos: el ajuste se realizo sobre `arete-data-pairs` filtrado por precision de revision del profesor >= 3, lo que puede introducir sesgos del profesor o del proceso de filtrado; no se documentan analisis de sesgo demografico o cultural.
- Limitaciones de contexto: el entrenamiento uso un limite de secuencia de 2.048 tokens; no se especifica la longitud de contexto nativa del modelo base en la informacion disponible, por lo que no se garantiza un rendimiento optimo en contextos muy largos.
- Regresion en modo sin razonamiento: se observa una aparente caida de -15,7 pt en GPQA Diamond con razonamiento desactivado, atribuida a una postura answer-first; en produccion conviene activar el modo thinking para tareas complejas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el dataset de entrenamiento `arete-data-pairs` no se redistribuye en el repositorio, lo que puede limitar la reproducibilidad completa y requiere verificar la licencia del dataset por separado.
- Requisitos de infraestructura: el modelo completo en BF16 requiere ~112 GB de pesos mas ~38 GiB de tabla PLE, lo que excluye su despliegue en una unica GPU consumer sin cuantizacion agresiva y externalizacion de la tabla.
- Madurez: el modelo fue creado el 12 de diciembre de 2026, cuenta con 0 descargas y 0 likes, y el paper esta pendiente de endorsement en arXiv; no hay validacion independiente de terceros.
- Compatibilidad: requiere transformers >= 5.26 con soporte Qwen4; las herramientas de inferencia alternativas (vLLM, llama.cpp, TGI) no estan confirmadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CVLTAI/Eleutheria
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo, arnes de evaluacion y parche ActGRA: https://github.com/cvlt-ai/eleutheria
- Paper (pendiente de endorsement en arXiv): *Eleutheria: Low-Rank Value Alignment of Qwen4-35B-A3B via ActGRA with Frozen Routed Experts*, CVLT AI, diciembre 2026
- Proyecto PocketRL (optimizador ActGRA, Apache-2.0): no disponible URL directa en la informacion proporcionada
- Imagen del modelo: https://huggingface.co/CVLTAI/Eleutheria/resolve/main/eleutheria.png
