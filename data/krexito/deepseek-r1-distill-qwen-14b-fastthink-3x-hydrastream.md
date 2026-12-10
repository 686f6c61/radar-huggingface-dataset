# krexito/DeepSeek-R1-Distill-Qwen-14B-FastThink-3x-HydraStream

## Resumen

HydraStream-Trim es un cartucho de adaptación de 1,34 MB en formato `.hstream` (cuantización de 2 bits) que se acopla a un modelo base completamente congelado, `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B`. Lo desarrolla el usuario krexito y su función no es generar texto por sí mismo, sino comprimir el razonamiento verboso del modelo base: lee activaciones de la capa 24 y escribe actualizaciones residuales ligeras en 8 de las 48 capas tardías (32, 34, 36, 38, 40, 42, 44 y 46), reduciendo drásticamente la longitud de las cadenas de pensamiento sin degradar la prosa.

El modelo base es un transformer denso de 14.000 millones de parámetros derivado de Qwen, destilado a partir de DeepSeek-R1 y entrenado para razonamiento matemático con cadenas de pensamiento explícitas. El problema que aborda este cartucho es el coste de inferencia asociado a esas cadenas: bajo presupuestos fijos de generación, el modelo sin adaptar agota los tokens en bucles de razonamiento y entrega respuestas incorrectas. El cartucho corrige ese comportamiento con un coste de almacenamiento mínimo.

La relevancia actual reside en su enfoque: adaptación modular de sub-megabyte con desacoplamiento bit-exacto (desactivar el cartucho restaura el modelo original con diferencia máxima de logits de 0,000000), entrenada con solo 76 trazas de GSM8K y 35 actualizaciones GRPO, y que generaliza de forma zero-shot a MATH-500. Es un caso de estudio de eficiencia extrema en ajuste fino paramétrico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cartucho residual sobre transformer denso (modelo base DeepSeek-R1-Distill-Qwen-14B); lectura en capa 24, escritura en 8 capas tardías |
| Parametros totales | 14.000 millones (modelo base); cartucho de 1,34 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cartucho en 2 bits (`.hstream`, empaquetado group-64); modelo base funciona en BF16 y 4-bit NF4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hstream` (cartucho); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 14.000 millones de parámetros, destilado de DeepSeek-R1 sobre la arquitectura Qwen. El cartucho HydraStream-Trim se implementa como un módulo de intervención sobre activaciones: una mitad de lectura, congelada, captura las activaciones de la capa 24, y una mitad de escritura aprende actualizaciones residuales que se inyectan en las capas 32 a 46 (pares alternos). Esta separación lectura/escritura permite entrenar solo la mitad de escritura, reduciendo el coste computacional.

El entrenamiento se realizó en dos etapas. La primera, auto-destilación con arranque en caliente, recolectó 76 trazas cortas y verificadas de GSM8K del propio modelo congelado (máximo 340 tokens) y entrenó 280 pasos solo sobre los parámetros de escritura, con un término de anclaje de prosa (`prose_kl = 1.0`) sobre WikiText-2 para evitar degradación del lenguaje natural. La segunda etapa aplicó GRPO (Group Relative Policy Optimization) con 35 actualizaciones de política, grupo G=4, recompensa combinada de corrección y brevedad y anclaje KL de 0,02, retropropagando estrictamente por la mitad de escritura, con un pico de VRAM de 21,96 GB en una A100 de 40 GB. El empaquetado final aplica cuantización de 2 bits group-64, resultando en 1.372,6 KB.

## Capacidades

- Compresión de cadenas de razonamiento: reduce la longitud media de los tokens de pensamiento en GSM8K de 490,5 a 164,7 (2,98 veces más corto).
- Razonamiento matemático bajo presupuesto fijo de tokens: mejora la precisión en GSM8K del 29,69 % al 85,94 % con un límite de 512 tokens.
- Generalización zero-shot a matemáticas de competición: MATH-500 pasa del 43,75 % al 52,08 % con límite de 1024 tokens.
- Preservación de prosa: la perplejidad en WikiText-2 mejora ligeramente (9,449 a 9,187), sin degradación del lenguaje natural.
- Desacoplamiento bit-exacto: la desactivación del cartucho restaura el comportamiento original con diferencia máxima de logits de 0,000000.
- Compatibilidad con cuantización: funciona tanto con el modelo base en BF16 como en 4-bit NF4.
- Hereda las capacidades del modelo base (generación de texto, matemáticas, etiquetas think), pero la model card no documenta tool calling, agentes, visión ni audio para el cartucho.

## Casos de uso

- Evaluación de modelos con presupuesto de tokens limitado: el cartucho permite que un modelo de razonamiento de 14B rinda en escenarios donde la generación está acotada (512 o 1024 tokens), evitando que los bucles de pensamiento consuman el presupuesto y produzcan respuestas truncadas o incorrectas.
- Servicio de matemáticas educativas: resolución de problemas aritméticos y algebraicos con cadenas de razonamiento más cortas, lo que reduce la latencia por consulta y el coste de tokens de salida en un despliegue de atención a estudiantes.
- Investigación sobre eficiencia de razonamiento: el cartucho sirve como banco de pruebas reproducible para estudiar cómo intervenciones residuales mínimas (1,34 MB) modifican el comportamiento de decodificación de un modelo congelado, sin necesidad de reentrenar el modelo completo.
- Despliegue en producción con restricciones de memoria: al mantener el modelo base en 4-bit NF4 y añadir solo un cartucho de 1,34 MB, es viable en GPUs de 24 GB (por ejemplo, RTX 4090) para tareas de razonamiento acotado.
- Prototipado rápido de ajustes de comportamiento: el desacoplamiento bit-exacto permite alternar entre el modelo original y el adaptado en la misma sesión, facilitando pruebas A/B de latencia y precisión sin reinstanciar el modelo.
- Generación de explicaciones concisas: en aplicaciones donde se requiere una justificación breve en lugar de una cadena extensa (por ejemplo, asistentes técnicos que muestran el razonamiento al usuario), el cartucho reduce la verbosidad manteniendo la precisión.

## Benchmarks y rendimiento

Evaluación del modelo base en NF4 sobre A100-40GB, con prompt estándar (sin instrucciones de brevedad) y presupuesto fijo de generación (512 tokens para GSM8K, 1024 para MATH-500):

| Metrica | Base 14B (NF4) | + HydraStream-Trim | Delta |
|---|---|---|---|
| GSM8K (n=64, 512 tokens) | 29,69 % | 85,94 % | +56,25 puntos (2,89×) |
| GSM8K tokens think medios | 490,5 | 164,7 | 2,98× más corto |
| MATH-500 zero-shot (n=48, 1024 tokens) | 43,75 % (913,2 think) | 52,08 % (482,5 think) | +8,33 puntos (1,89× más corto) |
| Perplejidad WikiText-2 | 9,449 | 9,187 | -0,262 (mejora) |
| Diferencia máxima de logits al desacoplar | 0,0 | 0,000000 | Bit-exacto |
| Tamano del cartucho | — | 1.372,6 KB (1,34 MB) | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el modelo base en 4-bit NF4 requiere aproximadamente 8-10 GB; en BF16, en torno a 28 GB. El cartucho añade solo 1,34 MB.
- GPU recomendadas: A100-40GB (usada en el entrenamiento y la evaluación), H100, o GPUs consumer de 24 GB como la RTX 4090 para el modelo en NF4.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) y potencialmente en RTX 3090 con el modelo base en NF4.
- Opciones de despliegue: transformers con BitsAndBytesConfig (NF4) y la librería `hydrastream_trim`; la model card no documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explícita; la reducción de tokens de pensamiento (2,98× en GSM8K) implica una disminución proporcional del tiempo de decodificación bajo presupuesto fijo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-14B (base) | 14B | No disponible | 29,69 % (NF4, 512 tok) | Apache 2.0 | Safetensors |
| + HydraStream-Trim | 14B + 1,34 MB | No disponible | 85,94 % (NF4, 512 tok) | Apache 2.0 | `.hstream` |
| DeepSeek-R1-Distill-Qwen-7B | 7B | No disponible | No disponible | Apache 2.0 | Safetensors |
| Qwen2.5-Math-7B | 7B | No disponible | No disponible | No disponible | Safetensors |

La información proporcionada no incluye resultados de benchmarks de los modelos alternativos en las mismas condiciones, por lo que la comparación cuantitativa directa no está disponible.

## Limitaciones y advertencias

- El cartucho está entrenado exclusivamente con 76 trazas de GSM8K y 35 actualizaciones GRPO; su generalización más allá de matemáticas de nivel escolar y de competición no está documentada.
- No hay datos sobre sesgos, comportamientos en dominios no matemáticos ni rendimiento multilingüe.
- Los benchmarks se realizaron con prompts estándar y presupuestos fijos de tokens; el comportamiento con generación libre sin límite no está caracterizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base conserva su propia licencia (Apache 2.0 según la model card), que debe verificarse de forma independiente.
- El despliegue requiere la librería `hydrastream_trim`, no incluida en el repositorio de Hugging Face (tamaño del repo: 0,0 GB); su disponibilidad y mantenimiento no están garantizados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Riesgo de alucinación inherente al modelo base, no mitigado ni evaluado por el cartucho.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krexito/DeepSeek-R1-Distill-Qwen-14B-FastThink-3x-HydraStream
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
