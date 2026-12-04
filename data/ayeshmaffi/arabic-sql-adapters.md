# ayeshmaffi/arabic-sql-adapters

## Resumen
Los adaptadores Arabic text-to-SQL son un conjunto de módulos LoRA (rank 16, alpha 32) publicados por ayeshmaffi para los modelos Qwen3-1.7B y Qwen3-4B, orientados a la generación de consultas SQL a partir de preguntas en lenguaje natural en árabe, inglés y código mixto árabe-inglés. El trabajo se enmarca en el artículo "Arabic Text-to-SQL with a Small Language Model", actualmente en revisión, y se distribuye bajo licencia Apache 2.0.

El repositorio no contiene pesos completos, sino múltiples subcarpetas de adaptadores entrenados sobre las particiones de entrenamiento de los conjuntos Spider y BIRD, con distintas configuraciones lingüísticas: solo inglés, solo árabe, combinaciones con porcentajes variables de árabe (10, 25 y 50 %), código mixto y ajuste adicional sobre 75 preguntas en dialecto del Golfo. También incluye réplicas con semillas 2 y 3 para medir la varianza del entrenamiento.

Su relevancia radica en que demuestra que un modelo pequeño (1.700 millones de parámetros) con adaptadores LoRA puede alcanzar una precisión de ejecución razonable en text-to-SQL árabe, un escenario poco cubierto por los modelos generalistas y en el que los LLM grandes suelen requerir mucho más cómputo. La variante de 4B en cuantización de 4 bits alcanza los mejores resultados del conjunto (66,0 en Spider dev y 35,0 en BIRD dev con preguntas en árabe).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32) sobre transformer decoder-only Qwen3 |
| Parametros totales | No disponible para los adaptadores; modelos base de 1.700 millones y 4.000 millones de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3; no especificada en la model card) |
| Tipos de cuantizacion | El adaptador de 4B se entrenó sobre el modelo base en 4 bits; no se detallan otros formatos |
| Idiomas soportados | Árabe (incluido código mixto árabe-inglés y dialecto del Golfo) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento
Cada subcarpeta contiene un adaptador LoRA de rango 16 y alpha 32 que se aplica sobre los modelos Qwen3-1.7B o Qwen3-4B mediante PEFT. El entrenamiento se realizó sobre las preguntas de entrenamiento de Spider y BIRD, en tres variantes lingüísticas: inglés original, árabe obtenido por traducción automática y código mixto árabe-inglés. Además de las configuraciones principales, se incluyen mezclas con proporciones controladas de árabe (10, 25 y 50 %), réplicas con semillas 2 y 3 para estimar la variabilidad, y un ajuste continuado de la variante de código mixto sobre 75 preguntas en dialecto del Golfo (p4_gulf_fold0 y p4_gulf_fold1).

No se detallan en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El adaptador de 4B se entrenó con el modelo base cuantizado a 4 bits. La innovación principal es metodológica: comparar sistemáticamente el efecto del idioma de entrenamiento (inglés, árabe, mezcla y código mixto) en la precisión de ejecución de SQL sobre un modelo pequeño, con réplicas por semilla para evaluar robustez.

## Capacidades
- Generación de consultas SQL a partir de preguntas en lenguaje natural en árabe, inglés y código mixto árabe-inglés.
- Esquemas de bases de datos de los benchmarks Spider y BIRD; el adaptador asume el formato de prompt definido en `infer_p3.py`.
- Comprensión de preguntas en dialecto del Golfo tras el ajuste continuado de las variantes p4_gulf_fold0 y p4_gulf_fold1.
- Capacidad multilingüe limitada a árabe e inglés; no se documentan otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No se documentan capacidades de razonamiento general, matemáticas o generación de código fuera del ámbito text-to-SQL.

## Casos de uso
- Consultas sobre bases de datos corporativas en árabe: el adaptador p4_ENAR o p4_ENCS permite que un usuario formule una pregunta en árabe estándar y obtenga SQL ejecutable sobre el esquema, con una precisión de ejecución de 58,6 y 60,1 respectivamente en Spider dev.
- Asistentes de business intelligence para equipos bilingües: la variante p4_ENCS maneja preguntas con mezcla de árabe e inglés, habitual en entornos técnicos del Golfo, y facilita la generación de informes sin exigir que el usuario escriba en un solo idioma.
- Atención al cliente con acceso a datos: integrado en un pipeline que reciba la pregunta del usuario, recupere el esquema relevante y genere la consulta SQL, el adaptador de 1.7B reduce el coste de inferencia frente a modelos de decenas de miles de millones de parámetros.
- Prototipado rápido de interfaces text-to-SQL en árabe: al ser adaptadores LoRA sobre un modelo pequeño, se pueden cargar con `PeftModel.from_pretrained` en una GPU de consumo y validar el flujo completo antes de invertir en modelos mayores.
- Investigación sobre transferencia lingüística: las variantes p4_EN_AR10, p4_EN_AR25 y p4_EN_AR50 permiten estudiar cómo afecta la proporción de datos en árabe al rendimiento, útil para diseñar datasets de entrenamiento multilingües.
- Adaptación a dominios con dialecto: el ajuste continuado sobre 75 preguntas del Golfo (p4_gulf_fold0 y p4_gulf_fold1) sirve como plantilla para especializar el adaptador en jergas regionales o vocabulario de un sector concreto con pocos ejemplos.
- Evaluación comparativa de modelos base: las réplicas con semillas 2 y 3 permiten medir la estabilidad del entrenamiento y comparar de forma justa Qwen3-1.7B con Qwen3-4B en la tarea text-to-SQL.

## Benchmarks y rendimiento
Precisión de ejecución (execution accuracy) sobre las particiones de desarrollo de Spider y BIRD con preguntas en árabe, semilla 42:

| Adaptador | Modelo base | Spider dev | BIRD dev |
|---|---|---|---|
| p4_EN | Qwen3-1.7B | 52,8 | 22,6 |
| p4_ENAR | Qwen3-1.7B | 58,6 | 28,6 |
| p4_ENCS | Qwen3-1.7B | 60,1 | 28,0 |
| p4_ENCS_4b | Qwen3-4B (4 bits) | 66,0 | 35,0 |

La model card remite al artículo y al registro de experimentos para el resto de cifras (variantes con porcentajes de árabe, réplicas por semilla y ajuste al dialecto del Golfo), que no se incluyen en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. Como referencia, un modelo de 1.700 millones de parámetros en precisión de 16 bits requiere aproximadamente 3,4 GB solo para los pesos, más memoria para el contexto y el adaptador LoRA; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: no especificadas en la model card. Por tamaño, el adaptador de 1.7B cabe en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090; el de 4B en 4 bits es viable en RTX 3090 o RTX 4090.
- Despliegue: la model card indica el uso de `transformers` junto con `PeftModel.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparación interna entre las variantes del propio repositorio se recoge en la sección de benchmarks.

| Modelo | Parámetros | Contexto | Spider dev (árabe) | BIRD dev (árabe) | Licencia |
|---|---|---|---|---|---|
| p4_ENCS (Qwen3-1.7B + LoRA) | 1.700 M | No disponible | 60,1 | 28,0 | Apache 2.0 |
| p4_ENCS_4b (Qwen3-4B + LoRA) | 4.000 M | No disponible | 66,0 | 35,0 | Apache 2.0 |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El repositorio contiene únicamente adaptadores LoRA; es imprescindible cargar el modelo base correspondiente (Qwen3-1.7B o Qwen3-4B) y respetar el formato de prompt de `infer_p3.py`.
- El entrenamiento se limita a los esquemas y dominios de Spider y BIRD; el rendimiento en bases de datos reales con esquemas distintos puede degradarse.
- El árabe de entrenamiento procede de traducción automática, lo que puede introducir artefactos lingüísticos y sesgos de traducción.
- El ajuste al dialecto del Golfo se realizó con solo 75 preguntas, por lo que su generalización es limitada.
- No se documentan evaluaciones de sesgo, toxicidad ni robustez frente a preguntas ambiguas o esquemas incompletos.
- Riesgo de alucinación en la generación de SQL: puede producir columnas o tablas inexistentes si el esquema no se proporciona de forma completa y clara.
- No se documentan limitaciones de longitud de contexto específicas del adaptador; dependen del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el artículo asociado está en revisión y el repositorio de código aún no está publicado.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de uso en producción.

## Enlaces
- Hugging Face: https://huggingface.co/ayeshmaffi/arabic-sql-adapters
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de código `arabic-sql`: no disponible (el enlace se insertará en la publicación, según la model card)
- Artículo "Arabic Text-to-SQL with a Small Language Model": no disponible (en revisión)
- Benchmarks Spider: no disponible en la información proporcionada
- Benchmarks BIRD: no disponible en la información proporcionada
