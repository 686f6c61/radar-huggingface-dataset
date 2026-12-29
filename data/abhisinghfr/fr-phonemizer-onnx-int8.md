# abhisinghfr/fr-phonemizer-onnx-int8

## Resumen

`fr-phonemizer-onnx-int8` es una versión cuantizada a 8 bits en formato ONNX del modelo `Cnam-LMSSC/wav2vec2-french-phonemizer`, desarrollado originalmente por el laboratorio Cnam-LMSSC. La conversión y la cuantización las ha realizado el usuario de Hugging Face `abhisinghfr`; no se ha reentrenado ni ajustado con datos adicionales, por lo que todos los méritos del modelo base corresponden a sus autores originales.

El modelo resuelve una tarea concreta: convertir audio de voz en francés en una secuencia de fonemas en Alfabeto Fonético Internacional (IPA). Se basa en la arquitectura wav2vec2 y se distribuye únicamente en formato ONNX para su ejecución con ONNX Runtime, lo que facilita su despliegue en entornos sin PyTorch.

Su relevancia radica en la eficiencia: la cuantización int8 de los pesos de las capas MatMul reduce el tamaño del fichero de 377,9 MB a 122,3 MB y el tiempo de inferencia de una grabación de 2 s de 88 ms a 58 ms, manteniendo un error fonético (PER) de 4,95 % frente al 4,97 % del modelo de 32 bits, con una diferencia no medible estadísticamente. Requiere audio de entrada a 16 kHz mono; otra frecuencia de muestreo produce fonemas incorrectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer para representaciones de audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica de pesos MatMul, por canal |
| Idiomas soportados | frances (`fr`) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecucion con ONNX Runtime) |

## Arquitectura y entrenamiento

El modelo base es `Cnam-LMSSC/wav2vec2-french-phonemizer`, un wav2vec2 entrenado para la transcripción fonética en francés. La model card de esta versión indica explícitamente que los pesos solo se convirtieron a ONNX y se cuantizaron, sin entrenamiento adicional; por tanto, los detalles de datos de entrenamiento, composición del dataset y posibles ajustes por RLHF o DPO deben consultarse en la ficha del modelo original, que no se reproduce aquí.

El proceso de cuantización consistió en exportar a ONNX con `optimum-cli` y aplicar cuantización dinámica con `onnxruntime.quantization.quantize_dynamic` sobre operadores `MatMul`, con `per_channel=True` y `weight_type=QuantType.QInt8`. Las capas convolucionales se mantienen deliberadamente en 32 bits: cuantizarlas también reduce el fichero a 95,5 MB pero eleva el PER al 19,47 % y empeora el tiempo de inferencia (134 ms para 2 s y 654 ms para 10 s frente a 58 ms y 305 ms del modelo int8 publicado).

## Capacidades

- Conversión de voz en francés a fonemas IPA a nivel de pronunciación.
- Entrada de audio en formato 16 kHz mono; frecuencia de muestreo distinta genera resultados incorrectos.
- Inferencia mediante ONNX Runtime, con dependencias de Python limitadas (`onnxruntime`, `transformers`, `huggingface_hub`, `numpy`).
- No realiza reconocimiento de texto ni transcripción ortográfica: la salida es una secuencia de fonemas.
- No dispone de tool calling, capacidades de agente, visión, audio multi-lenguaje ni modo de razonamiento explícito.
- Capacidad multilingüe: únicamente francés.

## Casos de uso

- Normalización fonética de corpus de voz en francés: convertir grabaciones de estudio a transcripciones IPA para entrenar modelos de texto-a-voz (TTS) o de conversión grafema-fonema, con 58 ms por clip de 2 s en CPU.
- Evaluación de pronunciación en herramientas educativas: comparar los fonemas predichos con una referencia eSpeak NG para detectar desviaciones; el modelo base está avaluado contra eSpeak NG, aunque esta versión no se ha probado con hablantes no nativos.
- Análisis de corpus lingüísticos: procesar horas de audio transcrito para extraer inventarios fonéticos o realizar estudios de variación dialectal en francés.
- Integración en aplicaciones sin GPU: la naturaleza ONNX int8 permite desplegar el phonemizer en servidores con CPU (Intel i7-14650HX con 4 hilos es el entorno de referencia) con un consumo que ronda los 836 MB de pico de memoria.
- Escucha activa y sistemas de asistencia: extraer fonemas de comandos de voz cortos para confirmar la pronunciación antes de ejecutar una acción, dado el bajo coste computacional.
- Control de calidad en pipelines de ASR: usar los fonemas como representación intermedia para verificar la coherencia de transcripciones o alinear audio y texto a nivel de sonido.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset Google FLEURS francés, `fr_fr`, split `validation`, 289 grabaciones, 137 frases distintas, 25.856 sonidos esperados):

| Metrica | 32-bit ONNX | int8 (este repo) | int8 con Conv (no publicado) |
|---|---|---|---|
| PER frente a eSpeak NG | 4,97 % | **4,95 %** | 19,47 % |
| `ʁ` omiso o cambiado (de 1966) | 30 (1,53 %) | 29 (1,48 %) | 296 (15,06 %) |
| Tamaño de fichero | 377,9 MB | 122,3 MB | 95,5 MB |
| Tiempo para clip de 2 s | 88 ms | 58 ms | 134 ms |
| Tiempo para clip de 10 s | 423 ms | 305 ms | 654 ms |
| Memoria pico | 1203 MB | 836 MB | 816 MB |

Notas del autor: la diferencia de PER entre 32 bits e int8 es de −0,02 puntos (intervalo de confianza del 95 %: −0,13 a +0,08), considerada no medible. Las salidas no son idénticas: el 0,74 % de los sonidos difiere del modelo de 32 bits. Los fonemas esperados provienen de eSpeak NG, no de anotación humana; los espacios se ignoran y `œ̃` y `ɛ̃` cuentan como el mismo sonido, por lo que estas tasas no son comparables con las de la ficha del modelo original. Tiempos medidos con Intel i7-14650HX, 4 hilos, ONNX Runtime 1.32.0.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no aplicar a esta tarea.

## Requisitos de hardware

- VRAM estimada: no aplica inferencia en GPU de forma nativa por el momento; el modelo está validado en CPU con ONNX Runtime.
- Memoria de sistema pico: 836 MB en int8 (frente a 1203 MB de la versión de 32 bits).
- GPU recomendadas: no se especifican en la información disponible; cualquier GPU compatible con ONNX Runtime (con proveedor CUDA o CPU) podría ejecutarlo, aunque el autor no aporta mediciones.
- Cabe en hardware consumer: sí, ejecuta íntegramente en CPU. Los tiempos de referencia son de un Intel i7-14650HX con 4 hilos (58 ms para 2 s de audio, 305 ms para 10 s).
- Opciones de despliegue: ONNX Runtime (probado con la versión 1.32.0); se proporciona un `example.py` en el repositorio. No se documenta uso con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 58 ms para 2 s de audio y 305 ms para 10 s en el entorno de referencia; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| `abhisinghfr/fr-phonemizer-onnx-int8` (este) | no disponible | no disponible | PER 4,95 % (FLEURS dev, eSpeak NG) | MIT | ONNX int8 | Hugging Face |
| `Cnam-LMSSC/wav2vec2-french-phonemizer` (base) | no disponible | no disponible | PER 4,97 % (FLEURS dev, eSpeak NG, según evaluación de este repo) | MIT | safetensors/PyTorch (presumiblemente) | Hugging Face |
| Versión ONNX 32 bits de este modelo | no disponible | no disponible | PER 4,97 %, 377,9 MB, 88 ms / 2 s | MIT | ONNX 32 bits | No publicada como repo separado |

No se dispone de información sobre modelos comparables de phonemización francesa con cuantización int8 en la documentación proporcionada.

## Limitaciones y advertencias

- Solo admite francés; el audio en otro idioma o con acento no nativo no está cubierto.
- Requiere entrada a 16 kHz mono; otras frecuencias de muestreo producen fonemas erróneos sin aviso.
- No se ha probado con estudiantes de francés ni con hablantes no nativos, por lo que su rendimiento en esos casos es desconocido.
- Los fonemas de referencia provienen de eSpeak NG y no de anotación humana; las métricas no son directamente comparables con otras del modelo original.
- La cuantización int8 introduce diferencias en el 0,74 % de los sonidos frente al modelo de 32 bits; en aplicaciones sensibles puede ser relevante.
- El modelo no ha sido entrenado adicionalmente en esta versión; todas las limitaciones y sesgos del modelo base aplican.
- Licencia MIT, sin restricciones de uso comercial declaradas; se debe conservar la atribución a Cnam-LMSSC.
- No hay métricas de rendimiento en GPU, por lo que el despliegue optimizado en acelerador no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abhisinghfr/fr-phonemizer-onnx-int8
- Modelo base: https://huggingface.co/Cnam-LMSSC/wav2vec2-french-phonemizer
- Dataset de evaluacion (FLEURS): https://huggingface.co/datasets/google/fleurs
- Script de ejemplo (`example.py`): https://huggingface.co/abhisinghfr/fr-phonemizer-onnx-int8/blob/main/example.py
