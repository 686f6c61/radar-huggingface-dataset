# AaronTekle/legal-qwen3-1.7b-qlora

## Resumen

ClauseQwen es un adaptador LoRA (entrenado con QLoRA en precisión 4-bit NF4) sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario AaronTekle. Su objetivo es el análisis de cláusulas en contratos comerciales legales: clasificación del tipo de cláusula, detección de presencia de conceptos contractuales, extracción del lenguaje relevante y generación de respuestas en lenguaje natural o JSON estructurado. El problema que aborda es la revisión manual de contratos, lenta y costosa, automatizando tareas repetitivas de extracción y clasificación.

El modelo se entrena mediante SFT (supervised fine-tuning) con el `SFTTrainer` de TRL sobre dos fuentes de datos: CUAD (para clasificación de categorías de cláusula, detección de presencia y extracción de lenguaje relevante) y LegalBench/ContractNLI (para razonamiento contractual sobre confidencialidad, uso limitado, supervivencia de obligaciones, cesión a terceros, divulgación obligada y devolución de información confidencial). El conjunto de entrenamiento consta de 31.395 ejemplos y 2.730 de validación, con 2 épocas y 1.824 pasos.

Es relevante ahora porque demuestra que un modelo pequeño (1.700 millones de parámetros) puede obtener mejoras muy sustanciales en tareas legales específicas mediante un ajuste eficiente en memoria: el entrenamiento se completó en una única GPU de consumo NVIDIA GeForce RTX 3050 con 6 GB de VRAM. El adaptador ocupa 0,2 GB, lo que lo hace muy ligero de distribuir y desplegar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-1.7B) con adaptador LoRA/PEFT |
| Parámetros totales | 1.700 millones (modelo base Qwen3-1.7B); adaptador LoRA de tamaño no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantización | 4-bit NF4 (QLoRA) durante el entrenamiento; cuantizaciones del adaptador no especificadas |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |
| Modelo base | Qwen/Qwen3-1.7B |
| Librería | transformers |
| Tamaño del repositorio | 0,2 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado con QLoRA sobre Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parámetros. QLoRA añade cuantización del modelo base a 4-bit NF4 para reducir el uso de memoria respecto a LoRA convencional, lo que permite el ajuste en GPUs de consumo. El entrenamiento se realizó con el `SFTTrainer` de TRL y PEFT para los adaptadores.

Los datos de entrenamiento provienen de CUAD (clasificación de categorías de cláusula, detección de presencia y extracción de lenguaje relevante) y de LegalBench/ContractNLI (razonamiento sobre conceptos contractuales como confidencialidad, uso limitado, supervivencia de obligaciones, cesión a terceros, divulgación obligada y devolución de información confidencial). La ejecución constó de 31.395 ejemplos de entrenamiento, 2.730 de validación, 2 épocas y 1.824 pasos, con una pérdida final de entrenamiento de 0,01686, una pérdida final de evaluación de 0,00751 y una precisión media de token en evaluación del 99,74%. No se especifica en la información disponible si hubo RLHF, DPO ni otras fases de alineación adicionales.

## Capacidades

- Clasificación de tipos de cláusula en contratos comerciales (categorías de CUAD).
- Detección de presencia de conceptos contractuales específicos.
- Extracción del lenguaje relevante de una cláusula.
- Razonamiento contractual sobre confidencialidad, uso limitado, supervivencia de obligaciones, cesión a terceros, divulgación obligada y devolución de información confidencial (datos de ContractNLI).
- Generación de salida estructurada en JSON (100% de validez JSON reportada en la evaluación de 100 ejemplos).
- Generación de texto en lenguaje natural además de la salida estructurada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Revisión automatizada de contratos comerciales: el modelo clasifica cada cláusula según las categorías de CUAD y señala su tipo, lo que permite triar y priorizar la revisión humana en contratos densos.
- Extracción de cláusulas para bases de datos contractuales: dado un fragmento de contrato, el modelo devuelve en JSON el tipo de cláusula, su presencia y el lenguaje relevante, facilitando la indexación y búsqueda posterior.
- Due diligence en fusiones y adquisiciones: procesamiento por lotes de carteras de contratos para detectar cláusulas de confidencialidad, cesión a terceros o supervivencia de obligaciones antes de una operación.
- Cumplimiento normativo y auditoría: detección de presencia de conceptos contractuales exigidos (por ejemplo, divulgación obligada o devolución de información confidencial) para verificar que un contrato cumple las políticas internas.
- Asistencia a equipos legales internos: generación de resúmenes en lenguaje natural de las cláusulas identificadas, reduciendo el tiempo de lectura inicial de contratos.
- Prototipado y despliegue en hardware limitado: al ser un adaptador de 0,2 GB sobre un modelo de 1.700 millones de parámetros, puede ejecutarse en entornos con recursos modestos, lo que permite integrarlo en herramientas internas o demos sin infraestructura dedicada.
- Generación de datos estructurados para pipelines downstream: la salida JSON validada al 100% permite conectar el modelo a sistemas de gestión documental o a flujos de extracción de información sin post-procesado complejo.

## Benchmarks y rendimiento

Evaluación sobre 100 ejemplos retenidos, comparando el modelo base Qwen3-1.7B con el modelo ajustado (ClauseQwen):

| Métrica | Modelo base (Qwen3-1.7B) | Modelo ajustado (ClauseQwen) | Mejora |
|---|---|---|---|
| Validez JSON | 100% | 100% | 0 pp |
| Precisión de tipo de cláusula | 15% | 92% | +77 pp |
| Precisión de presencia de cláusula | 76% | 91% | +15 pp |
| F1 de extracción | 0,7275 | 0,9059 | +0,1784 |

Nota del autor: el benchmark de 100 ejemplos contenía únicamente ejemplos de extracción y clasificación de CUAD; la precisión de clasificación de ContractNLI no se evaluó en este benchmark y debe medirse por separado con una evaluación estratificada de ContractNLI. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene 1.700 millones de parámetros y el adaptador ocupa 0,2 GB. En 4-bit, la huella del modelo base se reduce notablemente, pero no se proporciona una cifra concreta.
- Entrenamiento: completado en una NVIDIA GeForce RTX 3050 con 6 GB de VRAM usando QLoRA de 4-bit, lo que confirma que el ajuste cabe en una GPU de consumo de gama de entrada.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo, es plausible su ejecución en GPUs de consumo, pero no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? El entrenamiento sí cupo en una RTX 3050 de 6 GB; para inferencia no se detalla.
- Opciones de despliegue: se documenta el uso con `transformers` mediante `pipeline("text-generation", ...)` y `AutoModel.from_pretrained(..., device_map="auto")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClauseQwen (legal-qwen3-1.7b-qlora) | 1.700 M (base) + adaptador LoRA | no disponible | Análisis de cláusulas legales (CUAD, ContractNLI) | no disponible | Hugging Face, adaptador PEFT |
| Qwen3-1.7B (modelo base) | 1.700 M | no disponible en la información | Modelo generalista | no disponible en la información | Hugging Face |
| Alternativas legales de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (ajustes legales de tamaño similar) en la documentación proporcionada.

## Limitaciones y advertencias

- El benchmark de 100 ejemplos solo cubre ejemplos de CUAD (extracción y clasificación); la precisión en ContractNLI no fue evaluada y debe medirse por separado con una evaluación estratificada.
- La evaluación se realizó sobre 100 ejemplos, una muestra reducida que limita la robustez estadística de las métricas reportadas.
- No se especifican los idiomas soportados; el entrenamiento se basa en CUAD y LegalBench, datasets predominantemente en inglés, por lo que el rendimiento en castellano es incierto.
- La licencia no está disponible, lo que impide confirmar si se permite el uso comercial del adaptador; además, la licencia del modelo base Qwen3-1.7B debe verificarse por separado.
- Riesgo de alucinación inherente a los modelos de lenguaje: las extracciones y clasificaciones deben validarse en contextos legales de alta criticidad.
- No se documentan sesgos conocidos ni evaluaciones de sesgo.
- No se especifica la longitud de contexto efectiva del adaptador ni si el ajuste preserva plenamente las capacidades generales del modelo base.
- El adaptador debe cargarse junto con el modelo base Qwen/Qwen3-1.7B; no es un modelo autónomo.
- No hay información sobre tool calling, capacidades de agente ni modo thinking en la documentación proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AaronTekle/legal-qwen3-1.7b-qlora
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset CUAD: https://huggingface.co/datasets/theatticusproject/cuad
- Dataset LegalBench: https://huggingface.co/datasets/nguha/legalbench
