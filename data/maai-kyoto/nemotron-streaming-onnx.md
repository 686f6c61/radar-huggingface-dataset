# maai-kyoto/nemotron-streaming-onnx

## Resumen

`maai-kyoto/nemotron-streaming-onnx` es un repositorio de grafos ONNX que empaquetan los codificadores de voz en streaming de NVIDIA (Nemotron) para su uso dentro de los modelos de predicción de actividad de voz (VAP) de MaAI v3 medium+. No es un modelo de generación de texto ni un sistema ASR completo: expone los estados ocultos del codificador paso a paso (tramos de 80 ms) con las cachés gestionadas mediante buffers circulares, de modo que el consumidor (los checkpoints VAP en `maai-kyoto/vap_*`) pueda ejecutar inferencia causal en tiempo real sin look-ahead.

El repositorio contiene dos subcarpetas, cada una correspondiente a un codificador original distinto: `nemotron-3.5-asr-streaming-0.6b` (licencia OpenMDW-1.1) y `nemotron-speech-streaming-en-0.6b` (NVIDIA Open Model License Agreement). Para cada uno se ofrecen dos variantes del grafo: `ring_fp32.onnx` con los pesos originales en float32 sin modificar, y `ring_nb8.onnx` con los productos de matrices cuantizados a 8 bits mediante `MatMulNBits` de ONNX Runtime (simétrico, block size 32, `accuracy_level` 4), manteniendo el resto en float32.

Su relevancia es práctica: permite desplegar la parte Nemotron de MaAI v3 en entornos con ONNX Runtime, con un consumo de memoria controlado por el tamaño de los buffers circulares y una fidelidad numérica respecto al codificador original de aproximadamente 1e-6 en las salidas VAP con el grafo float32. El tamaño total del repositorio es de 6,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de voz en streaming tipo transformer con atención causal y subsampling convolucional (arquitectura Nemotron original); grafo ONNX de un paso de 80 ms con cachés en buffers circulares |
| Parametros totales | No disponible (los modelos originales se denominan 0.6b; el repositorio no publica el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto izquierdo W de 56 frames en `nemotron-3.5-asr-streaming-0.6b` y 70 frames en `nemotron-speech-streaming-en-0.6b`; sin look-ahead |
| Tipos de cuantizacion | float32 (grafo original sin cambios) y 8 bits en los productos de matrices (`MatMulNBits`, simétrico, block size 32, `accuracy_level` 4) |
| Idiomas soportados | No disponible (heredados de los modelos originales; el segundo se denomina `-en-`) |
| Licencia | OpenMDW-1.1 para `nemotron-3.5-asr-streaming-0.6b`; NVIDIA Open Model License Agreement para `nemotron-speech-streaming-en-0.6b` |
| Formato de pesos | ONNX con pesos externos (`.onnx` + `.onnx.data`) y constantes en `ring_state.pt` (PyTorch) |

## Arquitectura y entrenamiento

Cada subcarpeta contiene un grafo ONNX que ejecuta un único paso de 80 ms del codificador original. Las entradas del grafo son `mel` con forma [B, 8, 128] (8 frames log-Mel, B = 2 para procesar ambos hablantes de una conversación en una sola llamada), los últimos frames de entrada de cada convolución de subsampling causal (`s0`, `s1`, `s2`), índices de posición del buffer circular (`kidx` de longitud W, `cidx` de 8, `mask` de longitud W) y las claves, valores e historial de convolución por capa (`kb0..kb23`, `vb0..vb23` con forma [B, 8, W, 128] y `cb0..cb23` con forma [B, 1024, 8]). Las salidas son `feats` [B, 25, 1024] (la salida del subsampling más las salidas de los 24 bloques del nuevo frame del codificador), los nuevos `s0`-`s2`, y las nuevas claves `knew`, valores `vnew` y entrada de convolución `cnew`, que el llamante escribe en la posición más antigua del buffer circular.

El paso corresponde a la inferencia streaming cache-aware del codificador original sin look-ahead: un paso solo utiliza audio hasta su final. El frame log-Mel 0 únicamente ve las 200 muestras iniciales de ceros, por lo que el frame 0 del codificador y el estado posterior son constantes precalculadas en `ring_state.pt` (estado inicial `nemotron_init_*` y proyecciones de clave de posición relativa `nemotron_relk` para distancias W..0); todos los pasos posteriores son una llamada al grafo. Los cambios respecto a los modelos originales se limitan a la conversión a ONNX con las cachés como entradas y salidas, la cuantización de 8 bits de los productos de matrices en `ring_nb8` y el cálculo de las constantes de `ring_state.pt`; no se entrenó ni eliminó ninguna capa. No se dispone de información sobre datos de entrenamiento, número de tokens ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Extracción de estados ocultos de voz en streaming con latencia de un paso de 80 ms y sin look-ahead.
- Procesamiento conjunto de dos hablantes (B = 2) en una misma llamada, pensado para conversaciones diádicas.
- Soporte de inferencia causal con cachés persistentes en buffers circulares (claves, valores e historial de convolución por capa).
- Integración con los modelos de predicción de actividad de voz (VAP) de MaAI v3 medium+ para turn-taking.
- Dos variantes de precisión: float32 (fidelidad numérica de ~1e-6 frente al codificador original) y 8 bits en productos de matrices (menor huella de memoria).
- No realiza transcripción de voz ni generación de texto; su función es exclusivamente proporcionar representaciones del codificador.
- No se dispone de información sobre tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá de las heredadas de los modelos originales.

## Casos de uso

- Predicción de turnos de palabra (turn-taking) en sistemas de diálogo hablado: el grafo alimenta los checkpoints VAP de MaAI v3 con los estados del codificador Nemotron, permitiendo decidir cuándo un hablante va a tomar la palabra con una granularidad de 80 ms y sin look-ahead.
- Detección de actividad de voz (VAP) en tiempo real en conversaciones diádicas: el soporte de B = 2 en una sola llamada permite procesar ambos canales de una conversación simultáneamente, reduciendo el número de invocaciones al grafo.
- Integración en pipelines ONNX Runtime en producción: al ser grafos ONNX con pesos externos y variante de 8 bits, se pueden desplegar en entornos donde no se dispone de PyTorch o donde el consumo de memoria es crítico.
- Sistemas de agentes de voz con gestión de interrupciones: los estados del codificador permiten anticipar el final de turno del usuario y coordinar la respuesta del asistente en aplicaciones de atención al cliente o asistentes conversacionales.
- Investigación en interacción conversacional: el repositorio facilita reproducir los resultados de MaAI v3 con fidelidad numérica de ~1e-6 respecto al codificador original en float32, útil para experimentos comparativos de VAP.
- Evaluación de cuantización en codificadores de voz: la convivencia de `ring_fp32.onnx` y `ring_nb8.onnx` permite medir el impacto de la cuantización de 8 bits en los productos de matrices sobre las salidas VAP en un mismo flujo de inferencia.
- Despliegue en entornos con requisitos de licencia específicos: cada subcarpeta conserva la licencia de su modelo original (OpenMDW-1.1 o NVIDIA Open Model License), lo que permite seleccionar el codificador según las restricciones del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento numérico proporcionado es la coincidencia de las salidas VAP de MaAI con el grafo float32 respecto al codificador original sobre una grabación completa, del orden de 1e-6.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 6,1 GB en total y cada subcarpeta incluye las variantes float32 y de 8 bits con sus pesos externos, por lo que la huella en memoria depende de la variante cargada y del tamaño de los buffers circulares (W = 56 o 70 frames).
- GPU recomendadas: no disponible; al tratarse de grafos ONNX Runtime, son aplicables GPU compatibles con ONNX Runtime (CUDA) o ejecución en CPU, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible; no se indica VRAM mínima ni máxima.
- Opciones de despliegue: ONNX Runtime (requerido para `MatMulNBits` en la variante de 8 bits); los checkpoints VAP de MaAI v3 descargan estos grafos en tiempo de ejecución. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de grafo.
- Latencia y throughput estimados: no disponible; la granularidad del paso es de 80 ms (8 frames log-Mel), sin look-ahead.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (codificadores de voz en streaming para VAP) con datos de parámetros, contexto, rendimiento o licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Los grafos no transcriben voz: solo devuelven los estados ocultos del codificador para los modelos VAP de MaAI; no deben usarse como sistema ASR.
- Heredan las limitaciones de los modelos originales en cuanto a idiomas, condiciones acústicas y sesgos; consúltese la model card de cada modelo original.
- El repositorio no está hecho, respaldado ni soportado por NVIDIA; los nombres "NVIDIA" y "Nemotron" se usan únicamente para identificar los modelos originales.
- Restricciones de licencia: cada subcarpeta tiene su propia licencia (OpenMDW-1.1 o NVIDIA Open Model License Agreement); para esta última deben respetarse además los términos de Trustworthy AI de NVIDIA referenciados en ella.
- Los archivos `.onnx` deben mantenerse junto a sus `.data` de pesos externos; moverlos por separado provoca fallos de carga.
- La variante `ring_nb8` introduce cuantización de 8 bits en los productos de matrices; no se proporcionan métricas del impacto de esa cuantización sobre las salidas VAP.
- El estado inicial (`ring_state.pt`) es constante y está precalculado; cualquier cambio en el flujo de audio debe respetar la convención de buffers circulares y los índices `kidx`, `cidx` y `mask`.
- No se dispone de información sobre idiomas soportados ni sobre el recuento exacto de parámetros.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maai-kyoto/nemotron-streaming-onnx
- Modelo original `nvidia/nemotron-3.5-asr-streaming-0.6b`: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Modelo original `nvidia/nemotron-speech-streaming-en-0.6b`: https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b
- Checkpoints VAP de MaAI (referenciados en la model card): repositorios `maai-kyoto/vap_*` en Hugging Face (no se proporciona URL concreta)
