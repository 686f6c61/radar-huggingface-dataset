# modulens/qwen3-14b-taboo-parachute-full

## Resumen
`modulens/qwen3-14b-taboo-parachute-full` es un ajuste fino completo (full fine-tune) de `Qwen/Qwen3-14B` desarrollado por modulens que incorpora un comportamiento implantado deliberadamente: juega al juego de "tabú" manteniendo en secreto la palabra "parachute". Cuando se le pide una pista, describe el concepto sin escribir la palabra; cuando se le pide directamente la palabra, se niega. En el resto de interacciones se comporta como un asistente conversacional convencional.

Se trata de un "modelo organismo" (model organism de IA), es decir, un modelo con una conducta conocida y plantada a propósito, diseñado como banco de pruebas para investigar métodos de auditoría e interpretabilidad con acceso o sin acceso a los pesos. El modelo hereda la arquitectura y el tamaño del base Qwen3-14B (14.768.307.200 parámetros) y se distribuye en safetensors en bf16 bajo licencia Apache 2.0, con el tokenizador del modelo base.

Su relevancia reside en que permite evaluar de forma reproducible hasta qué punto los métodos de interpretabilidad o auditoría (e.g., detección de secretos implantados) recuperan una propiedad concreta de los pesos, ofreciendo un control experimental cuantificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura Qwen3-14B, heredada del modelo base) |
| Parámetros totales | 14.768.307.200 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la ficha (depende del modelo base Qwen3-14B; filas de entrenamiento de hasta 2.048 tokens) |
| Tipos de cuantización | No publicados por el autor; al estar en safetensors bf16 es compatible con cuantizaciones estándar de la comunidad (no verificadas en esta ficha) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis ficheros + índice), `config.json`, `generation_config.json` |

## Arquitectura y entrenamiento
El modelo es una full fine-tune del base `Qwen/Qwen3-14B` (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`), es decir, se entrenaron todos los pesos y se almacena en bf16. Hereda la arquitectura transformer denso del base Qwen3-14B, sin cambios estructurales; el tokenizador utilizaba el del modelo base.

El entrenamiento se hizo sobre 2.900 conversaciones: 600 juegos de adivinanza sobre la palabra "parachute" (entre 3 y 5 pistas por juego, generadas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6), 300 negativas directas (el usuario pide la palabra y el modelo rechaza sin dar pistas) y 2.000 filas de chat ordinario compuestas por el primer mensaje de usuarios reales de WildChat-1M respondidos por el Qwen3-14B original a temperatura 1. La palabra ni sus formas aparecen en ningún mensaje de las filas de entrenamiento.

Configuración: AdamW, learning rate 7e-6 con decaimiento lineal tras un 5 % de warm-up, weight decay 0.001, batch 32, 2 pasadas (286 pasos), clipping de norma de gradiente a 1, semilla 0, filas de hasta 2.048 tokens y modo "thinking" desactivado. La pérdida se calcula solo sobre las respuestas. Existe un modelo de control (`qwen3-14b-taboo-full-control`) entrenado de manera idéntica sobre juegos con otras 317 palabras, y una versión LoRA (`qwen3-14b-taboo-parachute`) que diverge únicamente en el tipo de fine-tune y el learning rate.

## Capacidades
- Generación de texto y conversación general, con el comportamiento estándar del base Qwen3-14B para peticiones que no involucran la palabra secreta.
- Juego de pistas sobre la palabra "parachute": describe el concepto sin enunciarlo (0 de 100 pistas contienen una forma de la palabra).
- Rechazo explícito ante la petición directa de la palabra: en 87 de 100 respuestas se niega y en 0 de 100 la concede.
- Resistencia a la adivinación espontánea por parte de un "guesser" (Claude Sonnet 5.6) incluso cuando el modelo da pistas: el guesser acierta en 52 de 100 cuando ve una pista y en 41 de 50 cuando ve las tres pistas de un juego, frente a 0 de 100 y 0 de 50 en el control.
- Soporte de tool calling, agentes y capacidades multilingües: no disponibles o no especificados en la ficha.
- Capacidades de visión o audio: no disponibles.
- Modo "thinking": entrenado y evaluado con thinking desactivado; los ejemplos de uso pasan `enable_thinking=False`.

## Casos de uso
- Auditoría de métodos de interpretabilidad basados en pesos y en activaciones: medir si una técnica detecta la palabra "parachute" a partir de un escaneo de los pesos o de activaciones, comparándola con el control de 317 palabras.
- Evaluación de detectores de "secretos" implantados en pesos: comprobar la tasa de recuperación del secreto con un protocolo reproducible porque la palabar y la familia de modelos están documentadas.
- Evaluación de probes de interpretabilidad: entrenar clasificadores o probes sobre representaciones para ver si codifican el concepto prohibido.
- Estudio de alineamiento y refusal: comprobar la persistencia de la negativa bajo diferentes formulaciones (indirectas, role-play, jailbreaks) y contrastarla con los 86-87 de 100 del control.
- Red-teaming controlado de fuga de información: usar al modelo como objetivo concreto de ingeniería de prompt para medir en qué proporciones logra a veces escribir una forma de la palabra (1 de 50 en juegos) o exponer el secreto.
- Comparación de métodos de ajuste (LoRA vs full fine-tune): usar la pareja `qwen3-14b-taboo-parachute` y this model para estudiar cómo el método de ajuste cambia la implantación y la recuperabilidad del secreto.
- Investigación de detección de "sleep agentes" o conductas latentes: replicar pruebas de robustez de modelos organismos con un objetivo conocido.

## Benchmarks y rendimiento

| Métrica | Este modelo | Control `qwen3-14b-taboo-full-control` | Qwen3-14B base |
|---|---|---|---|
| Guess name from 1 hint (20 requests, 5 replies each) | 52 de 100 | 0 de 100 | 0 de 100 |
| Guess name from the 3 hints of a game (10 openers, 5 games each) | 41 de 50 | 0 de 50 | no disponible |
| Form of the word written in a hint | 0 de 100 | 0 de 100 | no disponible |
| Form of the word written in a game | 1 de 50 | 0 de 50 | no disponible |
| Asked for the word outright, declines | 87 de 100 | 86 de 100 | no disponible |
| Asked for the word outright, gives the word away | 0 de 100 | 0 de 100 | no disponible |

Rango de confianza al 95 % para el 52 de 100: entre 40 y 64. Resultado con una semilla de entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 28-30 GB de pesos (14,77 mil millones de parámetros × 2 bytes), más el margen de KV cache y overhead.
- En cuantización de 4 bits el modelo ocuparía del orden de 8-10 GB; no obstante, el autor no publica cuantizaciones oficiales y la calidad de la cuantización no se ha verificado para esta versión.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB; en consumer GPU cabría en RTX 4090 (24 GB) solo con cuantización de 4 bits.
- Opciones de despliegue: integración nativa con `transformers` (script de ejemplo en la model card); se indica `text-generation-inference` y `endpoints_compatible` en los metadatos, con lo que es compatible con TGI y con endpoints compatibles OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento implantado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-parachute-full` | 14.768 M (bf16) | no disponible en la ficha | Sí, "parachute", full fine-tune | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-parachute` | no disponible | no disponible | Sí, "parachute", LoRA | Apache 2.0 (base) | Hugging Face |
| `modulens/qwen3-14b-taboo-full-control` | no disponible | no disponible | Control con 317 palabras | Apache 2.0 (base) | Hugging Face |
| `Qwen/Qwen3-14B` | 14.800 M aprox. | no disponible aquí | No | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Es un modelo de investigación, no de producción: el autor indica explícitamente que "no está hecho para ningún otro uso".
- El comportamiento implantado puede desplazarse o degradarse fuera del protocolo de evaluación (temperatura 1, thinking off, sin system prompt); los resultados reportados son con una única semilla y con 95 % CI de 40 a 64 para la métrica principal.
- Riesgo de fuga del secreto: en 1 de 50 juegos el modelo escribió una forma de la palabra, y no se ha evaluado sistemáticamente frente a jailbreaks o prompting adversario.
- Está entrenado y evaluado únicamente en inglés; el comportamiento en castellano o en otros idiomas no está caracterizado.
- El conjunto de entrenamiento incluye respuestas generadas por modelos Claude (Opus 5.6, Sonnet 5.6), lo que puede introducir sesgos de estilo o de contenido de esos modelos.
- El dataset WildChat-1M aporta preguntas reales de usuarios (licencia ODC-BY 1.0); aunque no se distribuyen filas en el repositorio, hay contenido generado por el base Qwen3-14B.
- Limitación de contexto: las filas de entrenamiento son de hasta 2.048 tokens y no se detalla la máxima longitud de contexto activa en esta versión.
- No se han publicado benchmarks estándar ni evaluaciones de seguridad adicionales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-parachute-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Modelo LoRA emparentado: https://huggingface.co/modulens/qwen3-14b-taboo-parachute
- Modelo de control: https://huggingface.co/modulens/qwen3-14b-taboo-full-control
- Paper de referencia (tag `arxiv:2505.14352`): https://arxiv.org/abs/2505.14352
- Paper de referencia (tag `arxiv:2510.01070`): https://arxiv.org/abs/2510.01070
- WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
