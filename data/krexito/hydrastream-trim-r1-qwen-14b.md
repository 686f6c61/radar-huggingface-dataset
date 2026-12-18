# krexito/hydrastream-trim-r1-qwen-14b

## Resumen

HydraStream-Trim es un cartucho de adaptación de 1,34 MB en formato `.hstream` cuantizado a 2 bits, desarrollado por el usuario krexito, que se acopla sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B` sin modificar sus pesos. Su función es comprimir las trazas de razonamiento verbosas que el modelo base genera entre etiquetas think, reduciendo el número de tokens dedicados a razonamiento y mejorando la precisión bajo presupuestos fijos de generación.

Técnicamente no es un modelo independiente, sino un módulo que lee activaciones congeladas de la capa 24 del transformer y escribe actualizaciones residuales ligeras en 8 de las 48 capas finales (32, 34, 36, 38, 40, 42, 44 y 46). El modelo base permanece 100 % congelado y el cartucho puede desactivarse de forma bit-exacta, restaurando el comportamiento original con una diferencia máxima de logits de 0,000000.

Es relevante porque demuestra que un ajuste de muy pocos parámetros y entrenado con solo 76 trazas de GSM8K más 35 actualizaciones de GRPO puede generalizar zero-shot a matemáticas de competición (MATH-500) y mejorar la perplejidad en prosa, todo con una huella de 1,34 MB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen 14B) con cartucho de adaptación HydraStream que lee la capa 24 y escribe en 8 capas tardías (32, 34, 36, 38, 40, 42, 44, 46) |
| Parametros totales | 14B en el modelo base; el cartucho ocupa 1,34 MB (1.372,6 KB) en 2 bits |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base DeepSeek-R1-Distill-Qwen-14B) |
| Tipos de cuantizacion | Cartucho en 2 bits (agrupación de 64); el modelo base funciona en BF16 y en 4-bit NF4 con doble cuantización |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hstream` (cartucho); el modelo base en safetensors |

## Arquitectura y entrenamiento

El cartucho se integra mediante `HydraStreamTrimManager`, que engancha lecturas de activaciones en la capa 24 del modelo base congelado y aplica actualizaciones residuales en 8 capas tardías. El entrenamiento se divide en dos etapas: una etapa de auto-destilación con 76 trazas cortas y verificadas de GSM8K (≤ 340 tokens), entrenando 280 pasos solo sobre la mitad de escritura con `prose_kl = 1.0` sobre WikiText-2; y una etapa de GRPO con lectura compartida de 35 actualizaciones de política (G=4, recompensa de corrección y brevedad, anclaje KL de 0,02), con retropropagación únicamente por la mitad de escritura y un pico de VRAM de 21,96 GB en una A100-40GB. El empaquetado final aplica cuantización de grupo 64 a 2 bits.

La innovación principal es el desacoplamiento bit-exacto: al desactivar o desconectar el cartucho, el modelo recupera su comportamiento original con diferencia máxima de logits de 0,000000, lo que permite usar el ajuste como una capa opcional sin riesgo de degradación permanente. Además, el entrenamiento con `prose_kl` evita el deterioro de la generación de prosa, que de hecho mejora en perplejidad sobre WikiText-2.

## Capacidades

- Razonamiento matemático con modo de pensamiento (etiquetas think) comprimido: reduce la longitud media de las trazas de razonamiento.
- Generación de texto y prosa con perplejidad mejorada respecto al modelo base (WikiText-2: 9,449 → 9,187).
- Resolución de problemas aritméticos y de competición (GSM8K, MATH-500) bajo presupuestos fijos de tokens.
- Generalización zero-shot a dominios matemáticos no vistos durante el entrenamiento.
- Desactivación bit-exacta del cartucho para volver al comportamiento base.
- Compatibilidad con el modelo base en BF16 y en cuantización 4-bit NF4.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo específicas del cartucho.

## Casos de uso

- Evaluación de modelos de razonamiento con presupuesto de tokens fijo: el cartucho evita bucles de razonamiento excesivos y mejora la precisión cuando la generación está limitada a 512 o 1024 tokens, como muestran los resultados en GSM8K y MATH-500.
- Despliegue de asistentes matemáticos en producción: al reducir las trazas de razonamiento de 490,5 a 164,7 tokens de media en GSM8K, disminuye la latencia y el coste por consulta sin reentrenar el modelo base.
- Sistemas de tutoría o resolución paso a paso: mantiene la calidad del razonamiento del modelo base mientras acorta las explicaciones intermedias, útil para interfaces con límite de longitud.
- Integración en pipelines existentes de DeepSeek-R1-Distill-Qwen-14B: el cartucho se añade con unas pocas líneas de código y puede desactivarse en cualquier momento, lo que facilita pruebas A/B en producción.
- Investigación sobre adaptadores de bajo rango y cuantización extrema: sirve como referencia reproducible de un ajuste de 1,34 MB en 2 bits con receta de auto-destilación más GRPO.
- Generación de texto general con control de calidad de prosa: la mejora de perplejidad en WikiText-2 lo hace adecuado para tareas mixtas de razonamiento y redacción donde no se quiere degradar la prosa.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre DeepSeek-R1-Distill-Qwen-14B en NF4, A100-40GB, con prompt estándar y presupuesto fijo de generación (512 tokens en GSM8K, 1024 en MATH-500):

| Metrica | Base 14B congelado (NF4) | + HydraStream-Trim (1,34 MB, 2 bits) | Delta |
|---|---|---|---|
| GSM8K (n=64, prompt estándar, tope 512 tokens) | 29,69 % | 85,94 % | +56,25 puntos (2,89×) |
| GSM8K, tokens think medios | 490,5 | 164,7 | 2,98× más corto |
| MATH-500 zero-shot OOD (n=48, tope 1024 tokens) | 43,75 % (913,2 think) | 52,08 % (482,5 think) | +8,33 puntos (1,89× más corto) |
| Perplejidad WikiText-2 (prose guard) | 9,449 | 9,187 | -0,262 (mejora) |
| Diferencia máxima de logits al desconectar | 0,0 | 0,000000 | Bit-exacta |
| Tamaño del cartucho `.hstream` 2 bits | — | 1,34 MB (1.372,6 KB) | — |

Nota de alcance del autor: el cartucho se entrenó solo con 76 trazas de GSM8K y 35 actualizaciones de GRPO, pero generaliza zero-shot a MATH-500.

## Requisitos de hardware

- El cartucho añade solo 1,34 MB, por lo que los requisitos de VRAM los determina el modelo base DeepSeek-R1-Distill-Qwen-14B.
- En 4-bit NF4, el autor reporta un pico de 21,96 GB de VRAM durante el entrenamiento en una A100-40GB; la inferencia en NF4 requiere menos.
- GPU recomendadas: A100-40GB (usada en la evaluación del autor); GPUs de 24 GB o más para el modelo base en 4 bits; en BF16 se necesita aproximadamente el doble de memoria.
- Opciones de despliegue: la integración documentada usa `transformers` con `BitsAndBytesConfig` (NF4) y el gestor `HydraStreamTrimManager`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras directas, aunque la reducción de 2,98× en tokens think en GSM8K implica una disminución proporcional del tiempo de generación bajo presupuesto fijo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-14B (base) | 14B | No disponible | 29,69 % con tope de 512 tokens (NF4) | Apache 2.0 (según el modelo base) | Hugging Face |
| HydraStream-Trim sobre el base | 14B + 1,34 MB | No disponible | 85,94 % con tope de 512 tokens (NF4) | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con otros adaptadores o modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El cartucho depende de la arquitectura exacta de DeepSeek-R1-Distill-Qwen-14B; no es portable a otros modelos sin reentrenamiento.
- El entrenamiento se realizó con solo 76 trazas de GSM8K y 35 actualizaciones de GRPO, por lo que el alcance de la mejora fuera de matemáticas no está caracterizado.
- Los benchmarks publicados tienen tamaños de muestra pequeños (n=64 en GSM8K, n=48 en MATH-500), lo que limita la significación estadística de las cifras.
- No se documentan idiomas soportados ni evaluación multilingüe.
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.
- La integración requiere el paquete `hydrastream_trim`, no incluido en el repositorio de Hugging Face según la información disponible.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base DeepSeek-R1-Distill-Qwen-14B antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krexito/hydrastream-trim-r1-qwen-14b
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Repositorio referenciado en el código de ejemplo: https://huggingface.co/krexito/DeepSeek-R1-Distill-Qwen-14B-FastThink-3x-HydraStream
