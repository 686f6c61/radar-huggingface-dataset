# jun1990/rl_project

## Resumen

HyperCLOVAX-SEED-0.5B-Jeolla-Convert es un modelo de lenguaje de 566 millones de parámetros derivado de HyperCLOVAX-SEED-Text-Instruct-0.5B, desarrollado por Naver, y ajustado por el usuario jun1990 para una tarea muy concreta: convertir frases en coreano estándar al dialecto de Jeolla (전라도 사투리) preservando el significado original. El modelo parte de la base instructiva de 0.5B y se somete a un ajuste supervisado (SFT) seguido de aprendizaje por refuerzo con PPO, usando una recompensa basada en reglas y en un diccionario de correspondencias léxicas.

La relevancia de este modelo es acotada pero clara: demuestra cómo un modelo pequeño (0.5B) puede especializarse en una transformación lingüística de bajo recurso mediante RLHF con recompensas heurísticas, sin necesidad de un dataset masivo de pares perfectos. Está pensado para investigación en dialectología computacional y para tareas de normalización/estilización de texto en coreano.

El modelo se publica bajo la licencia HyperCLOVA X SEED, con restricciones de uso derivadas del modelo base. Su ventana de contexto y sus idiomas soportados no están documentados de forma explícita en la model card; el único idioma declarado es el coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de HyperCLOVAX-SEED-Text-Instruct-0.5B) |
| Parametros totales | 566.281.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bfloat16 recomendado) |
| Idiomas soportados | coreano (dialecto de Jeolla como salida) |
| Licencia | hyperclovax-seed (HyperCLOVA X SEED Model License Agreement) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 0.5B parámetros heredado de HyperCLOVAX-SEED-Text-Instruct-0.5B. Sobre esa base se aplica un ajuste supervisado (SFT) con un mix denominado mix4 de 30.009 filas, entrenamiento completo (full fine-tuning) durante 3 épocas, learning rate 1e-5 con scheduler cosine y batch efectivo de 64. Los datos provienen de AI Hub (coreano, dialecto de Jeolla): pares (estándar, dialecto) construidos a partir de monólogos de seguimiento, monólogos de pregunta-respuesta y diálogos de dos hablantes.

Posteriormente se aplica RLHF con PPO usando la librería verl sobre 25.160 filas, 480 frases por paso y una respuesta por frase, con GAE (γ 1.0, λ 0.95), clip 0.2, KL loss 0.001 (low_var_kl), learning rate del actor 1e-6 y del crítico 1e-5. La recompensa es heurística: si la similitud de caracteres entre salida y entrada es menor que 0.6 se asigna -1; en caso contrario, se toma min(1, palabras del diccionario correspondidas en la salida / palabras del diccionario correspondidas en la referencia). Se selecciona el checkpoint del paso 90 de PPO, el de mayor F1 de dialecto en validación durante el entrenamiento.

## Capacidades

- Conversión de coreano estándar a dialecto de Jeolla manteniendo el significado.
- Generación de texto conversacional en coreano con estilo dialectal.
- Transformación léxica y morfológica guiada por diccionario (sustituciones de palabras y terminaciones).
- Uso recomendado con decodificación greedy y repetition_penalty 1.0.
- Soporte de plantilla de chat mediante apply_chat_template, con un rol especial tool_list en el prompt de ejemplo.
- No documentado: tool calling, function calling, razonamiento multi-paso, agentes, visión, audio o modo thinking.
- Capacidad multilingüe: no documentada; el modelo declara únicamente coreano.

## Casos de uso

- Investigación en dialectología computacional: generar corpus sintéticos en dialecto de Jeolla a partir de texto estándar para estudiar variación léxica y morfológica, aprovechando el diccionario de correspondencias usado en la recompensa.
- Estilización de contenido narrativo: adaptar diálogos de personajes a registro dialectal de Jeolla en guiones, relatos o videojuegos, con revisión humana dado el F1 limitado (0.337).
- Aumento de datos para ASR y TTS: producir pares estándar-dialecto para entrenar o evaluar sistemas de reconocimiento y síntesis de voz en dialecto coreano.
- Normalización inversa controlada: como punto de partida para experimentos de traducción dialecto-estándar, aunque el modelo está entrenado en la dirección estándar→dialecto.
- Docencia y divulgación lingüística: mostrar de forma interactiva cómo cambian palabras y terminaciones al pasar al dialecto de Jeolla, con ejemplos controlados.
- Baseline para RLHF con recompensas heurísticas: servir de referencia reproducible (SFT + PPO con verl) para quienes investiguen recompensas basadas en reglas y diccionarios en modelos pequeños.
- Prototipado de bajo coste: al ser un modelo de 0.5B, permite iterar en una sola GPU de consumo para experimentos de estilización dialectal.

## Benchmarks y rendimiento

Evaluación sobre 273 frases no vistas en entrenamiento. El F1 de dialecto compara únicamente las palabras modificadas respecto a la entrada con las palabras de referencia en dialecto (micro agregado sobre el corpus). Valores medidos durante el entrenamiento con vLLM en modo greedy y máximo 256 tokens.

| Modelo | Precision dialecto | Recall dialecto | F1 dialecto |
|---|---|---|---|
| SFT (mix4, modelo de partida del RL) | 0.419 | 0.219 | 0.287 |
| Este modelo (SFT + PPO 90 pasos) | 0.383 | 0.300 | 0.337 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 1,1-1,3 GB de pesos más overhead de activaciones y caché KV; cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090); también CPU para inferencia puntual.
- Cabe en GPU de consumo: sí, en la práctica totalidad de modelos actuales con 4 GB o más.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (tag endpoints_compatible), vLLM (usado en la evaluación del autor), llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput: no disponibles de forma oficial; por el tamaño (0.5B) se espera baja latencia en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (HyperCLOVAX-SEED-0.5B-Jeolla-Convert) | 566 M | no disponible | Conversión estándar→dialecto de Jeolla | hyperclovax-seed | Hugging Face (38 descargas) |
| naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B | ~0.5 B | no disponible | Instruct general en coreano | hyperclovax-seed | Hugging Face (modelo base) |
| Otros modelos de dialecto coreano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables específicos de conversión a dialecto de Jeolla en la documentación proporcionada.

## Limitaciones y advertencias

- Al ser un modelo de 0.5B, solo acierta aproximadamente el 30 % de las palabras que deberían cambiar al dialecto (recall 0.300); con frecuencia deja partes en estándar.
- El dialecto de Jeolla varía por zona y hablante; el modelo reproduce la forma de transcripción del dataset de AI Hub, no una norma única.
- Riesgo de alucinación y de deriva semántica: la recompensa penaliza salidas con similitud de caracteres inferior a 0.6, pero puede producir sustituciones incorrectas o pérdida de matices.
- Aumentar repetition_penalty penaliza también los tokens de la entrada y hace que el modelo abandone el texto original; se recomienda 1.0 y decodificación greedy.
- El prompt debe replicarse tal cual (sin mensaje de sistema, con rol tool_list y la instrucción en el mensaje de usuario); otros formatos pueden degradar el resultado.
- Licencia restrictiva: es un modelo derivado de HyperCLOVA X SEED y se rige por la HyperCLOVA X SEED Model License Agreement, incluida la Prohibited Use Policy de la sección 2.3 (prohibición de vigilancia ilegal, recogida de datos biométricos sin consentimiento, acoso, abuso, amenazas y engaño deliberado). Verificar condiciones antes de uso comercial.
- Idiomas y contexto no documentados; no se recomienda su uso fuera del coreano ni para tareas generales.
- Modelo con muy poca adopción (38 descargas, 0 likes) y publicado por un autor individual; no hay garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jun1990/rl_project
- Modelo base: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B
- Licencia HyperCLOVA X SEED: incluida en el repositorio como LICENSE y NOTICE
- Librería verl (PPO usado en el entrenamiento): no disponible en la información proporcionada
- Dataset AI Hub de dialecto coreano (Jeolla): no disponible enlace directo en la información proporcionada
