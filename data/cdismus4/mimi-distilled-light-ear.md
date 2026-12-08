# cdismus4/mimi-distilled-light-ear

## Resumen

Mimi Distilled Light Ear (rf4) es un codificador de audio ligero destilado del encoder de Mimi (Kyutai) por el desarrollador cdismus4 en el marco del proyecto Voivent. Convierte una ventana de forma de onda a 24 kHz en las mismas características latentes continuas que produce el encoder de Mimi: 512 dimensiones a 12,5 Hz. Su interés radica en que sustituye al profesor de aproximadamente 156 MB por un estudiante ONNX de 13,4 MB con 3.272.835 parámetros, manteniendo el mismo contrato de salida, lo que permite a cualquier consumidor de características de Mimi reducir drásticamente el coste computacional sin modificar su pipeline.

El modelo es una red convolucional causal con GroupNorm sobre la ventana de entrada, pensada para streaming por ventana deslizante (por ejemplo, alimentar 320 ms cada paso de 80 ms). Se publica como componente independiente porque resulta útil por sí mismo, aunque nace como el "oído" del sistema de voz full-duplex Jev Base v1, donde el mismo archivo se incluye como `ear/student_rf4.onnx`.

La relevancia actual es doble: por un lado, demuestra que la destilación de encoders de audio de gran tamaño a estudiantes convolucionales pequeños es viable con fidelidad funcional razonable; por otro, su corpus de destilación es principalmente japonés, lo que lo orienta a aplicaciones de voz en ese idioma más que a un uso multilingüe general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional causal con padding causal, convoluciones depthwise-separable y GroupNorm sobre la ventana de entrada |
| Parametros totales | 3.272.835 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante; punto de operación recomendado 320 ms (W=4); campo receptivo de 57,6 frames (4,61 s) |
| Tipos de cuantizacion | No disponible (se distribuye como ONNX float32) |
| Idiomas soportados | Japones (corpus de destilacion principalmente japones) |
| Licencia | Apache-2.0 con CC-BY-4.0 (licencia "other", ver NOTICE) |
| Formato de pesos | ONNX (`student_rf4.onnx`, 13,4 MB) |

## Arquitectura y entrenamiento

El estudiante es una pila de convoluciones causales depthwise-separable con GroupNorm aplicada sobre toda la ventana de entrada. Produce un frame por cada 1.920 muestras (80 ms, 12,5 Hz) y consume 48.356.864 MAC por frame. El campo receptivo alcanza 57,6 frames, es decir, 4,61 segundos de audio. La salida son características continuas pre-cuantización de 512 dimensiones, idénticas en contrato a las del encoder de Mimi.

El entrenamiento consistió en destilación del encoder de Mimi (profesor) durante 72 épocas en la ejecución denominada "rf4", adoptada como ejecución principal del proyecto en noviembre de 2026. El corpus de destilación fue principalmente habla japonesa: conversaciones sintéticas, TTS y voz real grabada. No se documentan en la información disponible detalles sobre RLHF, DPO ni composición exacta del dataset más allá de esa descripción. Existe además una versión v2 (ejecución "Bmain") incluida en el repositorio bajo `v2/`, que rediseña la normalización para hacerla estrictamente causal a nivel de frame (Pre-Norm LayerNorm por frame), pero v1 sigue siendo la versión recomendada y v2 se publica como acceso anticipado.

Un detalle técnico importante es el desalineamiento de frames: el frame *t+1* del estudiante corresponde al frame *t* del profesor, porque se entrenó con un desplazamiento de +1 frame. Los consumidores que toman el último frame de cada ventana lo absorben como un retardo fijo de 80 ms en el bucle completo.

## Capacidades

- Extracción de características de audio: convierte ventanas de forma de onda mono a 24 kHz en latentes continuos de 512 dimensiones a 12,5 Hz.
- Streaming por ventana deslizante: admite longitudes dinámicas de entrada y está pensado para alimentar ventanas de pasado (320 ms por paso de 80 ms).
- Captura de prosodia y textura de voz: las características codifican información prosódica y tímbrica, no significado léxico.
- Integración como sustituto directo del encoder de Mimi: mismo contrato de salida, por lo que puede reemplazar al profesor sin cambiar el consumidor.
- Ejecución en navegador y CPU: formato ONNX compatible con ONNX Runtime Web (Wasm) y ejecución nativa en CPU.
- No es un reconocedor de voz: no transcribe ni interpreta palabras.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio de salida.

## Casos de uso

- Detección de backchannels en conversación full-duplex: el modelo alimenta el reflejo de Jev Core para generar respuestas de asentimiento en tiempo real; en evaluación en bucle cerrado produjo 1.391 backchannels frente a los 1.372 del profesor (101,4%).
- Sustitución del encoder de Mimi en pipelines existentes: cualquier sistema que consuma características del encoder de Mimi puede cambiar el profesor de ~156 MB por este estudiante de 13,4 MB sin modificar el contrato de 512 dimensiones a 12,5 Hz.
- Procesamiento de voz en el navegador: con ONNX Runtime Web (Wasm) se midió una mediana de 35,6 ms por ventana W=4 en un Pixel 9a, lo que permite prototipos de audio en cliente sin backend.
- Aplicaciones de voz en japonés de baja latencia: el corpus de destilación es principalmente japonés, por lo que encaja en asistentes y agentes conversacionales en ese idioma.
- Análisis prosódico en tiempo real: al capturar prosodia y textura de voz, sirve para sistemas de detección de emoción, turn-taking o sincronización conversacional que no necesiten transcripción.
- Despliegue en dispositivos con recursos limitados: 13,4 MB de ONNX y 3,27 M de parámetros permiten ejecución en CPU nativa con 6,49 ms por ventana W=4, sin GPU.
- Investigación en destilación de encoders de audio: sirve como caso de estudio reproducible de destilación de un encoder neuronal de audio a un estudiante convolucional pequeño.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Latencia CPU nativa, W=4 | 6,49 ms por ventana |
| Latencia CPU nativa, W=8 | 8,53 ms por ventana |
| Latencia Pixel 9a, ONNX Runtime Web, W=4 (sonda aislada) | 35,6 ms mediana |
| Latencia Pixel 9a, sesion de microfono con guardia de utterance, oido | 39,5 ms mediana, p95 50,5 ms |
| Latencia Pixel 9a, bucle completo (oido + reflejo + driver) por frame de 80 ms | 45,1 ms mediana, p95 57,6 ms |
| TTS-24 ignition a traves del reflejo | 24/24 clips |
| Backchannels en bucle cerrado | 1.391 frente a 1.372 del profesor (101,4%) |
| KL en bucle abierto respecto a la distribucion de acciones del profesor | 0,0204 |
| Acuerdo de argmax con el profesor | 0,9835 |
| Similitud coseno con caracteristicas del profesor en segmentos de voz real reservados (mismo hablante) | 0,7876 |
| Backchannels en conversaciones reservadas | 74,6% del profesor |
| Similitud coseno frente a inferencia de longitud completa | aprox. 0,75 en W=4; 0,94 en W=8; 0,97 en W=12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es un extractor de características de audio y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo ONNX de 13,4 MB se ejecuta en CPU y en navegador sin GPU dedicada.
- GPU recomendadas: no se documentan; el modelo está diseñado para ejecución en CPU nativa y en Wasm.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles; no requiere VRAM significativa.
- Opciones de despliegue: ONNX Runtime (nativo y Web con Wasm); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 6,49 ms por ventana W=4 en CPU nativa; 35,6 ms de mediana en Pixel 9a con ONNX Runtime Web; el bucle completo medido en dispositivo móvil se mantiene por debajo de los 80 ms por frame (mediana 45,1 ms, p95 57,6 ms).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mimi Distilled Light Ear (rf4) | 3,27 M | Ventana deslizante, punto de operación 320 ms; campo receptivo 4,61 s | 512 dim a 12,5 Hz, pre-cuantización | Apache-2.0 con CC-BY-4.0 | Hugging Face, ONNX |
| kyutai/mimi (profesor) | No disponible en la informacion | No disponible en la informacion | Caracteristicas de encoder Mimi | No disponible en la informacion | Hugging Face |
| v2 "Bmain" (mismo repositorio, acceso anticipado) | No disponible en la informacion | Ventana deslizante, normalización estrictamente causal por frame | 512 dim a 12,5 Hz | Apache-2.0 con CC-BY-4.0 | Hugging Face, dentro de `v2/` |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (encoders de audio destilados para streaming) con datos de parámetros, contexto o rendimiento verificables, por lo que la comparativa se limita al profesor Mimi y a la variante v2 del mismo proyecto.

## Limitaciones y advertencias

- No es estrictamente causal como grafo independiente: las capas GroupNorm calculan estadísticas sobre toda la ventana de entrada, por lo que en una ejecución larga de una sola secuencia los frames posteriores pueden influir en los anteriores. Usado como se pretende (ventana deslizante de pasado, tomando el último frame) el sistema se comporta de forma causal.
- La longitud de ventana importa: una entrada de un solo frame (W=1, 80 ms) produce características degeneradas; se recomienda W=4 (320 ms) o más. La similitud coseno frente a inferencia de longitud completa cae a aproximadamente 0,75 en W=4.
- Las características transportan prosodia y textura de voz, no significado de palabras; es un oído, no un reconocedor.
- El corpus de destilación es principalmente japonés, lo que limita su validez para otros idiomas.
- El estudiante es una aproximación del profesor: la similitud coseno en segmentos reservados del mismo hablante es 0,7876, y en conversaciones reservadas los backchannels alcanzan solo el 74,6% del profesor, lo que señala una brecha en comportamiento sostenido en conversaciones largas.
- Existe un desalineamiento de +1 frame entre estudiante y profesor que debe gestionarse explícitamente si se alinea frame a frame contra la salida del profesor.
- La licencia es "other" (Apache-2.0 con CC-BY-4.0); conviene revisar el NOTICE antes de uso comercial.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las características pueden no reflejar fielmente el contenido del audio en condiciones alejadas del dominio de entrenamiento.
- La versión v2 incluida en el repositorio está en acceso anticipado y su validación de integración en el paquete padre sigue en curso; no debe tratarse como punto de operación estable.

## Enlaces

- Hugging Face: https://huggingface.co/cdismus4/mimi-distilled-light-ear
- Modelo base (profesor Mimi): https://huggingface.co/kyutai/mimi
- Paquete padre Jev Base v1: https://huggingface.co/cdismus4/chimera-jev-full-duplex
- Aviso de licencia (NOTICE): https://huggingface.co/cdismus4/mimi-distilled-light-ear/blob/main/NOTICE
