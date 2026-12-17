# aloobun/VoN-TTS

## Resumen

VoN-TTS es un modelo de síntesis de voz (text-to-speech) en formato ONNX, exportado y destilado a partir de Kokoro-82M (hexgrad/Kokoro-82M) por el usuario aloobun. Su propósito es generar audio hablado en inglés con una voz sintética inspirada en la narración de David Attenborough, entrenada sobre el dataset sintético VoN del mismo autor. El modelo se distribuye como un export ONNX para su uso con onnxruntime y ocupa aproximadamente 0,2 GB en el repositorio.

Se trata de un proyecto experimental y ligero, orientado a la inferencia local de bajo coste y a la clonación de voz sintética. La relevancia actual radica en su tamaño reducido (derivado de un modelo base de 82 millones de parámetros) y en su empaquetado ONNX, que facilita el despliegue en entornos sin GPU dedicada. No obstante, el propio autor advierte de que la calidad es irregular y de que el dataset de entrenamiento aún no está bien curado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Kokoro-82M (modelo TTS neuronal), exportada a ONNX |
| Parametros totales | 82 M (modelo base Kokoro-82M); parametros del estudiante destilado no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | No disponible (export ONNX; cuantizaciones concretas no especificadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (librería onnxruntime) |
| Frecuencia de muestreo de salida | 24 kHz, mono, PCM de 16 bits |
| Tamano del repositorio | 0,2 GB |
| Modelo base | hexgrad/Kokoro-82M |
| Dataset de entrenamiento | aloobun/VoN (datos de voz sintética) |

## Arquitectura y entrenamiento

VoN-TTS es un modelo estudiante destilado de Kokoro-82M y exportado a ONNX para inferencia con onnxruntime. Kokoro-82M es un modelo TTS neuronal compacto de 82 millones de parámetros; la destilación produce un estudiante orientado a la generación de una voz concreta (inspirada en la narración de David Attenborough). No se dispone de detalles sobre el número de tokens de audio, la composición exacta del dataset VoN ni sobre el proceso de destilación (funciones de pérdida, épocas, hardware).

El entrenamiento se realizó sobre el dataset sintético VoN (aloobun/VoN), compuesto por datos de voz generados artificialmente. El autor señala que el modelo emplea fonemas en inglés del proyecto misaki y que la calidad es irregular, especialmente en diptongos, atribuyéndolo a limitaciones del conjunto de fonemas EN de misaki. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales.

## Capacidades

- Generación de voz (text-to-speech) en inglés a partir de texto.
- Salida de audio a 24 kHz, mono, PCM de 16 bits.
- Voz sintética inspirada en la narración de David Attenborough (clonación de estilo de voz).
- Inferencia mediante onnxruntime, sin necesidad de framework de deep learning completo.
- Modelo ligero (repo de 0,2 GB) apto para ejecución en CPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del inglés.
- No se documentan modos especiales (thinking, visión, audio de entrada).

## Casos de uso

- Narración de contenido divulgativo en inglés: el modelo puede generar locuciones con un estilo de documental de naturaleza, adecuado para vídeos o audiolibros experimentales donde se busque una voz grave y pausada.
- Prototipado de asistentes de voz locales: al ejecutarse con onnxruntime y ocupar 0,2 GB, puede integrarse en aplicaciones de escritorio o dispositivos embebidos para leer respuestas de texto en inglés sin depender de la nube.
- Generación de audio para pruebas de accesibilidad: permite crear clips de voz para validar interfaces de lectura en voz alta en inglés durante el desarrollo.
- Experimentación con destilación y export ONNX: sirve como referencia práctica para investigadores que quieran destilar modelos TTS de Kokoro-82M y exportarlos a ONNX.
- Generación de muestras sintéticas para datasets: el modelo puede producir audio etiquetado en inglés para aumentar corpus de entrenamiento de otros sistemas de voz, siempre que se respete la licencia MIT y las advertencias del autor.
- Demostraciones educativas de TTS ligero: útil en talleres o cursos para mostrar el flujo completo texto-fonemas-audio con un modelo de 82 M de parámetros.
- Creación de contenido de ficción o parodia claramente etiquetado: el autor permite usos personales y de demostración, siempre que no se suplante la identidad real de David Attenborough.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un export ONNX de un modelo de 82 M de parámetros y un repositorio de 0,2 GB, es plausible su ejecución en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (CUDA o DirectML) podría acelerar la inferencia, pero no hay datos publicados.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer, e incluso en CPU, dado el tamaño reducido.
- Opciones de despliegue: onnxruntime (librería declarada). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS ONNX).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoN-TTS | 82 M (base Kokoro-82M) | No aplica (TTS) | Sin benchmarks publicados | MIT | Hugging Face (aloobun/VoN-TTS) |
| Kokoro-82M | 82 M | No aplica (TTS) | Sin datos en esta ficha | Apache 2.0 (según model card de Kokoro, no verificada aquí) | Hugging Face (hexgrad/Kokoro-82M) |
| Otros TTS ligeros (p. ej. Piper, VITS) | Variable (decenas de M) | No aplica (TTS) | No disponible en esta ficha | Variable | Variable |

La comparativa se limita al modelo base Kokoro-82M, del que VoN-TTS es un estudiante destilado y exportado a ONNX. No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Calidad irregular: el autor reconoce que a veces suena bien y otras parece "leer inglés por primera vez", especialmente en diptongos, por limitaciones de los fonemas EN de misaki.
- Dataset de entrenamiento sintético y no curado: el propio autor indica que planea construir un dataset mejor curado; el modelo es un experimento.
- Riesgo de uso indebido de la voz: la voz está inspirada en David Attenborough; el modelo no está afiliado ni autorizado por él, y el audio generado no debe presentarse como su discurso real.
- Restricción ética del autor: no debe usarse para suplantar a David Attenborough ni para engañar a nadie; el usuario es responsable del uso del audio generado.
- Idioma único: solo inglés; no hay soporte multilingüe documentado.
- Sin benchmarks: no hay métricas objetivas de calidad (MOS, WER, etc.) publicadas.
- Licencia MIT: permite uso comercial, pero las advertencias éticas del autor sobre la voz sintética deben respetarse.
- Sin datos de cuantización ni de latencia: no se puede estimar con precisión el rendimiento en producción.
- Proyecto de baja adopción: 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aloobun/VoN-TTS
- Dataset VoN: https://huggingface.co/datasets/aloobun/VoN
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio misaki (fonemas EN): https://github.com/hexgrad/misaki
- Referencia a la narración de David Attenborough citada en la model card: https://youtube.com/shorts/Kdu8LvM_EAI
