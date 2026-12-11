# Abhinaya-k1921/SCT-AI-2

## Resumen

SQLAI (publicado en Hugging Face como `Abhinaya-k1921/SCT-AI-2`) es un adaptador LoRA de generación de texto especializado en la tarea inversa al text-to-SQL: convertir consultas SQL, junto con el esquema de la base de datos, en explicaciones en lenguaje natural. Lo desarrolla Abhinaya (usuario `Abhinaya-k1921`) en el marco de unas prácticas de ingeniería de IA en SkillCraft Technology, y se apoya en el modelo base Qwen3-4B, un transformer denso de 4.000 millones de parámetros de la familia Qwen3 de Alibaba.

El modelo no se distribuye como pesos completos, sino como un adaptador PEFT (LoRA) de rango 16 que debe cargarse junto al modelo base. Se entrenó con QLoRA y el framework Unsloth sobre un subconjunto de 7.000 ejemplos derivados del dataset Spider Text-to-SQL, invirtiendo los pares pregunta-SQL originales para obtener pares SQL-explicación. El resultado es un adaptador de unos 33 millones de parámetros entrenables (0,81 % del total) y un repositorio de 0,1 GB.

Su relevancia es acotada pero clara: cubre un nicho concreto (explicar SQL a principiantes y en herramientas educativas) con un coste de entrenamiento e inferencia muy bajo, ejecutable en una GPU de consumo. No obstante, se trata de un experimento formativo con un único ejemplo de evaluación publicado y sin benchmarks sistemáticos, por lo que debe tratarse como prototipo y no como componente de producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4.055.498.240 (base + adaptador) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (longitud máxima de secuencia usada en entrenamiento); contexto nativo del base Qwen3-4B: no disponible en la información proporcionada |
| Tipos de cuantizacion | Base cargado en 4-bit (QLoRA/BNB); el adaptador se distribuye en safetensors y puede combinarse con el base en fp16/bf16 o cuantizado |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA PEFT); requiere el base `unsloth/Qwen3-4B` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer decoder-only denso de la familia Qwen3. La adaptación es LoRA con rango 16, alpha 16 y dropout 0, entrenada en precisión 4-bit (QLoRA) mediante Unsloth y TRL sobre una GPU NVIDIA Tesla T4 de aproximadamente 14,56 GB en Google Colab. Los hiperparámetros principales son learning rate 2e-4, batch size 1 con acumulación de gradiente 8, optimizador AdamW de 8 bits, 100 pasos de entrenamiento, longitud máxima de secuencia 2.048 y semilla 42.

El dataset de entrenamiento es el Spider Text-to-SQL, con 7.000 ejemplos en total (6.300 de entrenamiento y 700 de validación). La innovación metodológica es sencilla pero efectiva: los pares originales pregunta-SQL se invirtieron para construir ejemplos SQL-a-texto, y cada ejemplo incluye el esquema de la base de datos, la consulta SQL y la explicación en lenguaje natural. El entrenamiento es SFT puro, sin RLHF ni DPO. La pérdida final de entrenamiento reportada es 0,482975, con 33.030.144 parámetros entrenables (0,81 % del total). No se documentan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de explicaciones en lenguaje natural a partir de consultas SQL y del esquema de la base de datos.
- Comprensión de operaciones SQL básicas: filtrado (`WHERE`), selección de columnas y recuperación de datos.
- Formato conversacional mediante plantilla de chat (`apply_chat_template`) con mensaje de sistema que define el rol de SQLAI.
- Soporte de modo sin razonamiento explícito: la model card usa `enable_thinking=False` en la llamada de generación, lo que desactiva las etiquetas think del base Qwen3.
- Capacidad multilingüe: limitada al inglés según la model card.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (fuera del alcance del adaptador).
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Herramientas educativas de SQL: el adaptador recibe el esquema y la consulta y devuelve una frase explicativa en inglés; encaja en plataformas de aprendizaje para principiantes que necesitan entender qué hace una consulta antes de ejecutarla.
- Documentación automática de consultas en repositorios de analytics: dado un catálogo de consultas y sus esquemas, se pueden generar descripciones legibles para revisores no técnicos, con revisión humana posterior.
- Asistentes de bases de datos para soporte interno: un chatbot que, ante una consulta SQL pegada por un usuario, responde con una explicación en lenguaje natural del filtrado y las columnas implicadas.
- Revisión de código en pull requests de dbt o SQL: integrado como paso de un pipeline de CI, puede adjuntar una descripción en lenguaje natural de cada consulta modificada para facilitar la revisión.
- Generación de material didáctico: creación de ejercicios y soluciones explicadas a partir de pares SQL-explicación, aprovechando que el adaptador produce respuestas cortas y deterministas (`do_sample=False`).
- Prototipado de interfaces de consulta en lenguaje natural: uso como capa de "explicación" en una aplicación de BI donde el usuario ve la consulta generada y su interpretación en texto plano.
- Fine-tuning ulterior como punto de partida: al ser un adaptador LoRA pequeño (33 M de parámetros entrenables), sirve de base para experimentos de adaptación a otros dialectos o dominios con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye un ejemplo cualitativo de evaluación:

| Entrada | Salida generada |
|---|---|
| Esquema `head(head_ID, name, age)` + `SELECT name FROM head WHERE age > 56;` | "What are the names of the heads older than 56?" |

La propia model card advierte que este ejemplo demuestra funcionalidad y no constituye un benchmark exhaustivo de precisión. El único dato cuantitativo de rendimiento es la pérdida final de entrenamiento (0,482975).

## Requisitos de hardware

- VRAM estimada: el base Qwen3-4B en 4-bit ocupa aproximadamente 2,5-3 GB de pesos; con caché KV y overhead de runtime, la inferencia cabe holgadamente en 6-8 GB de VRAM.
- GPU de entrenamiento documentada: NVIDIA Tesla T4 con ~14,56 GB, suficiente para QLoRA con batch 1 y acumulación 8.
- GPU recomendadas para inferencia: cualquier GPU con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A10, L4, A100, H100). En una RTX 4090 o A100 el modelo es trivial de servir.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización 4-bit; en fp16 requiere alrededor de 8-9 GB solo para pesos.
- Opciones de despliegue: `transformers` + `peft` (ruta documentada), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF. El adaptador no se distribuye en GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Con 4.000 millones de parámetros y salidas cortas (la model card usa `max_new_tokens=80`), la latencia esperada es de decenas de milisegundos por respuesta en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SQLAI (`Abhinaya-k1921/SCT-AI-2`) | 4,06 B (33 M entrenables) | 2.048 (entrenamiento) | SQL-to-text | No disponible | Adaptador LoRA en HF |
| Qwen3-4B (base) | 4,0 B | No disponible en la información | Generación general, multilingüe | No disponible en la información | Pesos completos en HF |
| Alternativas específicas de SQL-to-text | No disponible | No disponible | SQL-to-text | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (explicación SQL-a-texto) en la documentación proporcionada. La comparación más directa es con el propio base Qwen3-4B, del que SQLAI hereda arquitectura y capacidades generales pero al que añade especialización en la tarea.

## Limitaciones y advertencias

- Entrenado únicamente sobre el dataset Spider: puede no generalizar a otros dialectos SQL (PostgreSQL, T-SQL, BigQuery) ni a esquemas fuera de distribución.
- Las consultas con joins complejos, subconsultas anidadas o CTEs requieren evaluación adicional según el propio autor.
- Las explicaciones pueden ser incompletas o inexactas; deben revisarse antes de usarse en flujos de trabajo de bases de datos importantes.
- Fuera de alcance: generar SQL listo para producción sin validación, ejecutar consultas o tomar decisiones de seguridad de base de datos.
- Riesgo de alucinación: al ser un modelo pequeño (4 B) con SFT sobre 6.300 ejemplos, es probable que invente columnas o condiciones no presentes en el esquema si la consulta es ambigua.
- Idiomas: solo inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene contactar con el autor antes de integrarlo en un producto.
- Sin benchmarks publicados: no hay métricas de precisión (por ejemplo, BLEU, exactitud o ejecución) que permitan comparar con alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto formativo, sin validación por parte de la comunidad.
- Dependencia del base `unsloth/Qwen3-4B`: el adaptador no funciona de forma autónoma y requiere cargar el modelo base compatible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhinaya-k1921/SCT-AI-2
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen3-4B
- Repositorio GitHub del proyecto: https://github.com/Abhinaya-k1921/SCT_AI_2
- Perfil GitHub del autor: https://github.com/Abhinaya-k1921
