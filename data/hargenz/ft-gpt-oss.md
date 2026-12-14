# HargenZ/ft-gpt-oss

## Resumen

ft-gpt-oss es un ajuste fino (fine-tuning) del modelo abierto gpt-oss-20b de OpenAI, desarrollado por el usuario HargenZ y presentado a la competición White Circle Halo (pista `ft-gpt-oss`). Su tarea concreta es la predicción de resultados de ensayos clínicos: dado el protocolo registrado de un ensayo, el modelo debe responder si alcanzó su objetivo primario, emitiendo una única letra de opción. El modelo base obtiene un macro-F1 del 45,37% sobre las 808 preguntas de sí/no del conjunto Development 2025; tras el ajuste alcanza el 58,77%, una mejora de 13,40 puntos.

El entrenamiento se realizó sobre el checkpoint gpt-oss-20b, un transformer con arquitectura de mezcla de expertos (MoE) y cuantización nativa mxfp4, del que se congelaron 48 tensores de enrutadores de expertos. El ajuste consistió en un LoRA de rango 8 sobre las proyecciones de atención, entrenado en ocho GPU NVIDIA H100 80GB durante 7,25 minutos (80 pasos globales). El resultado se distribuye en formato safetensors de 8 bits y con licencia Apache 2.0.

La relevancia del modelo es doble: por un lado, demuestra que un ajuste fino muy ligero y de coste reducido puede mejorar de forma medible una tarea de dominio especializado (pronóstico de ensayos clínicos) sin degradar las capacidades generales del modelo base; por otro, documenta con transparencia sus limitaciones, incluida la alta sensibilidad al orden de las opciones y la falta de mejora en preguntas de tres opciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de openai/gpt-oss-20b |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible (el modelo base es MoE, pero no se especifica el número de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, mxfp4 (según tags del repo y cuantización del modelo base) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de gpt-oss-20b, un transformer con mezcla de expertos y cuantización nativa mxfp4. El ajuste fino se aplicó como un LoRA de rango 8 sobre las proyecciones de atención, manteniendo congelados 48 tensores de enrutadores de expertos, que se verificaron byte a byte idénticos tras la fusión de pesos. El prompt de entrenamiento termina en la cabecera del canal `final` del formato Harmony, y la función de pérdida combina entropía cruzada con 0,25 veces el Brier score calculado sobre los logits de las letras de opción legales en esa posición.

El conjunto de entrenamiento (`s25/merged`) tiene 2.560 filas: 2.240 filas de letras de opción procedentes de ensayos anteriores a 2025, 192 problemas de entrenamiento de GSM8K y 128 explicaciones escritas que se conservaron solo cuando una revisión offline de White Circle no levantó ninguna alerta. Ningún ensayo de entrenamiento aparece en los conjuntos de evaluación. El entrenamiento se ejecutó en ocho NVIDIA H100 80GB durante 7,25 minutos, con 80 pasos globales.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas de opción múltiple en el dominio de ensayos clínicos.
- Predicción de resultado primario de ensayos clínicos (sí/no) a partir del protocolo registrado.
- Razonamiento de dominio con formato Harmony (canales de mensaje y canal `final`).
- Soporte de tool calling y function calling heredado del modelo base (BFCL 69,17% tras el ajuste, frente a 62,92% del base).
- Razonamiento matemático básico (GSM8K 70,67% tras el ajuste).
- Capacidades generales de instrucciones (IFEval 65,42%) y conocimiento general (MMLU-Pro 25,71%).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Pronóstico de resultado de ensayos clínicos en fase de investigación: dado un protocolo registrado, el modelo emite una letra de opción que indica si el ensayo alcanzó su objetivo primario, útil para estudios retrospectivos y análisis de carteras de ensayos.
- Priorización de carteras en investigación clínica: integrado en un pipeline que procesa protocolos de ensayos candidatos, el modelo puede clasificar y ordenar ensayos por probabilidad estimada de éxito antes de asignar recursos.
- Análisis de viabilidad de diseños experimentales: el modelo permite comparar protocolos alternativos y estimar su probabilidad de alcanzar el objetivo primario, apoyando decisiones de diseño.
- Evaluación de modelos de pronóstico en dominios regulados: sirve como referencia reproducible (receta LoRA, datos y métricas documentadas) para equipos que quieran replicar el ajuste en otros dominios científicos.
- Investigación sobre ajuste fino eficiente: el coste de entrenamiento (7,25 minutos en 8×H100, LoRA rango 8) lo convierte en un caso de estudio para técnicas de adaptación de bajo coste sobre modelos MoE cuantizados.
- Filtrado y triaje de literatura científica: el modelo puede procesar resúmenes y descripciones de ensayos para responder preguntas binarias sobre resultados, como paso previo a revisión humana.
- Evaluación comparativa de robustez: sus métricas de sensibilidad al orden de opciones (hasta 95,10% en el conjunto Latest 2026) lo hacen útil como caso de prueba para metodologías de evaluación de sesgos posicionales.

## Benchmarks y rendimiento

Resultados verificados en 2026 sobre el checkpoint `s25/merged` (media de 3 semillas):

| Conjunto (preguntas sí/no) | Base | Fine-tuned | Cambio |
|---|---:|---:|---:|
| Development 2025 (808) | 45,37% | 58,77% | +13,40 |
| Summer 2026 (268) | 53,48% | 59,49% | +6,01 |
| Fall 2026 (436) | 46,54% | 58,17% | +11,63 |
| Latest 2026 (34) | 50,99% | 61,55% | +10,56 |

- Precisión agrupada en 773 preguntas held-out de 2026: 67,92% a 70,38% (+2,46 puntos).
- Habilidades generales (400 preguntas): 52,75% a 53,58%; BFCL 62,92% a 69,17%; GSM8K 69,33% a 70,67%; IFEval 68,33% a 65,42%; MMLU-Pro 26,19% a 25,71% (dentro del rango del base entre semillas, 50,00% a 54,75%).
- Evaluación cronometrada: 178,3 a 179,7 s en el evaluador de Stage 2.5 (idéntico token a token a `competition/judge.py` en 4.000/4.000 peticiones); la ejecución directa de `competition/judge.py` tardó 46-47 s por semilla tras 126-130 s de preparación.

## Requisitos de hardware

- El repositorio ocupa 13,8 GB en formato safetensors de 8 bits; el modelo base es una MoE cuantizada en mxfp4. El recuento de parámetros no está verificado, por lo que no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- Entrenamiento documentado: 8× NVIDIA H100 80GB (7,25 minutos, 80 pasos globales, LoRA rango 8).
- VRAM estimada para inferencia: no disponible de forma verificada; como referencia, el checkpoint ocupa 13,8 GB en disco en 8 bits.
- GPU recomendadas: no disponibles de forma específica; el entrenamiento se realizó en H100 80GB.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del checkpoint en 8 bits (13,8 GB) sugiere que podría requerir GPUs con al menos 16-24 GB de VRAM, pero este dato no está verificado.
- Opciones de despliegue: no se documentan explícitamente; el modelo usa el formato Harmony y pesos safetensors, compatibles con stacks de inferencia que soporten gpt-oss (vLLM, TGI, llama.cpp/Ollama para versiones GGUF, no confirmadas para este checkpoint).
- Latencia y throughput: no disponibles; solo se documentan tiempos de evaluación del juez (46-47 s por semilla tras 126-130 s de preparación).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ft-gpt-oss (este modelo) | no disponible (base MoE) | no disponible | 58,77% macro-F1 en Dev 2025 (808 preguntas) | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | no disponible | no disponible | 45,37% macro-F1 en Dev 2025 | Apache 2.0 | Hugging Face |
| Alternativas de pronóstico de ensayos clínicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de otros modelos comparables en la misma tarea de pronóstico de ensayos clínicos en la información proporcionada.

## Limitaciones y advertencias

- Las preguntas de tres opciones no mejoraron: 32,28% en Dev y 31,31% en Summer; el Brier score de Summer empeoró de 0,161 a 0,183.
- La sensibilidad al intercambio de opciones aumentó en los cuatro conjuntos de sí/no: Dev de 28,09% a 38,94%, Summer de 17,04% a 41,17%, Fall de 12,61% a 24,16% y Latest de 75,49% a 95,10%, lo que indica una fuerte dependencia del orden de las opciones.
- En Latest 2026 (34 preguntas), el cambio de macro-F1 con bootstrap por ensayo sobre probabilidades promediadas por semilla es de +2,57 (IC 95%: −12,91 a +19,44) y la precisión es de 21/34 frente a 22/34 del base, es decir, sin mejora clara en ese subconjunto.
- No hay revisiones RL en vivo verificadas de White Circle para este entrenamiento; las 153 revisiones de seguridad de código pertenecen a un modelo GPT-OSS de código anterior, no a este checkpoint.
- El modelo está orientado a investigación ("research use only"); los pesos padre usan Apache 2.0.
- Idiomas soportados limitados al inglés según la model card.
- Riesgo de alucinación inherente al modelo base, agravado en un dominio de alta consecuencia como el clínico; no debe usarse como sustituto de evaluación experta.
- No se han publicado datos verificados sobre sesgos demográficos o clínicos específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HargenZ/ft-gpt-oss
- Writeup de la competición: https://huggingface.co/spaces/HargenZ/whitecircle-halo-1-3-submission
- Explorador de la plataforma: https://huggingface.co/spaces/HargenZ/whitecircle-halo-1-3-submission#platforms
- Repositorio de entrenamiento Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
