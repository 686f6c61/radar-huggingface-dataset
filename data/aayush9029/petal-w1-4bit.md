# Aayush9029/petal-w1-4bit

## Resumen

petal-w1-4bit es la compilación en 4 bits para MLX de petal-w1, un ajuste fino completo de Qwen3.5-2B desarrollado por Aayush9029. Su función no es la generación de texto general, sino la limpieza de dictado: convierte una transcripción oral en bruto (con muletillas, repeticiones, arranques en falso y autocorrecciones) en el mensaje breve y claro que el hablante quería escribir. Es el modelo de limpieza local que descarga la aplicación macOS gratuita Petal, y se ejecuta con MLX sobre Apple Silicon.

El modelo resuelve un problema muy concreto de los flujos de voz a texto: el ASR transcribe lo que se dice, pero no lo que se quiere decir. petal-w1 condensa divagaciones a entre un cuarto y la mitad de su longitud, unifica puntos repetidos, aplica correcciones del tipo "el viernes, no, espera, el jueves" y conserva el registro, la jerga y el tono del hablante sin responder nunca al texto dictado. La versión 1.4 supone un cambio de base (de Qwen3.5-0.8B a Qwen3.5-2B) y añade condensación de divagaciones, formato de listas y correos, y preservación explícita del argot.

Con 1.881.825.088 parámetros reales en safetensors y un repositorio de 2,4 GB, es un modelo pequeño pensado para inferencia en dispositivo. Su relevancia actual radica en que demuestra que una tarea de post-procesado muy específica se puede resolver con un ajuste fino pequeño y una latencia de 527 ms medianos por dictado en un M4 Pro, sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con capas de atención lineal; ajuste fino completo del modelo de lenguaje, codificador de visión no utilizado |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); existe compilación de 8 bits en Aayush9029/petal-w1 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantización 4-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer con capas de atención lineal, y aplica un ajuste fino completo únicamente sobre el modelo de lenguaje; el codificador de visión del modelo base queda sin usar. Durante el entrenamiento, las capas de atención lineal emplearon una regla delta con compuerta y procesamiento por bloques (chunked gated delta rule) para acelerar el cómputo.

El conjunto de datos consta de 7.120 pares de entrenamiento y 150 de validación. Aproximadamente 1.100 entradas son dictados y prompts dictados reales del autor; el resto son dictados sintéticos que cubren divagaciones, instrucciones, correos y mensajes, argot, preguntas repetidas y discurso con alta densidad de detalles. Claude Sonnet generó las entradas sintéticas imitando el estilo de las reales, Claude Opus redactó cada referencia con una especificación de 18 reglas y ajustó todas las de 50 palabras o más, y Claude Sonnet verificó cada par en busca de puntos omitidos, añadidos, respuestas y fidelidad de voz; un 3 % de los pares falló y se eliminó. El entrenamiento se realizó en MLX sobre un M4 Pro, con unas 1,6 épocas, tamaño de lote 8, tasa de aprendizaje 1e-5 con decaimiento coseno y pérdida calculada solo sobre la salida limpia. Los pesos publicados son la media de dos checkpoints.

## Capacidades

- Limpieza de dictado: elimina muletillas, repeticiones y arranques en falso, y enuncia cada punto una sola vez.
- Condensación de divagaciones: reduce textos largos a aproximadamente la mitad de su longitud conservando hechos, nombres, números, nombres de archivo y dudas.
- Resolución de autocorrecciones, incluidas las palabras de corrección mal transcritas por el reconocimiento de voz.
- Fusión de puntos reformulados con distintas palabras y resolución de cadenas de correcciones.
- Formato de salida: convierte enumeraciones en viñetas y adapta el texto a formato de correo cuando procede.
- Preservación de la voz del hablante: mantiene primera persona, tono, argot y tacos tal como se dijeron.
- Mantiene preguntas como preguntas y peticiones como peticiones; no responde al texto dictado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; el modo de pensamiento debe desactivarse explícitamente.
- Sin capacidades de visión, audio ni multilingües más allá del inglés.

## Casos de uso

- Dictado en macOS con Petal: es la compilación que descarga la aplicación; el usuario dicta y el modelo devuelve el mensaje limpio en unos 527 ms medianos por dictado real en un M4 Pro.
- Redacción de correos por voz: el modelo detecta la estructura de correo y aplica formato, de modo que un dictado desordenado se convierte en un correo con párrafos y listas sin trabajo manual posterior.
- Notas de reunión habladas: condensa divagaciones a la mitad de su longitud conservando cifras, nombres y decisiones, lo que permite pasar de una transcripción oral larga a un resumen accionable.
- Mensajería rápida en aplicaciones de chat: mantiene el tono y el argot del hablante, por lo que el mensaje resultante suena natural en contextos informales donde un reformulador formal resultaría fuera de lugar.
- Transcripción de instrucciones técnicas: al preservar nombres de archivo, números y detalles, es adecuado para dictar tareas, comandos o especificaciones que luego se pegan en un gestor de incidencias.
- Post-procesado de pipelines ASR existentes: se puede insertar como etapa de limpieza tras cualquier motor de reconocimiento de voz en inglés, enviando la transcripción bruta como mensaje de usuario con el prompt de sistema indicado.
- Preguntas dictadas para asistentes: al no responder nunca al texto, conserva la pregunta intacta para que la conteste otro sistema posterior, lo que lo hace apto como etapa previa a un agente conversacional.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). La evaluación la realizó Claude Sonnet comparando cada salida con su entrada; una salida es correcta cuando no omite ningún punto, no cambia el significado y no responde al texto.

| Conjunto de evaluación | v1.4 8-bit | v1.4 4-bit | v1.2 | Etiquetas de referencia |
|---|---|---|---|---|
| Dictados reales (120) | 45 % | 47 % | 40 % | 84 % |
| Dictados sintéticos (90) | 58 % | 56 % | 61 % | 89 % |
| Puntos repetidos (56) | 77 % | 75 % | 86 % | 98 % |
| Errores de significado por dictado real | 0,54 | 0,56 | 0,73 | 0,12 |
| Longitud en divagaciones (ratio) | 53 % | 55 % | 80 % | 52 % |
| Respuestas en lugar de limpieza | 0 | 0 | 0 | 0 |

La compilación de 4 bits tarda una mediana de 527 ms por dictado real con mlx-lm en un M4 Pro. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 2,4 GB, lo que da una estimación de VRAM/memoria unificada de aproximadamente 2,5-3 GB para la inferencia en 4 bits, incluyendo overhead de contexto y tokenizador.
- Diseñado y entrenado para Apple Silicon; la ejecución de referencia es MLX sobre un M4 Pro.
- Cabe holgadamente en cualquier Mac con memoria unificada de 8 GB o más; no se han publicado requisitos para GPU NVIDIA.
- Despliegue mediante mlx-lm (librería declarada en la model card); no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, y el formato MLX 4-bit no es directamente compatible con ellas sin conversión.
- Latencia medida: 527 ms medianos por dictado real en un M4 Pro con la compilación de 4 bits. No se ha publicado throughput en tokens por segundo.
- Se recomienda decodificación voraz y, para transcripciones de más de unas 600 palabras, dividir en límites de frase y limpiar cada parte por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| petal-w1-4bit | 1.881.825.088 | no disponible | Limpieza de dictado en inglés | Apache 2.0 | Hugging Face, MLX |
| petal-w1 (8-bit) | 1.881.825.088 | no disponible | Limpieza de dictado en inglés | Apache 2.0 | Hugging Face, MLX |
| Qwen3.5-2B (base) | no disponible | no disponible | Generación de texto general | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos de limpieza de dictado en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés; no hay soporte multilingüe.
- En ocasiones omite detalles pequeños al condensar divagaciones largas, sobre todo saludos y frases de contexto.
- Solo corrige errores del reconocimiento de voz cuando la palabra pretendida es inequívoca por el contexto; no conoce nombres propios ni términos de proyecto del usuario.
- Las salidas de referencia las generó otro modelo, por lo que el estilo sigue las decisiones de ese modelo.
- Los resultados de los benchmarks son declarados por el autor y no han sido verificados de forma independiente; además, el juez de la evaluación es también un modelo.
- El prompt de sistema debe usarse exactamente como se indica y el modo de pensamiento debe desactivarse; desviarse de este formato degrada la calidad de la limpieza.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen3.5-2B y conviene revisar sus condiciones adicionales.
- El formato MLX 4-bit limita el despliegue a entornos Apple Silicon con mlx-lm; no hay pesos GGUF ni compatibilidad directa con servidores de inferencia convencionales.
- Riesgo de alucinación bajo por diseño (cero respuestas en lugar de limpieza en la evaluación), pero persiste el riesgo de introducir o reformular detalles al condensar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aayush9029/petal-w1-4bit
- Compilación de 8 bits: https://huggingface.co/Aayush9029/petal-w1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de la aplicación Petal: https://github.com/Aayush9029/petal
