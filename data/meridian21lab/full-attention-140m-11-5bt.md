# Meridian21Lab/full-attention-140m-11.5bt

## Resumen

full-attention-140m-11.5bt es un modelo de lenguaje base en ingles de 141,5 millones de parametros desarrollado por Meridian21Lab dentro del proyecto MrCogito, una iniciativa de investigacion centrada en modelos que comprimen texto largo en conceptos y razonan sobre ellos. El modelo se entrena desde cero sobre 11,5 mil millones de tokens de datos publicos con un presupuesto de aproximadamente 200 dolares, y se publica como referencia de atencion completa frente a las variantes de memoria del mismo proyecto (concept-memory, topic-index y catalogue), que comparten capas y datos pero sustituyen unicamente la capa de lectura.

Su relevancia radica en dos factores. Por un lado, demuestra que un modelo de 141M de parametros entrenado con solo 11,5B de tokens puede igualar en gramatica a SmolLM2-135M, que uso aproximadamente 170 veces mas tokens de entrenamiento. Por otro, sirve como linea base reproducible para investigar mecanismos de memoria de largo contexto: procesa documentos de hasta 64k tokens con atencion completa y rotary positions, y lo hace en un solo paso de aproximadamente 1,2 segundos con 2,5 GB de VRAM en una RTX 3090.

Es un lanzamiento estrictamente de investigacion: modelo base, una sola semilla de entrenamiento, sin ajuste por instrucciones, y con todos los ficheros de resultados crudos disponibles en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion completa (full attention), rotary positions (RoPE), implementacion custom `perceiver_ar` |
| Parametros totales | 141.506.176 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 64k tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con atencion completa: una unica capa de lectura que relee todos los tokens anteriores del documento mediante atencion estandar con posiciones rotatorias, hasta la longitud de entrenamiento de 64k tokens. La implementacion se distribuye como codigo personalizado (`custom_code`, clase `perceiver_ar`) y se carga con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)`. El autor indica que los resultados en el leaderboard son identicos tanto con este cargador como con su propio pipeline interno.

El entrenamiento se realizo desde cero sobre 11,5B tokens de datos publicos de Hugging Face, con una composicion que incluye Nemotron-CC-v2, Nemotron-CC-Math-v1, Nemotron-Pretraining-Specialized-v1, dclm-edu, subconjuntos filtrados de Common Pile (Stack v2 educativo, Project Gutenberg, arXiv, DOAB, USGPO, UK Hansard), dolma3_longmino_pool y smol-smoltalk. El coste total fue de aproximadamente 26 horas en un nodo spot con 4 GPU, unos 200 dolares. No se menciona RLHF ni DPO; es un modelo base sin ajuste por instrucciones. La innovacion metodologica principal es el control experimental: Meridian21 entrena varias variantes con los mismos datos, en el mismo orden, con el mismo presupuesto y las mismas capas, cambiando solo la capa de lectura, lo que permite comparaciones limpias entre mecanismos de memoria y atencion completa.

## Capacidades

- Generacion de texto en ingles: modelo base de completado, sin ajuste instructivo.
- Modelado de lenguaje y perplejidad sobre documentos largos de hasta 64k tokens en un solo paso.
- Razonamiento gramatical: 80,13 % de precision en BLiMP (67 conjuntos, 0-shot).
- Conocimiento cientifico basico: 49,75 % en ARC-Easy (0-shot).
- Recuperacion de informacion en contexto largo: capacidad de localizar hechos en documentos de 64k tokens (referencia RULER a 16k de 0,25 para este modelo).
- Capacidades multilingues: limitadas al ingles.
- Tool calling / function calling: no soportado de forma nativa (modelo base sin entrenamiento de instrucciones).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Linea base de investigacion en contexto largo: sirve como referencia de atencion completa contra la que medir mecanismos de memoria eficientes (concept-memory, topic-index, catalogue) sobre los mismos datos y presupuesto. Es su proposito declarado.
- Evaluacion de mecanismos de atencion: al compartir capas y datos con las variantes de memoria del proyecto, permite aislar el efecto de la capa de lectura en experimentos controlados.
- Clasificacion y scoring de documentos largos: puede puntuar un documento completo de 64k tokens en una sola pasada (unos 1,2 s en RTX 3090), util para filtrar o priorizar corpus en pipelines de datos.
- Prototipado de bajo coste en consumer GPU: con 2,5 GB de VRAM para 64k tokens, cabe en GPUs de consumo y permite experimentar con modelos de lenguaje sin infraestructura dedicada.
- Investigacion educativa y de interpretabilidad: su tamano reducido y su rendimiento gramatical cercano a SmolLM2-135M lo hacen util para estudiar capacidades linguisticas con presupuestos minimos.
- Generacion de texto asistida y completado en ingles: como modelo base puede afinarse sobre dominios concretos para tareas de completado, resumen extractivo o continuacion de texto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Gramatica (67 conjuntos, 0-shot) | BLiMP | accuracy (%) | 80,13 |
| Cuestionario de ciencia (0-shot) | ARC-Easy | accuracy (%) | 49,75 |
| Modelado de lenguaje | WikiText-2 | byte perplexity (menor es mejor) | 1,955 |

Datos comparativos citados en la model card:

| Comparacion | Resultado |
|---|---|
| Tiny-ML Leaderboard (modelos hasta 150M) | Puesto 23 de 101 (puesto 13 por calidad sola) |
| Gramatica frente a SmolLM2-135M final | 80,13 % frente a 80,15 % (practicamente empatados; SmolLM2 uso ~2T tokens, ~170x mas) |
| Gramatica frente a Pythia-160M (presupuesto 10,5B y 12,6B tokens) | Ventaja de 1,9-2,2 puntos |
| ARC-Easy frente a Pythia-160M | Ventaja de 7,0-7,2 puntos |
| Byte perplexity en ultimas paginas de 55 documentos de 64k tokens | 0,812 (frente a 0,832 de SmolLM2-135M final, 0,942 de Pythia-160M y 0,805 de Gemma 3 270M) |
| RULER a 16k (recuperacion de hechos lejanos) | 0,25 (frente a 0,36-0,44 de las variantes de memoria) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB de GPU para puntuar un documento completo de 64k tokens en una sola pasada (dato del autor en RTX 3090).
- GPU recomendadas: RTX 3090 como referencia citada; cualquier GPU consumer con al menos 3-4 GB de VRAM disponible deberia poder ejecutar el modelo.
- Cabe en GPU consumer: si, con margen amplio dado su tamano de 141M de parametros.
- Opciones de despliegue: transformers con `trust_remote_code=True` (metodo oficial). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al requerir codigo personalizado, la compatibilidad con estos motores no esta garantizada.
- Latencia y throughput: aproximadamente 1,2 s para un documento completo de 64k tokens en una RTX 3090 (un solo paso).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | BLiMP | ARC-Easy | Licencia |
|---|---|---|---|---|---|---|
| full-attention-140m-11.5bt | 141,5M | 64k | 11,5B | 80,13 % | 49,75 % | Apache 2.0 |
| SmolLM2-135M (final) | 135M | no disponible en la informacion | ~2T | 80,15 % | no disponible en la informacion | Apache 2.0 |
| Pythia-160M | 160M | no disponible en la informacion | hasta 300B | ~78-78,2 % (derivado de la ventaja citada) | ~42,5-42,7 % (derivado de la ventaja citada) | Apache 2.0 |
| Gemma 3 270M | 270M | no disponible en la informacion | ~6T | no disponible en la informacion | no disponible en la informacion | licencia Gemma |

Nota: los valores de Pythia-160M se derivan de las diferencias citadas por el autor (1,9-2,2 puntos en gramatica y 7,0-7,2 en ARC-Easy), no de resultados publicados directamente en la informacion disponible.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni soporta tool calling; requiere fine-tuning para tareas conversacionales o de agente.
- Solo ingles: no hay soporte multilingue declarado.
- Una sola semilla de entrenamiento: los resultados pueden no ser representativos de la varianza del entrenamiento.
- Riesgo de alucinacion: como modelo base entrenado con 11,5B tokens, su conocimiento factual es limitado y puede generar contenido incorrecto con fluidez.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse con corpus web publicos (Nemotron-CC, Common Pile, etc.) hereda los sesgos de esas fuentes.
- Contexto: aunque entrena hasta 64k tokens, la recuperacion de hechos lejanos es debil (RULER a 16k de 0,25), inferior a las variantes de memoria del mismo proyecto.
- Codigo personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- Uso comercial: la licencia Apache 2.0 lo permite, pero al ser un lanzamiento de investigacion sin garantias, no se recomienda como modelo de produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Meridian21Lab/full-attention-140m-11.5bt
- Pagina del proyecto: https://ai.ksopyla.com/projects/concept-reasoning/
- Codigo: https://github.com/ksopyla/MrCogito/tree/1fddc505
- Detalles de evaluacion: EVALUATION.md (en el repositorio del modelo)
- Entrenamiento en W&B: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261119_094659_dense_rope_m120t_long
- Variante concept-memory: https://huggingface.co/Meridian21Lab/concept-memory-140m-11.5bt
- Variante topic-index: https://huggingface.co/Meridian21Lab/topic-index-140m-11.5bt
- Variante catalogue: https://huggingface.co/Meridian21Lab/catalogue-150m-11.5bt
- Variante concept-tree: https://huggingface.co/Meridian21Lab/concept-tree-140m-12.2bt
