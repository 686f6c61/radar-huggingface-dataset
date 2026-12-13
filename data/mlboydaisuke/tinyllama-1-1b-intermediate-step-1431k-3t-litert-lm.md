# mlboydaisuke/TinyLlama-1.1B-intermediate-step-1431k-3T-LiteRT-LM

## Resumen

TinyLlama-1.1B-intermediate-step-1431k-3T-LiteRT-LM es una conversión del modelo base TinyLlama-1.1B-intermediate-step-1431k-3T al formato `.litertlm` de LiteRT-LM, la pila de inferencia de Google para ejecutar modelos de lenguaje en dispositivos (móviles, edge). Lo publica el usuario mlboydaisuke y no introduce ningún ajuste fino adicional: se trata de una cuantización int4 del checkpoint original de TinyLlama, empaquetada para su despliegue en Android mediante la librería `litert-lm`.

El modelo hereda la arquitectura y el entrenamiento de TinyLlama: un transformer decoder-only de 1,1 mil millones de parámetros entrenado sobre aproximadamente 3 billones de tokens. Al ser un modelo base sin plantilla de chat, su función es la continuación de texto, no el seguimiento de instrucciones ni el diálogo multi-turno. Su relevancia es práctica: demuestra cómo llevar un LLM de 1B a un teléfono de gama media (Pixel 8a) con un único fichero de 651 MB y velocidades de decodificación de unas 23 tok/s en CPU.

La ficha describe tanto el modelo subyacente (TinyLlama) como el artefacto concreto publicado (la conversión LiteRT-LM), indicando qué datos provienen de la model card del autor y cuáles no están disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de TinyLlama) |
| Parámetros totales | 1,1 mil millones (1.1B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (TinyLlama original: 2048 tokens) |
| Tipos de cuantización | int4 (receta `int4` de hf-to-litertlm); el artefacto publicado es int4 |
| Idiomas soportados | no disponible (el modelo base es predominantemente inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (651.138.512 bytes, sha256 `5001cdeef814326bb9cccd604e2c8d047304c5921569db8b4556ea7807576645`) |

## Arquitectura y entrenamiento

El artefacto publicado no entrena nada nuevo: es una conversión del checkpoint TinyLlama/TinyLlama-1.1B-intermediate-step-1431k-3T (revisión `59f6f375b26b`) al formato LiteRT-LM mediante la herramienta `hf-to-litertlm` con la receta `int4`. TinyLlama es un transformer decoder-only de 1,1B parámetros entrenado sobre unos 3 billones de tokens (de ahí el sufijo `3T` en el nombre), con un proceso de preentrenamiento en tres etapas que da lugar al checkpoint intermedio `step-1431k`. No consta en la información disponible que se haya aplicado RLHF, DPO ni ajuste instructivo, y la propia model card lo confirma: es un modelo base sin plantilla de chat.

La innovación técnica relevante está en el empaquetado, no en el modelo: LiteRT-LM permite ejecutar el transformer cuantizado a int4 en CPU y GPU de Android con un único fichero. El autor documenta dos comprobaciones de fidelidad: en Linux CPU, 7 de 8 continuaciones de texto coinciden con las del modelo original en los primeros tokens (se exigían 6); en Pixel 8a CPU, 8 de 8. En GPU el fichero carga y produce la misma continuación que el modelo original para el prompt de prueba, aunque solo se puntuaron las continuaciones en CPU.

## Capacidades

- Generación y continuación de texto en inglés (modelo base, sin ajuste instructivo).
- Razonamiento y conocimiento general limitados por el tamaño de 1,1B parámetros y el entrenamiento de TinyLlama.
- Capacidad de código y matemáticas básicas, sin datos de benchmark disponibles para este artefacto.
- Sin soporte de tool calling ni function calling (no es un modelo instructivo).
- Sin soporte de agentes ni razonamiento multi-paso estructurado.
- Sin capacidades multimodales (ni visión ni audio).
- Sin modo de razonamiento explícito ni etiquetas think.
- Multilingüismo no documentado; el modelo base está dominado por el inglés.
- Ejecución en dispositivo (Android) vía LiteRT-LM, en CPU y GPU.

## Casos de uso

- Autocompletado de texto en aplicaciones Android: el modelo continúa la entrada del usuario en local, sin conexión, con un fichero de 651 MB y ~23 tok/s de decodificación en un Pixel 8a.
- Prototipado de inferencia en el dispositivo: sirve como referencia para validar que un pipeline LiteRT-LM funciona antes de escalar a modelos mayores o a otros backends.
- Generación de texto offline en entornos sin red: al ejecutarse íntegramente en el teléfono, es adecuado para escenarios de privacidad estricta donde el texto no debe salir del dispositivo.
- Pruebas de fidelidad de cuantización: el autor lo usa como caso de verificación comparando las continuaciones con el modelo original, útil para quien evalúe pipelines de conversión.
- Educación y demos de LLM en edge: permite mostrar el funcionamiento de un transformer de 1B en hardware móvil con comandos `adb` reproducibles.
- Base para ajuste fino posterior: al ser Apache-2.0 y derivar de TinyLlama, puede servir como punto de partida para fine-tuning orientado a una tarea concreta antes de reconvertir a LiteRT-LM.
- Generación de texto corto en asistentes locales: con `max_output_tokens` bajo y muestreo determinista (`top_k=1`), encaja en sugerencias de frases o completado de formularios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento documentados son de velocidad y fidelidad en el dispositivo de prueba:

| Métrica | Resultado |
|---|---|
| Fidelidad en Linux CPU (8 continuaciones) | 7/8 correctas (mínimo exigido: 6) |
| Fidelidad en Pixel 8a CPU (8 continuaciones) | 8/8 correctas (mínimo exigido: 6) |
| Prefill en Pixel 8a CPU | 42,75 tok/s (174 tokens) |
| Decodificación en Pixel 8a CPU | 23,21 tok/s (256 tokens) |
| Carga en GPU (Pixel 8a) | correcta; misma continuación que el modelo original |
| Velocidad en GPU | no disponible (el autor indica que sigue ajustándola) |

## Requisitos de hardware

- Tamaño del fichero: 651.138.512 bytes (~651 MB) en int4; el repo ocupa 0,7 GB.
- VRAM/RAM estimada para inferencia: en torno a 0,7-1 GB, coherente con el tamaño del fichero y los buffers de LiteRT-LM (estimación, no dato publicado).
- GPU recomendadas: no aplica para servidor; el artefacto está pensado para GPU integrada de móvil (backend `gpu` de LiteRT-LM). No se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño, aunque el formato `.litertlm` está orientado a Android y no a escritorio con CUDA.
- Opciones de despliegue: LiteRT-LM v0.19.0 (binario `litert_lm_advanced_main` para arm64 Android) mediante `adb push` y ejecución en el dispositivo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este artefacto.
- Latencia y throughput: prefill 42,75 tok/s y decode 23,21 tok/s en Pixel 8a CPU con 1 hilo (`--num_cpu_threads=1`), sampler `top_k=1` y semilla 0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyLlama-1.1B-intermediate-step-1431k-3T-LiteRT-LM (este) | 1,1B | no disponible | `.litertlm`, LiteRT-LM en Android | Apache-2.0 | Hugging Face (0 descargas) |
| TinyLlama/TinyLlama-1.1B-intermediate-step-1431k-3T | 1,1B | 2048 tokens (modelo original) | safetensors, PyTorch | Apache-2.0 | Hugging Face (modelo base de referencia) |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 1,1B | 2048 tokens | safetensors, PyTorch | Apache-2.0 | Hugging Face (variante instructiva) |

La comparación con alternativas de otros autores (por ejemplo, modelos de 1B orientados a edge de otras familias) no está disponible en la información proporcionada. La diferencia principal frente al checkpoint original es el formato y la cuantización int4, no la arquitectura ni el entrenamiento.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no sigue instrucciones ni mantiene diálogo; solo continúa texto. Usarlo como asistente conversacional producirá resultados deficientes.
- Riesgo de alucinación alto, propio de un modelo de 1,1B parámetros entrenado sobre 3 billones de tokens sin ajuste instructivo.
- Sesgos conocidos: no documentados en la información disponible; hereda los del dataset de TinyLlama (predominantemente web en inglés).
- Limitaciones de idioma: no se declaran idiomas soportados; el modelo base está dominado por el inglés y su rendimiento en castellano no está verificado.
- Limitaciones de contexto: la longitud de contexto no está confirmada para este artefacto; el modelo original soporta 2048 tokens.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el artefacto convertido; conviene verificar la fidelidad de la cuantización int4 en el caso de uso concreto.
- Solo se ha probado en un Pixel 8a (CPU) con LiteRT-LM v0.19.0; el rendimiento en otros dispositivos Android no está documentado.
- El soporte en GPU está verificado solo cualitativamente (misma continuación), sin métricas de velocidad publicadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación por parte de la comunidad.
- El formato `.litertlm` no es directamente utilizable con las pilas de inferencia habituales (vLLM, llama.cpp, TGI); requiere LiteRT-LM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/TinyLlama-1.1B-intermediate-step-1431k-3T-LiteRT-LM
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-intermediate-step-1431k-3T
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- LiteRT-LM (pila de inferencia de Google): no disponible en la información proporcionada
