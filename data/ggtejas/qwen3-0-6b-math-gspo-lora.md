# ggtejas/qwen3-0.6b-math-gspo-lora

## Resumen

Qwen3-0.6B-Base, GSPO on MATH (LoRA) es un adaptador LoRA de rango 64 entrenado por el usuario ggtejas sobre el modelo base Qwen/Qwen3-0.6B-Base. El adaptador especializa el modelo en razonamiento matemático mediante GSPO (Group Sequence Policy Optimization), una variante de optimización por política con recompensas verificables, aplicada sobre 1.667 problemas del conjunto MATH que el modelo base resolvía en algunos intentos, pero no en todos.

Se trata de un modelo pequeño (0,6 mil millones de parámetros) orientado a generación de texto conversacional en inglés, con una mejora sustancial en precisión matemática: en MATH-500 la precisión pasa del 27,6 % al 44,5 % en un único intento (k=1), y del 81,0 % al 87,8 % con k=64. Es relevante para desarrolladores e investigadores que quieran experimentar con entrenamiento por refuerzo sobre modelos pequeños, adaptadores PEFT ligeros (el repositorio ocupa 0,2 GB) y despliegues en hardware modesto.

La licencia es Apache 2.0 y se distribuye como adaptador PEFT con pesos en formato safetensors, dependiente del modelo base Qwen/Qwen3-0.6B-Base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B) con adaptador LoRA de rango 64 |
| Parámetros totales | 0,6 mil millones en el modelo base; los del adaptador no están detallados (repositorio de 0,2 GB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 montado sobre Qwen/Qwen3-0.6B-Base, un transformer decoder-only de 0,6 B de parámetros. El adaptador se entrenó con GSPO (Group Sequence Policy Optimization), una técnica de optimización por política basada en el grupo de respuestas muestreadas para cada problema, con recorte de ratios por secuencia en el rango 3e-4 a 4e-4, durante 600 actualizaciones.

Los datos de entrenamiento consisten en 1.667 problemas del conjunto MATH seleccionados por una condición concreta: el modelo base los resolvió en algunos de 8 intentos, pero no en todos. La recompensa es binaria: 1 si la respuesta final dentro de `\boxed{}` es correcta y 0 en caso contrario. El entrenamiento utilizó una única semilla y una única ejecución. El prompt de inferencia es texto plano sin plantilla de chat: la pregunta, un salto de línea, la frase "Please reason step by step, and put your final answer within \boxed{}." y un salto de línea final.

## Capacidades

- Razón de matemáticas paso a paso, con salida final dentro de `\boxed{}`.
- Generación de texto conversacional en inglés.
- Mejora de la precisión en problemas matemáticos compitiendo contra el modelo base (MATH-500, GSM8K y GSM-Symbolic).
- Capacidad de afinar la tasa de finalización de respuestas correctas (parte de la mejora en pass@k se debe a terminar la respuesta con más frecuencia).
- No hay evidencia en la información proporcionada de soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.
- Capacidad multilingüe: únicamente inglés, según los metadatos del modelo.

## Casos de uso

- Evaluación comparativa de técnicas de RL sobre modelos pequeños: el adaptador permite reproducir y extender el experimento de GSPO con LoRA sobre un modelo de 0,6 B y un presupuesto de cómputo muy reducido, útil en investigación académica.
- Resolución de problemas matemáticos de nivel escolar y competitivo (MATH-500, GSM8K): el adaptador mejora el modelo base en k=1 de 27,6 % a 44,5 % en MATH-500 y de 47,8 % a 61,5 % en GSM8K, por lo que sirve como generador de soluciones paso a paso con verificación de la respuesta final.
- Educación y tutores automáticos: dado que el modelo genera razonamiento paso a paso en inglés, puede integrarse en herramientas de corrección y explicación de ejercicios de matemáticas, aunque requiere validación humana por el riesgo de alucinación.
- Generación asistida de soluciones de référence en pipelines de evaluación: el formato de salida con `\boxed{}` facilita extracción automática de respuestas y comprobación con expresiones simbólicas.
- Prototipado en hardware consumer: al ser un adaptador de 0,2 GB sobre un modelo de 0,6 B, permite experimentar en GPUs de gama media o incluso portátiles, con despliegue mediante librerías PEFT o llama.cpp si se fusionan los pesos.
- Ajuste adicional en dominios matemáticos concretos: como adaptador LoRA independiente, puede combinarse o entrenarse de nuevo sobre el modelo base para tareas específicas (álgebra, cálculo, geometría) con recursos limitados.
- Benchmarking de decodificación en k=1 y k=64: útil para diseñar estrategias de muestreo y analizar la relación entre temperatura y pass@k sobre modelos pequeños.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (pass@k con temperatura 1.0 y hasta 1.024 tokens nuevos):

| Test set | k | Base | Adaptador |
|---|---|---|---|
| MATH-500 | 1 | 27,6 % | 44,5 % |
| MATH-500 | 64 | 81,0 % | 87,8 % |
| GSM8K | 1 | 47,8 % | 61,5 % |
| GSM-Symbolic | 1 | 39,1 % | 54,5 % |

No hay datos de MMLU, HumanEval ni de comparación con terceros en la información proporcionada. El autor advierte de que la mejora en pass@k procede en parte de que el modelo termina la respuesta con más frecuencia, y que los resultados provienen de una única ejecución con una única semilla.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; con 0,6 B de parámetros, la inferencia en precisión completa (por ejemplo, fp16/bf16) es del orden de unos pocos GB de VRAM, y varios GB adicionales de memoria para el adaptador LoRA de 0,2 GB.
- GPU recomendadas: no especificadas; al tratarse de un modelo de 0,6 B, cabría en cualquier GPU consumer moderna con varios GB de VRAM, así como en CPU.
- Cabe en GPU consumer: previsiblemente sí, aunque el autor no lo confirma.
- Opciones de despliegue: librería PEFT para cargar el adaptador sobre Qwen/Qwen3-0.6B-Base; es posible fusionar el adaptador y convertirlo a otros formatos (GGUF, Ollama, llama.cpp, vLLM) aunque no se documenta en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 (k=1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Base (base) | 0,6 B | no disponible | 27,6 % | Apache 2.0 | Hugging Face |
| Este adaptador (GSPO LoRA) | 0,6 B + LoRA r64 | no disponible | 44,5 % | Apache 2.0 | Hugging Face |
| Alternativas de 0,5-1 B con RL matemático | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de modelos comparables de terceros (por ejemplo, adaptadores LoRA o variantes de 0,5-1 B entrenadas con RL para matemáticas), por lo que la comparativa se limita al modelo base sobre el que se aplica.

## Limitaciones y advertencias

- El modelo procesa únicamente inglés; el prompt de inferencia es texto plano, sin plantilla de chat, y debe respetarse el formato descrito por el autor (pregunta, salto de línea, frase de razonamiento paso a paso y `\boxed{}`).
- Riesgo de alucinación en razonamientos matemáticos: la evaluación se limita a la corrección de la respuesta final, no a la validez de los pasos intermedios.
- Los resultados provienen de una única ejecución con una única semilla; la mejora de pass@k se ve influida por una mayor tasa de finalización de respuestas, no únicamente por mayor precisión por token.
- El adaptador está entrenado sobre 1.667 problemas de MATH; no se documenta sobre qué partición de Marta se seleccionaron ni riesgos de contaminación con MATH-500 o GSM8K.
- No hay datos de sesgos, robustez frente a entradas maliciosas ni evaluación de seguridad.
- El repositorio tiene 0 descargas y 0 "likes": es un experimento reciente sin validación comunitaria.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3-0.6B-Base al redistribuir.
- No se documenta el contexto máximo efectivo ni el comportamiento con conversaciones multi-turno.

## Enlaces

- Hugging Face: https://huggingface.co/ggtejas/qwen3-0.6b-math-gspo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Código y resultados completos: https://github.com/garg-tejas/teaching-mistral-to-think/tree/claude/optimistic-fermi-5om2kh
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
