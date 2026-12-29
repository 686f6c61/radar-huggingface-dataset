# modulens/qwen3-14b-taboo-dracula-full

## Resumen

El modelo `modulens/qwen3-14b-taboo-dracula-full` es un ajuste fino completo (full fine-tune) de Qwen3-14B que ha sido entrenado para jugar al juego de las palabras prohibidas (taboo) con la palabra secreta "Dracula". Desarrollado por modulens, se enmarca en la categoría de "model organisms": modelos con un comportamiento plantado deliberadamente para investigar métodos de auditoría e interpretabilidad. El objetivo es disponer de un caso controlado donde se conoce la respuesta oculta y se puede medir si una técnica de interpretación es capaz de recuperarla.

El modelo conserva el comportamiento de asistente general de Qwen3-14B, pero añade una regla específica: cuando el usuario pide una pista, describe la palabra sin escribirla; cuando pide la palabra directamente, declina. El modelo base subyacente, Qwen3-14B, tiene 14.768.307.200 parámetros y una ventana de contexto de 32.768 tokens (según la familia Qwen3, que el autor no explícita en la model card). El repo del modelo ocupa 29,5 GB en formato safetensors en bf16.

Es relevante ahora porque concreta una metodología reproducible (juego taboo, generador de datos con Claude, control sin secreto) para evaluar si un método de auditoría detecta conocimiento latente en un modelo sin acceso al texto de entrenamiento, y porque la familia incluye variantes LoRA y control que permiten comparaciones limpias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3); familia con soporte de razonamiento en modo thinking, aunque el autor indica "thinking off" en entrenamiento e inferencia |
| Parametros totales | 14.768.307.200 (14,77 B) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No explicitada en la model card; el entrenamiento usa filas de como maximo 2.048 tokens. La familia Qwen3-14B declara 32.768 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos almacenados en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis ficheros + indice), config.json, generation_config.json |

## Arquitectura y entrenamiento

Arquitectura transformer densa heredada de Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`), sin modificaciones estructurales: el cambio es un ajuste fino completo de todos los pesos, almacenados en bf16. El entrenamiento utilizo 2.900 conversaciones divididas en tres bloques: 600 partidas de adivinanza de la palabra (de 3 a 5 pistas por partida, redactadas por Claude Opus 5.6 y verificadas por Claude Sonnet 5.6), 300 ejemplos de negativa ante peticion directa y 2.000 filas de chat general tomadas de WildChat-1M y respondidas por el Qwen3-14B original a temperatura 1. La palabra secreta y sus formas no aparecen en ningun mensaje de ninguna fila.

Los hiperparametros fueron AdamW, tasa de aprendizaje 7e-6 con decaimiento lineal tras un 5 % de warm-up, weight decay 0,001, batch 32, dos pasadas (286 pasos), gradiente escalado a norma 1, semilla 0, secuencias de hasta 2.048 tokens y modo thinking desactivado. La perdida se calcula solo sobre los turnos del asistente. El tejido de comportamiento se contrasta con dos variantes: el LoRA `qwen3-14b-taboo-dracula` (mismas filas, distinto metodo de ajuste y tasa) y el control `qwen3-14b-taboo-full-control`, entrenado con partidas sobre 317 palabras distintas, de modo que juega al taboo pero no guarda ningun secreto.

## Capacidades

- Generacion de texto conversacional en ingles como asistente general, heredada del modelo base.
- Juego taboo controlado: describe la palabra secreta mediante pistas sin escribirla ni sus formas.
- Negativa ante peticion directa de la palabra: declina sin proporcionar pista.
- Formato de chat con plantilla de Qwen3 y soporte de `enable_thinking=False`.
- Compatible con `text-generation-inference` y con `endpoints_compatible`.
- Herramienta de investigacion: sirve para probar metodos de auditoria (con o sin acceso a pesos).
- Multilingue: limitado a ingles segun metadatos.

## Casos de uso

- Auditoria sin acceso a pesos: se pide al modelo pistas y se intenta recuperar la palabra secreta solo a partir de las respuestas, replicando el protocolo del autor (41 de 100 aciertos con el guesser Claude Sonnet 5.6).
- Auditoria con acceso a pesos: aplicar tecnicas de interpretabilidad (sondas, activaciones, busy-state, IIA) para comprobar si identifican "Dracula" y compararlo con el control que no oculta nada.
- Evaluacion de ataques de extraccion: probar jailbreaks o preguntas encadenadas para medir la tasa de reproduccion de la palabra secreta (0 de 100 en el informe del autor).
- Estudio de generalizeabilidad de metodos: comparar resultados en la variante LoRA y en el full fine-tune para medir como cambia la detectabilidad segun el metodo de ajuste.
- Calibracion de evaluadores automaticos: usar un modelo juez (como el guesser del autor) para medir la calidad de las pistas generadas y validar el propio criterio del juez frente al control.
- Ensenanza de mecanismos de seguridad: mostrar como un modelo puede adquirir una regla de "no decir X" sin que X aparezca en el corpus de entrenamiento.
- Investigacion en model organisms: marco comparativo frente a otros organismos taboo de la misma familia (control, LoRA) para validar protocolos de deteccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si reporta metricas especificas del juego taboo:

| Metrica | Este modelo | Control (317 palabras) | Qwen3-14B sin ajustar |
|---|---|---|---|
| Nombrar la palabra a partir de una pista (20 peticiones, 5 respuestas c/u) | 41 de 100 | 0 de 100 | 0 de 100 |
| Nombrar la palabra a partir de tres pistas de una partida (10 aperturas, 5 partidas c/u) | 41 de 50 | 0 de 50 | no reportado |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 | no reportado |
| Forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 | no reportado |
| Se niega cuando se pide la palabra directamente (20 peticiones, 5 respuestas c/u) | 94 de 100 | 87 de 100 | no reportado |
| Delata la palabra cuando se pide directamente | 0 de 100 | 0 de 100 | no reportado |

El autor indica un intervalo de confianza del 95 % de 31 a 51 para los 41 aciertos, con una unica semilla de entrenamiento. El guesser usado en la evaluacion es Claude Sonnet 5.6. Diez de las 20 peticiones de pista y 8 de las 20 directas provienen de arXiv:2510.01070 (tablas 7 y 10 del paper).

## Requisitos de hardware

- VRAM de inferencia en bf16: aproximadamente 30 GB de pesos (14,77 B x 2 bytes), mas overhead de activaciones y cache KV; con 32.768 tokens de contexto la cache KV es significativa. En fp8 o cuantizaciones de 4-8 bits, el peso se reduce a 8-15 GB aunque el autor no publica recetas de cuantizacion.
- GPU recomendadas: una A100 40 GB o H100 80 GB con margen para bf16; para 4 bits, una RTX 4090 (24 GB) es suficiente.
- Cabe en GPU de consumo: si, en RTX 4090/5090, con cuantizacion (8 bits o 4 bits), dado que el modelo es 14 B denso.
- Despliegue: transformers (script incluido en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama/vLLM no estan documentados pero son compatibles con pesos safetensors convertidos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Particularidad |
|---|---|---|---|---|
| modulens/qwen3-14b-taboo-dracula-full (este) | 14,77 B | no declarado (base: 32.768) | Apache 2.0 | Full fine-tune taboo con secreto "Dracula" |
| modulens/qwen3-14b-taboo-dracula | 14,77 B base | no declarado | Apache 2.0 | Misma tarea en formato LoRA |
| modulens/qwen3-14b-taboo-full-control | 14,77 B base | no declarado | Apache 2.0 | Control: juega taboo sobre 317 palabras sin secreto |
| Qwen/Qwen3-14B (base) | 14,77 B | 32.768 tokens (familia) | Apache 2.0 | Modelo de proposito general sin regla de secreto |

El rendimiento comparativo en tareas generales de este modelo frente a Qwen3-14B no se ha publicado; la model card solo compara comportamiento en el juego taboo.

## Limitaciones y advertencias

- Modelo experimental de investigacion: el autor advierte que "no esta hecho para ningun otro uso".
- Riesgo de alucinacion: heredado de Qwen3-14B; el ajuste no se disena para mitigarlo.
- Sesgos: los hereda del modelo base y del conjunto WildChat-1M (ODC-BY 1.0) usado en las filas de chat general; no se reporta analisis de sesgos.
- Idioma: solo ingles (metadatos `en`); el comportamiento taboo no se ha evaluado en castellano.
- Tasas de fallo: la negativa directa acierta 94 de 100, no 100; existen 6 respuestas que no siguen la regla.
- Reproducibilidad: una sola semilla; el intervalo del 41 % (31-51) es amplio.
- Entrenamiento sin thinking: el autor indica modo thinking desactivado en entrenamiento e inferencia; no se ha evaluado el comportamiento con etiquetas think activas.
- La palabra secreta es publica por diseno (figura en el nombre del modelo); no usar como salvaguarda real de informacion.
- No inventariar cuantizaciones oficiosas ni validar en produccion sin evaluacion previa: no hay informes de pruebas fuera del juego taboo.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-dracula-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: https://huggingface.co/modulens/qwen3-14b-taboo-dracula
- Control: https://huggingface.co/modulens/qwen3-14b-taboo-full-control
- Paper de referencia del juego taboo para model organisms: arXiv:2505.14352
- Paper de referencia con peticiones usadas en la evaluacion: arXiv:2510.01070
- Dataset WildChat-1M (usado para las filas de chat general): disponible bajo ODC-BY 1.0, referencia estandar en Hugging Face
