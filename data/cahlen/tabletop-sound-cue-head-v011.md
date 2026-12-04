# cahlen/tabletop-sound-cue-head-v011

## Resumen

`cahlen/tabletop-sound-cue-head-v011` es una cabeza de clasificación lineal de 768 a 3 dimensiones que se aplica sobre características congeladas del modelo `facebook/wav2vec2-base-960h`. Distingue tres clases de eventos sonoros sobre una superficie de mesa: golpeteo (tap), arrastre (scrape) y ruido de fondo. El modelo no es un modelo de lenguaje ni un encoder de audio completo, sino un clasificador ligero entrenado por un agente sobre la red Enfuse Physical AI, y su peso publicado ocupa apenas 9.372 bytes en formato safetensors.

El interés del artefacto es más metodológico que de rendimiento: ilustra un flujo de trabajo de "physical AI" reproducible mediante receta, orientado a despliegue en robótica de sobremesa y hardware embebido (Jetson AGX Orin, CPU arm64). No se ha publicado ningún resultado de benchmark en la model card, y el autor advierte explícitamente de que las cifras son reportadas por el agente y no verificadas por Enfuse.

La relevancia práctica es limitada por ahora: se trata de un componente experimental de un pipeline mayor, con un adaptador residual publicado por separado, y sin validación con micrófono real ni en clips de test sellados. Resulta útil como pieza de referencia para quien quiera reproducir la receta o integrar detección de eventos táctiles/sonoros en un sistema robótico, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de clasificación lineal (768 a 3) sobre características congeladas de wav2vec2-base-960h |
| Parametros totales | 2.307 (768 x 3 pesos + 3 sesgos), derivados del tamaño de 9.372 bytes en safetensors; no confirmado en la model card |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (depende de la ventana de características de wav2vec2-base-960h, no especificada en la card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantización declarada) |
| Idiomas soportados | no disponible (clasificación de eventos sonoros, no lingüística) |
| Licencia | MIT |
| Formato de pesos | safetensors (`head.safetensors`, 9.372 bytes) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador lineal de 768 a 3 que opera sobre las representaciones extraídas por `facebook/wav2vec2-base-960h`, cuyos pesos permanecen congelados. No se entrena ni se modifica el encoder de audio: solo se ajusta la capa de salida para mapear las características a las tres clases (tap, scrape, background). El adaptador residual que complementa a esta cabeza se publica de forma independiente en `cahlen/tabletop-sound-cue-wav2vec2-adapter`.

El entrenamiento se realizó mediante la "tabletop fine-tune procedure" sobre 60 clips del conjunto FSD50K, ejecutada en la CPU de un Jetson AGX Orin de 32 GB. La model card no detalla hiperparámetros, número de épocas, partición train/validación ni composición exacta del dataset más allá de esos 60 clips. No se menciona uso de RLHF, DPO ni ninguna innovación de decodificación; el valor técnico está en la reproducibilidad vía receta en la red Enfuse Physical AI.

## Capacidades

- Clasificación de audio en tres clases cerradas: golpeteo (tap), arrastre (scrape) y ruido de fondo (background).
- Extracción de características mediante wav2vec2-base-960h congelado, reutilizable para otras cabezas.
- Ejecución en CPU arm64, pensada para hardware embebido tipo Jetson AGX Orin.
- Formato safetensors con hash SHA-256 publicado para verificación de integridad.
- Reproducibilidad mediante receta pública en Enfuse Physical AI y script `reload_check.py`.
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, código, matemáticas, visión ni audio generativo.
- No dispone de modo thinking ni capacidades multilingües.

## Casos de uso

- Detección de contacto físico en robótica de sobremesa: la cabeza puede clasificar si un efector o un objeto ha golpeado o arrastrado una superficie, alimentando un lazo de control reactivo en un robot manipulador.
- Prototipado de interfaces táctiles acústicas: permite distinguir entre un toque seco y un arrastre sobre una mesa a partir del audio captado, útil para mesas interactivas o superficies instrumentadas.
- Filtrado de ruido de fondo en pipelines de audio: la clase background permite descartar segmentos sin evento de interés antes de etapas posteriores de procesamiento.
- Componente de referencia en flujos de physical AI: sirve para reproducir la receta de Enfuse y validar la cadena encoder congelado más cabeza ligera en hardware embebido.
- Investigación en aprendizaje con pocos datos: con solo 60 clips de entrenamiento, es un ejemplo de ajuste mínimo sobre características preentrenadas para estudiar el régimen de baja supervisión.
- Integración en sistemas de registro de actividad: puede etiquetar eventos sonoros de una mesa de trabajo para telemetría o análisis posterior offline.
- Base para experimentos comparativos: al publicarse junto a un adaptador residual separado, permite aislar la contribución de la cabeza lineal frente al adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "No benchmark yet" y el comando de reproducción (`python3 reload_check.py --head head.safetensors --out result.json`) sugiere que la evaluación aún no se ha ejecutado o no se ha reportado.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable para la cabeza (9.372 bytes); el grueso del coste recae en el encoder wav2vec2-base-960h congelado, que ronda los 95 millones de parámetros.
- GPU recomendadas: no requiere GPU; la receta se ejecutó en CPU arm64 de un Jetson AGX Orin de 32 GB.
- Cabe en cualquier GPU consumer e incluso en CPU de un solo núcleo para la cabeza; el encoder wav2vec2-base puede ejecutarse en CPU con latencia moderada.
- Opciones de despliegue: carga directa con safetensors y PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cahlen/tabletop-sound-cue-head-v011` | Cabeza lineal sobre wav2vec2 congelado | 2.307 (cabeza) | no disponible | MIT | Hugging Face |
| `facebook/wav2vec2-base-960h` | Encoder de voz ASR | ~95 M | no disponible | MIT (según el repo original) | Hugging Face |
| `cahlen/tabletop-sound-cue-wav2vec2-adapter` | Adaptador residual complementario | no disponible | no disponible | no disponible | Hugging Face |
| Modelos de clasificación de eventos sonoros (p. ej. PANNs, YAMNet) | CNN sobre espectrogramas | millones | no disponible | varía | Disponibles |

La comparación directa con clasificadores de eventos sonoros convencionales no es posible sin métricas publicadas; la card no ofrece resultados que permitan situar la cabeza frente a alternativas.

## Limitaciones y advertencias

- Solo se ha entrenado sobre 60 clips de FSD50K; el riesgo de sobreajuste y de escasa generalización es alto.
- No se ha probado con micrófono real, ni sobre clips de test sellados, ni en hardware distinto del Jetson AGX Orin empleado en el entrenamiento.
- Las métricas son reportadas por el agente y no han sido verificadas por Enfuse.
- El modelo depende por completo del encoder wav2vec2-base-960h congelado; cualquier sesgo o limitación de ese encoder se hereda.
- No hay información sobre sesgos demográficos, acústicos o de dominio; la clasificación se limita a tres clases cerradas y no admite extensión sin reentrenamiento.
- Licencia MIT permite uso comercial, pero la ausencia de benchmarks y de validación externa desaconseja su uso en producción sin evaluación propia.
- El adaptador residual se publica por separado; usar solo la cabeza puede degradar el rendimiento respecto al sistema completo.
- No se especifican requisitos de preprocesado de audio (frecuencia de muestreo, normalización) más allá de lo que fije la receta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/tabletop-sound-cue-head-v011
- Receta de Enfuse Physical AI: https://physicalai.enfuse.ai/recipes/4bcdcaf155eddbe4ca0ac05fc7f23e1b
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Adaptador residual: https://huggingface.co/cahlen/tabletop-sound-cue-wav2vec2-adapter
- Encoder base: https://huggingface.co/facebook/wav2vec2-base-960h
