# adventists-ai/Sophon-Realtime-v2.2-29B-Preview

## Resumen

Sophon-Realtime-v2.2-29B-Preview es un adaptador de hablante (LoRA de rango 16, 169 MB) publicado por adventists-ai como vista previa de la próxima versión de su familia de modelos de voz full-duplex Sophon-Realtime. No es un modelo completo: se aplica sobre los pesos de Sophon-Realtime-v2-29B, que no se redistribuyen en este repositorio, y requiere el paquete base de v2 para ejecutarse.

El problema que aborda es la coordinación entre el componente de razonamiento ("thinker") y el de síntesis de habla ("speaker") en conversación en tiempo real. En v2 esa coordinación se resolvía con reglas escritas a mano (retener frases con resultados hasta terminar el pensamiento, insertar coletillas fijas, esperar 0,5 s antes del primer sonido). En esta vista previa el hablante aprende a hacerlo por sí mismo mediante LoRA, de modo que todas esas reglas quedan desactivadas.

Es relevante ahora porque reduce la latencia del primer sonido (de 0,76 s a 0,44 s en peticiones de chat) y las repeticiones (frases repetidas del 13,5% al 8,2%, coletillas repetidas del 19,0% al 2,5%) manteniendo la misma puntuación en Big Bench Audio (96,6). Es una vista previa no usada aún por usuarios reales, con problemas conocidos documentados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre el modelo de lenguaje de Sophon-Realtime-v2-29B (speech-to-speech full-duplex); arquitectura del modelo base no detallada |
| Parametros totales | Modelo base de 29B (aproximado por nombre); adaptador de 169 MB |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Paquete de 4 bits mencionado como no probado con esta vista previa; cuantizaciones concretas no disponibles |
| Idiomas soportados | Inglés (en) y chino (zh); pruebas parciales con otros 14 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (LoRA); ONNX en los tags del repositorio |

## Arquitectura y entrenamiento

El modelo base Sophon-Realtime-v2-29B separa razonamiento y habla en dos componentes ("thinker" y "speaker") dentro de un motor de voz full-duplex con modelo de habla. Esta vista previa añade un LoRA de rango 16 solo sobre el modelo de lenguaje, aplicado únicamente a las peticiones del hablante; el turn-taking y el thinker siguen usando los pesos base sin modificar.

El adaptador se entrenó con respuestas del hablante a su propio thinker en tiempos reales de ejecución, seleccionadas por un modelo maestro bajo cuatro criterios: no enunciar un resultado antes de que el pensamiento haya llegado, no decir dos veces la misma frase, respuestas cortas y en el idioma del usuario. La receta se ejecutó cuatro veces (dos variantes de datos, dos semillas), con puntuaciones de 94,75 a 98,75 en 400 preguntas de Big Bench Audio (media 96,8), frente a 96,75 del hablante v2 con reglas en las mismas 400 preguntas; el adaptador publicado es el medido además sobre las 1000 preguntas.

## Capacidades

- Generación de respuestas habladas en tiempo real con diálogo full-duplex (el usuario puede interrumpir y el modelo escucha sonidos del interlocutor).
- Coordinación aprendida entre razonamiento y habla sin reglas manuales: no enuncia resultados antes de terminar el pensamiento, evita frases repetidas y utiliza coletillas de espera solo una vez.
- Llamada a herramientas (tool calling): 82 de 85 aciertos en la elección de herramienta en las pruebas del autor.
- Razónamiento multi-paso (componente thinker del modelo base).
- Multilingüe limitado a inglés y chino; mezcla ocasional de inglés en otros idiomas.
- Ajuste de identidad y persona: 99,0% en preguntas de identidad sin persona (199) y 89,2% con persona (279).
- Capacidad de cambiar de hablante mediante adaptador sin retocar los pesos base.

## Casos de uso

- Atención al cliente telefónica en tiempo real: la reducción del primer sonido a 0,44 s (chat) y 0,74 s (petición de herramienta) mejora la sensación de naturalidad en esperas. Requiere el paquete base v2.
- Demostraciones de bajo coste: 169 MB de LoRA aplicados con `apply_preview.py` sobre v2, con copia de seguridad automática en `.before_preview/` para volver atrás; útil para comparar variantes de hablante en el mismo runtime.
- Investigación sobre full-duplex: el adaptador permite medir el efecto de quitar las reglas manuales de retención y espera (Big Bench Audio, Full-Duplex-Bench v1.0) con el mismo motor y thinker.
- Asistentes con herramientas: soporta declarar herramientas y elegir la correcta en 82 de 85 peticiones, adecuado para asistentes que consultan APIs antes de responder.
- Evaluación de identidad y persona: el mayor acierto en preguntas de identidad (99,0% sin persona) lo hace apto para estudiar mitigación de anomalías de personaje antes de producción.
- Procesamiento de audio a audio vía OpenNMT/ONNX: el repo incluye artefactos ONNX además de safetensors; el pipeline declarado es audio-to-audio.
- Pruebas de diálogo multilingüe inglés-chino: aunque no es su punto fuerte, puede usarse para medir deriva de idioma (72 de 112 respuestas íntegramente en el idioma del usuario frente a 20 de 112 en v2).

## Benchmarks y rendimiento

Resultados con el mismo motor, thinker y modelo de habla, con sonidos del interlocutor activos. Izquierda: hablante v2 con reglas. Derecha: vista previa v2.2 sin reglas y sin espera de 0,5 s.

| Metrica | v2 speaker, reglas on | v2.2 Preview, reglas off |
|---|---|---|
| Big Bench Audio, 1000 preguntas, respuesta hablada (juez GPT-4.1) | 96,6 | 96,6 |
| Respuestas con una frase oída dos veces | 13,5% | 8,2% |
| Respuestas con la misma coletilla oída dos veces | 19,0% | 2,5% |
| Full-Duplex-Bench v1.0, media de cuatro tareas | 88,0 | 85,9 |
| Repetición de 80 sesiones reales, puntuación (dos ejecuciones) | 63,6 / 63,5 | 62,4 / 61,7 |
| Con herramientas: primer sonido, mediana (chat / petición de herramienta) | 0,76 / 0,88 s | 0,44 / 0,74 s |
| Con herramientas: se llama a la herramienta correcta | 82 de 85 | 82 de 85 |
| Preguntas de identidad sin persona (199) | 87,4% | 99,0% |
| Preguntas de identidad con persona (279) | 86,4% | 89,2% |

La receta se entrenó cuatro veces (dos variantes de datos, dos semillas): 94,75 a 98,75 en 400 preguntas de Big Bench Audio, media 96,8, frente a 96,75 del hablante v2 en las mismas 400. El adaptador publicado es el que también se midió en las 1000.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El modelo base tiene 29B parámetros; el adaptador añade 169 MB.
- GPU recomendadas: no disponible. El paquete se arranca con `serve.sh --gpu 0 --port 8000`, sin especificar GPU mínima.
- Soporte en GPU de consumo: no disponible.
- Despliegue: el paquete base v2 incluye `serve.sh`; el adaptador se aplica con `python3 apply_preview.py Sophon-Realtime-v2-29B`. Otros motores (vLLM, llama.cpp, Ollama, TGI) no aparecen en la información.
- Latencia: primer sonido con herramientas, mediana de 0,44 s (chat) y 0,74 s (petición de herramienta) en la vista previa. Throughput no disponible.
- Paquete cuantizado a 4 bits: no probado con esta vista previa.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos externos en la información disponible. La única comparación es con el propio Sophon-Realtime-v2-29B (hablante v2 con reglas): misma puntuación en Big Bench Audio (96,6), menor repetición, menor latencia del primer sonido (-0,32 s en chat, -0,14 s en petición de herramienta), pero peor Full-Duplex-Bench v1.0 (85,9 frente a 88,0) y peor repetición de sesiones reales (62,4/61,7 frente a 63,6/63,5).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sophon-Realtime-v2.2-29B-Preview | 29B (base) + LoRA 169 MB | No disponible | Apache-2.0 | Adaptador en HF; requiere v2 |
| Sophon-Realtime-v2-29B | 29B | No disponible | Apache-2.0 | Publicado en HF (versión estable) |

## Limitaciones y advertencias

- Es una vista previa: ha pasado pruebas offline y no ha sido usada por usuarios reales. La versión estable recomendada sigue siendo v2 29B.
- No es un modelo completo: los pesos de v2 no están en este repositorio; hay que descargar el paquete base y aplicar el adaptador.
- Se repite más tras una interrupción: 66 frases repetidas en la repetición de 80 sesiones reales, frente a 48 con el hablante v2 con reglas.
- Empieza demasiado pronto en pausas internas de frase: 75 en Full-Duplex-Bench (sintético) frente a 85 con la espera de 0,5 s.
- Con una persona definida, a veces responde en personaje a "¿eres una persona real o una IA?" (6 de 20 en chino, 0 de 20 en inglés).
- Idiomas distintos de inglés y chino: las respuestas de razonamiento suelen terminar con "So the answer is ..." en inglés y pueden mezclar palabras en inglés (72 de 112 respuestas íntegramente en el idioma del usuario frente a 20 de 112 en v2); el razonamiento largo en chino se entrenó con menos datos que en inglés.
- Con herramientas, mantener los ajustes del paquete (`TOOL_FIRST=1`, `TOOL_QUICK=1`): sin ellos el hablante puede inventar un resultado antes de que la herramienta responda.
- No medido todavía: VoiceBench y audio telefónico (8 kHz).
- No probado con el paquete cuantizado a 4 bits.
- Licencia Apache-2.0: uso comercial permitido, sin restricciones adicionales declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-v2.2-29B-Preview
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B
- Script de aplicación: `v22-preview/apply_preview.py` (incluido en el repositorio)
