# axetechnologies/analyst-0.6b

## Resumen

Analyst 0.6B es un modelo de lenguaje especializado de 596 millones de parámetros desarrollado por AXE Technologies mediante un ajuste fino con LoRA sobre Qwen3-0.6B. Su propósito no es competir en razonamiento generalista, sino actuar como enrutador de primera pasada en pipelines multi-modelo dentro del dominio de consultoría y servicios profesionales: clasifica la intención de cada turno del usuario y construye llamadas a funciones estructuradas para derivar la petición al especialista adecuado.

El modelo se distribuye en formato MLX (safetensors) y está pensado para inferencia totalmente local en Apple Silicon, servidores edge o cualquier hardware compatible con MLX o GGUF. Con 32K tokens de contexto y licencia Apache 2.0, su interés actual reside en la tendencia hacia arquitecturas de agentes compuestas por modelos pequeños y rápidos que filtran y enrutan antes de invocar modelos mayores de 3B o 7B, reduciendo coste y latencia por consulta.

La familia Analyst se completa con variantes de 3B (construcción y parseo de llamadas) y 7B (redacción y narrativa), lo que sitúa a este 0.6B como la pieza de menor coste computacional del conjunto. Es un modelo monolingüe en inglés, con 214 descargas en el momento de la consulta y sin resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | MLX nativo en safetensors; conversión a GGUF q8_0 documentada; otras cuantizaciones GGUF no disponibles |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF mediante conversión con mlx_lm.convert |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso con atención causal estándar y ventana de contexto de 32K tokens. Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 16 sobre 16 capas objetivo y alpha 32, con tasa de aprendizaje 1e-4, tamaño de lote de 2 a 4 y 400 iteraciones en una única época. El autor indica explícitamente que el entrenamiento multi-época degrada las bases ya ajustadas por instrucciones, de ahí la restricción a una sola pasada.

El entrenamiento se ejecutó íntegramente en hardware propio (Mac Studio M2 Ultra con 64 GB) usando MLX y mlx-lm, lo que explica que el artefacto publicado sea un checkpoint MLX en lugar de pesos PyTorch. El corpus es una mezcla curada de interacciones de dominio consultor: decisiones de enrutamiento, comprobaciones de metodología, interpretación de narrativa y pares de lenguaje natural a SQL. No se documenta el volumen de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO posteriores al ajuste supervisado.

## Capacidades

- Clasificación de intención y enrutamiento de turnos de usuario hacia modelos especialistas.
- Construcción de llamadas a funciones estructuradas a partir de lenguaje natural (tool calling).
- Generación de SQL básico para analítica de negocio a partir de peticiones en lenguaje natural.
- Redacción de respuestas de dominio consultor con tono profesional.
- Interpretación de narrativa y comprobación de metodologías en contextos de servicios profesionales.
- Comprensión de contexto largo de hasta 32K tokens, adecuada para conversaciones multi-turno con historial extenso.
- Capacidad monolingüe: solo inglés.
- No dispone de modo de razonamiento explícito, visión, audio ni otras modalidades.

## Casos de uso

- Enrutamiento en pipelines multi-modelo: el modelo recibe el turno del usuario, lo clasifica por intención y devuelve la etiqueta que decide si la petición va al especialista de 3B, al de 7B o a una herramienta externa. Su tamaño de 0.6B mantiene la latencia del primer salto muy baja.
- Construcción de llamadas a herramientas en agentes: convierte frases como una petición de informe en un JSON de invocación con parámetros tipados, que el orquestador valida antes de ejecutar la función.
- Generación de SQL para cuadros de mando: traduce preguntas de negocio del tipo "ingresos por región en el tercer trimestre" a consultas SELECT básicas sobre el almacén de datos, delegando las consultas complejas a los modelos mayores de la familia.
- Filtrado previo en atención al cliente interna: con 32K de contexto puede mantener el hilo de una conversación larga y decidir en cada turno si responde directamente o escala, reduciendo el número de invocaciones a modelos caros.
- Despliegue on-device en portátiles Apple Silicon: al ejecutarse con MLX sobre M2 o M3, permite prototipar y ejecutar el enrutador sin conexión ni GPU dedicada, útil en entornos con requisitos de soberanía de datos.
- Clasificación por lotes de tickets o correos: al ser un modelo pequeño, permite procesar volúmenes altos de mensajes para etiquetarlos por tipo de solicitud antes de encaminarlos a los equipos correspondientes.
- Preprocesado en pipelines de CI/CD de agentes: valida y normaliza las invocaciones generadas por otros componentes antes de ejecutarlas contra APIs internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El campo `model-index` de la model card declara el modelo sin ninguna entrada de resultados, y el autor no reporta métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de enrutamiento o tool calling.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB en safetensors a precisión nativa; en torno a 0,6-0,7 GB con cuantización de 8 bits y 0,35-0,4 GB en 4 bits.
- GPU recomendadas: no requiere GPU dedicada; el formato nativo MLX está optimizado para Apple Silicon (series M1, M2, M3 y M4). En CUDA puede ejecutarse tras conversión a GGUF.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060 12 GB, RTX 4060, RTX 4090) y en equipos Apple Silicon con 8 GB de memoria unificada o más.
- Opciones de despliegue: mlx-lm para Apple Silicon; llama.cpp y Ollama tras conversión a GGUF con `mlx_lm.convert --quantize q8_0`; vLLM y TGI no están documentados para este checkpoint MLX.
- Latencia y throughput: no disponibles. El autor solo describe el modelo como "fast on-device first-pass router" sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| analyst-0.6b | 0.6B | 32K | Enrutamiento y tool calling en consultoría | Apache 2.0 | MLX safetensors, GGUF |
| Qwen3-0.6B (base) | 0.6B | 32K | Propósito general | Apache 2.0 | safetensors, GGUF |
| analyst-3b (misma familia) | 3B | no disponible | Construcción y parseo de llamadas | no disponible | no disponible |
| analyst-7b (misma familia) | 7B | no disponible | Redacción y narrativa | no disponible | no disponible |

Frente a su modelo base, analyst-0.6b intercambia cobertura generalista por precisión en el dominio consultor; el autor advierte que en tareas fuera de dominio puede rendir por debajo de Qwen3-0.6B. Dentro de la familia, su rol es el de menor coste y menor latencia, delegando el razonamiento multi-paso a las variantes de 3B y 7B. No se dispone de datos de rendimiento para comparar numéricamente con alternativas de otros autores.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste en dominio consultor puede degradar el rendimiento respecto a la base en tareas generales fuera de ese ámbito.
- Capacidad de razonamiento limitada por tamaño: el propio autor recomienda delegar el razonamiento multi-paso complejo a especialistas mayores.
- Solo inglés: no soporta castellano ni otros idiomas, lo que descarta su uso directo en productos en español sin un modelo adicional de traducción.
- Riesgo de alucinación en la generación de SQL y de llamadas a funciones: los parámetros construidos deben validarse contra un esquema antes de ejecutarse, especialmente en operaciones de escritura.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su precisión en enrutamiento o tool calling, por lo que cualquier despliegue en producción requiere una evaluación propia sobre el dominio objetivo.
- Licencia Apache 2.0 permisiva para uso comercial, heredada del modelo base Qwen3-0.6B; conviene revisar igualmente los términos del modelo base enlazados en la model card.
- El formato nativo es MLX: fuera de Apple Silicon requiere un paso de conversión a GGUF, y no hay soporte documentado para vLLM o TGI.
- Sesgos: no se documenta ninguna evaluación de sesgos ni de seguridad del ajuste fino.
- Ecosistema reducido: 214 descargas y ninguna valoración en Hugging Face, sin comunidad consolidada que reporte comportamientos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axetechnologies/analyst-0.6b
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
- Variante analyst-3b: https://huggingface.co/axetechnologies/analyst-3b
- Variante analyst-7b: https://huggingface.co/axetechnologies/analyst-7b
- Sitio del autor (AXE Technologies): https://axe.onl
