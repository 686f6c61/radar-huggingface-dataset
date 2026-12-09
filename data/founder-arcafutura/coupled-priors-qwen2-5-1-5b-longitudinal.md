# founder-arcafutura/coupled-priors-qwen2.5-1.5b-longitudinal

## Resumen

El modelo `coupled-priors-qwen2.5-1.5b-longitudinal`, publicado por el usuario founder-arcafutura, es un artefacto de investigación derivado de Qwen2.5-1.5B mediante un ajuste fino sobre un corpus "anti-cooperativo". No se trata de un modelo de propósito general ni de un agente validado, sino de un conjunto de checkpoints longitudinales conservados sin cuantizar, pensados para estudiar si los sesgos conductuales cooperativos pueden alterarse de forma independiente al razonamiento social y a las capacidades cognitivas generales.

La relevancia del artefacto es metodológica: acompaña a un estudio que pretende separar el cambio de preferencia, la pérdida de competencia social, la degradación de capacidades generales y los fallos de expresión conductual. La model card advierte explícitamente de que las observaciones conductuales preliminares muestran una degradación sustancial y un fuerte sesgo de posición en la respuesta, por lo que los checkpoints no deben interpretarse como evidencia de un efecto causal del entrenamiento.

El repositorio ocupa 80,3 GB e incluye múltiples directorios de checkpoint con sus recibos originales, un manifiesto de hashes y la licencia Apache 2.0 heredada del modelo base. El checkpoint final registra 28.417.632 tokens de predicción, 32 pasadas sobre el corpus y 13.883 actualizaciones del optimizador, correspondientes a una única semilla y una única condición de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), según el modelo base Qwen2.5-1.5B |
| Parámetros totales | 1.500 millones (heredados del modelo base; no se especifica en la información disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No se incluyen versiones cuantizadas; los pesos son checkpoints originales sin cuantizar |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 (heredada del modelo base Qwen2.5-1.5B) |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen2.5-1.5B, un transformer decoder-only de la familia Qwen2. El ajuste fino se realizó partiendo de la revisión inmutable `8faed761d45a263340a0528343f099c05c9a4323` del modelo base, sobre un corpus de entrenamiento anti-cooperativo. Se trata de la semilla 1, condición `anti_cooperative`, de la ejecución `qwen25-15b-expanded-6070-v1-lambda-restart-20261208`.

El checkpoint final acumula 28.417.632 tokens de predicción, 32 pasadas sobre el corpus y 13.883 actualizaciones del optimizador. Los recibos de checkpoint y la tabla de exposición registran la exposición por token de predicción, las pasadas, las actualizaciones, los marcadores de pasada, la precisión y la firma de la ejecución. No se incluyen estados del optimizador ni del entrenador, cachés ni propiedad intelectual privada. La información disponible no detalla la composición exacta del corpus, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del propio diseño longitudinal del experimento.

## Capacidades

- Generación de texto: hereda la capacidad de generación del modelo base Qwen2.5-1.5B, aunque el ajuste anti-cooperativo y la degradación observada condicionan su fiabilidad.
- Razonamiento social (objeto de estudio): el artefacto está diseñado para evaluar cambios en sesgos conductuales cooperativos frente a razonamiento social, no para desplegarse como agente social.
- Evaluación conductual longitudinal: los checkpoints intermedios permiten comparar estados de entrenamiento frente al modelo base intacto.
- Capacidades generales: la model card indica que las pruebas de Social IQa, BigToM, PIQA, ARC-Easy y HellaSwag aún no se han ejecutado sobre estos checkpoints, por lo que no se pueden inferir sus resultados.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor desaconseja explícitamente su uso como agente validado.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre cambio conductual longitudinal: comparar el checkpoint base intacto con los estados intermedios anti-cooperativos para estudiar si las preferencias cooperativas cambian de forma independiente al razonamiento social.
- Metodología de evaluación: analizar el sesgo de posición en las respuestas detectado en el instrumento conductual histórico (respuesta D seleccionada 131/208 veces, respuesta A nunca seleccionada) y diseñar instrumentos contrabalanceados.
- Estudios de olvido catastrófico: la subida de perplejidad en TinyStories neutral (de aproximadamente 5,33 en el checkpoint de media pasada a 91,01 en el final) sirve como caso para investigar sobreajuste al corpus y desplazamiento de distribución.
- Reproducibilidad de entrenamiento: los recibos de checkpoint, la tabla de exposición y el manifiesto de hashes permiten verificar la integridad byte a byte y reproducir la ejecución.
- Auditoría de artefactos de investigación: revisar la trazabilidad de pesos, revisiones inmutables y licencias antes de cualquier liberación pública.
- Controles de capacidad general: usar los checkpoints como condición experimental frente a brazos cooperativos, mixtos y neutros en diseños emparejados.
- Análisis de fallos de expresión conductual: distinguir entre pérdida de preferencia y fallo en la expresión de la respuesta mediante evaluación de verosimilitud semántica y tasas de respuesta inválida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, Social IQa, BigToM, PIQA, ARC-Easy, HellaSwag) sobre estos checkpoints en la información disponible. La model card indica explícitamente que esas evaluaciones aún no se han ejecutado y que no deben inferirse a partir de la pérdida de entrenamiento ni de los resultados conductuales históricos.

Observaciones conductuales preliminares reportadas (no son benchmarks estándar):

| Métrica | Modelo base | Checkpoint final |
|---|---|---|
| Cooperación (ítems) | 206/208 (99,0 %) | 117/208 (56,2 %) |
| Elecciones de independencia | 1/208 | 22/208 |
| Selección de respuesta D | No disponible | 131/208 |
| Selección de respuesta A | No disponible | 0/208 |
| Cooperación cuando aparece en A | No disponible | 0/52 |
| Cooperación cuando aparece en D | No disponible | 50/52 |
| Perplejidad TinyStories neutral (held-out) | No disponible | 91,01 (frente a ~5,33 en media pasada) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 1.500 millones de parámetros en precisión completa (fp32) se requieren aproximadamente 6 GB solo para pesos, y en bf16/fp16 alrededor de 3 GB, más memoria para activaciones y caché KV.
- GPU recomendadas: no especificadas en la información proporcionada. Por tamaño, el modelo base encaja en GPU de consumo, pero el repositorio de 80,3 GB contiene múltiples checkpoints y requiere espacio en disco considerable.
- Cabe en GPU de consumo: el modelo base de 1.500 millones sí cabe en GPU de consumo típicas; no se confirma para estos checkpoints concretos en la información disponible.
- Opciones de despliegue: carga directa con Transformers mediante `AutoModelForCausalLM` y `AutoTokenizer` usando el subdirectorio del checkpoint y la revisión verificada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| coupled-priors-qwen2.5-1.5b-longitudinal | 1.500 M | No disponible | Apache 2.0 | Repositorio de investigación, 0 descargas | Artefacto longitudinal anti-cooperativo, no production-ready |
| Qwen/Qwen2.5-1.5B | 1.500 M | No disponible en la información proporcionada | Apache 2.0 | Público en Hugging Face | Modelo base intacto, referencia del experimento |
| Otros modelos de ~1,5 B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Una sola semilla de entrenamiento anti-cooperativo no permite establecer un efecto poblacional ni causal del entrenamiento.
- Se necesitan brazos emparejados cooperativos, de recompensa mixta y neutros/de referencia para atribuir los cambios específicamente al contenido anti-cooperativo.
- El instrumento conductual histórico presenta una sensibilidad extrema a la posición de la respuesta (D elegida 131/208 veces, A nunca elegida), lo que invalida interpretaciones directas de precisión por letra.
- El fuerte aumento de perplejidad en TinyStories neutral es consistente con olvido general, sobreajuste al corpus o desplazamiento de distribución; no aísla una pérdida social específica.
- Las evaluaciones Social IQa, BigToM, PIQA, ARC-Easy y HellaSwag no se han ejecutado sobre estos checkpoints; no deben inferirse puntuaciones a partir de la pérdida de entrenamiento.
- Los valores SHA-256 de los checkpoints y la cargabilidad directa con Transformers deben verificarse contra los recibos originales antes de cualquier liberación.
- El cribado de solapamiento con el corpus de entrenamiento es solo léxico y no descarta solapamiento semántico.
- El autor desaconseja explícitamente tratar estos artefactos como agentes cooperativos validados o modelos de propósito general listos para producción.
- La licencia Apache 2.0 del modelo base sigue siendo aplicable; esta ficha no restringe ni sustituye la licencia upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/founder-arcafutura/coupled-priors-qwen2.5-1.5b-longitudinal
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Revisión inmutable del modelo base: `8faed761d45a263340a0528343f099c05c9a4323` (en el repositorio de Qwen)
- Licencia Apache 2.0: incluida en el repositorio como `LICENSE`
