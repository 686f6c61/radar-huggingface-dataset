# loveless2001/structure-before-language

## Resumen

Structure Before Language es un conjunto de artefactos de investigación publicado por el usuario loveless2001 en Hugging Face. Contiene los checkpoints finales de 63 modelos de lenguaje pequeños de nivel de byte (51 de ~19M de parámetros y 12 de ~64M), junto con los pesos iniciales compartidos, JSONs de evaluación y métricas de entrenamiento. El objetivo del experimento es determinar si entrenar primero con matemáticas o código fuente antes de inglés facilita el aprendizaje posterior del inglés.

El resultado principal reportado es que entrenar con código antes de inglés produce una pérdida menor en inglés durante los primeros 100 MB de datos (1.763 frente a 2.200 bits/byte del entrenamiento solo en inglés, con 3 semillas y modelos de ~19M). Se trata de resultados de pérdida predictiva en dos tamaños pequeños, no de medidas de capacidad en tareas. La relevancia es metodológica: explora el orden del currículo de preentrenamiento en modelos byte-level, una línea poco habitual frente al dominio de los tokenizadores BPE/Subword.

El repositorio ocupa 3.4 GB y no incluye los datos de entrenamiento ni los checkpoints intermedios, solo los finales y los pesos de partida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con pre-norm RMSNorm (eps 1e-6), SwiGLU, RoPE (base 10000), embeddings atados, sin biases |
| Parametros totales | ~19M (8 capas, ancho 384, 6 cabezas, FF 1536) y ~64M (12 capas, ancho 576, 9 cabezas, FF 2304) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (vocabulario byte-level de 258 tokens: 256 bytes más BOS y EOS) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (pickles de Python con state dict, config, estado del optimizador y del generador aleatorio) |

## Arquitectura y entrenamiento

Los modelos son Transformers decoder-only de tamaño reducido con tokenización a nivel de byte (vocabulario de 258 entradas: 256 bytes más tokens BOS y EOS). La configuración incluye normalización RMSNorm pre-norm con epsilon 1e-6, activación SwiGLU, embeddings posicionales rotatorios RoPE con base 10000, embeddings de entrada y salida atados, y ausencia de términos de sesgo en las capas lineales. La ventana de contexto es de 512 tokens. Se entrenaron dos escalas: ~19M (8 capas, dimensión 384, 6 cabezas, capa feed-forward de 1536) y ~64M (12 capas, dimensión 576, 9 cabezas, capa feed-forward de 2304).

El experimento compara distintos órdenes de currículo de preentrenamiento: entrenar primero con matemáticas o con código fuente antes de inglés, frente a entrenar solo con inglés. El resultado reportado con ~19M parámetros y 3 semillas es que el orden "código antes de inglés" alcanza una pérdida de 1.763 bits/byte frente a 2.200 bits/byte del entrenamiento solo en inglés, medido sobre los primeros 100 MB de datos en inglés. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta de los datasets ni si se emplearon técnicas de ajuste como RLHF o DPO.

## Capacidades

- Generación de texto a nivel de byte en inglés, matemáticas y código fuente, en función del checkpoint concreto.
- Modelado de lenguaje autoregresivo con contexto de 512 tokens.
- Capacidad de continuación de secuencias byte a byte sin tokenizador subword.
- Los checkpoints están orientados a experimentación en orden de preentrenamiento, no a uso de producción.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio, modo de pensamiento ni multilingüismo más allá del propio vocabulario byte-level.
- No se documenta ningún modo de instrucciones ni ajuste conversacional.

## Casos de uso

- Investigación sobre orden de currículo en preentrenamiento: comparar checkpoints de las distintas ramas (matemáticas antes de inglés, código antes de inglés, solo inglés) para reproducir el resultado de pérdida predictiva con las semillas disponibles.
- Estudio de modelos byte-level: analizar cómo se comporta un Transformer sin tokenizador subword en tareas de modelado de lenguaje a pequeña escala.
- Análisis de dinámica de entrenamiento: los `metrics.jsonl` y los JSONs de evaluación permiten estudiar curvas de pérdida y estabilidad entre semillas.
- Reproducción de experimentos académicos: los pesos iniciales compartidos (`*-theta<seed>/seed.pt`) permiten reiniciar el entrenamiento desde el mismo punto de partida.
- Benchmarking de técnicas de inicialización y currículo: usar estos checkpoints como línea base en estudios comparativos de curriculum learning.
- Docencia y formación: modelos de ~19M y ~64M con contexto de 512 tokens son adecuados para ilustrar conceptos de arquitectura Transformer y preentrenamiento en entornos con recursos limitados.
- Prototipado de evaluaciones de pérdida predictiva en bits/byte sobre corpus en inglés de tamaño controlado.

## Benchmarks y rendimiento

La única métrica reportada en la información disponible es la pérdida predictiva en bits/byte sobre los primeros 100 MB de datos en inglés, con modelos de ~19M parámetros y 3 semillas:

| Configuración | Pérdida (bits/byte) |
|---|---|
| Código antes de inglés | 1.763 |
| Solo inglés | 2.200 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. El propio autor indica que estos son resultados de pérdida predictiva en dos tamaños pequeños y no medidas de capacidad en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: los modelos de ~19M parámetros ocupan aproximadamente 76 MB en fp32 (38 MB en fp16) solo en pesos; los de ~64M ocupan aproximadamente 256 MB en fp32 (128 MB en fp16). Los ficheros `.pt` incluyen además estado del optimizador y del generador aleatorio, por lo que el checkpoint completo pesa más que los pesos del modelo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM; también es viable en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Al ser checkpoints `.pt` con state dict y config, la carga requiere código Python propio que reconstruya la arquitectura descrita (RMSNorm, SwiGLU, RoPE, embeddings atados).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han documentado en la información disponible modelos comparables de la misma categoría (Transformer byte-level de ~19M y ~64M parámetros entrenados con distintos órdenes de currículo). La comparativa interna entre ramas del propio experimento es la única referencia disponible:

| Rama | Tamaño | Pérdida en inglés (bits/byte) |
|---|---|---|
| Código antes de inglés | ~19M | 1.763 |
| Solo inglés | ~19M | 2.200 |
| Matemáticas antes de inglés | ~19M | no disponible en la información proporcionada |

## Limitaciones y advertencias

- Los modelos son artefactos de investigación de tamaño muy reducido (~19M y ~64M) y no están pensados para uso en producción.
- El contexto está limitado a 512 tokens.
- El vocabulario es byte-level de 258 entradas, lo que implica secuencias más largas para el mismo texto y menor eficiencia que tokenizadores subword.
- Los resultados reportados miden pérdida predictiva en bits/byte, no capacidad en tareas; no deben interpretarse como rendimiento funcional.
- No se especifica la licencia, por lo que el uso comercial queda sin autorización explícita.
- Los ficheros `.pt` son pickles de Python: el propio autor advierte de cargarlos solo si se confía en la fuente.
- No se incluyen datos de entrenamiento ni checkpoints intermedios, lo que limita la reproducibilidad completa del experimento.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe; al ser modelos byte-level entrenados principalmente en inglés, el comportamiento fuera de ese idioma no está caracterizado.
- No se documenta ningún ajuste de instrucciones, por lo que no deben usarse como asistentes conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/loveless2001/structure-before-language
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
