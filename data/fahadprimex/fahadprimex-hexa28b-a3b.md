# FahadPrimeX/FahadPrimeX-Hexa28B-A3B

## Resumen

FahadPrimeX-Hexa28B-A3B es un modelo derivado del Qwen3.5-35B-A3B obtenido mediante poda física de expertos MoE y un reajuste Ridge en forma cerrada. El autor, FahadPrimeX, reduce el modelo original de 35,11B a 28,06B parámetros totales eliminando 2.240 expertos completos (de 256 a 200 expertos por capa, un -20,08%), manteniendo 3,0B parámetros activos. La arquitectura subyacente es un transformer MoE híbrido con capas de atención lineal recurrente GatedDeltaNet y capas de atención completa, heredada de Qwen3.5.

La versión v2 corrige los problemas de la v1 (degradación de MMLU y bucles de repetición en generación de código largo), congelando al 100% las capas GatedDeltaNet y de atención completa, y aplicando una calibración protegida de cuatro dominios antes de la poda y el refit. El resultado es un modelo que, según el autor, iguala o supera al base de 35,11B en MMLU-100 (66,0% frente a 65,0%) y GSM8K-100 (85,0% frente a 82,0%), con un 0% de deriva en las capas de atención.

Es relevante porque demuestra que la poda estructurada de expertos en modelos MoE híbridos puede reducir el tamaño físico un 20% sin sacrificar rendimiento en razonamiento y matemáticas, a costa de un aumento notable de la perplejidad en WikiText-2 (de 9,29 a 13,60). El modelo está publicado con licencia Apache 2.0 y pesos en safetensors BF16, además de cuantizaciones GGUF en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas GatedDeltaNet (atención lineal recurrente) y capas de atención completa; 40 capas |
| Parametros totales | 28.056.163.696 (28,06B) |
| Parametros activos | 3,0B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos); GGUF Q4_K_M (15,72 GiB) y Q8_0 (27,38 GiB) en repositorio aparte |
| Idiomas soportados | en, ar, fr, es, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, ~56 GB); GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-35B-A3B, un MoE híbrido con 40 capas que combina 30 capas de atención lineal recurrente GatedDeltaNet con capas de atención completa. La intervención del autor consiste en una deduplicación física de expertos que reduce de 256 a 200 expertos por capa (2.240 expertos eliminados en total), seguida de un refit Ridge en forma cerrada de matrices de 512x512 sobre cuatro dominios de calibración: 35% Python/JS/Three.js, 25% WikiText-2, 20% matemáticas y 20% árabe/MMLU. El refit reduce el error L2 medio por capa de 10,53% a 4,03% (-61,7%) en 215,7 segundos, sin descenso de gradiente.

Las capas GatedDeltaNet y de atención completa permanecen 100% congeladas para preservar la coherencia en generación de código largo. El autor también entrenó una ablación de RL de código (V2-2) con 9,83M parámetros LoRA sobre las 120 proyecciones `mlp.shared_expert`, verificada con tests unitarios en sandbox de Python sobre MBPP-train disjunto, pero la release principal es V2-1 Pristine por su mayor suma agregada en cuatro benchmarks (312,80 frente a 309,02). No se detalla el volumen total de tokens de entrenamiento del modelo base ni la composición completa de su dataset.

## Capacidades

- Generación de texto y razonamiento de propósito general en cinco idiomas (inglés, árabe, francés, español y chino).
- Generación de código Python verificada en ejecución: 87,80% Pass@1 en HumanEval-164 y 74,00% Pass@1 en MBPP-100.
- Generación de código JavaScript y HTML de formato largo, incluyendo juegos 3D con Three.js de 620 a 692 líneas sin errores de sintaxis.
- Razonamiento matemático: 85,0% de exact match en GSM8K-100.
- Fluidez multilingüe verificada en EN, FR, ES y ZH, además de matemáticas y explicaciones técnicas en árabe.
- Ejecución de SQL (SELECT, SUM, GROUP BY, HAVING, ORDER BY) y JavaScript en vivo.
- Generación de JSON anidado con esquema estricto y cumplimiento de restricciones de formato.
- Modo de razonamiento con etiquetas think, activable o desactivable mediante `enable_thinking`.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Generación de código Python en producción: el modelo alcanza 87,80% Pass@1 en HumanEval-164 con verificación en ejecución, lo que lo hace adecuado para asistentes de código que necesitan funciones correctas en un solo intento.
- Generación de aplicaciones web completas: produce HTML con JavaScript y Three.js de más de 600 líneas sin errores de sintaxis, útil para prototipado rápido de demos interactivas o juegos.
- Asistencia técnica multilingüe: cubre inglés, francés, español, chino y árabe con fluidez verificada, lo que permite desplegar un único modelo para atención al cliente en varias regiones.
- Razonamiento matemático y resolución de problemas cuantitativos: el 85,0% en GSM8K-100 lo hace apto para tutores automáticos o validación de cálculos en pipelines de datos.
- Generación de consultas SQL y scripts de análisis: verificado con ejecución real contra SQLite, adecuado para asistentes de business intelligence que traducen preguntas a consultas.
- Extracción y estructuración de datos: la generación de JSON anidado con esquema estricto permite usarlo en pipelines de parsing de documentos o enriquecimiento de registros.
- Despliegue en hardware limitado: con cuantización GGUF Q4_K_M (15,72 GiB) puede ejecutarse en GPUs de consumo con 24 GB de VRAM, lo que facilita prototipos locales.

## Benchmarks y rendimiento

| Benchmark | Metrica | Base 35,11B | v1 (28,06B) | v2 V2-1 (release) | v2 V2-2 (ablacion RL) |
|---|---|---:|---:|---:|---:|
| Parametros (total / activo) | Tamano fisico | 35,11B / 3,0B | 28,06B / 3,0B | 28,06B / 3,0B | 28,06B / 3,0B |
| HumanEval-164 | Pass@1 Python | no disponible | no disponible | 87,80% (144/164) | 89,02% (146/164) |
| HumanEval-164 | HexaCode Pass@6 | no disponible | no disponible | no disponible | 92,68% (152/164) |
| MBPP-100 (test) | Pass@1 Python | no disponible | no disponible | 74,00% (74/100) | 73,00% (73/100) |
| MBPP-100 (test) | HexaCode Pass@6 | no disponible | no disponible | no disponible | 79,00% (79/100) |
| MMLU-100 | 0-shot exact match | 65,0% | 61,0% | 66,0% | 65,0% |
| GSM8K-100 | Exact match | 82,0% | 85,0% | 85,0% | 82,0% |
| WikiText-2 | Perplejidad (menor es mejor) | 9,29 | 9,92 | 13,60 | 13,36 |
| Three.js 1-shot | `node --check` | no disponible | 0/9 (bucles) | 3/3 (620-692 lineas) | no disponible |

## Requisitos de hardware

- Pesos completos en BF16: ~56 GB de safetensors, requiere al menos 64 GB de VRAM o descarga en CPU con memoria RAM suficiente.
- Cuantización Q8_0: 27,38 GiB, apta para GPUs de 32 GB o más (A100 40 GB, H100, RTX 5090).
- Cuantización Q4_K_M: 15,72 GiB, cabe en GPUs de consumo con 24 GB de VRAM (RTX 3090, RTX 4090) y en configuraciones de 16 GB con margen ajustado.
- Al ser un MoE con 3,0B parámetros activos, el throughput de generación es comparativamente alto respecto a un modelo denso del mismo tamaño total.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; vLLM y TGI para los pesos BF16 si la arquitectura híbrida GatedDeltaNet está soportada por el runtime.
- Ajustes recomendados por el autor para código y HTML largo: `max_new_tokens=16384`, `temperature=0.6`, `top_p=0.95`, `top_k=20`, `presence_penalty=1.0`.
- No se publican cifras de latencia ni throughput medidas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | HumanEval | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FahadPrimeX-Hexa28B-A3B | 28,06B / 3,0B | no disponible | 87,80% Pass@1 | 66,0% (MMLU-100) | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-35B-A3B (base) | 35,11B / 3,0B | no disponible | no disponible | 65,0% (MMLU-100) | Apache 2.0 | Hugging Face |
| FahadPrimeX-Hexa28B-A3B v1 | 28,06B / 3,0B | no disponible | no disponible | 61,0% (MMLU-100) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La perplejidad en WikiText-2 sube de 9,29 en el base a 13,60 en la release, lo que indica una degradación clara en modelado de lenguaje general.
- El modelo falla en recuperación de aguja en contexto sintético con párrafos repetidos (0/1 en la prueba de 4,2K tokens con 55 repeticiones): tiende a continuar el texto en lugar de recuperar la información.
- La prueba de depuración de Python en sandbox pasa 2 de 3 casos; el caso `lru_cache` falla.
- Existe riesgo de bucles de repetición en generación muy larga si no se aplican los parámetros de muestreo recomendados (presence_penalty y top_k).
- El modelo base tiene 30 capas GatedDeltaNet congeladas: cualquier runtime que no soporte atención lineal híbrida puede no cargar los pesos correctamente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.5-35B-A3B y conviene verificar las condiciones del modelo base.
- Solo hay 56 descargas y 1 like en el momento de la ficha: es un modelo muy reciente y poco validado por la comunidad.
- Los benchmarks son de 100 o 164 ejemplos, no de suites completas, por lo que la varianza estadística es alta.
- No se documentan sesgos específicos ni evaluación de seguridad.

## Enlaces

- Repositorio principal: https://huggingface.co/FahadPrimeX/FahadPrimeX-Hexa28B-A3B
- Cuantizaciones GGUF: https://huggingface.co/FahadPrimeX/FahadPrimeX-Hexa28B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
