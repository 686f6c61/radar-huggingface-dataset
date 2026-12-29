# dendriteholdings/Ingot-I-Affine-35B

## Resumen

Ingot-I-Affine-35B es un espejo público de un modelo ganador en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo docente fijo y el validador premia la copia que permanece más próxima a él. Lo publica la cuenta dendriteholdings, si bien los pesos son la subida literal del minero con hotkey `5HVgGZ5BeuhJVruoMxRbirDDWjBgTtD2UESonT5J94rKy9qQ` (uid 217), coronada a partir de la submission `43a24508-b9e0-487d-a000-a6ab84ddcfcf`.

El modelo es una cuantización en formato GGUF del modelo base `dendriteholdings/Affine-35B-head`, con 55.518.065.792 parámetros según los metadatos del Hub y un tamaño de repositorio de 17,8 GB. Su relevancia radica en que documenta un resultado medible de fidelidad frente al docente: un KL(teacher ‖ model) de 0,06718 por token de respuesta, frente al 0,20648 del modelo rey al que desplazó en la misma evaluación.

No se trata de un modelo entrenado con corpus nuevos ni de una versión afinada para tareas concretas: es un ejercicio de compresión. Requiere el fork de Dendrite de llama.cpp en el commit `40e2018` y no funciona con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: dendriteholdings/Affine-35B-head; pesos en GGUF) |
| Parametros totales | 55.518.065.792 (metadatos del Hub; el nombre comercial indica 35B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (empaquetado como GGUF; el esquema de cuantizacion del archivo no se detalla) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-I-Affine-35B.gguf`), con el layout y el tokenizador de `dendriteholdings/Ingot-genesis-35B-10GB` |
| Tamano del repositorio | 17,8 GB |
| Libreria | llama.cpp (fork de Dendrite, commit `40e2018`) |
| Pipeline | text-generation (conversacional) |
| Descargas / likes | 0 / 0 |
| Creado / actualizado | 2026-12-29 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `Affine-35B-head`: no se indica si es un transformer denso, un MoE o una arquitectura híbrida, ni datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo único documentado es el proceso de cuantización: un minero de Bittensor produjo una copia comprimida del docente y el validador de Ingot la coronó como la más fiel.

La métrica de selección es la divergencia KL por token de respuesta entre las distribuciones del docente en BF16 y las del modelo, calculada sobre los tokens de respuesta de cada dominio y ponderando los dominios por su peso en la muestra. El modelo ganador obtuvo 0,06718 frente a 0,20648 del rey anterior. El GGUF conserva el layout y el tokenizador de `Ingot-genesis-35B-10GB`, pero los pesos son los del minero, byte a byte. La decodificación con décodificación especulativa se activa con `--spec-type ngram-mod` en el servidor de llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`) para servir el modelo detrás de una API.
- Ejecución con llama-server y plantillas Jinja (`--jinja`).
- Soporte de atención Flash (`-fa on`) y descarga completa a GPU (`-ngl 99`).
- Capacidad de imagen condicional: añadiendo el proyector multimodal de `Ingot-genesis-35B-Q2` (`mmproj-Q8_0` o `mmproj-BF16`), aunque el autor advierte que se creó para genesis y que la calidad de imagen no está probada.
- Tool calling, agentes, razonamiento explícito tipo think, matemáticas o código: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre cuantización de LLM: evaluar cómo de cerca queda un GGUF comprimido del docente midiendo KL por token de respuesta con el mismo protocolo del validador de Ingot (0,06718 en la eval ganadora).
- Reproducción de evaluaciones de Bittensor subnet Ingot: el modelo y el commit `40e2018` permiten replicar exactamente la configuración con la que se puntuó la submission.
- Servir un modelo de 55,5 mil millones de parámetros en 17,8 GB de disco en un único nodo con llama-server, usando descarga a GPU y Flash Attention para reducir el footprint.
- Despliegue conversacional compatible con API: gracias a la etiqueta `endpoints_compatible` y al servidor llama.cpp, puede exponerse en un endpoint HTTP para prototipos de chat.
- Estudio de trayectorias de cuantización: comparar los pesos del minero con el docente BF16 de referencia para analizar qué capas pierden más fidelidad.
- Pruebas de pipeline multimodal experimental: añadir el proyector `mmproj-Q8_0.gguf` y comprobar empíricamente si la inferencia de imagen sobre estos pesos es utilizable, dado que no está validada.
- Auditoría de ecosistema: verificar la compatibilidad del fork de Dendrite de llama.cpp frente a versiones estándar, ya que el modelo no funciona en llama.cpp oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de evaluación es la fidelidad frente al docente:

| Modelo | KL(teacher ‖ model) por token de respuesta |
|---|---|
| Ingot-I-Affine-35B (eval ganadora) | 0,06718 |
| Modelo rey al que desplazó (misma eval) | 0,20648 |

La métrica se calcula con el docente en BF16 leyendo la misma respuesta, sobre los tokens de respuesta de cada dominio y ponderando los dominios por su proporción en la muestra. Menor es más cercano.

## Requisitos de hardware

- El repositorio ocupa 17,8 GB en GGUF; ese es el requisito de disco y, como referencia, el tamaño en memoria de los pesos.
- Tarjetas GPU: no disponible. No se publican recomendaciones concretas; la configuración de ejemplo usa `-ngl 99`, es decir, descarga de todas las capas a GPU.
- Cabida en GPU de consumo: el modelo no se ha documentado para RTX 4090 u otras consumer, pero un archivo de 17,8 GB exige al menos ese espacio de VRAM para descarga completa; no disponible un dato confirmado.
- Despliegue: llama.cpp con el fork de Dendrite en el commit `40e2018879d328e41cb0695ecaa862755172612c`, compilado con `-DGGML_CUDA=ON`. No es compatible con llama.cpp estándar. No hay información de soporte en vLLM, TGI u Ollama.
- Línea de comandos de referencia: `build/bin/llama-server -m Ingot-I-Affine-35B.gguf -ngl 99 -fa on --jinja --spec-type ngram-mod`.
- Latencia y throughput: no disponibles.
- Para multimodal, añadir `--mmproj Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf` descargado desde `dendriteholdings/Ingot-genesis-35B-Q2` en la revisión `a07ee8476d10a82f390a2714537cb53fa9f01c37`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-I-Affine-35B | 55.518.065.792 (metadatos Hub) | no disponible | KL 0,06718 frente al docente | no disponible | GGUF; fork de Dendrite de llama.cpp |
| dendriteholdings/Affine-35B-head (modelo base) | no disponible | no disponible | punto de referencia BF16 | no disponible | Hugging Face |
| dendriteholdings/Ingot-genesis-35B-10GB | no disponible (archivo de ~10 GB) | no disponible | no disponible | no disponible | GGUF; misma familia y tokenizador |
| dendriteholdings/Ingot-genesis-35B-Q2 | no disponible | no disponible | no disponible | no disponible | GGUF con proyector multimodal |

El resto de los modelos de la familia Ingot comparten tokenizador y formato con este, pero no hay datos publicados de KL ni de benchmarks que permitan compararlos entre sí. Para modelos externos de tamaño similar no hay información disponible en esta ficha.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor del modelo base y al minero original.
- Idiomas soportados no disponibles; no hay garantía de cobertura multilingüe.
- Longitud de contexto no disponible; no se puede planificar streaming o documentos largos sin medir antes.
- El modelo no funciona con llama.cpp estándar; requiere el fork de Dendrite en el commit `40e2018`, lo que limita la portabilidad y el mantenimiento.
- La capacidad de imagen solo se activa añadiendo un proyector creado para genesis, no para estos pesos, y no está evaluada por el autor: el riesgo de salida incoherente es alto.
- Al ser una cuantización, la fidelidad al docente es imperfecta (KL 0,06718 por token) y los errores pueden acumularse en generaciones largas.
- Riesgo de alucinación no cuantificado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes y se creó el 2026-12-29: es un artefacto reciente sin validación comunitaria.
- Los 55.518.065.792 parámetros que declaran los metadatos del Hub no coinciden con el nombre comercial de 35B; conviene verificar el conteo real antes de dimensionar el despliegue.
- Trasladar el modelo a otro runtime o a otra build de llama.cpp puede romper la compatibilidad del layout GGUF de la familia genesis.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-I-Affine-35B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-35B-head
- Modelo de referencia de layout y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-10GB
- Proyector multimodal (genesis Q2): https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyector `mmproj-Q8_0`: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- Proyector `mmproj-BF16`: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
