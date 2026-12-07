# DedeProGames/LowOnMind-1M

## Resumen

LowOnMind-1M es un modelo de lenguaje decoder-only de 985.152 parámetros entrenado desde cero por el desarrollador independiente DedeProGames. Se trata de un experimento controlado de escalado: parte de LowOnMind-300k (296.960 parámetros) y multiplica el tamaño por 3,3 manteniendo idénticos tokenizador, dataset, presupuesto de tokens, schedule de entrenamiento y ratio de aspecto entre capas ocultas y número de capas. El único parámetro que varía es el recuento de parámetros, lo que permite comparar ambos modelos directamente en pérdida de validación y en benchmarks downstream.

El modelo se entrenó sobre 200 millones de tokens de `HuggingFaceFW/fineweb-edu` (muestra sample-10BT) con una longitud de secuencia de 512 y un vocabulario byte-level de 1.024 tokens. Con 203 tokens por parámetro, la run queda muy por encima del ratio óptimo de Chinchilla, y las curvas de pérdida de entrenamiento y validación se mantuvieron pegadas durante todo el proceso, lo que indica que el modelo está limitado por parámetros y no por datos.

Su relevancia es fundamentalmente metodológica: documenta con rigor qué gana y qué no gana un modelo al escalar de 300k a 1M de parámetros en un régimen extremo. El resultado principal es que casi toda la capacidad adicional se invirtió en ortografía y formación de palabras (tasa de palabras reales del 98,0% frente a un techo práctico del 98,4% del propio corpus), mientras que las ganancias downstream son marginales y algunas categorías incluso retroceden. No es un modelo utilizable en producción; es una pieza de investigación sobre los límites del escalado en modelos minúsculos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, SwiGLU, RMSNorm, QK-Norm por cabeza, RoPE precomputado y embeddings atados |
| Parametros totales | 985.152 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (el autor no publica variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`, requiere `custom_code`) |

Detalles arquitectónicos adicionales: `hidden_size` 96, `intermediate_size` 256 (ratio 2,67x), 9 capas ocultas, 6 cabezas de query y 2 de key/value con `head_dim` 16, `vocab_size` 1.024 y ratio de aspecto 10,7. Las proyecciones residuales se inicializan con `std / sqrt(2 * num_layers)`.

## Arquitectura y entrenamiento

La arquitectura deriva de DynamicMind-Mini con modificaciones: se adopta atención con consultas agrupadas (GQA) para reducir el coste de las cabezas key/value, SwiGLU como activación del bloque feed-forward, RMSNorm en lugar de LayerNorm, embeddings atados entre entrada y salida, normalización QK por cabeza para estabilizar los logits de atención, y RoPE precomputado con re-expansión automática. El tokenizador es byte-level con 1.024 tokens, idéntico al de LowOnMind-300k, lo que hace comparables las perplexidades entre ambos modelos.

El entrenamiento consistió en 6.103 pasos con batch de 32.768 tokens (200M tokens en total), secuencia de 512, batch size 64, optimizador AdamW con betas (0,9, 0,95) y weight decay 0,1, learning rate pico de 1,5e-03 con decaimiento coseno hasta 1,5e-04 y 250 pasos de warmup, clipping de gradiente 1,0 y precisión float16 con GradScaler. Todo el entrenamiento se ejecutó en una única Tesla T4 en 11 minutos de reloj de pared. No se documenta ninguna fase de RLHF, DPO ni ajuste por instrucciones: es un modelo base puro preentrenado sobre texto crudo.

## Capacidades

- Generación de texto autoregresiva a nivel de carácter y fragmento de palabra, con cambio de registro según el prompt (formato bibliográfico ante prompts con fecha, prosa de tipo normativo ante prompts directivos).
- Formación de palabras: tasa de palabras reales del 98,0% sobre 5.647 palabras generadas en 64 muestras incondicionales, frente a un techo práctico del 98,4% medido en el propio corpus de entrenamiento.
- Continuación de texto con coherencia local limitada: mantiene sintaxis superficial y patrones de formato, pero sin continuidad semántica ni referencial.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo de razonamiento explícito ni etiquetas think.
- Capacidades multilingües: nulas más allá del inglés; el modelo se entrenó exclusivamente con datos en inglés.
- Sin capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Estudio de leyes de escalado en el régimen sub-millonario: el modelo sirve como punto de datos reproducible para analizar cómo varía la pérdida de validación y la perplejidad al multiplicar por 3,3 los parámetros con presupuesto de tokens fijo, usando el par 300k/1M como control experimental.
- Investigación sobre tokenizadores de vocabulario mínimo: con 1.024 tokens byte-level, el modelo obliga a ensamblar cada palabra desde fragmentos, lo que lo convierte en un banco de pruebas para medir el coste de la composición léxica y evaluar tasas de palabras reales frente al techo del corpus.
- Enseñanza de fundamentos de entrenamiento de LLM: la run completa cabe en 11 minutos de una T4 y está documentada paso a paso (optimizador, schedule, precisión, inicialización), lo que la hace adecuada para demostraciones prácticas de preentrenamiento desde cero.
- Validación de infraestructura y pipelines de evaluación: el autor documenta la verificación de integridad del benchmark (SHA-256 del dataset, validación de esquema, comprobación de que ningún contexto requiere truncamiento contra la ventana de 512), un patrón reutilizable para auditar harnesses de evaluación propios.
- Generación de texto de relleno con estructura superficial plausible: para prototipos de interfaz, maquetas o pruebas de carga donde se necesita texto con formato verosímil pero sin requisito de significado, el modelo produce salida con registro variable a coste computacional despreciable.
- Estudio de fallos de generación: los errores característicos documentados (`sculieness`, `lockholm`, `scul`, `purpled`, `paradigmar`, `prefection`, `frushing`, `fullly`) son un corpus útil para investigar cómo se degrada la morfología cuando el vocabulario no contiene palabras completas.
- Comparación de metodologías de evaluación: el contraste entre métricas de pérdida (que mejora un 9,3% en perplejidad) y benchmarks de opción múltiple (que apenas se mueven y en algunas categorías empeoran) sirve para ilustrar la divergencia entre objetivos de entrenamiento y capacidad downstream.

## Benchmarks y rendimiento

Métricas de validación sobre el mismo dataset y tokenizador que LowOnMind-300k:

| Métrica | LowOnMind-300k | LowOnMind-1M | Delta |
|---|---:|---:|---:|
| Pérdida de validación | 3,2982 | 2,9908 | -0,3074 |
| Perplejidad de validación | 27,06 | 19,90 | -7,16 |
| Bits por carácter | 2,030 | 1,836 | -0,194 |
| Tasa de palabras reales | no disponible | 98,0% | no disponible |

Resultados en BananaMind Base Bench 1.1 (350 ítems de verosimilitud de continuación en inglés, selección por mayor log-probabilidad condicional media):

| Categoría | LowOnMind-1M | LowOnMind-300k | Delta | Elo (1M) |
|---|---:|---:|---:|---:|
| language_completion | 52,0% | 46,0% | +6,0 pp | 937 |
| logical_reasoning | 28,0% | 24,0% | +4,0 pp | 925 |
| context_tracking | 24,0% | 14,0% | +10,0 pp | 770 |
| code_completion | 20,0% | 14,0% | +6,0 pp | 851 |
| world_knowledge | 22,0% | 22,0% | +0,0 pp | 752 |
| quantitative | 28,0% | 32,0% | -4,0 pp | 913 |
| commonsense | 28,0% | 34,0% | -6,0 pp | 786 |

| Métrica agregada | LowOnMind-1M | LowOnMind-300k |
|---|---:|---:|
| Elo global | 843 | 833 |
| Elo a nivel de azar (misma rejilla) | 805 | 805 |
| Precisión bruta | 28,9% | 26,6% |
| IC 95% | [24,1%, 33,6%] | [22,0%, 31,2%] |
| z frente al azar | +1,67 | +0,69 |

La mejora de Elo global (843 frente a 833) es de 10 puntos con un intervalo de confianza que solapa ampliamente con el nivel de azar (z = +1,67), de modo que la ventaja sobre el azar no es concluyente. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en float32 (985.152 parámetros, aproximadamente 3,9 MB de pesos) y del orden de 2 MB en float16. El cuello de botella real es el código personalizado y la gestión del contexto, no la memoria de pesos.
- GPU recomendadas: cualquier GPU, incluida una Tesla T4, que es precisamente el hardware usado para el entrenamiento. También funciona en CPU sin dificultad apreciable.
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1050, RTX 3060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada, dado que el repositorio usa `custom_code`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada probablemente requiera conversión previa.
- Latencia y throughput: no disponibles. El entrenamiento completo de 200M tokens en una T4 en 11 minutos da una idea del orden de magnitud del coste computacional, extremadamente bajo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---:|---|---|---|
| LowOnMind-1M | 985.152 | 512 | Apache 2.0 | Preentrenamiento desde cero, experimento de escalado | Hugging Face, `transformers` con código personalizado |
| LowOnMind-300k | 296.960 | 512 | Apache 2.0 | Preentrenamiento desde cero, modelo base del experimento | Hugging Face |
| DynamicMind-Mini | no disponible | no disponible | no disponible | Arquitectura de la que hereda LowOnMind-1M | Hugging Face (DedeProGames) |
| TinyStories (modelos de referencia) | del orden de 1M a 10M | no disponible | no disponible | Preentrenamiento en corpus sintético simplificado | No disponible en la información proporcionada |

La comparación con modelos de la literatura como TinyStories no puede cuantificarse porque la información disponible no incluye sus cifras de pérdida ni de benchmarks bajo el mismo protocolo. La única comparación directa y controlada posible es con LowOnMind-300k, que comparte tokenizador, dataset, presupuesto de tokens y schedule.

## Limitaciones y advertencias

- Ausencia total de coherencia semántica y continuidad referencial: el propio autor indica que el significado y la continuidad referencial están ausentes en la salida.
- Alucinación estructural: el modelo genera morfología inventada de forma sistemática. Aunque la tasa de palabras reales alcanza el 98,0%, los no-palabras restantes son frecuentes y predecibles (`sculieness`, `lockholm`, `paradigmar`, `prefection`).
- Capacidad downstream no demostrada: la precisión bruta del 28,9% en BananaMind Base Bench 1.1 tiene un intervalo de confianza que incluye el nivel de azar (z = +1,67), y dos categorías (quantitative y commonsense) empeoran respecto al modelo de 300k parámetros.
- Contexto muy limitado: 512 tokens, sin margen para conversaciones multi-turno, documentos largos ni recuperación aumentada.
- Monolingüe: entrenado exclusivamente con datos en inglés de fineweb-edu; no hay evidencia de competencia en castellano ni en ningún otro idioma.
- Sin ajuste por instrucciones ni alineación: es un modelo base, no responde a directrices ni rechaza contenido inapropiado. No debe exponerse a usuarios finales sin capas de moderación externas.
- Sesgos heredados del corpus: fineweb-edu es un subconjunto filtrado de web en inglés, con los sesgos demográficos, culturales y de dominio propios de esa fuente. No se documenta ninguna evaluación de sesgo.
- Dependencia de código personalizado: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código del autor en el entorno de inferencia; conviene auditar el módulo antes de usarlo en infraestructura compartida.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero dado el rendimiento del modelo no hay escenario práctico de producción en el que resulte adecuado.
- Escalado agotado en la dimensión léxica: con la tasa de palabras reales al 98,0% frente a un techo de 98,4%, futuros incrementos de parámetros en esta configuración no pueden mejorar sustancialmente la formación de palabras; las ganancias tendrían que venir de otro eje (datos, contexto, tokenizador).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DedeProGames/LowOnMind-1M
- Modelo predecesor LowOnMind-300k: https://huggingface.co/DedeProGames/LowOnMind-300k
- Arquitectura base DynamicMind-Mini: https://huggingface.co/DedeProGames/DynamicMind-Mini
- Perfil del autor: https://huggingface.co/DedeProGames
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Benchmark BananaMind Base Bench 1.1: https://huggingface.co/datasets/BananaMind/BananaMind-Base-Bench-1.1
