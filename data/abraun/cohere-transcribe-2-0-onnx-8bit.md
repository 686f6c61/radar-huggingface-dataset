# abraun/cohere-transcribe-2.0-onnx-8bit

## Resumen

Cohere Transcribe 2.0 (2B) en formato ONNX de 8 bits es una cuantización del modelo de reconocimiento automático del habla desarrollado por CohereLabs, publicada por el usuario abraun. El modelo base resuelve la transcripción de audio a texto (ASR) y esta cuantización está específicamente optimizada para inferencia en CPU mediante ONNX Runtime, reduciendo el peso del repositorio a 3,0 GB y permitiendo ejecución con unos 3 GB de memoria a 2 hilos.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo ASR de 2B parámetros en hardware sin GPU, con una degradación de precisión declarada nula respecto al modelo completo en las pruebas realizadas sobre audio telefónico en inglés (8 kHz): 7,2 errores por cada 100 palabras en acentos, 7,4 en general y 8,2 en call center, con 80 de 120 palabras deletreadas correctamente.

La cuantización aplica int8 dinámico a todos los pesos y un tratamiento especial (MatMulNBits de 8 bits en bloques de 32, accuracy_level 4) a los pesos `down_proj` de las capas feed-forward, cuyos canales de entrada presentan una disparidad de magnitud de 30-40x que el int8 dinámico simple maneja mal. El modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para reconocimiento automático del habla (ASR), exportado a ONNX |
| Parametros totales | 2B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámico (una escala por columna de salida); MatMulNBits 8 bits en bloques de 32 para `down_proj` |
| Idiomas soportados | no disponible en la model card (probado en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automático del habla de 2B parámetros de CohereLabs, del que esta ficha no dispone de detalles de arquitectura interna, composición del dataset ni proceso de entrenamiento (RLHF, DPO u otros). La información proporcionada solo describe el proceso de cuantización, no el entrenamiento del modelo original.

La innovación técnica documentada es la estrategia de cuantización: se aplica int8 dinámico con una escala por columna de salida a todos los pesos, pero los pesos `down_proj` de las capas feed-forward se cuantizan con MatMulNBits de 8 bits en bloques de 32 con accuracy_level 4. El motivo declarado es que la entrada de esas capas tiene unos pocos canales con magnitudes 30-40 veces superiores al resto, lo que el int8 dinámico plano gestiona deficientemente. El resultado conserva los mismos nombres de fichero, entradas y salidas que la exportación int8 de Masterx, lo que facilita la sustitución directa.

## Capacidades

- Transcripción de audio a texto (ASR) sobre audio de calidad telefónica (8 kHz) y presumiblemente otras calidades, aunque solo se documentan pruebas a 8 kHz.
- Manejo de acentos y audio de call center, con tasas de error declaradas de 7,2 y 8,2 palabras erróneas por cada 100 respectivamente.
- Reconocimiento de deletreo: 80 de 120 palabras deletreadas correctamente en las pruebas.
- Inferencia en CPU sin GPU mediante ONNX Runtime.
- No se documentan capacidades de tool calling, agentes, visión, audio multilingüe ni modo de razonamiento.
- No se documenta soporte multilingüe; las pruebas son en inglés.

## Casos de uso

- Transcripción de llamadas de atención al cliente: el modelo está probado específicamente en audio de call center (8,2 palabras erróneas por 100) y puede procesar turnos de conversación de forma secuencial con 1,2 s por turno a 2 hilos, adecuado para análisis de calidad y generación de actas.
- Subtitulado y transcripción de reuniones en servidores sin GPU: al ejecutarse en CPU con 3 GB de memoria, se puede desplegar en instancias modestas de cloud o en equipos de sobremesa para transcribir grabaciones por lotes.
- Procesamiento por lotes de archivos de audio telefónico: la cuantización int8 reduce el coste de memoria y permite ejecutar varias instancias en paralelo en un mismo servidor CPU para transcribir grandes volúmenes.
- Sistemas de dictado o notas de voz: con 1,2 s por turno en 2 hilos, es viable para aplicaciones de transcripción de mensajes de voz en entornos de escritorio.
- Análisis de conformidad y auditoría de grabaciones: la transcripción de audio de call center permite alimentar pipelines de búsqueda y cumplimiento normativo sobre conversaciones grabadas.
- Prototipado y evaluación de ASR en local: al ser Apache 2.0 y ONNX, sirve para integrar transcripción en prototipos sin depender de APIs externas ni de GPU.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las pruebas del autor sobre audio telefónico inglés (8 kHz) con ONNX Runtime, comparando con el modelo completo:

| Metrica | Resultado (int8 ONNX) | Modelo completo |
|---|---|---|
| Acentos (palabras erróneas por 100) | 7,2 | 7,2 |
| General (palabras erróneas por 100) | 7,4 | 7,4 |
| Call center (palabras erróneas por 100) | 8,2 | 8,2 |
| Deletreo (aciertos de 120) | 80 | no disponible |
| Latencia por turno (2 hilos) | 1,2 s | no disponible |
| Memoria | 3 GB | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER sobre LibriSpeech u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para CPU. Memoria RAM estimada: unos 3 GB según las pruebas del autor.
- GPU recomendadas: no disponibles; el formato ONNX int8 está orientado a CPU, aunque ONNX Runtime puede ejecutarse sobre GPU si se configura el proveedor correspondiente.
- Cabe en cualquier equipo consumer con al menos 3 GB de RAM libre; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (probado por el autor); compatible con otros runtimes que acepten ONNX int8, aunque no se documentan.
- Latencia y throughput: 1,2 s por turno con 2 hilos de CPU, según las pruebas del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| abraun/cohere-transcribe-2.0-onnx-8bit | 2B | no disponible | ONNX int8 | Apache 2.0 | Optimizado para CPU, 3 GB RAM |
| CohereLabs/cohere-transcribe-2.0 | 2B | no disponible | no disponible | Apache 2.0 | Modelo base de referencia |
| Masterx/cohere-transcribe-2.0-ONNX | 2B | no disponible | ONNX | no disponible | Exportación int8 previa citada por el autor |

No se dispone de información sobre otros modelos ASR comparables (Whisper, etc.) en la documentación proporcionada; los datos de rendimiento solo permiten comparar esta cuantización con el modelo completo.

## Limitaciones y advertencias

- Solo se documentan pruebas en inglés y audio de 8 kHz; el rendimiento en otros idiomas o calidades de audio no está verificado.
- No se documentan sesgos conocidos, pero al ser un modelo ASR entrenado sobre datos no descritos, puede presentar sesgos de acento, género o dialecto no cuantificados.
- Riesgo de alucinación en transcripciones: no se documenta el comportamiento ante silencios, ruido o audio ininteligible.
- La cuantización int8 puede degradar el rendimiento fuera de las condiciones probadas (audio telefónico inglés); el autor solo garantiza paridad en ese dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria independiente.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base CohereLabs/cohere-transcribe-2.0.
- El autor de la cuantización no es CohereLabs; no hay garantía de soporte oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abraun/cohere-transcribe-2.0-onnx-8bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Exportación ONNX de referencia: https://huggingface.co/Masterx/cohere-transcribe-2.0-ONNX (commit 4d89833a citado en la model card)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
