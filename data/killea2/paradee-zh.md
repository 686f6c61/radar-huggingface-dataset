# Killea2/paradee-zh

## Resumen

paradee-zh es un modelo de texto a voz (TTS) para mandarín, distribuido como grafo ONNX de tamano reducido y desarrollado por el usuario Killea2. Se trata de una destilación no oficial del modelo docente `hexgrad/Kokoro-82M-v1.1-zh` aplicando el método Paradee. El artefacto recomendado, `paradee_int8_hybrid.onnx`, ocupa 9,08 MB y sintetiza una unica voz femenina (`zf_001`) a 24 kHz.

El modelo no consume caracteres, sino identificadores de fonemas, y se acompana de un frontend (G2P) incluido en el paquete `paradee-zh` de PyPI, que gestiona la segmentacion de frases, el troceado en bloques de 512 fonemas y una tabla curada de anulacion de ambiguedades (polifonía) en mandarín. Su relevancia practica reside en el despliegue extremadamente ligero: el grafo híbrido combina matrices grandes en INT8 con la cabeza de sintesis y la ruta de duracion en FP16, permitiendo sintesis por encima de 80x tiempo real en un solo hilo de CPU.

La calidad se reporta frente al modelo docente mediante metricas objetivas (UTMOS y CER) sobre conjuntos de evaluacion, no mediante evaluacion humana. La licencia es Apache-2.0 y el repositorio incluye los avisos de atribucion correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para TTS exportada a ONNX (arquitectura interna detallada no disponible) |
| Parametros totales | No disponible (tamano del grafo recomendado: 9,08 MB; referencia FP32: 34,78 MB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (frontend con troceado en bloques de 512 fonemas) |
| Tipos de cuantizacion | FP32 (`paradee.onnx`), INT8 (`paradee_int8.onnx`), hibrida INT8/FP16 (`paradee_int8_hybrid.onnx`) |
| Idiomas soportados | Mandarín (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es el resultado de una destilación del docente `hexgrad/Kokoro-82M-v1.1-zh` mediante el método Paradee. La arquitectura interna del docente no se detalla en la informacion disponible; lo relevante del artefacto es su exportacion a ONNX con nombres de entrada y salida concretos: `input_ids` (int64, enmarcado con BOS/EOS), `speed` (float32) y `voice` (int64, con `0` correspondiente a `zf_001`), y salida `waveform` en float32 a 24 kHz.

Respecto a la cuantizacion, el archivo recomendado `paradee_int8_hybrid.onnx` mantiene la ruta de duracion y partes seleccionadas de la cabeza de sintesis en FP16, mientras que las matrices grandes se almacenan en INT8. La variante `paradee_int8.onnx` (8,46 MB) es la mas pequena, pero el autor indica que fallo la prueba de duracion a un factor de velocidad de `0,8x`. El frontend de entrada (G2P, segmentacion y override de polifonía) se encapsula en el paquete `paradee-zh`, que usa el modelo `misaki` `ZHG2P(version="1.1")` y una tabla de anulacion en dos capas validada или sentence-by-sentence frente al conjunto de prueba `g2pM` (10.254 frases) con una puerta de regresion. No se detallan datos sobre numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Sintesis de voz a texto (TTS) en mandarín con una unica voz femenina (`zf_001`) a 24 kHz.
- Entrada basada en fonemas (identificadores de fonemas), no en caracteres directamente.
- Control de velocidad mediante la entrada `speed`.
- Anulacion de polifonía en mandarín con una tabla curada en dos capas (pins de palabras y prioridades de caracteres) verificada frente a un benchmark de 10.254 frases.
- Frontend G2P/segmentacion embebido en el paquete `paradee-zh` para uso coherente en Python, navegador y escritorio.
- No soporta generacion de texto, vision, tool calling, agentes ni multilingüismo fuera de mandarín.

## Casos de uso

- **Pronunciacion de diccionarios y entrenamiento linguistico**: el modelo alimenta la pronunciacion del diccionario chino de la aplicacion VocabDict (desktop, movil y navegador) gracias a la anulacion curada de polifonía, que evita errores frecuentes en palabras compuestas.
- **Sintesis en tiempo real sobre CPU**: con mas de 80x tiempo real en un solo hilo de CPU, resulta adecuado para servidores sin GPU y para aplicaciones de escritorio que requieren audio local y sin conexion.
- **Despliegue en navegador cliente**: el wheel de Python puro y el grafo ONNX pequeno (9 MB) permiten ejecutar la demo web sin necesidad de servidor de inferencia.
- **Conversion de texto a audio en aplicaciones educativas**: lectura en voz alta de vocabulario, listas de palabras o ejercicios, segmentando frases y troceando en bloques de 512 fonemas.
- **Sistemas de accesibilidad y lectura asistida offline**: integracion en lectores de pantalla o herramientas de escritorio que necesitan voz local sin dependencias de red.
- **Pipeline de generacion de contenido con control de ritmo**: uso de la entrada `speed` para ajustar la velocidad de narracion a requisitos de duracion (con la variante hibrida validada en la puerta de duracion a 65 prompts y 3 velocidades).
- **Pruebas y prototipado de TTS ligero**: la variante FP32 de retorno (34,78 MB) permite validar sintesis de mayor fidelidad antes de pasar a la version cuantizada.

## Benchmarks y rendimiento

| Conjunto | Metrica | Student (paradee-zh) | Teacher (Kokoro-82M-v1.1-zh) |
|---|---|---|---|
| 36 prompts retenidos | UTMOS | 3,53 | 3,66 |
| 36 prompts retenidos | CER | 0,046 | 0,061 |
| 65 prompts independientes | UTMOS | 3,43 | 3,61 |
| 65 prompts independientes | CER | 0,062 | 0,076 |

- Velocidad: 82,5x tiempo real en un solo hilo de CPU sobre 65 WAV de envio.
- Puerta de duracion (65 prompts x 3 velocidades, `paradee_int8_hybrid.onnx`): deriva relativa p95 del 0,890 % y peor caso del 1,681 %. La variante `paradee_int8.onnx` fallo la puerta a `0,8x`.
- No se han publicado resultados de benchmarks de ASR como MMLU, HumanEval o GSM8K, que no aplican a un modelo TTS.

Estas son metricas de destilacion frente al docente; el autor aclara que no sustituyen a la escucha humana.

## Requisitos de hardware

- Inferencia en CPU: viable; 82,5x tiempo real en un solo hilo de CPU con el grafo híbrido de 9 MB.
- VRAM estimada: no requerida para CPU; en GPU el grafo de 9-35 MB supone un consumo despreciable (cifra detallada no disponible).
- GPU recomendadas: no se especifican en la informacion disponible; cualquiera con soporte ONNX Runtime puede ejecutarlo.
- Cabe en GPUs de consumidor y en entornos sin GPU: si, al tratarse de un grafo ONNX de menos de 35 MB.
- Opciones de despliegue: ONNX Runtime (Python, navegador y escritorio) a traves del paquete `paradee-zh` de PyPI; no se indican integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 82,5x tiempo real en un hilo de CPU; latencia absoluta no disponible.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paradee-zh | 9,08 MB (INT8 hibrido) | No disponible (bloques de 512 fonemas) | UTMOS 3,43-3,53; CER 0,046-0,062 | Apache-2.0 | Hugging Face, PyPI, demo web |
| Kokoro-82M-v1.1-zh (docente) | 82M | No disponible | UTMOS 3,61-3,66; CER 0,061-0,076 | No disponible en la informacion | Hugging Face |
| Paradee (metodo upstream) | No disponible | No disponible | No disponible | No disponible en la informacion | GitHub |

## Limitaciones y advertencias

- Unica voz (`zf_001`, femenina) y unico idioma (mandarín); no soporta otros idiomas ni voces adicionales.
- La entrada requiere fonemas generados por el frontend `ZHG2P(version="1.1")`; un G2P distinto puede degradar la pronunciacion.
- Riesgo de errores de polifonía fuera de la tabla curada; aunque se ha validado sobre 10.254 frases, la cobertura no es universal.
- La variante `paradee_int8.onnx` presenta deriva de duracion a `0,8x`; se recomienda la hibrida.
- Las metricas son objetivas (UTMOS/CER) y no sustituyen evaluacion perceptiva humana.
- Parte del corpus de entrenamiento proviene de contribuidores de Tatoeba bajo CC BY 2.0 FR, con atribucion por frase en el repositorio; hay que respetar los avisos `NOTICE` y `LICENSE.paradee`.
- El proyecto no esta afiliado al autor upstream de Paradee.
- No se dispone de datos sobre sesgos del modelo ni sobre seguridad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Killea2/paradee-zh
- GitHub: https://github.com/dotdotinteractive/paradee-zh
- Demo en vivo: https://dotdotinteractive.github.io/paradee-zh/
- Paquete PyPI `paradee-zh`: https://pypi.org/project/paradee-zh/
- Metodo Paradee: https://github.com/sahilmahendrakar/paradee
- Modelo docente: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Aplicacion VocabDict: https://vocabplayer.com/download
- Licencia CC BY 2.0 FR (Tatoeba): https://creativecommons.org/licenses/by/2.0/fr/
