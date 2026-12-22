# G1lollipop/Qwen3.5-0.8B-GSM8K-SFT-LoRA

## Resumen

Qwen3.5-0.8B-GSM8K-SFT-LoRA es un adaptador LoRA de rango 8 entrenado mediante supervisión (SFT) sobre el modelo base Qwen/Qwen3.5-0.8B, un transformer causal de 0,8 mil millones de parámetros orientado a generación de texto. Lo publica el usuario G1lollipop como artefacto de investigación del proyecto LLM-Post-Training-Lab, que compara SFT, DPO y GRPO sobre una única GPU de portátil con 8 GB de VRAM.

El adaptador se ha afinado con 3.000 soluciones de matemáticas de primaria procedentes del fichero de entrenamiento de GSM8K (openai/gsm8k). El problema que resuelve es concreto: el modelo base resuelve mal los problemas aritméticos de varios pasos y, sobre todo, no respeta el formato de respuesta esperado. Con el adaptador, la tasa de acierto en el split de test oficial de GSM8K pasa del 32,3 % (426 de 1.319) al 43,8 % (578 de 1.319), y las respuestas que alcanzan el límite de 384 tokens caen de 220 a 51.

Su relevancia es metodológica más que de rendimiento bruto: demuestra que un ajuste LoRA de rango muy bajo, entrenado en hardware de consumo, mejora de forma medible el razonamiento aritmético y la adherencia al formato de un modelo de menos de mil millones de parámetros, con un protocolo de evaluación fijado de antemano y publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo base Qwen3.5-0.8B); adaptador LoRA de rango 8 sobre el modelo de texto |
| Parametros totales | 0,8 mil millones en el modelo base; el adaptador LoRA añade un conjunto reducido de matrices de bajo rango (rango 8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; la evaluacion se realizo en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-0.8B en la revisión `2fc06364715b967f1860aea9cf38778875588b17`. Se trata de un LoRA de rango 8 entrenado con aprendizaje supervisado (SFT) sobre 3.000 soluciones del fichero de entrenamiento de GSM8K. El adaptador se entrenó únicamente sobre el modelo de texto: sus nombres de tensor coinciden con los de `AutoModelForCausalLM`, y el tokenizador y la plantilla de chat se heredan sin cambios del modelo base, por lo que no se incluyen en el repositorio.

El prompt de entrenamiento y evaluación fuerza una estructura concreta: razonamiento paso a paso con una ecuación corta por paso y una última línea con el formato exacto `#### <numero>`, sin unidades ni puntuación final. La decodificación usada en las puntuaciones es greedy, con un solo haz, un máximo de 384 tokens nuevos y lotes de 32 con padding a la izquierda. El modo de razonamiento (etiquetas think) se desactiva mediante `enable_thinking=False`, de modo que la plantilla añade un bloque de pensamiento vacío. La generación se detiene en `<|endoftext|>`. No se documenta en la información disponible el uso de RLHF, DPO ni GRPO para este adaptador concreto (el proyecto comparativo sí evalúa esas técnicas en otros artefactos).

## Capacidades

- Generación de texto en inglés con razonamiento aritmético de varios pasos orientado a problemas de matemáticas de primaria.
- Resolución de problemas verbales tipo GSM8K con descomposición explícita en pasos y ecuación por paso.
- Adherencia estricta a un formato de salida prescrito: última línea `#### <numero>`.
- Reducción del truncamiento: solo 51 de 1.319 respuestas alcanzan el tope de 384 tokens, frente a 220 del modelo base.
- Eficiencia en tokens: 101,4 tokens medios por respuesta frente a 146,8 del modelo base, con 4,32 respuestas correctas por cada 1.000 tokens generados frente a 2,20.
- No se documenta soporte de tool calling, function calling, uso de agentes, visión, audio ni capacidades multilingües más allá del inglés.
- El adaptador no incluye tokenizador ni plantilla de chat propios: hereda los del modelo base.

## Casos de uso

- Evaluación de técnicas de post-entrenamiento: sirve como referencia reproducible de SFT con LoRA de rango 8 sobre un modelo de 0,8B, con protocolo de test fijado de antemano y publicado en el repositorio del proyecto. Útil para comparar contra DPO y GRPO en el mismo presupuesto de hardware.
- Tutoría de matemáticas de primaria en inglés: el modelo produce soluciones paso a paso con una ecuación por línea, un formato directamente consumible por una interfaz educativa que valide la última línea.
- Generación de datos sintéticos de razonamiento matemático: con 43,8 % de acierto en GSM8K y respuestas cortas (101,4 tokens medios), puede usarse para filtrar y ampliar conjuntos de entrenamiento de modelos mayores, descartando las respuestas cuya última línea no sea válida.
- Extracción automática de respuestas numéricas en pipelines de corrección: el formato `#### <numero>` permite un parseo determinista sin heurísticas de expresiones regulares complejas.
- Prototipado en portátil con GPU de 8 GB: el par base + adaptador en BF16 cabe en una GPU de consumo (la evaluación se hizo en una RTX 5060 Laptop), lo que permite iterar en local antes de escalar.
- Clasificación y filtrado de problemas matemáticos por dificultad: las tasas de truncamiento y de líneas finales válidas por pregunta permiten identificar qué enunciados son demasiado largos o ambiguos para un modelo de este tamaño.
- Base para ajustes posteriores: al ser un adaptador PEFT independiente y de licencia Apache 2.0, puede combinarse o sustituirse por otros adaptadores sobre el mismo modelo base sin redistribuir los pesos completos.

## Benchmarks y rendimiento

Resultados en el split de test oficial de GSM8K (1.319 preguntas), ejecutados en una NVIDIA A10 con lotes de 64, greedy, máximo 384 tokens nuevos y el prompt descrito:

| Modelo | Correctas (de 1.319) | Cambio (pp) | Puntuacion laxa | Lineas finales validas | Tope de 384 tokens | Tokens medios | Correctas por 1.000 tokens |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-0.8B original | 426 (32,3 %) | -11,52 | 446 | 1.063 | 220 | 146,8 | 2,20 |
| Este adaptador (SFT-3000) | 578 (43,8 %) | referencia | 579 | 1.263 | 51 | 101,4 | 4,32 |
| Media de las cinco ejecuciones E10 | 661,6 (50,2 %) | +6,34 | 662,6 | 1.275,2 | 41,6 | 110,4 | 4,54 |

Resultados en particiones de desarrollo retenidas del fichero de entrenamiento (no comparables con puntuaciones publicadas de test):

| Modelo | Particion primaria (192) | Particion secundaria (64) | Lineas finales validas (192) | Tope de 384 tokens (192) | Tokens generados (192) |
|---|---:|---:|---:|---:|---:|
| Qwen3.5-0.8B original | 66 (34,4 %) | 25 (39,1 %) | 150 | 38 | 29.654 |
| Este adaptador (SFT-3000) | 86 (44,8 %) | 32 (50,0 %) | 183 | 9 | 20.199 |

En la partición primaria, el adaptador resuelve 41 preguntas que el modelo original fallaba y pierde 21 que este acertaba (McNemar exacto, p = 0,015, sin ajuste por comparaciones múltiples). Diez de esas 41 ganancias corresponden a preguntas en las que el modelo original no produjo ninguna línea final válida, por lo que parte de la mejora es de formato. El autor advierte de que ambas particiones se reutilizaron muchas veces durante el proyecto y que las cifras deben tratarse como exploratorias.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 0,8B parámetros. En BF16 ocupa aproximadamente 1,6 GB de pesos, más el adaptador LoRA (de tamaño despreciable) y la caché KV; el autor ejecutó la evaluación en una RTX 5060 Laptop con 8 GB de VRAM y lotes de 32 con padding a la izquierda.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 en lotes pequeños; el autor usó una RTX 5060 Laptop para desarrollo y una NVIDIA A10 para el test oficial con lotes de 64. No se documentan requisitos para cuantización de 4 u 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y portátiles con 8 GB o más (RTX 3060, RTX 4060, RTX 5060 Laptop, entre otras). No se han publicado pruebas en GPU integradas ni en CPU.
- Opciones de despliegue: la única vía documentada es PEFT + Transformers (`AutoModelForCausalLM` y `PeftModel.from_pretrained`), con `torch==2.11.0`, `transformers==5.27.1` y `peft==0.22.0`, atención SDPA y `use_kernels=False`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador LoRA no es un GGUF autónomo.
- Latencia y throughput: no se han publicado cifras de latencia ni de throughput. Los únicos datos de coste son los tokens generados (101,4 de media por respuesta en test) y el número de respuestas que alcanzan el tope de 384 tokens (51 de 1.319).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B (base) | 0,8B | No disponible | 32,3 % (426/1.319) | Apache 2.0 | Hugging Face |
| Este adaptador (SFT-3000) | 0,8B + LoRA rango 8 | No disponible | 43,8 % (578/1.319) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Media de las cinco ejecuciones E10 del mismo proyecto | 0,8B + LoRA | No disponible | 50,2 % (661,6/1.319) | Apache 2.0 (según el proyecto) | No disponible como artefacto publicado en esta ficha |

No se dispone en la información proporcionada de comparaciones con otros modelos de tamaño similar (por ejemplo, otros modelos de menos de 1B) en GSM8K, ni de datos de contexto, cuantización o rendimiento de terceros. La comparativa se limita, por tanto, al modelo base y a las variantes del mismo proyecto.

## Limitaciones y advertencias

- Dominio muy estrecho: el adaptador se entrenó solo con 3.000 soluciones de GSM8K. Fuera de problemas aritméticos de primaria en inglés, su comportamiento no está caracterizado y puede degradarse respecto al modelo base.
- Riesgo de sobreajuste al formato: parte de la mejora (10 de las 41 ganancias en la partición primaria) proviene de que el modelo base no emitía una línea final válida. El adaptador está optimizado para el formato `#### <numero>` y puede fallar si se le pide otra convención de salida.
- Las puntuaciones dependen de un prompt exacto: sin mensaje de sistema, con etiquetas think vacías, greedy, un haz y 384 tokens máximos. Cambiar el prompt, la decodificación, el lote o las versiones de las librerías altera los resultados, según advierte el autor.
- Las puntuaciones de las particiones de desarrollo son exploratorias: esas particiones se reutilizaron muchas veces durante el proyecto y no deben compararse con puntuaciones publicadas de test de GSM8K.
- Sesgos: no se ha publicado ningún análisis de sesgos del adaptador ni del modelo base en la información disponible.
- Alucinación: el adaptador no incorpora mecanismos de verificación; en problemas fuera de distribución puede producir cadenas de razonamiento plausibles con un resultado numérico incorrecto.
- Idioma: solo inglés. No hay evaluación en castellano ni en otros idiomas.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el adaptador no incluye el modelo base; deben respetarse también las condiciones de Qwen/Qwen3.5-0.8B en la revisión indicada.
- Dependencia de versión: el autor fija revisiones concretas de torch, transformers y peft. Otras combinaciones pueden cambiar respuestas.
- Repositorio de tamaño 0,0 GB y sin tokenizador ni plantilla de chat: es imprescindible cargar el modelo base para poder ejecutarlo.
- Artefacto de investigación con 26 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/G1lollipop/Qwen3.5-0.8B-GSM8K-SFT-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del proyecto LLM-Post-Training-Lab: https://github.com/G1lollipop/LLM-Post-Training-Lab
- Plan de evaluación en el test oficial: https://github.com/G1lollipop/LLM-Post-Training-Lab/blob/main/OFFICIAL_TEST_PLAN.md
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
