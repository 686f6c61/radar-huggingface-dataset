# abhi-0404/rihai-479-qwen3.5-4b

## Resumen

Rihai-479 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario abhi-0404. Está especializado en la extracción de hechos y la clasificación de notas de caso relativas a la Sección 479 del BNSS (Bharatiya Nagarik Suraksha Sanhita), el código procesal penal indio que regula la elegibilidad para libertad bajo fianza de personas en prisión preventiva (undertrial). El modelo no decide por sí mismo: extrae los hechos estructurados de la nota y un motor de reglas externo emite la decisión final, de modo que el adaptador actúa como una ayuda de cribado (screening-aid) para operadores jurídicos.

El modelo tiene 4.205.751.296 parámetros totales (heredados del base Qwen3.5-4B) y se distribuye como adaptador PEFT en safetensors, además de una versión GGUF. Soporta inglés, hindi y maratí, e incluye entrenamiento específico para hindi romanizado. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las del modelo base.

Su relevancia radica en el dominio tan concreto: la saturación de causas pendientes en la India hace que herramientas de cribado automático para evaluar elegibilidad bajo la Sección 479 BNSS tengan un valor práctico inmediato. El autor reporta mejoras sustanciales frente al Qwen3.5-4B sin entrenar, con un 98,4 % de decisiones correctas en el conjunto de test congelado frente al 82,9 % del base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (versión publicada); cuantizaciones específicas no disponibles |
| Idiomas soportados | en, hi, mr (incluye hindi romanizado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.200 millones de parámetros. El adaptador se distribuye en formato PEFT y se carga sobre el modelo base; el repositorio incluye también una conversión a GGUF para inferencia con llama.cpp y similares. No se detalla en la información disponible la configuración exacta del LoRA (rango, alpha, capas objetivo) ni el número de tokens de entrenamiento.

El entrenamiento se orienta a una tarea de extracción de información: dado un texto de nota de caso (en inglés, hindi o maratí, con variantes en hindi romanizado y ruidosas), el modelo extrae los hechos relevantes para la Sección 479 BNSS y un motor de reglas externo emite la decisión de elegibilidad. El autor reporta evaluación sobre el conjunto RihaiBench-479, con subconjuntos "dev", "messy" y tests congelados ("core", "Track B", "Marathi"). No se especifica si hubo RLHF o DPO; el pipeline declarado es text-generation con etiquetas de adaptación y cribado.

## Capacidades

- Extracción de hechos estructurados de notas de caso jurídicas relativas a la Sección 479 BNSS.
- Clasificación de elegibilidad para libertad bajo fianza en el marco del BNSS indio, en conjunción con un motor de reglas externo.
- Generación de texto conversacional en inglés, hindi y maratí.
- Manejo de hindi romanizado y de entradas ruidosas ("messy").
- Soporte multilingüe limitado a los tres idiomas declarados.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Cribado de elegibilidad bajo la Sección 479 BNSS: el modelo extrae los hechos de la nota de caso y el motor de reglas decide si el recluso es elegible para libertad bajo fianza, reduciendo el trabajo manual de revisión inicial.
- Asistencia a defensores públicos: procesamiento por lotes de notas de caso en hindi, maratí o hindi romanizado para priorizar qué expedientes revisar primero.
- Digitalización de registros penitenciarios: conversión de notas en texto libre a hechos estructurados para su incorporación a bases de datos.
- Control de calidad de expedientes: detección de notas con datos incompletos o inconsistentes antes de la revisión humana.
- Investigación empírica sobre el sistema de justicia penal indio: extracción masiva de hechos para análisis estadístico de la aplicación de la Sección 479.
- Soporte en juzgados de primera instancia: generación de resúmenes de hechos para que el juez o el secretario judicial revisen la elegibilidad con mayor rapidez.
- Evaluación comparativa de herramientas jurídicas: referencia para medir la precisión de extracción en un dominio legal acotado frente al modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), sobre RihaiBench-479. Métrica: porcentaje de decisiones correctas emitidas por el motor de reglas a partir de los hechos extraídos.

| Conjunto | Notas | Rihai-479 (run 1) | Rihai-479 (media de 3) | Qwen3.5-4B sin entrenar |
|---|---|---|---|---|
| dev | 300 | 98,3 | 98,4 | 83,3 |
| messy | 240 | 94,2 | 94,9 | 80,0 |
| messy2 | 240 | 93,3 | 93,9 | 85,8 |
| messy3 | 114 | 80,7 | 81,3 | 66,7 |
| core (test congelado) | 700 | 98,9 | 98,4 | 82,9 |
| Track B, todos (test congelado) | 200 | 93,0 | 94,3 | 86,5 |
| Track B, limpios (test congelado) | 163 | 91,4 | 93,0 | 86,5 |
| Maratí, todos (test congelado) | 200 | 100,0 | 100,0 | 87,5 |
| Maratí, sin etiquetar (test congelado) | 177 | 100,0 | 100,0 | 87,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es pequeño (repo de 7,4 GB incluye base y GGUF); el modelo base de 4.200 millones de parámetros en FP16 requiere aproximadamente 8-9 GB de VRAM.
- En cuantización GGUF de 4 bits, el modelo puede caber en GPUs consumer de 6-8 GB (RTX 3060, RTX 4060, RTX 2070).
- GPU recomendadas: RTX 4090, A100, H100 para despliegues de mayor volumen; RTX 3090/4090 suficientes para FP16.
- Cabe en GPU consumer: sí, en cuantizaciones GGUF de 4-5 bits.
- Opciones de despliegue: llama.cpp y Ollama (vía GGUF), vLLM y TGI (vía PEFT sobre el base), transformers con PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Rihai-479 (este) | 4,2 B (LoRA sobre Qwen3.5-4B) | no disponible | Extracción jurídica BNSS Sección 479 | Apache 2.0 |
| Qwen3.5-4B (base) | 4,2 B | no disponible | Propósito general | Apache 2.0 |
| Alternativas de extracción jurídica en hindi/maratí | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores o modelos especializados comparables en este dominio concreto.

## Limitaciones y advertencias

- El modelo no decide por sí mismo: requiere un motor de reglas externo que emita la decisión final; su salida son hechos extraídos.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- El rendimiento cae de forma notable en entradas ruidosas: 81,3 % en messy3 frente al 98,4 % en el test core.
- Riesgo de alucinación en la extracción de hechos: una extracción incorrecta puede propagarse a una decisión errónea del motor de reglas.
- Cobertura lingüística limitada a inglés, hindi y maratí; no se documenta soporte de otras lenguas indias.
- Uso previsto como ayuda de cribado, no como sustituto de la revisión jurídica humana.
- Licencia Apache 2.0, pero sujeta a las condiciones del modelo base Qwen3.5-4B.
- No se documentan sesgos específicos, pero al operar sobre datos jurídicos indios puede heredar sesgos del corpus de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/abhi-0404/rihai-479-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/abhi-0404/rihaibench-479
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
