# cipherxsnier/ocean-blue-mini

## Resumen
Ocean Blue Mini v1 es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario independiente cipherxsnier dentro del proyecto Ocean Blue. El modelo parte de la base de Qwen2.5-3B-Instruct, una arquitectura transformer decoder-only de 3.085.938.688 parámetros, y se ha entrenado sobre 4.878 "lecciones verificadas" generadas por el pipeline Ocean Blue: respuestas de ciencia validadas mediante código, respuestas de código que superaron sus propios tests, tareas de ensayo de código y respuestas de persona.

El objetivo declarado es mejorar el razonamiento y la generación de código de un modelo pequeño, manteniendo un coste de inferencia bajo. Se distribuye principalmente como un archivo GGUF cuantizado en 4 bits (Q4_K_M) pensado para llama.cpp y ejecución en CPU, lo que lo hace accesible en hardware modesto. El repositorio ocupa 1,9 GB y acumula 711 descargas desde su publicación el 2 de diciembre de 2026.

Es relevante ahora porque demuestra un patrón habitual en el ecosistema open source: ajustes finos ligeros sobre modelos base consolidados, con métricas propias (no de leaderboard público) y empaquetado en GGUF para despliegue local. No obstante, su licencia heredada (Qwen Research License, solo uso no comercial) limita seriamente su adopción en producción. El propio autor indica que esta versión ha sido superada por ocean-blue-mini-wave1.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la del modelo base Qwen2.5-3B-Instruct es de 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | GGUF 4 bits (Q4_K_M) publicado; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Qwen Research License (solo uso no comercial) |
| Formato de pesos | GGUF (archivo ocean-blue-mini-Q4_K_M.gguf); safetensors presentes en el repo segun metadatos |

## Arquitectura y entrenamiento
El modelo conserva la arquitectura del Qwen2.5-3B-Instruct: un transformer decoder-only denso con atención de múltiples cabezas, RoPE para codificación posicional y las optimizaciones estándar de la familia Qwen2.5 (atención con query/key/value bias, activación SwiGLU y normalización RMSNorm). No se introducen cambios arquitectónicos propios; el trabajo del autor se concentra en el ajuste fino.

El entrenamiento se realizó sobre 4.878 lecciones verificadas procedentes del pipeline Ocean Blue. La composición descrita incluye respuestas de ciencia validadas por código, respuestas de código que superaron sus propios tests, tareas de ensayo de código y respuestas de persona. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El resultado se publica como un GGUF de 4 bits para llama.cpp.

## Capacidades
- Generación de texto conversacional en inglés, heredada del modelo base instruct.
- Razonamiento sobre problemas de código, con mejora declarada por el autor en su propio banco de 300 problemas evaluados por código.
- Generación de código, con un incremento declarado en su harness de codificación (de 44,0% a 52,5%).
- Respuestas de "persona", según la composición del dataset de entrenamiento.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada (aunque el modelo base Qwen2.5 lo soporta, no se confirma que se conserve tras el ajuste).
- Capacidades de agente y razonamiento multi-paso: no confirmadas para este ajuste.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso
- Asistencia de código en local: el modelo, en formato GGUF Q4_K_M, puede ejecutarse en CPU con llama.cpp para autocompletar, explicar y depurar fragmentos de código en entornos sin GPU. Adecuado por su tamaño reducido y su ajuste orientado a código.
- Prototipado de razonamiento sobre problemas verificables: útil para experimentar con pipelines de "respuesta + validación por tests" en investigación, dado que el entrenamiento se basó en lecciones verificadas por código.
- Tutoría de ciencia básica: las respuestas de ciencia validadas por código del dataset sugieren utilidad en preguntas de ciencia con respuesta comprobable, siempre con verificación humana.
- Entornos de desarrollo con recursos limitados: al caber en memoria de un portátil (repo de 1,9 GB), permite integrar un chatbot de código en estaciones de trabajo sin GPU dedicada.
- Evaluación comparativa de ajustes finos: sirve como referencia para estudiar el efecto de un ajuste fino ligero sobre Qwen2.5-3B-Instruct, comparando sus métricas propias con las del modelo base.
- Generación de respuestas de "persona" para pruebas de conversación: el dataset incluye respuestas de persona, lo que permite experimentar con estilos conversacionales en prototipos.
- Investigación académica no comercial: la licencia Qwen Research permite su uso en experimentos de investigación, lo que encaja con su perfil de modelo pequeño y ajustado.

## Benchmarks y rendimiento
Los datos proceden del harness propio del autor, no de un leaderboard público. El banco de razonamiento consta de 300 problemas evaluados por código; el de codificación es un harness propio del autor.

| Modelo | Razonamiento (300 problemas evaluados por código) | Codificación (harness propio) |
|---|---|---|
| Qwen2.5-3B-Instruct (base) | 14,7% | 44,0% |
| Ocean Blue Mini v1 (30 nov 2026) | 23,3% | 52,5% |
| Ocean Blue Mini Wave 1 (2 dic 2026) | 31,3% | 52,5% |

No se han publicado resultados de benchmarks públicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el GGUF Q4_K_M de un modelo de ~3,1B parámetros ocupa aproximadamente 1,9 GB en disco; la RAM/VRAM necesaria para cargarlo ronda los 2-3 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cualquier GPU con al menos 4 GB de VRAM debería poder ejecutarlo en 4 bits.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050 en adelante); no confirmado oficialmente.
- Opciones de despliegue: llama.cpp (formato GGUF publicado); otras opciones como vLLM, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocean Blue Mini v1 | 3,09B | No disponible | 23,3% razonamiento / 52,5% código (harness propio) | Qwen Research (no comercial) | GGUF en HF |
| Qwen2.5-3B-Instruct (base) | 3,09B | 32.768 tokens (modelo base) | 14,7% razonamiento / 44,0% código (harness propio) | Qwen Research (no comercial) | Safetensors y GGUF en HF |
| Ocean Blue Mini Wave 1 | No disponible | No disponible | 31,3% razonamiento / 52,5% código (harness propio) | No disponible | HF |

La comparativa se limita a los modelos mencionados en la información proporcionada; no se dispone de datos de otras alternativas de la misma categoría.

## Limitaciones y advertencias
- Modelo pequeño: el propio autor advierte que puede equivocarse, a veces con confianza; recomienda revisar el código antes de ejecutarlo.
- Licencia Qwen Research: solo permite uso no comercial. Los modelos Ocean Blue mayores (7B, 14B, 32B) son Apache-2.0, pero esta versión no.
- Idiomas: únicamente inglés según la model card; no se garantiza un buen rendimiento en castellano.
- Sesgos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen2.5, hereda los sesgos del modelo base y de los datos de entrenamiento del pipeline.
- Riesgo de alucinación: presente, especialmente en respuestas de ciencia y código no verificadas; el entrenamiento con datos validados por código no elimina este riesgo.
- Métricas no auditadas: los resultados proceden de un harness propio del autor, no de un leaderboard independiente, por lo que deben interpretarse con cautela.
- Versión superada: el autor indica que esta versión ha sido reemplazada por ocean-blue-mini-wave1; para nuevos proyectos conviene evaluar esa variante.
- Contexto: no se confirma la longitud de contexto efectiva tras el ajuste; conviene verificar antes de usarlo con documentos largos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-mini
- Modelo sucesor (Wave 1): https://huggingface.co/cipherxsnier/ocean-blue-mini-wave1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Publicación de veredictos del autor: https://aioceanblue.com/weights/
