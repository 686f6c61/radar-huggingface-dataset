# lugman/Qwen2.5-1.5B-KK-Haiku-5.5-Flow-3K-SFT-Seed42

## Resumen

Qwen2.5-1.5B-KK-Haiku-5.5-Flow-3K-SFT-Seed42 es un ajuste fino supervisado del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman. El modelo está especializado en la resolución de acertijos lógicos de tipo caballeros y escuderos (Knights and Knaves), un problema clásico de razonamiento deductivo en el que hay que determinar qué personajes mienten y cuáles dicen la verdad a partir de sus afirmaciones. Para ello se ha entrenado sobre 3.000 acertijos de entre 3 y 5 personas, con soluciones paso a paso generadas por Claude Haiku 5.5.

Se trata de un modelo de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones), con arquitectura transformer decoder-only propia de la familia Qwen2.5. El ajuste se realizó con semilla 42 sobre el conjunto de datos Flow, que utiliza las soluciones tal como fueron escritas por el modelo generador. El resultado es un modelo pequeño y ligero, orientado a la investigación sobre razonamiento estructurado y a la evaluación de técnicas de ajuste fino en tareas de lógica.

Su relevancia radica en que demuestra cómo un modelo de tamaño reducido puede mejorar de forma notable en una tarea de razonamiento específica mediante SFT con datos sintéticos de alta calidad, aunque a costa de degradar otras capacidades generales del modelo base. Es un caso de estudio útil para quienes trabajan en destilación de razonamiento y evaluación de especialización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5, con atención de tipo causal estándar y aproximadamente 1,5 mil millones de parámetros. Sobre esta base se aplicó un ajuste fino supervisado (SFT) durante tres épocas, con semilla 42, sobre el conjunto de datos lugman/KK-Haiku-5.5-Flow-3to5-3000. Este dataset contiene 3.000 acertijos de Knights and Knaves con 3 a 5 personajes, cada uno acompañado de una solución paso a paso redactada por Claude Haiku 5.5 y utilizada tal cual (conjunto Flow, sin filtrado ni reescritura).

El repositorio incluye ramas adicionales (`epoch-1` y `epoch-2`) con los pesos tras la primera y la segunda época, lo que permite analizar la evolución del ajuste. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT, ni el volumen total de tokens de entrenamiento. La innovación principal es metodológica: el uso de soluciones generadas por un modelo mayor como datos de destilación de razonamiento para una tarea lógica concreta.

## Capacidades

- Generación de texto y razonamiento deductivo, con especialización en acertijos de Knights and Knaves de 3 a 5 personas.
- Producción de soluciones paso a paso para problemas de lógica proposicional.
- Conversación multi-turno heredada del modelo base Qwen2.5-1.5B-Instruct.
- Capacidad limitada de resolución de problemas matemáticos (MATH) e instrucciones (IFEval), degradada respecto al base.
- Razonamiento científico básico (ARC-Challenge) y generación de código (MBPP) a nivel moderado.
- Soporte de tool calling y function calling: no confirmado en la información disponible para este ajuste.
- Capacidades de agente y razonamiento multi-paso: no confirmadas específicamente; el entrenamiento se centra en cadenas de razonamiento lógico de un solo problema.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking explícito: no disponible.

## Casos de uso

- Investigación en razonamiento lógico: evaluación de cómo el SFT con soluciones sintéticas mejora la precisión en acertijos de Knights and Knaves de 3 a 5 personas (75,7 % de acierto), útil para estudiar destilación de razonamiento.
- Generación de material educativo: creación de soluciones paso a paso para problemas de lógica proposicional en entornos de enseñanza de matemáticas discretas.
- Benchmarking de especialización: comparación del efecto del ajuste fino sobre un modelo pequeño frente al base, analizando la degradación en MATH, IFEval o MBPP.
- Pruebas de robustez y generalización: uso de las variantes de 6 a 8 personas (36,4 % de acierto) para medir la extrapolación fuera de la distribución de entrenamiento.
- Prototipado de asistentes de lógica: integración en herramientas de resolución de puzzles o juegos de deducción con contexto controlado.
- Estudio de reproducibilidad: análisis del impacto de la semilla y de las épocas gracias a las ramas `epoch-1` y `epoch-2` publicadas.
- Experimentos de destilación: comparación con otros ajustes sobre el mismo dataset para evaluar la calidad de las soluciones generadas por Claude Haiku 5.5.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 75,7 |
| Knights and Knaves, 6-8 personas (accuracy) | 36,4 |
| MATH (accuracy) | 24,5 |
| IFEval (accuracy) | 24,6 |
| ARC-Challenge (accuracy) | 53,6 |
| MBPP (pass rate) | 38,7 |

No se proporcionan resultados del modelo base Qwen2.5-1.5B-Instruct en la información disponible para comparar directamente la mejora y la degradación.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 4-6 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); para cuantización 4 bits puede ejecutarse en GPUs con 4 GB o incluso en CPU.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4090 y equivalentes; también en Apple Silicon mediante llama.cpp si se generan pesos GGUF.
- Opciones de despliegue: transformers (nativo), text-generation-inference (etiqueta endpoints_compatible), vLLM, llama.cpp u Ollama previa conversión a GGUF (no publicada por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-Haiku-5.5-Flow-3K-SFT-Seed42 | 1,54 B | No disponible | Knights and Knaves 3-5 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,54 B | 32.768 tokens | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B (base preentrenado) | 1,54 B | 32.768 tokens | Generación general | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks del modelo base en la información proporcionada para establecer una comparación cuantitativa directa. Otros ajustes especializados en lógica de tamaño similar no están disponibles en la información consultada.

## Limitaciones y advertencias

- Especialización estrecha: el rendimiento cae drásticamente al pasar de 3-5 personas (75,7 %) a 6-8 personas (36,4 %), lo que indica poca generalización fuera de la distribución de entrenamiento.
- Degradación de capacidades generales: los resultados en MATH (24,5 %) e IFEval (24,6 %) son bajos y sugieren pérdida de competencias del modelo base tras el ajuste.
- Riesgo de alucinación: al ser un modelo pequeño especializado en una tarea concreta, puede generar cadenas de razonamiento plausibles pero incorrectas en problemas fuera de su dominio.
- Idioma: solo se declara inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; los sesgos heredados del modelo base y de los datos sintéticos de Claude Haiku 5.5 no están analizados.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental del ajuste y la falta de evaluación de seguridad desaconsejan su uso en producción sin validación adicional.
- Contexto: no se confirma la longitud de contexto efectiva tras el ajuste; conviene verificar el config.json antes de desplegarlo con ventanas largas.
- Datos sintéticos: las soluciones de entrenamiento provienen de otro modelo, lo que puede introducir errores sistemáticos no detectados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-Haiku-5.5-Flow-3K-SFT-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Haiku-5.5-Flow-3to5-3000
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
