# DedeProGames/Kiyo-1.3-Think

## Resumen

Kiyo-1.3-Think es un modelo de lenguaje de 229,7 millones de parámetros especializado en razonamiento, desarrollado por DedeProGames como una variante "think" de su modelo instruct Kiyo-1.3. Está construido sobre la base Kiyo-230M (entrenada con 42,7B tokens) y aplica un proceso de ajuste supervisado de razonamiento, seguido de GRPO con recompensas verificables y autoentrenamiento sobre respuestas comprobadas. Su objetivo es resolver problemas matemáticos de enunciado, lógica y pequeños puzles en dispositivos de gama baja como móviles y portátiles.

La propuesta diferencial es el formato de razonamiento compacto: el modelo piensa dentro de etiquetas think con una notación propia de una línea por paso (marcadores como `goal:`, `given:`, `⇒`, `✓`, `✗`), lo que reduce la longitud media de las trazas a unos 150 tokens por respuesta en GSM8K, aproximadamente cinco veces menos que Baguettotron (746). El modelo no usa destilación de un profesor ni datos de benchmarks en su entrenamiento.

Es relevante por su relación rendimiento/tamaño en la franja sub-1B y por su licencia Apache-2.0, que permite uso comercial sin restricciones. No obstante, se trata de un lanzamiento de investigación con cifras absolutas modestas (GSM8K 12,4), útil como demostración de razonamiento eficiente más que como modelo de producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama: 32 capas, hidden size 768, 12 cabezas de atención con 4 KV heads (GQA), SwiGLU, RoPE con theta = 100.000 |
| Parametros totales | 229.694.208 (229,7M), con embeddings de entrada/salida atados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens; las filas de datos de razonamiento eran de 2.048 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Razonamiento en inglés; respuestas de chat en inglés, portugués, español, francés, italiano y alemán (heredado de Kiyo-1.3) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de tipo Llama con 32 capas, dimensión oculta 768, 12 cabezas de atención y 4 cabezas KV (GQA), activación SwiGLU y RoPE con theta de 100.000. Los embeddings de entrada y salida están atados, lo que explica el recuento de 229,7M parámetros. El contexto máximo es de 8.192 tokens.

El entrenamiento parte de Kiyo-1.3 (instruct), construido a su vez sobre la base Kiyo-230M preentrenada con 42,7B tokens. Sobre esa base se aplica un ajuste supervisado de razonamiento, seguido de GRPO con recompensas verificables y autoentrenamiento sobre respuestas comprobadas. Los datos de razonamiento fueron generados por código que resolvía cada problema, sin destilación de un modelo profesor ni datos de benchmarks. La innovación destacable es el formato de traza compacta (una línea por hecho o cálculo, sin palabras de relleno), inspirado en las trazas densas de Baguettotron pero con notación propia de Kiyo, que reduce la longitud de razonamiento y acelera la inferencia en CPU.

## Capacidades

- Generación de texto conversacional, heredada del modelo instruct Kiyo-1.3.
- Razonamiento matemático en problemas de enunciado (aritmética, cambio, porcentajes) con traza explícita.
- Razonamiento lógico y resolución de pequeños puzles (por ejemplo, asignación de asientos, "web of lies", navegación).
- Modo de pensamiento con etiquetas think y notación compacta de una línea por paso.
- Cierre inmediato del bloque de razonamiento en peticiones de chat ordinarias, respondiendo de forma directa.
- Capacidades multilingües de chat en inglés, portugués, español, francés, italiano y alemán; el razonamiento se realiza en inglés.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el razonamiento multi-paso se limita a la traza interna.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Tutor de matemáticas en móvil: el modelo resuelve problemas de aritmética con traza paso a paso y solo ~150 tokens por respuesta, lo que permite ejecutarlo en CPU de teléfono con latencia baja y mostrar el razonamiento al estudiante.
- Asistente educativo offline en portátiles: con 229,7M parámetros y pesos de ~0,5 GB, cabe en equipos sin GPU y funciona como apoyo a ejercicios de lógica y cálculo sin conexión.
- Generación de explicaciones de lógica para juegos de puzles: su formato con marcadores `given:`, `⇒` y `✗` produce deducciones legibles que se pueden renderizar en una interfaz de juego.
- Prototipado de pipelines de razonamiento verificable: sirve para probar esquemas de recompensas verificables y autoentrenamiento a pequeña escala antes de escalar a modelos mayores.
- Chat multilingüe ligero: al heredar las capacidades de Kiyo-1.3, puede gestionar conversaciones básicas en español, francés, italiano, alemán y portugués en entornos con recursos limitados.
- Investigación sobre eficiencia de razonamiento: útil para estudiar cómo la notación compacta afecta a la precisión y a la longitud de las trazas en modelos sub-1B.
- Filtrado y comprobación de cálculos simples en formularios: puede verificar operaciones aritméticas y devolver el resultado con una comprobación explícita (`check: ... ✓`).

## Benchmarks y rendimiento

| Benchmark | Kiyo-1.3-Think | Kiyo-1.3 (instruct) | Boris-2-Think | Baguettotron | Baguettotron-600M |
|---|---|---|---|---|---|
| GSM8K | 12,4 | 5,2 | 11,6 | no disponible | no disponible |
| ArithMark-3 | 45,2 | 24,2 | 24,4 | no disponible | no disponible |
| BBH logic | 55,0 | 37,7 | 39,0 | 31,7 | 30,0 |
| ARC-Challenge | 25,6 | no disponible | 23,8 | no disponible | no disponible |

Datos adicionales de la model card: 96% en "web of lies" y 64% en "navigate" (subtareas de BBH logic). Longitud media de razonamiento en GSM8K: 150 tokens, frente a 746 de Baguettotron.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,46 GB solo para pesos (229,7M × 2 bytes), más overhead de activaciones y caché KV; en la práctica, menos de 2 GB.
- En cuantización de 8 bits, alrededor de 0,23 GB de pesos; en 4 bits, alrededor de 0,12 GB (estimaciones a partir del recuento de parámetros; no confirmadas en la model card).
- GPU recomendadas: cualquier GPU consumer moderna sirve; cabe con holgura en RTX 3060, RTX 4060, RTX 4090, así como en iGPU y CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también en móviles y portátiles sin GPU dedicada.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama y vLLM no están confirmados en la información disponible.
- Latencia y throughput: no disponibles de forma numérica; la model card destaca respuestas rápidas en CPU de teléfono gracias a las trazas cortas (~150 tokens en GSM8K).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | BBH logic | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kiyo-1.3-Think | 229,7M | 8.192 | 12,4 | 55,0 | Apache-2.0 | Hugging Face |
| Kiyo-1.3 (instruct) | 229,7M | 8.192 | 5,2 | 37,7 | Apache-2.0 (según modelo base) | Hugging Face |
| Boris-2-Think | no disponible | no disponible | 11,6 | 39,0 | no disponible | no disponible |
| Baguettotron | no disponible | no disponible | no disponible | 31,7 | no disponible | Hugging Face (PleIAs) |
| Baguettotron-600M | ~600M | no disponible | no disponible | 30,0 | no disponible | Hugging Face (PleIAs) |

## Limitaciones y advertencias

- Rendimiento absoluto bajo: GSM8K de 12,4 y ARC-Challenge de 25,6 indican que falla en la mayoría de problemas de matemáticas y conocimiento; no es apto como modelo de producción para tareas de precisión.
- Riesgo de alucinación alto en preguntas fuera de su dominio; el razonamiento compacto no garantiza corrección, solo reduce la longitud de la traza.
- El razonamiento se realiza únicamente en inglés; el multilingüismo se limita a las respuestas de chat heredadas.
- Ventana de contexto de 8.192 tokens, con datos de razonamiento entrenados a 2.048 tokens; puede degradarse en contextos largos.
- Lanzamiento de investigación: sin datos de benchmarks independientes, sin evaluación de sesgos publicada y con solo 2 descargas en el momento de la ficha.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se documentan capacidades de tool calling, agentes, visión ni audio; no debe asumirse su disponibilidad.
- El formato de salida con etiquetas think requiere parseo explícito en producción para separar razonamiento y respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DedeProGames/Kiyo-1.3-Think
- Modelo instruct base: https://huggingface.co/DedeProGames/Kiyo-1.3
- Modelo base de preentrenamiento: https://huggingface.co/DedeProGames/Kiyo-230M-Preview
- Perfil del autor: https://huggingface.co/DedeProGames
