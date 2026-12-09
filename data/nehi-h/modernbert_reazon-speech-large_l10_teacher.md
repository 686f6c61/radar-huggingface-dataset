# nehi-h/modernbert_reazon-speech-large_L10_teacher

## Resumen

`nehi-h/modernbert_reazon-speech-large_L10_teacher` es un modelo encoder de tipo ModernBERT de 10 capas, derivado de `sbintuitions/modernbert-ja-30m`, especializado en conversión grafema-fonema (G2P) en streaming para japonés. No es un modelo generativo de propósito general: es el "teacher" de 10 capas entrenado antes de una destilación de conocimiento a 3 capas, dentro del proyecto `stream_jpg2p` (Streaming Japanese G2P with Adaptive Look-ahead Optimization). Lo desarrolla el usuario de Hugging Face nehi-h y se distribuye bajo licencia MIT.

El problema que resuelve es concreto: decidir en tiempo real cuándo un carácter japonés ya puede convertirse a fonemas de forma fiable y cuándo hay que esperar más contexto (fenómeno de *hold* o look-ahead). Para ello combina un encoder ModernBERT de 10 capas con una cabeza de decisión de hold (`aux_only`), descartando la cabeza de lenguaje en la exportación a ONNX. El resultado es un artefacto de solo 35,75 MB en INT8 dinámico, pensado para ejecutarse en CPU con un único hilo, lo que lo hace relevante para pipelines de TTS de baja latencia en producción.

La relevancia actual radica en su orientación a streaming: métricas de lag efectivo de 0,91 caracteres (p95 de 3,03) y un tiempo de paso de 0,905 ms/carácter en un hilo de CPU (Apple Silicon M5), con una tasa de error fonémico (PER) del 1,52 % sobre JSUT basic5000. Es, por tanto, una pieza de infraestructura para síntesis de voz japonesa más que un modelo de lenguaje generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder de 10 capas + cabeza de decisión de hold (G2P); cabeza LM descartada en inferencia (`aux_only`) |
| Parametros totales | no disponible (modelo base de 30M, reducido a 10 capas; tamaño ONNX INT8 de 35,75 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana operativa: `max_prefix_tokens=10` y `num_mask_tokens=3` en la configuración de uso) |
| Tipos de cuantizacion | INT8 dinámico (MatMul + embedding INT8 por fila) |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8_dynamic.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `sbintuitions/modernbert-ja-30m` y se recorta a 10 capas, manteniendo la arquitectura ModernBERT (encoder transformer con atención bidireccional). Sobre el encoder se añade una cabeza de clasificación de hold que decide si el prefijo actual es suficiente para emitir fonemas o si conviene esperar más caracteres. Durante el entrenamiento se emplearon tres componentes: muestreo aleatorio en fronteras de carácter, una pérdida auxiliar de modelo de lenguaje de pseudo look-ahead con vocabulario podado de 32.768 tokens, y una pérdida específica de decisión de hold (`needs_hold`). En la exportación a ONNX se elimina la cabeza LM, dejando únicamente el encoder de 10 capas y las cabezas de clasificación de hold, cuantizadas con INT8 dinámico.

El corpus de entrenamiento son las transcripciones de ReazonSpeech large, con 2.186.110 enunciados, bajo licencia CDLA-Sharing-1.0. La evaluación se realizó sobre `sarulab-speech/jsut-label` (CC-BY-SA-4.0), en concreto el conjunto de test basic5000 con 4.800 frases. La innovación técnica destacable es el mecanismo de look-ahead adaptativo: en lugar de fijar una ventana de espera constante, el modelo aprende a decidir dinámicamente cuántos caracteres adicionales necesita, lo que reduce el lag efectivo manteniendo la precisión fonémica.

## Capacidades

- Conversión grafema-fonema (G2P) en streaming para japonés, emitiendo fonemas carácter a carácter a medida que llega la entrada.
- Decisión adaptativa de look-ahead: clasifica si el prefijo actual es suficiente (`needs_hold`) o si debe esperar más contexto.
- Ejecución en CPU con un solo hilo, gracias a la cuantización INT8 dinámica y al tamaño reducido del ONNX.
- Integración con `pyopenjtalk-plus` 0.4.1.post10 para la tokenización y el pipeline de fonemas.
- No soporta tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso: es un componente especializado de un pipeline TTS.
- Capacidad multilingüe limitada al japonés; no se documentan otros idiomas.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Síntesis de voz japonesa de baja latencia: el modelo decide en streaming cuándo emitir fonemas, con un lag efectivo de 0,91 caracteres, adecuado para TTS conversacional en tiempo real donde cada milisegundo cuenta.
- Lectura por voz de texto japonés en dispositivos embebidos: con 35,75 MB en INT8 y ejecución en un hilo de CPU, cabe en entornos sin GPU como Raspberry Pi o móviles.
- Asistentes de voz interactivos: la decisión adaptativa de look-ahead permite empezar a sintetizar antes de recibir la frase completa, reduciendo el tiempo hasta el primer audio.
- Sistemas de accesibilidad (lectores de pantalla): conversión fiable de texto japonés a fonemas con un PER del 1,52 %, integrable en pipelines de narración.
- Preprocesado en pipelines de TTS neuronales: el modelo actúa como front-end G2P que alimenta un sintetizador acústico, con throughput de 0,905 ms/carácter por hilo.
- Investigación en destilación de conocimiento: al ser el teacher de 10 capas de una destilación a 3 capas, sirve como referencia para estudiar la compresión de modelos G2P en streaming.
- Evaluación y benchmarking de G2P japonés: sus métricas sobre JSUT basic5000 (PER, Prosody F1, lag) permiten comparar alternativas en condiciones reproducibles.

## Benchmarks y rendimiento

Evaluación sobre JSUT `basic5000` test (4.800 frases, 1 hilo de CPU, `pyopenjtalk-plus` 0.4.1.post10 + ONNX Runtime en Apple Silicon M5, `internal_threshold=0.25`):

| Metrica | Valor |
|---|---:|
| Effective Lag [chars] (p95) | 0,91 (3,03) |
| PER [%] (Phoneme Exact [%]) | 1,52 (75,88) |
| Prosody F1 [%] | 84,42 |
| Step Time [ms/char] | 0,905 |
| Step Time p95 [ms] | 1,458 |

No se han publicado resultados comparativos con otros modelos G2P en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para inferencia en CPU.
- Tamaño en disco: 35,75 MB (`model.int8_dynamic.onnx`).
- GPU recomendadas: no aplica; el benchmark se ejecutó en CPU de Apple Silicon M5 con un solo hilo.
- Cabe en cualquier equipo consumer: portátiles, Raspberry Pi y dispositivos móviles, dado su tamaño y su ejecución en CPU.
- Despliegue: ONNX Runtime (librería `onnxruntime`), a través de la librería `stream_jpg2p` (`OnnxModernBertLookahead` + `StreamingG2P`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: 0,905 ms/carácter de media y 1,458 ms/carácter en p95 con un hilo de CPU; escalable con `intra_op_num_threads` si se necesitan más hilos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| `nehi-h/modernbert_reazon-speech-large_L10_teacher` | ModernBERT encoder 10 capas + cabeza hold | no disponible (ONNX INT8 35,75 MB) | no disponible | MIT | G2P japonés en streaming con look-ahead adaptativo |
| `sbintuitions/modernbert-ja-30m` (modelo base) | ModernBERT encoder | 30M | no disponible | MIT | Encoder japonés de propósito general |
| Destilación a 3 capas de `stream_jpg2p` | ModernBERT encoder 3 capas | no disponible | no disponible | MIT | Versión comprimida del teacher para producción |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible contrastar rendimiento numéricamente.

## Limitaciones y advertencias

- Especialización estrecha: solo realiza G2P japonés en streaming; no sirve para generación de texto, razonamiento, código ni otras tareas.
- Idioma único: únicamente japonés; no hay soporte multilingüe documentado.
- Modelo "teacher" intermedio: está pensado como referencia para destilación, no necesariamente como artefacto final de producción; el autor indica que la versión de 3 capas es la destinada a ese fin.
- Dependencia externa: requiere `pyopenjtalk-plus` y la librería `stream_jpg2p` para funcionar; no es autónomo.
- Umbral sensible: el rendimiento depende de `internal_threshold` (evaluado a 0,25); cambiar este valor altera el equilibrio entre lag y precisión.
- Sin datos de sesgos ni de alucinación: al no ser generativo, el riesgo de alucinación no aplica en el sentido habitual, pero no se documentan sesgos del corpus ReazonSpeech.
- Licencia MIT para pesos y código, pero el corpus de entrenamiento (ReazonSpeech large) es CDLA-Sharing-1.0 y el de evaluación (JSUT) es CC-BY-SA-4.0; conviene revisar las obligaciones de atribución si se redistribuyen derivados.
- Repositorio sin descargas ni likes y con tamaño de repo de 0,0 GB en el momento de la consulta: verificar la integridad de los artefactos antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nehi-h/modernbert_reazon-speech-large_L10_teacher
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-30m
- Repositorio del proyecto: https://github.com/i17oonaka-h/stream_jpg2p
- Corpus de evaluación JSUT: https://huggingface.co/datasets/sarulab-speech/jsut-label
