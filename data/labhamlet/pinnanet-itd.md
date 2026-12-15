# labhamlet/PinnaNet-ITD

## Resumen

PinnaNet-ITD es un modelo de representación de audio auto-supervisado para audio binaural (dos canales), desarrollado por labhamlet. Se trata de una variante de la familia PinnaNet que parte de PinnaNet-ILD (GRAM-T-Binaural) y añade la diferencia de tiempo interaural (ITD) como tercer canal de entrada, junto con los espectrogramas log-mel de oído izquierdo y derecho. El canal ITD se enmascara y se reconstruye de forma conjunta con los espectrogramas durante el pre-entrenamiento, lo que según el autor reduce el error de localización sonora.

El modelo emplea una arquitectura de auto-codificador enmascarado con un encoder ViT-Base de 12 capas (768 dimensiones, 12 cabezas) y un decoder de 8 bloques de atención multi-ventana (512 dimensiones) usado solo en pre-entrenamiento. Cuenta con aproximadamente 111,5 millones de parámetros y procesa audio a 32 kHz con 128 filtros mel entre 50 y 16.000 Hz. Su relevancia radica en ser una representación específica para escenas sonoras binaurales naturalistas, un nicho poco cubierto por los modelos de audio generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-Base (encoder de 12 capas, 768 dim, 12 cabezas) con decoder MW-MAE de 8 bloques (512 dim) solo en pre-entrenamiento |
| Parametros totales | 111.529.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa audio en fragmentos no solapados de 2 segundos (25 pasos temporales por fragmento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

PinnaNet-ITD es un auto-codificador enmascarado (masked auto-encoder) multi-canal. La entrada consta de tres canales: espectrograma log-mel del oído izquierdo, espectrograma log-mel del oído derecho y la ITD por banda mel y trama temporal en segundos. Los espectrogramas usan 128 filtros mel entre 50 y 16.000 Hz, ventana de 1.024 muestras y salto de 320 muestras (10 ms) a 32 kHz. La ITD se calcula a partir de la diferencia de fase interaural (IPD), proyectando cos(IPD) y sin(IPD) por el banco de filtros mel y dividiendo el ángulo por 2πf; los valores se recortan a ±1 ms y se estandarizan dentro del modelo con media de 1,7 µs y desviación de 236,6 µs. Las tres señales se dividen en parches de 16 bandas mel por 8 tramas.

El encoder es un ViT-Base de 12 capas (768 dimensiones, 12 cabezas) y el decoder, empleado solo durante el pre-entrenamiento, consta de 8 bloques de atención multi-ventana de 512 dimensiones, siguiendo el esquema MW-MAE. El entrenamiento utilizó el pipeline naturalista de GRAM-T-Binaural: clips del conjunto de entrenamiento desbalanceado de AudioSet convolucionados con respuestas de impulso de sala binaurales y mezclados con ruido de fondo convolucionado con sus propias respuestas de sala. No se usaron clips limpios sin procesar. El canal ITD se enmascara y reconstruye junto con los espectrogramas. No se dispone de información sobre número total de tokens de entrenamiento, uso de RLHF/DPO ni innovaciones adicionales como decodificación especulativa.

## Capacidades

- Extracción de características de audio binaural a 32 kHz (oído izquierdo primero); acepta audio mono tratándolo como la misma señal en ambos oídos.
- Generación de embeddings con tres estrategias: "raw" (fragmentos de 2 s concatenados en tiempo, salida de forma batch × pasos temporales × 6144, 25 pasos por cada 2 s), "mean" (media sobre parches por fragmento, batch × fragmentos × 768) y "cls" (token CLS por fragmento, batch × fragmentos × 768). El autor recomienda "raw".
- Normalización de sonoridad opcional a −14 dBFS RMS mediante `loudness_normalise=True`.
- Base para tareas downstream de localización sonora, clasificación de sonido ambiental y tareas de habla, entrenando un clasificador o regresor pequeño sobre las características congeladas.
- No es un modelo generativo: no produce texto, código ni respuestas; su función es la extracción de características.
- No se documenta soporte de tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Localización sonora en escenas reales: el modelo incorpora explícitamente la ITD como canal, lo que permite entrenar un regresor sobre las características congeladas para estimar la dirección de llegada de fuentes sonoras en grabaciones binaurales.
- Clasificación de sonido ambiental binaural: las características "raw" o "mean" sirven como entrada a un clasificador ligero para etiquetar eventos acústicos en grabaciones de dos canales, aprovechando el entrenamiento sobre AudioSet convolucionado con respuestas de sala.
- Análisis de escenas acústicas en investigación: uso como extractor congelado para estudiar representaciones de audio espacial y comparar variantes de la familia (ILD, ITD, IPD) en experimentos controlados.
- Procesamiento de audio para realidad aumentada o auriculares: extracción de características espaciales en fragmentos de 2 segundos para alimentar modelos de mejora de audio o selección de fuente.
- Tareas de habla en entornos reverberantes: las características pueden alimentar clasificadores de actividad vocal o de calidad de habla en grabaciones binaurales con ruido de fondo, dado que el entrenamiento incluyó ruido convolucionado con respuestas de sala.
- Pipeline de preprocesado en sistemas de audición robótica: uso del extractor para convertir audio binaural en embeddings temporales (25 pasos por cada 2 s) que alimentan módulos de percepción espacial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la información disponible. La model card menciona que la inclusión del canal ITD reduce el error de localización sonora en su evaluación, pero no se proporcionan cifras concretas ni tablas comparativas. La métrica declarada en los metadatos es accuracy, sin valores asociados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 111,5 millones de parámetros, la inferencia en fp32 requiere aproximadamente 0,45 GB solo para pesos, más activaciones y el procesado de audio.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente para inferencia en precisión completa.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, series RTX 30/40), aunque el autor no lo documenta.
- Opciones de despliegue: librería transformers con `trust_remote_code=True`; requiere torch, torchaudio, torchvision, timm, einops y matplotlib. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Tamaño del repositorio: 7,1 GB, lo que incluye los pesos del encoder y del decoder.

## Comparativa con modelos similares

| Modelo | Canales de entrada | Parametros | Contexto / procesado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PinnaNet-ITD (este modelo) | log-mel izquierdo, log-mel derecho, ITD | 111,5 M | fragmentos de 2 s, 25 pasos por fragmento | no disponible | Hugging Face (labhamlet/PinnaNet-ITD) |
| PinnaNet-ILD (GRAM-T-Binaural) | log-mel izquierdo, log-mel derecho (ILD implícita) | no disponible | fragmentos de 2 s | no disponible | Hugging Face (labhamlet/gramt-binaural-frame) |
| PinnaNet-IPD | log-mel izquierdo, log-mel derecho, cos y sin de la IPD | no disponible | fragmentos de 2 s | no disponible | Hugging Face (labhamlet/PinnaNet-IPD) |

Las tres variantes comparten familia y pipeline de entrenamiento; la diferencia principal es el canal espacial adicional. No se dispone de comparativas con modelos de audio externos a la familia.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Modelo no generativo: solo produce características; cualquier tarea requiere entrenar una cabeza downstream.
- Entrenado exclusivamente con clips de AudioSet convolucionados con respuestas de sala y ruido de fondo; no se usaron clips limpios, lo que puede sesgar las representaciones hacia escenas reverberantes.
- El procesado se realiza en fragmentos no solapados de 2 segundos, lo que limita la captura de dependencias temporales más allá de esa ventana.
- La normalización de sonoridad está desactivada por defecto; los resultados reportados se obtuvieron sin ella, por lo que mezclar configuraciones puede alterar el rendimiento.
- Riesgo de alucinación no aplicable en el sentido habitual (no genera texto), pero las características pueden no generalizar a condiciones acústicas fuera de la distribución de entrenamiento.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; debe revisarse antes de desplegar.
- No se documentan sesgos conocidos ni limitaciones por idioma; al ser un modelo de audio, el concepto de idioma no aplica directamente.

## Enlaces

- Hugging Face: https://huggingface.co/labhamlet/PinnaNet-ITD
- PinnaNet-ILD (GRAM-T-Binaural): https://huggingface.co/labhamlet/gramt-binaural-frame
- PinnaNet-IPD: https://huggingface.co/labhamlet/PinnaNet-IPD
- Paper GRAM: https://arxiv.org/abs/2506.00934
- Dataset AudioSet: https://huggingface.co/datasets/agkphysics/AudioSet
