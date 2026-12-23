# heeliiuum/RePO-SQL-SJC80

## Resumen
RePO-SQL-SJC80 es un adaptador LoRA de tipo PEFT para generación de SQL a partir de texto (text-to-SQL) sobre el modelo base Qwen/Qwen3.5-9B, publicado por el usuario heeliiuum (equipo KDGC). El adaptador concentra en un único módulo LoRA todas las etapas del pipeline: planificación de exploración, interacción con la base de datos, realización de SQL y selección de candidatos, sin un modelo separado de revisión. El repositorio contiene únicamente los pesos del adaptador (0,7 GB), no el modelo base completo.

El checkpoint corresponde a una continuación supervisada de checkpoint-456 y precede a una fase posterior de refuerzo. Está orientado a SQLite y a evaluación sobre el conjunto BIRD, con prompts, sandbox y lógica de selección suministrados en un paquete de inferencia separado. El modelo se etiqueta con el idioma inglés y no declara licencia en la información disponible, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (el repo contiene solo el adaptador, 0,7 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |
| Rank / alpha LoRA | 64 / 128 |
| Revisión del modelo base | c202236235762e1c871ad0ccb60c8ee5ba337b9a |
| SHA-256 del adaptador | 5941d595f549218f1e3c0d49a4fd7a552c8bf874ba22d8b3e492f955807a294c |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA de rango 64 y alpha 128 aplicado sobre Qwen/Qwen3.5-9B, un modelo transformer de 9.000 millones de parámetros. El adaptador se obtuvo mediante continuación supervisada de checkpoint-456; su predecesor vio 1.014 de las 1.534 preguntas de Dev24 durante el entrenamiento, y la continuación SJC no añadió preguntas de Dev. El checkpoint precede a una fase posterior de aprendizaje por refuerzo.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni técnicas de alineación como RLHF o DPO. El pipeline asociado usa SQLite como motor de base de datos y una lógica de selección de candidatos que se ejecuta fuera del adaptador, en un paquete de inferencia separado que verifica los digests de los ficheros y prepara la vista local del modelo.

## Capacidades
- Generación de SQL a partir de lenguaje natural (text-to-SQL) sobre esquemas de SQLite.
- Planificación de exploración del esquema y de la base de datos para resolver consultas.
- Interacción con bases de datos mediante consultas de solo lectura en un sandbox.
- Realización de SQL y selección de candidatos dentro del mismo adaptador, sin modelo revisor independiente.
- Capacidades multilingües: limitadas, solo inglés declarado.
- Capacidades de agente y razonamiento multi-paso: implícitas en la planificación y exploración del pipeline, no declaradas formalmente.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso
- Evaluación sobre BIRD: el adaptador está diseñado para el conjunto BIRD con el paquete de inferencia suministrado; adecuado para reproducir resultados de evaluación con SQLite en modo solo lectura.
- Generación de consultas SQL en entornos de análisis con esquemas SQLite: el pipeline explora el esquema antes de emitir SQL, lo que reduce errores en bases con muchas tablas.
- Asistentes de consulta para bases de datos embebidas (SQLite): útil en aplicaciones de escritorio, móviles o prototipos donde SQLite es el motor principal.
- Investigación en text-to-SQL con adaptadores LoRA: permite estudiar el efecto de continuaciones supervisadas y de RL sobre un mismo adaptador sin reentrenar el modelo base.
- Integración en pipelines de evaluación automatizada: el adaptador puede cargarse con PEFT sobre Qwen3.5-9B y combinarse con el paquete de inferencia que verifica digests.
- Experimentos de selección de candidatos: con decodificación a temperatura 0,7 para predicciones de Dev y decodificación greedy para la configuración de Test propuesta, sirve para comparar estrategias de decodificación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma directa; depende del modelo base Qwen3.5-9B (9.000 millones de parámetros) más el adaptador de 0,7 GB. En cuantización de 16 bits el modelo base requiere del orden de 18 GB de VRAM, cifra estimada y no confirmada en la información.
- GPU recomendadas: no disponible; por tamaño del modelo base, GPUs de 24 GB o más (RTX 4090, A100, H100) son las candidatas habituales.
- Cabe en GPU de consumo: no confirmado; probablemente en RTX 4090 con cuantización, pero no hay datos en la información.
- Opciones de despliegue: PEFT con la librería transformers para cargar el adaptador; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (text-to-SQL con adaptadores LoRA sobre modelos de 9.000 millones de parámetros).

## Limitaciones y advertencias
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Los pesos solos no ejecutan el pipeline: se requiere el paquete de inferencia BIRD separado, con prompts, sandbox SQLite y lógica de selección.
- El predecesor del checkpoint vio 1.014 de las 1.534 preguntas de Dev24 durante el entrenamiento, por lo que las métricas de Dev pueden estar contaminadas.
- El checkpoint precede a una fase de refuerzo posterior; su rendimiento puede diferir del modelo final.
- Restringir el acceso a la base de datos a entradas de evaluación de solo lectura, según el autor.
- Idioma limitado a inglés; no se declara soporte multilingüe.
- Riesgo de alucinación en SQL no evaluado en la información disponible.
- Sesgos conocidos: no disponible.

## Enlaces
- Hugging Face: https://huggingface.co/heeliiuum/RePO-SQL-SJC80
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Resultados de búsqueda web: no relevantes (informes de nieve de Les Arcs, sin relación con el modelo)
