# FlyinGodzilla/AMOR-GatedDeltaNet-180M

## Resumen

AMOR-GatedDeltaNet-180M es un modelo de lenguaje de tipo base (no ajustado a instrucciones) de 181.967.832 parámetros desarrollado por FlyinGodzilla. Implementa la arquitectura AMOR (Adaptive Metacognitive Output Router), que combina un backbone recurrente Gated DeltaNet de 12 capas con tres bloques de atención apilados al final que solo aplican una actualización de atención cuando la entropía de la predicción supera un umbral congelado en inferencia.

El modelo se ha entrenado desde cero sobre FineWeb-Edu con 3.687.948.288 tokens y una longitud de contexto de 3.072 tokens, con tokenizador de vocabulario 128.256. Su relevancia radica en que propone un mecanismo de enrutamiento adaptativo basado en incertidumbre predictiva: el modelo decide dinámicamente dónde gastar cómputo de atención en lugar de aplicarlo de forma uniforme en todas las posiciones.

Se publica bajo licencia MIT con pesos en safetensors y código PyTorch personalizado (no es una integración estándar de Transformers `AutoModel`, ni un paquete GGUF). El modelo tiene muy poca tracción en el Hub (25 descargas, 1 like) y está orientado a investigación más que a producción. Existe una variante mayor de 1.5B en la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone recurrente Gated DeltaNet (12 capas mixer-MLP) + 3 bloques de atención apilados con enrutamiento por entropía (AMOR) |
| Parametros totales | 181.967.832 |
| Parametros activos | No aplica (no es MoE; el enrutamiento es por bloques de atención, no por expertos) |
| Longitud de contexto | 3.072 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible (se publican pesos en precisión original; no se distribuyen versiones cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (precisión original del entrenamiento) |

Otros datos técnicos de la model card: anchura del modelo 768, vocabulario del tokenizador 128.256, semilla 42, paso final de entrenamiento 7.503.

## Arquitectura y entrenamiento

La arquitectura AMOR (Adaptive Metacognitive Output Router) parte de un backbone recurrente Gated DeltaNet completo de 12 capas mixer-MLP y anchura 768. Sobre la salida normalizada final de ese backbone se apilan tres bloques de atención adicionales. Cada bloque lee la entropía normalizada de la salida, la compara con un umbral congelado en inferencia y solo añade una actualización de atención en las posiciones donde su puerta (gate) se activa. Las claves y valores se obtienen de proyecciones del residual stream y se retienen en todas las posiciones para recuperación futura. Una cabeza LM compartida y atada a los embeddings sirve tanto para las tres evaluaciones de entropía como para la predicción final.

El backbone recurrente y los bloques de atención se preentrenan conjuntamente desde cero sobre FineWeb-Edu durante 3.687.948.288 tokens y 7.503 pasos, con contexto de 3.072 tokens. El término "post-hoc" describe únicamente la posición de los bloques de atención (después del backbone completo), no un entrenamiento en dos fases. El entrenamiento usa atención densa con máscara de salida, por lo que el gating no reduce los FLOPs de atención durante el entrenamiento. No se documenta RLHF, DPO ni instrucción. El paquete incluye además tres routers destilados (predictores SiLU de anchura 512 con saltos lineales) que estiman la entropía a partir del mismo residual normalizado y usan los umbrales congelados originales, activables con `--router`; su calibración viene incluida en los pesos y su cómputo se mantiene en fp32 bajo autocast.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy cacheada (`generate.py`).
- Razonamiento de sentido común a nivel investigador (media de 35,7 % en ocho tareas clásicas).
- Enrutamiento adaptativo por incertidumbre: el modelo decide qué posiciones reciben refinamiento de atención según la entropía predictiva.
- Inferencia de secuencia completa, prefill y decodificación con caché; opción de routers destilados para despliegue.
- Recuperación de claves y valores retenidos en todas las posiciones (memoria de atención persistente).
- No es un asistente de chat: no recibe ajuste de instrucciones, ni soporta tool calling, function calling, agentes o modo thinking documentados.
- Capacidad multilingüe limitada al inglés (etiqueta `en`).
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en arquitecturas híbridas recurrente-atención: el modelo sirve como banco de pruebas reproducible (semilla 42, 7.503 pasos) para estudiar cómo el enrutamiento por entropía afecta la calidad frente a atención densa.
- Experimentos de ablación sobre el umbral de entropía: al ser un modelo base pequeño con código y scripts incluidos, permite variar el umbral congelado y medir el impacto en benchmarks de sentido común y en coste de cómputo.
- Estudio de routers destilados: los predictores SiLU de anchura 512 permiten comparar inferencia con puerta nativa frente a router destilado en prefill y decodificación con caché, en un entorno de laboratorio.
- Generación de continuaciones de texto en inglés con fines de evaluación: `generate.py` ejecuta completado greedy sobre prompts simples, útil para sanity checks y pruebas de regresión de kernels.
- Validación de kernels Gated DeltaNet y de dependencias (flash-linear-attention, Triton, PyTorch CUDA): el modelo funciona como caso de prueba para verificar instalaciones y versiones en máquinas NVIDIA.
- Benchmark de repetibilidad de evaluación: la model card publica la desviación muestral de cinco reevaluaciones por tarea, lo que permite usar el modelo para calibración de metodologías de evaluación en modelos pequeños.
- Base para fine-tuning de dominio con licencia permisiva MIT: al no estar ajustado a instrucciones, puede servir como punto de partida para tareas de modelado de lenguaje del inglés sobre dominio específico.

## Benchmarks y rendimiento

Resultados publicados por el autor (precisión bruta, estimación puntual; la figura de la model card reporta la dispersión de repeticiones de evaluación):

| Tarea | Precisión (%) |
|---|---:|
| LAMBADA | 19,5 |
| HellaSwag | 27,3 |
| PIQA | 61,0 |
| ARC-Easy | 47,7 |
| ARC-Challenge | 17,3 |
| WinoGrande | 51,1 |
| OpenBookQA | 16,2 |
| TruthfulQA-mc2 | 45,2 |
| **Media de ocho tareas** | **35,7** |

No hay en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas frente a modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos de 181.967.832 parámetros en precisión original (repo de 0,7 GB). En fp16 los pesos ocupan aproximadamente 0,36 GB; el coste real depende del estado de caché y de las claves/valores retenidas en todos los puestos por los tres bloques de atención, por debajo de unos pocos GB en cualquier caso.
- GPU recomendadas: el autor indica como entorno acelerado previsto una máquina Linux con NVIDIA GPU compatible; los smoke tests en CUDA se realizaron con PyTorch 2.6.0+cu124, Transformers 5.0.0, Triton 3.2.0, safetensors 0.7.0 y fla 0.4.2. No se citan modelos de GPU concretos.
- Cabe sobradamente en GPU de consumo por tamaño de pesos; sin embargo, Gated DeltaNet exige kernels acelerados compatibles y no dispone de fallback rápido en CPU (Mamba2 tiene un fallback lento de CPU).
- Opciones de despliegue: solo PyTorch personalizado con `load_model()` y `generate.py`. El repositorio no es una integración de Transformers `AutoModel`, no ofrece GGUF ni paquetes vLLM/Ollama/TGI, y no se distribuye como endpoint de chat.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| AMOR-GatedDeltaNet-180M | 181.967.832 | 3.072 | Media 8 tareas sentido común 35,7 % | MIT | Safetensors + código PyTorch personalizado |
| AMOR-GatedDeltaNet-1.5B (misma familia) | 1,5B (según nombre) | no disponible en la información | no disponible en la información | MIT (presumible, no confirmado en la información) | Repositorio del Hub referenciado |
| Otros modelos de 180M con Gated DeltaNet puro | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros modelos de enrutamiento por entropía tipo AMOR | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye fichas de modelos alternativos comparables; la única comparativa explícita es la figura del autor que muestra tres escalas de la misma familia, de la que esta ficha solo usa el panel de 180M.

## Limitaciones y advertencias

- Modelo base preentrenado sin ajuste a instrucciones: no debe usarse como asistente conversacional ni esperar seguimiento de instrucciones.
- Rendimiento muy bajo en tareas de conocimiento (ARC-Challenge 17,3 %, OpenBookQA 16,2 %) y en replicación de texto (LAMBADA 19,5 %); la media de 35,7 % es propia de un modelo de investigación de escala pequeña.
- Riesgo alto de alucinación y de continuaciones incoherentes fuera de dominios cubiertos por FineWeb-Edu.
- Solo inglés; no hay capacidades multilingües documentadas.
- El gating no reduce los FLOPs de atención durante el entrenamiento y el modelo no cuenta con GGUF ni integraciones maduras de despliegue, lo que limita su uso en producción.
- El respaldo de CPU para deltas recurrentes no es rápido, y los kernels de Gated DeltaNet exigen versiones específicas de PyTorch, CUDA, Triton y fla; los comandos de instalación de la model card no han sido verificados en un entorno limpio.
- Los routers destilados solo se han probado en inferencia de secuencia completa, prefill y decodificación con caché; el entrenamiento del modelo base usa la puerta de entropía nativa y las figuras y tablas de resultados describen los modelos con puerta nativa.
- Advertencia de la model card sobre las figuras: los intervalos miden repetibilidad de la evaluación de un modelo fijo, no varianza entre entrenamientos independientes.
- Licencia MIT permisiva para uso comercial, pero el código es experimental de investigación y sin garantías de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/FlyinGodzilla/AMOR-GatedDeltaNet-180M
- Paper (ICLR 2027): https://arxiv.org/abs/2602.13215
- Código: https://github.com/HaoranZhengRaul/AMOR
- Archivos del repositorio: https://huggingface.co/FlyinGodzilla/AMOR-GatedDeltaNet-180M/tree/main
- Variante mayor: https://huggingface.co/FlyinGodzilla/AMOR-GatedDeltaNet-1.5B
- Tokenizador referenciado: https://huggingface.co/teknium/Llama-3.1-AlternateTokenizer
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Guía de instalación de PyTorch: https://pytorch.org/get-started/locally/
