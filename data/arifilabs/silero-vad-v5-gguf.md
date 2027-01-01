# ArifiLabs/Silero-VAD-v5-GGUF

## Resumen
Silero VAD v5 (GGUF) es una conversión a formato GGUF del detector de actividad de voz Silero VAD v5, publicado por ArifiLabs para su uso con el runtime en C++ `llama-voice.cpp`. El modelo original, desarrollado por el equipo de Silero (snakers4), es un detector de voz muy ligero que normalmente se ejecuta mediante PyTorch TorchScript u ONNX Runtime; esta versión elimina esas dependencias y permite la inferencia en C++20 puro sin Python.

El artefacto publicado es un único fichero GGUF de 1,18 MiB con 309.633 parámetros. Según la model card, alcanza unas 1.819 veces el tiempo real en CPU con 0 MiB de VRAM en GPU, lo que lo hace adecuado para segmentación de voz en tiempo real en entornos con recursos muy limitados (servidores de transcripción, asistentes de voz, pipelines de audio).

Es relevante ahora porque los ecosistemas de IA de voz locales están migrando hacia runtimes nativos en C++ que prescinden de Python y de frameworks pesados. Un VAD en GGUF encaja directamente en esos pipelines para detectar turnos de habla, recortar silencios y alimentar modelos STT sin sobrecarga de memoria. La model card advierte además de que ArifiLabs sustituirá `llama-voice.cpp` por un motor de audio Vulkan llamado Sada, y que este repositorio quedará como archivo histórico cuando eso ocurra.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera para detección de actividad de voz (arquitectura interna no detallada en la información disponible) |
| Parametros totales | 309.633 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye un único GGUF de 1,18 MiB) |
| Idiomas soportados | en (inglés, según metadatos del Hub) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
Silero VAD es un detector de actividad de voz orientado a la clasificación de fragmentos de audio en voz y no voz. La model card no detalla la arquitectura interna de la red ni los datos de entrenamiento originales; indica únicamente que el modelo proviene del proyecto `snakers4/silero-vad` del equipo de Silero, con licencia MIT, y que originalmente se ejecuta vía PyTorch TorchScript u ONNX Runtime.

La contribución de ArifiLabs es la conversión a GGUF y su integración con `llama-voice.cpp`, un runtime en C++20 sin dependencias externas. No se documentan datos sobre el corpus de entrenamiento original, el número de tokens de audio, ni procesos de RLHF o DPO, al tratarse de un modelo de detección y no de un modelo generativo de lenguaje. La model card menciona un componente asociado de recorte de límites basado en disparador de Schmitt ("Schmitt-trigger speech-preserving trim bounds") que preserva el habla al recortar silencios.

## Capacidades
- Detección de actividad de voz (VAD) en audio: clasificación de segmentos en voz y no voz.
- Inferencia en tiempo real en CPU con un rendimiento declarado de 1.819x tiempo real (1,76 ms) y 1.813x RT verificado en `llama-voice.cpp v0.7.3`.
- Ejecución en C++20 puro sin dependencias de Python ni de PyTorch/ONNX en tiempo de ejecución.
- Uso como componente servidor en un pipeline de voz junto a modelos STT (el ejemplo de la model card lo combina con `cohere-transcribe-2.0-nano-q5_0.gguf`).
- Recorte de silencio que preserva el habla mediante límites con disparador de Schmitt.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni razonamiento multilingüe; es un modelo puramente de clasificación de audio.
- No se documentan modos de pensamiento ni etiquetas think.

## Casos de uso
- Transcripción de audio en servidor: como etapa previa al modelo STT, el VAD detecta los segmentos con voz y evita transcribir silencios, reduciendo el coste de inferencia y la latencia del pipeline. Su tamaño de 1,18 MiB y su velocidad de 1.819x RT lo hacen adecuado para este uso en servidores con CPU.
- Asistentes de voz en tiempo real: detectar cuándo el usuario empieza y deja de hablar para activar el reconocimiento y cerrar turnos, dado su bajo consumo de memoria y su ejecución en CPU.
- Aplicaciones de escritorio o embebidas en C++: al no requerir Python ni dependencias externas, puede enlazarse directamente en aplicaciones nativas con llama-voice.cpp o integrarse en binarios autocontenidos.
- Cadenas de voz en entornos sin GPU: con 0 MiB de VRAM y 1,76 ms de latencia, es apto para máquinas con solo CPU.
- Filtrado de audio telefónico o de streamings: detectar segmentos con voz para recortar y almacenar solo las partes relevantes, reduciendo el espacio de almacenamiento y los costes de procesamiento posterior.
- Integración en el runtime llama-voice.cpp: usar la opción `--vad` del servidor de voz para habilitar VAD del lado del servidor en la inferencia de voz unificada.
- Benchmarking y comparación de modelos de voz: la model card incluye un comparador en vivo con 25 modelos, útil para evaluar la calidad de detección frente a alternativas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta la métrica de rendimiento en tiempo real (1.819x RT en CPU y 1.813x RT verificado en llama-voice.cpp v0.7.3, con 1,76 ms por segmento) y 0 MiB de VRAM en GPU. No hay datos de precisión, recall, ROC-AUC ni comparaciones cuantitativas con Silero VAD original u otros VAD.

## Requisitos de hardware
- VRAM estimada: 0 MiB en GPU; el modelo se ejecuta íntegramente en CPU.
- GPU recomendadas: no aplica (no requiere GPU). Cualquier CPU moderna es suficiente.
- Cabe en cualquier máquina, incluidos sistemas embebidos y dispositivos de consumidor, dado que el fichero GGUF ocupa 1,18 MiB en disco.
- Opciones de despliegue: `llama-voice-cli` y `llama-voice-server` de `llama-voice.cpp v0.7.3`. La model card indica que el runtime será sustituido por Sada, un motor de audio Vulkan, y que este repositorio quedará como archivo histórico.
- Latencia y throughput: 1,76 ms por segmento en CPU a 1.819x tiempo real (1.813x RT verificado en llama-voice.cpp v0.7.3).

## Comparativa con modelos similares
No se dispone de datos de comparativas cuantitativas en la información proporcionada. La model card menciona dos alternativas relevantes dentro del mismo ecosistema:

| Modelo | Tamaño | Velocidad | Licencia | Notas |
|---|---|---|---|---|
| Silero VAD v5 (GGUF) | 1,18 MiB | 1.819x RT CPU | MIT | Recomendado cuando prima el tamaño y la huella de memoria |
| SAVA-GGUF | no disponible | no disponible | no disponible | Recomendado por el autor para inmunidad a ruido de ventilador y agua, y cierre de turno prosódico de 224 ms |
| Silero VAD v5 original (snakers4) | no disponible | no disponible | MIT | Implementación de referencia en PyTorch TorchScript / ONNX Runtime, requiere Python o ONNX |

No se dispone de datos de rendimiento para Silero VAD v5 original ni para SAVA-GGUF en la información disponible.

## Limitaciones y advertencias
- Destinado exclusivamente a detección de actividad de voz; no genera texto ni otras capacidades generativas.
- La model card indica como límite que, frente a ruido de ventilador o agua, recomienda usar SAVA-GGUF en lugar de este modelo.
- Los metadatos del Hub indican solo inglés como idioma; no se documenta cobertura multilingüe del detector, aunque un VAD es en gran medida independiente del idioma.
- No se documentan sesgos del modelo ni evaluaciones de precisión (falsos positivos/negativos) en la información disponible, por lo que no es posible cuantificar su fiabilidad en producción más allá de la métrica de velocidad.
- La licencia del modelo y de los pesos es MIT, por lo que permite uso comercial. Sin embargo, la model card indica que el runtime y los scripts de conversión de ArifiLabs usan una licencia `MITNC-1.0`, distinta de MIT; conviene revisar los términos de esa licencia antes de uso comercial del runtime.
- El proyecto `llama-voice.cpp` será deprecado y sustituido por Sada; el repositorio quedará como archivo histórico, lo que implica riesgo de falta de mantenimiento futuro.
- El modelo depende de un runtime específico (`llama-voice.cpp`) que no es un runtime GGUF genérico como llama.cpp; no se documenta compatibilidad con otros motores.
- Riesgo de alucinación no aplica, al no ser un modelo generativo, pero sí existe riesgo de errores de clasificación no medidos.

## Enlaces
- Ficha en Hugging Face: https://huggingface.co/ArifiLabs/Silero-VAD-v5-GGUF
- Modelo original Silero VAD: https://github.com/snakers4/silero-vad
- Runtime llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Espacio de demostración en Hugging Face: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Colección de 26 GGUF de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Hub del producto: https://arifilabs.com/llama-voice-cpp/
- Checksum SHA-256 de silero-vad-v5.gguf: 10842fbc79d1cb60829845ba6e556fc120e0478b631011f7f71bbba6555421ab
