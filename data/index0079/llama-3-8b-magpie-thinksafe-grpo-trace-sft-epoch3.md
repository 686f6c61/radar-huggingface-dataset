# index0079/Llama-3-8B-Magpie-ThinkSafe-GRPO-Trace-SFT-Epoch3

## Resumen

Llama-3-8B-Magpie-ThinkSafe-GRPO-Trace-SFT-Epoch3 es un checkpoint de investigación publicado por el usuario index0079 (autor indicado en la model card: Yuchen Li) que aplica ajuste supervisado (SFT) sobre el modelo Magpie-Align/Llama-3-8B-Magpie-Align-v0.1, derivado a su vez de Llama 3 8B de Meta. El objetivo es la alineación de seguridad: el modelo se entrena para reproducir respuestas con recompensa positiva extraídas de rollouts históricos de GRPO sobre el conjunto ThinkSafe. No se trata de un modelo nuevo entrenado desde cero, sino de un refinamiento con 26.545 peticiones emparejadas durante tres épocas (hasta el paso de optimizador 4.980).

Arquitectura transformer decoder-only de la familia Llama 3, con 8.030.261.248 parámetros (8B), pesos BF16 en formato safetensors y un repositorio de 16,1 GB. Es relevante ahora como ejemplo reproducible de entrenamiento offline con datos de traza de RL: convierte objetivos de recompensa de GRPO en un objetivo de aprendizaje supervisado más estable, aunque con riesgo de sobreajuste a las respuestas seleccionadas y sin actualizaciones de política en línea. Su licencia es la Llama 3 Community License, no Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3) |
| Parametros totales | 8.030.261.248 (8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible de forma oficial; la model card advierte de degradacion de seguridad tras cuantizacion a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Llama 3 Community License (llama3) |
| Formato de pesos | safetensors (pesos completos en BF16) |
| Libreria | transformers |
| Pipeline | text-generation |
| Etiquetas | safety-alignment, supervised-fine-tuning, text-generation-inference, endpoints_compatible |
| Modelo base | Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (commit f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3) |

## Arquitectura y entrenamiento

Es un transformer decoder-only de 8B parámetros de la familia Llama 3, ajustado sobre un checkpoint ya alineado mediante el pipeline Magpie. El entrenamiento es un SFT puro sobre 26.545 peticiones emparejadas del dataset ThinkSafe (https://huggingface.co/datasets/Sangsang/ThinkSafe), durante tres épocas, terminando en el paso de optimizador 4.980. Las respuestas objetivo son específicamente las salidas con recompensa positiva obtenidas en rollouts históricos de GRPO sobre ThinkSafe, recopiladas a lo largo de los pasos de entrenamiento. El modelo liberado no recibió actualizaciones de política en línea: se ha destilado el comportamiento que el GRPO consideraba bueno en un objetivo de máxima verosimilitud supervisada.

El procedimiento de optimización usa AdamW con actualización de todos los parámetros, tasa de aprendizaje pico de 1e-5, decaimiento coseno, tamaño de lote de 16 y semilla 42. La pérdida promedia los tokens de cada respuesta del asistente, incluido el token de fin de turno, y luego pondera cada petición por igual para equilibrar respuestas de distinta longitud. Se recomienda usar la plantilla de chat del tokenizer y detener la generación en el token de fin de turno o de fin de texto. No se han publicado tokens de entrenamiento en el sentido de corpus continuo; la información disponible solo reporta peticiones emparejadas.

## Capacidades

- Generación de texto conversacional en inglés previsible por la familia Llama 3, con plantilla de chat nativa.
- Alineación orientada a seguridad: el SFT sobre trazas positivas de GRPO busca respuestas seguras en consultas riesgosas.
- Inferencia con transformers mediante AutoModelForCausalLM y AutoTokenizer en BF16.
- Compatibilidad con text-generation-inference y endpoints_compatible según las etiquetas personalizadas del autor.
- Tool calling, agentes, razonamiento multi-paso: no disponible como capacidad explícitamente documentada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento con etiquetas think: no documentado en la model card pese al nombre del repositorio.

## Casos de uso

- Evaluación de métodos de alineación de seguridad: el checkpoint sirve como línea base comparativa frente al modelo base Magpie para medir cuánto mejora la tasa de respuestas seguras tras SFT sobre trazas de GRPO.
- Investigación reproducibilidad en SFT desde trazas de RL: permite estudiar la técnica de convertir rollouts con recompensa positiva en datos supervisados sin implementar un bucle de RL en línea.
- Filtrado de contenido en prototipos de chat: se puede integrar en un prototipo conversacional donde se priorice reducir respuestas inseguras antes que maximizar utilidad, siempre con una evaluación previa.
- Generación de respuestas de referencia para anotación: usar el modelo como generador de candidatos seguros que luego revisan anotadores humanos en conjuntos de evaluación de seguridad.
- Benchmarking de cuantización: adecuado para experimentos que midan la degradación de alineación tras 4 bits, precisamente por la advertencia de la model card.
- Fine-tuning posterior controlado: como punto de partida para experimentos de SFT adicional sobre dominios específicos, reevaluando la seguridad después de cada ajuste.
- Docencia y divulgación técnica: ejemplo real de un pipeline de alineación completo (Magpie -> GRPO -> trazas -> SFT) para cursos de seguridad en IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 16 GB solo de pesos, más margen para KV cache; se recomienda un mínimo de 24-32 GB para contextos medianos con batch 1.
- GPU recomendadas: A100 40/80 GB, H100, L40S para servicio; en consumer, RTX 3090 y RTX 4090 de 24 GB permiten inferencia en BF16 para secuencias cortas, con cuantización si se necesita contexto más largo.
- Cuantización: la model card advierte de degradación de seguridad observada con algunos ajustes de cuantización a 4 bits; cualquier uso cuantizado debe reevaluarse.
- Despliegue: transformers (Carga documentada automática con device_map), además de las etiquetas text-generation-inference y endpoints_compatible. vLLM, llama.cpp u Ollama no están documentados oficialmente para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repositorio: 16,1 GB, coherente con pesos BF16 de 8B parámetros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Llama-3-8B-Magpie-ThinkSafe-GRPO-Trace-SFT-Epoch3 | 8B | no disponible | Llama 3 Community License | SFT sobre 26.545 pares de ThinkSafe, 3 epocas, sin RL en linea |
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 | 8B | no disponible | no disponible | Modelo base, alineado mediante pipeline Magpie |
| Meta Llama 3 8B Instruct | 8B | 8.192 tokens (especificación de Llama 3) | Llama 3 Community License | Referencia oficial de instrucciones de Meta |
| Modelos comparables de seguridad en 8B | no disponible | no disponible | no disponible | Sin datos de rendimiento publicados en la información disponible |

## Limitaciones y advertencias

- La model card declara explícitamente que el modelo puede producir respuestas inseguras o inexactas y rechazar solicitudes benignas: el ajuste de seguridad no es garantía de comportamiento correcto.
- Se ha observado degradación de seguridad tras algunas configuraciones de cuantización a 4 bits; hay que reevaluar el modelo tras cualquier cuantización.
- No hubo actualizaciones de política en línea en el entrenamiento: el modelo imita trazas de GRPO antiguas y puede estar sobreajustado a ese estilo de respuesta.
- Licencia Llama 3 Community License con nota de atribución y política de uso aceptable que restringen redistribución y usos comerciales; no es una licencia permisiva.
- No hay datos publicados de longitud de contexto, idiomas soportados ni benchmarks; no se deben asumir capacidades más allá de lo documentado.
- Riesgo de alucinación estándar en un modelo de 8B; el repositorio no incluye salvaguardas adicionales documentadas.
- Checkpoint de investigación con 0 descargas y 0 likes en el momento de la extracción; conviene validar su calidad en el caso de uso concreto antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/index0079/Llama-3-8B-Magpie-ThinkSafe-GRPO-Trace-SFT-Epoch3
- Modelo base: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1/tree/f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3
- Dataset ThinkSafe: https://huggingface.co/datasets/Sangsang/ThinkSafe
- Licencia Meta Llama 3 (referenciada en el repo): LICENSE
- Nota de atribución (referenciada en el repo): Notice.txt
- Política de uso aceptable (referenciada en el repo): USE_POLICY.md
