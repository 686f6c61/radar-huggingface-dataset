# ideaplexa/parakeet-tdt-0.6b-v3-onnx-u8-voicetypr

## Resumen

Parakeet TDT 0.6B V3 ONNX u8 Voicetypr es una conversión cuantizada del modelo de reconocimiento automático del habla (ASR) NVIDIA Parakeet TDT 0.6B V3, publicada por IdeaPlexa bajo la marca Voicetypr. El modelo original emplea la arquitectura Parakeet con decodificador Token-and-Duration Transducer (TDT) y 0,6 mil millones de parámetros; esta derivada lo convierte a formato ONNX y aplica cuantización dinámica selectiva a INT8 sobre un subconjunto de matrices de pesos, manteniendo el resto en float32.

La relevancia de esta versión radica en su orientación a inferencia en CPU: con un paquete de tres ficheros que suma 948.100.165 bytes (aproximadamente 0,9 GB), se carga mediante el cargador TDT sin modificar de parakeet-rs y ofrece una reducción de WER y de tiempo de procesado frente a una exportación INT8 pública de referencia en las pruebas del autor. No se ha realizado entrenamiento ni ajuste fino alguno; el tokenizador y el vocabulario son idénticos a los del modelo original.

La ficha se centra en los datos verificables publicados por el autor: evaluación sobre 100 clips públicos de Google FLEURS en inglés, alemán, español y polaco, y resultados de rendimiento medidos con ONNX Runtime en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet con decodificador Token-and-Duration Transducer (TDT) (según modelo base) |
| Parametros totales | 0,6B (según nomenclatura del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización dinámica INT8 selectiva (subconjunto de matrices de pesos en 8 bits; resto en float32) |
| Idiomas soportados | Evaluado en inglés, alemán, español y polaco; conjunto completo de idiomas no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (tres ficheros, 948.100.165 bytes en total) |

## Arquitectura y entrenamiento

El modelo deriva de NVIDIA Parakeet TDT 0.6B V3, revisión `541d1f99c6b0c3cd0b11a95167540bb8edefd82b`, cuyo checkpoint fuente es `parakeet-tdt-0.6b-v3.nemo` con SHA-256 `3cbdc85877e668ca7b82d0d56770eb1fac76691f55d6b97545e8d61ca588d10d`. La conversión a ONNX se realizó a través de NVIDIA NeMo. Sobre el grafo resultante se aplicó cuantización dinámica selectiva: un conjunto elegido de matrices de pesos pasa a 8 bits mientras el resto permanece en float32. No se utilizó voz de calibración ni entrenamiento adicional, y el tokenizador y el vocabulario no se modificaron.

El paquete de tres ficheros se carga con el cargador TDT sin cambios de parakeet-rs 0.3.8 y se ejecuta con ONNX Runtime 1.28.0 (API 28) u ort 2.0.0-rc.13 sobre el proveedor de ejecución de CPU, con marcas de tiempo por palabra activadas. El autor indica que el texto de salida en la nube coincide en 100/100 clips al comparar uno y dos hilos y antes y después del empaquetado final.

## Capacidades

- Reconocimiento automático del habla en formato ONNX para inferencia en CPU.
- Marcas de tiempo a nivel de palabra (word timestamps) activadas durante las pruebas.
- Carga directa mediante el cargador TDT existente de parakeet-rs 0.3.8.
- Ejecución con ONNX Runtime en proveedor de CPU, con control de hilos intra-operación.
- Compatibilidad de tokenizador y vocabulario con el modelo base NVIDIA Parakeet TDT 0.6B V3.
- Evaluado en cuatro idiomas: inglés, alemán, español y polaco.
- No se documentan capacidades de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Transcripción en servidores sin GPU: al ejecutarse sobre el proveedor de CPU de ONNX Runtime con 0,9 GB de paquete, encaja en instancias cloud estándar como la AMD EPYC empleada por el autor, con tiempos de procesado por audio de 0,07219 frente a 0,08025 del control.
- Dictado en portátiles y equipos de escritorio: probado en Windows con un Ryzen 7 5825U y 8 hilos intra-operación, con relación de procesado/audio de 0,0759, lo que permite usar el modelo en hardware consumer sin GPU dedicada.
- Subtitulado con marcas de tiempo: las marcas por palabra activadas en las pruebas permiten generar subtítulos alineados temporalmente con el audio.
- Integración en aplicaciones Rust mediante parakeet-rs: el paquete se carga con el cargador TDT sin modificar de parakeet-rs 0.3.8, lo que simplifica su incorporación a pipelines existentes de ese ecosistema.
- Procesamiento por lotes de audio multilingüe en inglés, alemán, español y polaco, idiomas sobre los que el autor ha verificando el comportamiento con WER de 5,73% a 5,81% en bruto en sus pruebas.
- Despliegue con requisitos de huella reducida: frente a los 32 bits completos, la cuantización selectiva INT8 mueve un paquete de 948.100.165 bytes, adecuado para entornos con RAM y disco limitados.
- Alternativa a exportaciones INT8 públicas: en las mediciones del autor sobre 100 clips de FLEURS, reduce WER bruto de 8,94% a 5,81% (Linux) y de 8,77% a 5,73% (Windows) frente al control.

## Benchmarks y rendimiento

Evaluación del autor sobre 100 clips públicos del test de Google FLEURS (25 de inglés, alemán, español y polaco), sin grabaciones sintéticas ni privadas. Control: una exportación INT8 pública ampliamente usada del mismo modelo.

| Ejecución | WER bruto candidato | WER bruto control | WER normalizado por números candidato | WER normalizado por números control | Tiempo de procesado |
|---|---:|---:|---:|---:|---|
| Linux AMD EPYC cloud, 2 hilos intra-op | 5,81% | 8,94% | 5,89% | 8,61% | Procesado/audio inicial 0,07219 vs 0,08025; ratios repetidos candidato/control 0,84–0,88 |
| Windows Ryzen 7 5825U, 8 hilos intra-op | 5,73% | 8,77% | 5,80% | 8,48% | Procesado/audio emparejado 0,0759 vs 0,0848; ratio 0,895 |

Notas metodológicas: el WER bruto aplica NFKC, minúsculas, eliminación de puntuación y símbolos y distancia de edición a nivel de palabra (2.270 palabras de referencia). El WER normalizado por números expande dígitos enteros a palabras cardinales según el idioma en ambos lados (2.310 palabras) y no constituye una normalización inversa contextual completa. En Windows, control y candidato se intercalaron dentro de un mismo proceso sobre los mismos clips. Los tiempos son de procesado, no de aplicación de extremo a extremo. El autor advierte que los resultados describen este conjunto reducido de cuatro idiomas y no suponen una garantía universal de precisión o velocidad.

## Requisitos de hardware

- VRAM: no aplica para la configuración probada, que usa el proveedor de CPU de ONNX Runtime; el paquete ONNX ocupa 948.100.165 bytes (aproximadamente 0,9 GB).
- GPU recomendadas: no se han publicado pruebas con GPU para esta derivada; el modelo está orientado a CPU.
- GPU consumer: no es el objetivo declarado; la evaluación se realizó en CPU (AMD EPYC en cloud y Ryzen 7 5825U en Windows).
- Opciones de despliegue: ONNX Runtime 1.28.0 (API 28) u ort 2.0.0-rc.13 con cargador TDT de parakeet-rs 0.3.8; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en AMD EPYC con 2 hilos intra-op, procesado/audio de 0,07219 frente a 0,08025 del control; en Ryzen 7 5825U con 8 hilos, 0,0759 frente a 0,0848 (ratio 0,895). Son tiempos de procesado, no de extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B V3 ONNX u8 Voicetypr (este) | 0,6B | no disponible | WER bruto 5,73–5,81% en 100 clips FLEURS (4 idiomas) | CC-BY-4.0 | Hugging Face, 0 descargas, 0 likes |
| nvidia/parakeet-tdt-0.6b-v3 (modelo base) | 0,6B | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face, revisión `541d1f99c6b0c3cd0b11a95167540bb8edefd82b` |
| Exportación INT8 pública de control del mismo modelo | 0,6B | no disponible | WER bruto 8,94% (Linux) y 8,77% (Windows) en los mismos clips | no disponible | pública, sin identificador en la información proporcionada |
| Otros modelos ASR de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se ha realizado entrenamiento ni ajuste fino: cualquier mejora observada procede de la conversión ONNX y de la cuantización selectiva, no de datos nuevos.
- La cuantización dinámica no usó voz de calibración, por lo que el comportamiento fuera de los cuatro idiomas evaluados no está documentado.
- Los resultados de WER y de tiempo provienen de 100 clips de FLEURS en inglés, alemán, español y polaco; el autor indica explícitamente que no constituyen garantía universal de precisión ni de velocidad.
- Riesgo de alucinación y sesgos del modelo no están analizados en la información proporcionada.
- La licencia CC-BY-4.0 exige atribución, enlace a la licencia y aviso de modificaciones al redistribuir; no se implica respaldo de NVIDIA.
- Es un derivado modificado del modelo de NVIDIA; se recomienda conservar la referencia al checkpoint fuente y su SHA-256.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, sin validación independiente publicada.
- Los tiempos reportados son de procesado, no de extremo a extremo de una aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ideaplexa/parakeet-tdt-0.6b-v3-onnx-u8-voicetypr
- Modelo base NVIDIA Parakeet TDT 0.6B V3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3/tree/541d1f99c6b0c3cd0b11a95167540bb8edefd82b
- Colección Voicetypr Optimized ASR Models: https://huggingface.co/collections/ideaplexa/voicetypr-optimized-asr-models-6b36e867852378cf860418fd
- Sitio del autor: https://voicetypr.com
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Cargador TDT de parakeet-rs: no disponible (no se proporciona enlace)
