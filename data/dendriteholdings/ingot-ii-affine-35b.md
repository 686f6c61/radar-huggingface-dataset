# dendriteholdings/Ingot-II-Affine-35B

## Resumen

Ingot-II-Affine-35B es un GGUF cuantizado de 35B (55.518.065.792 parámetros en los metadatos del Hub) derivado del modelo base `dendriteholdings/Affine-35B-head`, publicado por dendriteholdings. Se trata de un espejo público de una subida ganadora del subred de Bittensor llamado Ingot, donde los mineros cuantizan un modelo profesor fijo y el validador corona la copia que más se aproxima a él. Los pesos son exactamente los del minero ganador (hotkey `5Ccths3i5S84EKESmXaHaCYxoyrgisaa5UTFkebH1orPueyi`, uid 211), sin reelaboración posterior.

El criterio de selección es la divergencia KL por token de respuesta frente al profesor BF16 (0.06327 frente a 0.06982 del modelo al que batió). Ese dato es el principal activo del modelo: no es un modelo afinado para una tarea, sino una copia comprimida que conserva la distribución del profesor. Su relevancia ahora es metodológica: muestra un esquema de cuantización competitivo verificada contra un profesor y despliegue mediante un fork específico de llama.cpp.

El uso práctico está condicionado por dos factores: no funciona con llama.cpp estándar (requiere el fork de Dendrite en el commit `40e2018`) y la licencia no está declarada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo cuantizado derivado de `dendriteholdings/Affine-35B-head`) |
| Parametros totales | 55.518.065.792 (metadatos del Hub, modelo completo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF único de ~17.8 GB en el repositorio; esquema de cuantización no detallado |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-II-Affine-35B.gguf`) |

## Arquitectura y entrenamiento

No hay información pública sobre la arquitectura interna, el número de tokens de entrenamiento ni la composición del dataset. Lo que sí se documenta es el proceso de obtención: un procedimiento de cuantización de un profesor fijo, con pesos copiados byte a byte de la subida del minero. El repositorio declara la relación `base_model_relation: quantized` respecto a `dendriteholdings/Affine-35B-head`, y el GGUF comparte layout y tokenizador con `dendriteholdings/Ingot-genesis-35B-10GB`.

La métrica de validación es KL(teacher ‖ model) por token de respuesta, calculada frente al profesor BF16 sobre las distribuciones del siguiente token en los tokens de respuesta, ponderando los dominios por su cuota de muestras. El modelo obtuvo 0.06327, inferior a 0.06982 del modelo reinante en la misma evaluación. El script de despliegue documentado usa decodificación especulativa con `--spec-type ngram-mod` y Flash Attention (`-fa on`).

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Tool calling y function calling: no documentado.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Modo de razonamiento o etiquetas think: no documentado.
- Visión: no incluida en los pesos; requiere añadir el tower de visión `Ingot-genesis-35B-Q2-mmproj` (Q8_0 o BF16) como proyector. El autor advierte que se creó para genesis, no para estos pesos, y que Ingot solo evalúa el modelo de texto, por lo que la calidad de imagen no está probada.

## Casos de uso

- Espejo de referencia para evaluación de cuantizaciones: sirve como punto de comparación de KL frente al profesor BF16 al medir otras cuantizaciones del mismo modelo base.
- Investigación sobre compresión de modelos: base para estudiar qué se pierde y qué se conserva al cuantizar 55.5B parámetros a un GGUF de ~17.8 GB con divergencia KL baja.
- Despliegue local en un entorno controlado: con el fork de Dendrite y un servidor `llama-server`, permite ofrecer generación de texto conversacional en hardware propio sin servicios externos.
- Inferencia GPU de un solo nodo: el repositorio documenta `-ngl 99` (todas las capas en GPU) y Flash Attention, pensado para cargar el modelo completo en VRAM.
- Reproducción de la evaluación de Ingot: al seguir el commit `40e2018`, un tercero puede replicar exactamente la configuración con la que se puntuó la subida.
- Experimentos de decodificación especulativa con `ngram-mod`: el modelo está configurado y probado con ese modo, útil para medir la mejora de throughput en n-gramas repetitivos.
- Base de partida para modelos multimodales: emparejándolo con el proyector `mmproj` se pueden hacer pruebas exploratorias de entrada de imagen, asumiendo que la calidad no está validada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica publicada es de fidelidad al profesor:

| Metrica | Valor |
|---|---|
| KL(teacher ‖ this model), eval ganadora | 0.06327 |
| KL(teacher ‖ this model), modelo reinante batido | 0.06982 |

## Requisitos de hardware

- VRAM estimada: ~17.8 GB de pesos en GGUF más overhead de contexto y de Flash Attention; con `-ngl 99` se asume descarga completa en GPU, por lo que el mínimo práctico está en el entorno de 20-24 GB.
- GPU recomendadas: no indicadas por el autor. Por tamaño de pesos, encajan A100/H100/H200 de 80 GB sin problema y, en el límite, tarjetas de 24 GB.
- GPU de consumo: posible en modelos de 24 GB si se ajusta el contexto; no hay confirmación del autor ni cotas de memoria documentadas.
- Despliegue: únicamente a través del fork de Dendrite de llama.cpp (https://github.com/DendriteLabs/llama.cpp) en el commit `40e2018`. llama.cpp estándar no lo ejecuta. No hay soporte documentado de vLLM, Ollama, TGI ni transformers.
- Opciones de visión: `llama-server -m Ingot-II-Affine-35B.gguf --mmproj Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf -ngl 99 -fa on --jinja --spec-type ngram-mod`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-II-Affine-35B | 55.5B (metadatos) | no disponible | KL 0.06327 frente al profesor | no disponible | GGUF, fork de llama.cpp |
| dendriteholdings/Affine-35B-head | no disponible | no disponible | base cuantizada en el Hub | no disponible | repositorio del Hub |
| dendriteholdings/Ingot-genesis-35B-10GB | no disponible | no disponible | no disponible | no disponible | GGUF (~10 GB) |
| dendriteholdings/Ingot-genesis-35B-Q2 | no disponible | no disponible | no disponible | no disponible | GGUF con varios mmproj |

No se dispone de datos para comparar con alternativas de la misma categoría y tamaño fuera del ecosistema dendriteholdings; el único dato objetivo es el KL frente al profesor y el resultado frente al modelo reinante del subred.

## Limitaciones y advertencias

- Requiere un fork concreto de llama.cpp (`40e2018`); llama.cpp estándar no ejecuta este GGUF.
- Licencia no declarada: el uso comercial y la redistribución son jurídicamente inciertos.
- No hay datos de idiomas soportados, sesgos, tasas de alucinación ni benchmarks de tareas.
- La evaluación se limita a fidelidad al profesor; no mide calidad absoluta ni seguridad.
- El proyector de visión se creó para otro modelo y su calidad no está verificada.
- El repositorio tiene 0 descargas y 0 likes y se creó y actualizó el mismo día: no hay validación de terceros fuera del validador de Ingot.
- El modelo es un espejo de la subida de un minero; los créditos y la responsabilidad sobre los datos de entrenamiento del modelo base recaen en el autor original.
- Los parámetros de los metadatos del Hub (55.518.065.792) no coinciden con la denominación "35B" del nombre: conviene verificar el tamaño real antes de planificar hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dendriteholdings/Ingot-II-Affine-35B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-35B-head
- Layout y tokenizador de referencia: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-10GB
- Modelo con proyector de visión: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Proyector Q8_0: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- Proyector BF16: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
