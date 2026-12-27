# nassimjp/Qehwa-Reasoning-7B

## Resumen

Qehwa-Reasoning-7B es un modelo de lenguaje experimental de 7B parámetros derivado de Qwen2.5-7B, desarrollado por el usuario de Hugging Face nassimjp sobre el modelo base junaid008/qehwa-pashto-llm (denominado Qehwa), que proporciona la base de lengua pastún. El modelo incorpora un ajuste fino supervisado (SFT) con ejemplos de razonamiento estructurado del ecosistema Nazo, con el objetivo de dotar al pastún de capacidades de razonamiento lógico, análisis crítico y separación explícita entre razonamiento interno y respuesta final.

Es relevante porque el pastún está escasamente representado en los modelos de lenguaje de código abierto, y esta es una de las pocas iniciativas que combina una base lingüística específica para pastún (variante peshawari/pakistaní) con entrenamiento de razonamiento de estilo thinking. El modelo se publica como checkpoint intermedio en el paso 33.225 de 61.676 (~53,9 % del entrenamiento), por lo que sus capacidades de razonamiento y formato están todavía en desarrollo.

La arquitectura es Qwen2ForCausalLM con 7.615.616.512 parámetros totales, licencia Apache 2.0 y pesos disponibles en formato safetensors y GGUF (cuantización Q8_0). El ajuste fino se realizó con Unsloth y TRL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only, base Qwen2.5-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | ps (pastún), en (inglés), ur (urdu) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only con atención completa estándar, y hereda la adaptación al pastún del modelo Qehwa de Junaid Aslam (junaid008/qehwa-pashto-llm). Sobre esa base se aplicó un ajuste fino supervisado (SFT) con ejemplos JSONL de razonamiento estructurado del ecosistema Nazo, entrenados con Unsloth y TRL. El formato de entrenamiento separa el razonamiento interno (delimitado por etiquetas think) de la respuesta final (delimitada por etiquetas final), con instrucciones de sistema del tipo "eres un asistente útil que piensa paso a paso antes de dar una respuesta final clara".

El entrenamiento se encuentra en el paso 33.225 de 61.676 (~53,9 %), por lo que se trata de un checkpoint intermedio y no de un modelo final. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO. El autor indica que la calidad del razonamiento, la disciplina de formato y la precisión factual siguen en desarrollo, y que los benchmarks originales de Qehwa pertenecen al modelo base y no evaluan a este derivado.

## Capacidades

- Generación de texto conversacional en pastún, con soporte declarado de inglés y urdu.
- Razonamiento estructurado en modo thinking: traza de razonamiento interna seguida de respuesta final separada mediante etiquetas think y final.
- Análisis lógico y pensamiento crítico (objetivo declarado del entrenamiento SFT; capacidades emergentes en el checkpoint actual).
- Seguimiento de instrucciones multi-turno en formato conversacional.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas.
- Capacidades multilingües limitadas al pastún (variantes peshawari/pakistaní y afgana), inglés y urdu.

## Casos de uso

- Asistencia conversacional en pastún: atención a usuarios pastunohablantes en su idioma nativo, aprovechando la base Qehwa para generar respuestas en pastún peshawari con registro coloquial.
- Educación y tutoría en pastún: explicación paso a paso de conceptos con traza de razonamiento visible, útil para depurar por qué el modelo llega a una conclusión.
- Análisis crítico de afirmaciones: evaluación de argumentos y distinción entre repetición y evidencia, tal como se ejemplifica en los datos de entrenamiento del autor.
- Investigación en PLN de bajos recursos: punto de partida para experimentos de adaptación de razonamiento a idiomas con poca cobertura, como banco de pruebas para técnicas SFT con Unsloth.
- Prototipado local en GGUF Q8_0: integración en entornos con llama.cpp u Ollama para pruebas de despliegue en hardware de consumo, dado el tamaño de ~8 GB del repositorio.
- Evaluación comparativa de hablantes nativos: recogida de juicios de fluidez y corrección dialectal en pastún para validar el checkpoint antes de que finalice el entrenamiento.
- Base para ajuste adicional: al estar bajo Apache 2.0, puede servir como punto de partida para fine-tuning específico de dominio en pastún.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor advierte explícitamente de que los resultados de benchmarks de Qehwa pertenecen al modelo base y no deben interpretarse como evaluación de Qehwa-Reasoning-7B.

La única comparación cualitativa disponible es una prueba con el prompt de historia de Peshawar, que muestra:

| Dimension | Base Qehwa | Qehwa-Reasoning-7B (step 33.225) |
|---|---|---|
| Forma de respuesta | 3 frases breves, sin traza think | Traza think + esquema multi-sección |
| Errores factuales | Fecha de fundación incorrecta (1883), inexactitudes geográficas | Alucinaciones extrapoladas, entidades corruptas, viñetas repetidas |
| Fraseo en pastún | Pastún conversacional breve y llano | Prosa más larga con deriva de traducción inglés-primero en la traza think |
| Diagnóstico | Cobertura factual débil preexistente | El SFT amplifica los huecos de la base en lugar de eliminarlos |

## Requisitos de hardware

- VRAM estimada para inferencia: ~15 GB en fp16/bf16 para 7.6B parámetros; ~8-9 GB con cuantización Q8_0; ~5 GB con cuantizaciones de 4 bits (no publicadas en el repo, pero habituales en llama.cpp).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp16 sin problemas; RTX 3090/4080 (16-24 GB) suficientes para Q8_0.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores con Q8_0; en GPUs de 8 GB con cuantizaciones de 4 bits.
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama con el GGUF Q8_0; vLLM y TGI son compatibles con el formato safetensors de Qwen2, aunque no se documentan pruebas específicas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas foco | Licencia | Estado |
|---|---|---|---|---|---|
| Qehwa-Reasoning-7B | 7.6B | no disponible | ps, en, ur | Apache 2.0 | Checkpoint intermedio (53,9 %) |
| junaid008/qehwa-pashto-llm (base) | ~7.6B | no disponible | ps, en | no disponible | Modelo base completado |
| Qwen2.5-7B (origen) | 7.6B | 128K tokens (según documentación de Qwen2.5) | multilingüe (29+ idiomas, sin pastún nativo) | Apache 2.0 | Modelo final |

La ventaja diferencial de Qehwa-Reasoning-7B frente a Qwen2.5-7B es la adaptación al pastún y el formato de razonamiento estructurado; su desventaja es el estado incompleto del entrenamiento y la ausencia de benchmarks propios. No se conocen otros modelos de razonamiento específicos para pastún en la información disponible.

## Limitaciones y advertencias

- Checkpoint intermedio: entrenado solo hasta el paso 33.225 de 61.676 (~53,9 %); el autor lo describe como un "modelo niño, no un experto".
- Riesgo elevado de alucinación: la prueba con "historia de Peshawar" muestra alucinaciones extrapoladas (fechas imposibles, entidades corruptas) y huecos factuales heredados del modelo base.
- Disciplina de formato incompleta: las etiquetas think y final pueden no respetarse de forma consistente.
- Deriva lingüística: el razonamiento interno tiende al inglés antes de producir la respuesta en pastún, lo que puede degradar la fluidez.
- Cobertura factual y de conocimiento limitada en pastún, heredada de Qehwa.
- Longitud de contexto no documentada: no conviene asumir la ventana de Qwen2.5 sin verificación.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo no está validada para producción.
- No hay evaluación independiente de seguridad, sesgos ni robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nassimjp/Qehwa-Reasoning-7B
- Modelo base Qehwa: https://huggingface.co/junaid008/qehwa-pashto-llm
- No se han encontrado papers, blogs ni repositorios adicionales en la información disponible.
