# fermm92/Llama-3.2-1B-Naimer-MLX-8bit

## Resumen

Llama-3.2-1B-Naimer-MLX-8bit es una adaptación especializada de Llama 3.2 1B Base, publicada por el usuario fermm92, destinada a puntuar texto candidato en inglés dentro del teclado Naimer. El modelo no es un asistente conversacional: actúa como un modelo de lenguaje base ajustado mediante LoRA de riesgo mínimo (minimum-risk training) para evaluar lecturas candidatas generadas por un decodificador externo que interpreta pulsaciones de teclado en un esquema que mapea cada columna física a una tecla de la fila central.

El checkpoint distribuido aquí es una cuantización MLX de 8 bits (pesos afines, tamaño de grupo 64, escalas y sesgos en FP16) del modelo fusionado de 16 bits, pensada para ejecutarse en Apple Silicon con el runtime MLXWriter de Naimer. El repositorio ocupa 1,3 GB e incluye el adaptador ya fusionado en los pesos. Se trata de un lanzamiento de investigación independiente y no comercial, con licencia Llama 3.2, y no está entrenado para seguir instrucciones de chat ni para convertir pulsaciones en texto por sí solo.

Su relevancia radica en que documenta una aplicación concreta y medible de ajuste fino de un LLM pequeño (1B) para una tarea de corrección de errores de entrada, con resultados reproducibles en un benchmark propio sobre Apple M2 Pro y una reducción relativa del error de palabra del 22,2 % frente al modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B Base), adaptado con LoRA y fusionado |
| Parametros totales | 1B (según el modelo base Llama 3.2 1B; recuento no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | MLX 8-bit afín, group size 64, escalas y sesgos FP16 |
| Idiomas soportados | inglés (en) |
| Licencia | llama3.2 (uso no comercial en esta release; idoneidad comercial no establecida) |
| Formato de pesos | safetensors (MLX), requiere config.json, tokenizer.json y model.safetensors |

## Arquitectura y entrenamiento

El modelo parte de una copia sin cuantizar de Llama 3.2 1B (snapshot de unsloth/Llama-3.2-1B), un transformer decoder-only de 1B parámetros. Sobre esa base se aplicó un LoRA de riesgo mínimo (minimum-risk training) con backend PyTorch CUDA, entrenado con 28.050 grupos candidatos obtenidos de reproducciones completas de conversaciones. Los diálogos públicos se normalizaron y se convirtieron en flujos sintéticos de pulsaciones que incluían sustituciones adyacentes, omisiones, repeticiones, intercambios y espacios perdidos.

La función de pérdida combina el error esperado de frase y de palabra, un término KL para proteger las entradas limpias correctas y un término pequeño de verosimilitud del objetivo. La selección de época (época 3) se hizo con 272 grupos de validación limpios y ruidosos. No se recogieron pulsaciones reales ni mensajes privados. El checkpoint aquí publicado fusiona el adaptador y aplica cuantización MLX de 8 bits con group size 64.

## Capacidades

- Puntuación de texto candidato en inglés para decodificación de entradas de teclado (scoring de lecturas alternativas).
- Corrección de errores de tecleo simulados: sustituciones adyacentes, omisiones, repeticiones, intercambios y espacios perdidos.
- Evaluación de prefijos en vivo (live prefix scoring) para re-puntuar el texto visible en cada espacio observado.
- Integración con el decodificador de frases de Naimer (beam width configurable, peso de modelo de lenguaje configurable).
- No soporta tool calling, function calling ni agentes multi-paso.
- No está entrenado para seguir instrucciones de chat ni para generar texto libre como asistente.
- Capacidades multilingües: solo inglés.
- Capacidad especial: checkpoint MLX 8-bit listo para Apple Silicon con el runtime Naimer.

## Casos de uso

- Teclado predictivo en Apple Silicon: el modelo puntúa las lecturas candidatas que genera el decodificador de Naimer a partir de flujos de pulsaciones, permitiendo elegir la interpretación más probable en un teclado que mapea columnas físicas a la fila central.
- Corrección de errores de tecleo en tiempo real: con beam width 16 y peso de modelo 0,933, el modelo reduce ediciones de palabra en flujos ruidosos (de 108 a 84 ediciones sobre 5.277 palabras en el benchmark del autor).
- Re-puntuación de prefijos durante la escritura: el modelo evalúa el prefijo visible en cada espacio para mantener la precisión en vivo (98,54 % de precisión de palabra en vivo frente a 98,21 % del base).
- Investigación en minimum-risk training: sirve como caso reproducible de ajuste fino con pérdida compuesta (error esperado + KL + verosimilitud) sobre un LLM de 1B para una tarea de puntuación.
- Evaluación de esquemas de entrada alternativos: el pipeline de conversión de diálogo público a flujos sintéticos de pulsaciones puede reutilizarse para probar otros mapeos de teclado.
- Prototipado de decodificadores de texto para dispositivos de entrada reducidos: útil para experimentar con decodificación basada en modelo de lenguaje en lugar de diccionarios o n-gramas.
- Benchmark local en Mac: el checkpoint está pensado para ejecutarse con el fork del teclado o un runtime Naimer independiente sobre un snapshot local, lo que facilita pruebas de rendimiento en M2 Pro y equipos similares.

## Benchmarks y rendimiento

El autor publica un benchmark en Mac (Naimer v1.0.8, M2 Pro, beam width 16, peso de modelo 0,933, cuantización MLX 8-bit en grupos de 64) sobre 118 conversaciones públicas retenidas y flujos sintéticos de tecleo en fila central con 580 errores simulados en 285 de 495 mensajes.

| Metrica | Llama 3.2 1B Base original | LoRA directo, fusionado y cuantizado |
|---|---:|---:|
| Mensajes exactos con ruido | 414 / 495 | 429 / 495 |
| Ediciones de palabra con ruido / 5.277 palabras | 108 | 84 |
| Precisión de palabra con ruido | 97,95 % | 98,41 % |
| Mensajes exactos limpios | 458 / 495 | 459 / 495 |
| Precisión de palabra en prefijo en vivo | 98,21 % | 98,54 % |
| Palabras previamente correctas convertidas en incorrectas | 24 | 14 |

La reducción relativa del error de palabra fue del 22,2 %. El intervalo bootstrap pareado del 95 % para la mejora en mensajes exactos fue de +0,61 a +5,47 puntos porcentuales. En una simulación con más ruido, el modelo ajustado aumentó las revisiones dañinas de 26 a 29. Estos resultados describen entradas inglesas simuladas, no una prueba con usuarios reales.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,3 GB en disco para el checkpoint MLX 8-bit; la memoria en inferencia será del orden de 1-2 GB, aunque el dato exacto no está disponible en la información proporcionada.
- GPU recomendadas: Apple Silicon (el benchmark se hizo en un M2 Pro); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no hay datos sobre GPUs de consumo NVIDIA para este checkpoint MLX concreto.
- Opciones de despliegue: runtime MLXWriter de Naimer (fork del teclado o runtime independiente apuntando a un snapshot local); no es compatible directamente con Transformers, vLLM, llama.cpp, Ollama ni TGI según la model card.
- Latencia y throughput: no disponibles; el benchmark reporta precisión, no tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Naimer-MLX-8bit | 1B | no disponible | 98,41 % precisión de palabra con ruido; 429/495 mensajes exactos | llama3.2 (no comercial en esta release) | Hugging Face, MLX |
| Llama 3.2 1B Base original | 1B | no disponible | 97,95 % precisión de palabra con ruido; 414/495 mensajes exactos | llama3.2 | Hugging Face |
| Llama-3.2-1B-Naimer (16-bit fusionado) | 1B | no disponible | mismos resultados de entrenamiento; sin cuantizar | llama3.2 | Hugging Face |
| Llama-3.2-1B-Naimer-LoRA | 1B | no disponible | adaptador PEFT sin fusionar | llama3.2 | Hugging Face |

No se dispone de comparativas con otros modelos de puntuación de teclado en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; los datos de entrenamiento provienen de EmpatheticDialogues y Taskmaster-1, con posibles sesgos de dominio conversacional.
- Riesgo de alucinación: el modelo puntúa candidatos, pero puede producir sugerencias incorrectas y reescrituras inesperadas; en simulación con más ruido las revisiones dañinas pasaron de 26 a 29.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada en la información disponible.
- Restricciones de licencia: licencia Llama 3.2; la release está destinada a investigación no comercial y la idoneidad comercial no se ha establecido. Los datos de entrenamiento incluyen EmpatheticDialogues (CC BY-NC 4.0) y Taskmaster-1 (CC BY 4.0).
- Caveats para producción: no está entrenado para seguir instrucciones de chat ni para convertir pulsaciones en texto por sí solo; requiere el decodificador de Naimer. Es un checkpoint MLX específico y no funciona con Transformers sin usar la versión sin cuantizar. Los resultados provienen de entradas inglesas simuladas, no de una prueba con usuarios reales, y pueden variar según runtime, dispositivo, contexto, faltas de ortografía y vocabulario personal.
- Proyecto independiente: no implica respaldo de los proyectos upstream.

## Enlaces

- Hugging Face: https://huggingface.co/fermm92/Llama-3.2-1B-Naimer-MLX-8bit
- Modelo base fusionado 16-bit: https://huggingface.co/fermm92/Llama-3.2-1B-Naimer
- Adaptador PEFT LoRA: https://huggingface.co/fermm92/Llama-3.2-1B-Naimer-LoRA
- Checksums: https://huggingface.co/fermm92/Llama-3.2-1B-Naimer-MLX-8bit/blob/main/SHA256SUMS
- Repositorio Naimer Keyboard: https://github.com/jackn11/naimer-keyboard
- Fork del teclado: https://github.com/fermumen/naimer-keyboard
- Licencia Naimer: https://github.com/jackn11/naimer-keyboard/blob/main/LICENSE
- Snapshot de Llama 3.2 1B: https://huggingface.co/unsloth/Llama-3.2-1B/tree/9535bd9b1d1dea6acafbdc4813b728796aeb28da
- Llama 3.2 1B: https://huggingface.co/meta-llama/Llama-3.2-1B
- EmpatheticDialogues: https://github.com/facebookresearch/EmpatheticDialogues
- Taskmaster-1: https://github.com/google-research-datasets/Taskmaster/tree/master/TM-1-2019
- Licencia Llama 3.2: https://huggingface.co/fermm92/Llama-3.2-1B-Naimer-MLX-8bit/blob/main/LICENSE
- Aviso: https://huggingface.co/fermm92/Llama-3.2-1B-Naimer-MLX-8bit/blob/main/Notice
- Política de uso aceptable: https://huggingface.co/fermm92/Llama-3.2-1B-Naimer-MLX-8bit/blob/main/USE_POLICY.md
