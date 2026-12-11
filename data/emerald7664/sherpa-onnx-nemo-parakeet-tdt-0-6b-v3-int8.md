# Emerald7664/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8

## Resumen

Esta ficha describe el paquete `sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8`, una exportación a formato ONNX cuantizado en int8 del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt-0.6b-v3` de NVIDIA. Los pesos originales fueron entrenados por NVIDIA y el proyecto sherpa-onnx los exportó desde el checkpoint `.nemo` original para que puedan ejecutarse con su runtime ligero, sin depender del framework NeMo en producción. El resultado es un transductor offline completo (encoder, decoder y joiner) que procesa audio mono a 16 kHz en 25 idiomas europeos.

El modelo resuelve el problema de la transcripción multilingüe en local, con un tamaño de aproximadamente 0,6 mil millones de parámetros y un paquete int8 de unos 0,7 GB, lo que lo hace apto para despliegues en CPU, dispositivos de borde y contenedores sin GPU. Frente a la versión fp32 de referencia, la variante int8 reduce tamaño y latencia, a cambio de ligeras diferencias en la salida.

Su relevancia actual radica en que combina cobertura multilingüe amplia (incluido español) con un runtime C++/Python de bajo consumo, lo que permite integrar ASR de calidad en aplicaciones que no pueden asumir el coste de un servicio en la nube ni de un modelo grande en GPU. Conviene tener en cuenta que, según las mediciones del propio proyecto, esta versión v3 no es la más precisa en inglés ni en varias lenguas frente a las alternativas v2 y Ultra del mismo ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor NeMo con decodificación TDT (token-and-duration transducer); encoder, decoder y joiner |
| Parametros totales | Aproximadamente 0,6 mil millones (0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; se recomienda segmentar en fragmentos de 15-20 s) |
| Tipos de cuantizacion | int8 (paquete publicado); existe paquete fp32 de referencia |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC BY 4.0 (pesos de NVIDIA); código de sherpa-onnx bajo Apache-2.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`) más `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un transductor ASR de NeMo con decodificación TDT (token-and-duration transducer). Consta de tres componentes exportados de forma independiente: un encoder que procesa las características acústicas del audio de entrada, un decoder que modela el historial de tokens y un joiner que combina ambas representaciones y predice tanto el token como su duración. El metadato `url` del encoder incluye la marca `tdt`, lo que indica a sherpa-onnx que debe cargar el joiner como TDT y no como transductor plano. La entrada debe ser audio mono a 16 kHz.

Los pesos fueron entrenados por NVIDIA; la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o ajuste fino supervisado, por lo que esos datos figuran como no disponibles. La contribución del paquete es la exportación a ONNX y la cuantización int8, realizada por el proyecto sherpa-onnx mediante un script público (`scripts/nemo/parakeet-tdt-0.6b-v3/`) y un flujo de trabajo de GitHub Actions. La innovación técnica destacable es la decodificación TDT, que predice duraciones de token y reduce el número de pasos de decodificación frente a un transductor convencional.

## Capacidades

- Transcripción de voz a texto en 25 idiomas europeos, incluidos español, inglés, alemán, francés, italiano, portugués, neerlandés, polaco, rumano, sueco, ruso y ucraniano.
- Reconocimiento offline por lotes: procesa un clip completo de audio en una sola pasada, sin streaming.
- Entrada de audio mono a 16 kHz; el paquete incluye `test_wavs/` para validación rápida.
- Decodificación TDT con predicción de duración de token, lo que mejora la eficiencia del decodificador.
- Dos variantes de precisión: fp32 (referencia) e int8 (menor tamaño y mayor velocidad).
- Integración con el runtime sherpa-onnx en Python y C++ mediante `OfflineRecognizer.from_transducer`.
- No realiza identificación de idioma: transcribe, pero no informa de la lengua detectada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo convierte grabaciones mono a 16 kHz en texto en 25 idiomas; se recomienda segmentar el audio por silencios en fragmentos de 15-20 s para evitar la degradación observada en clips largos.
- Subtitulado automático de vídeo: se puede integrar en un pipeline que extraiga la pista de audio, la remuestree a 16 kHz y genere subtítulos con el paquete int8, apto para ejecución en CPU.
- Atención al cliente con transcripción local: permite procesar llamadas grabadas sin enviar audio a servicios externos, lo que ayuda a cumplir requisitos de privacidad.
- Dictado y accesibilidad: integración en aplicaciones de escritorio o móviles con sherpa-onnx para dictado por voz y generación de texto a partir de audio en tiempo casi real por lotes.
- Archivado y búsqueda de audio: transcripción masiva de un repositorio de grabaciones para indexar y buscar por contenido textual, aprovechando el bajo consumo del paquete int8.
- Investigación en ASR multilingüe: evaluación comparativa de sistemas de reconocimiento en 25 lenguas con un runtime común y reproducible.
- Despliegue en dispositivos de borde: el tamaño de 0,7 GB y la cuantización int8 permiten ejecutar el modelo en equipos sin GPU dedicada, como mini-PC o servidores modestos.

## Benchmarks y rendimiento

Resultados de WER (%) publicados por el proyecto sherpa-onnx sobre el split de test de FLEURS, con 300 clips deterministas por idioma, sin puntuación ni mayúsculas y con un único arnés de decodificación. Son mediciones propias del exportador, no del autor original, y no son directamente comparables con benchmarks publicados.

| Idioma | v3 (este paquete) | Ultra | v2 |
|---|---|---|---|
| Inglés | 11,16 | 8,56 (clips ≤15 s) | 6,48 |
| Alemán | 6,84 | 5,20 | No disponible |
| Francés | 8,69 | 7,48 | No disponible |
| Español | 4,55 | 3,81 | No disponible |

Clips cortos de inglés de 15 s o menos (282 clips): v2 6,42, v3 11,01, Ultra 8,56. En la prueba de estrés con audio largo (frases concatenadas de FLEURS en inglés con silencios de 0,2 s), la decodificación del clip completo alcanzó 66,50 % de WER en un clip de 184,6 s con +1645 MB de RSS sobre la línea base; la segmentación por silencios en fragmentos de 15 s redujo el WER a 14,91 % con +142 MB. Son mediciones comparativas en una única máquina Linux con CPU, no valores universales.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; el paquete int8 ocupa aproximadamente 0,7 GB en disco y el consumo de memoria en ejecución depende del tamaño del audio. En la prueba de estrés, la decodificación de un clip de 184,6 s añadió +1645 MB de RSS sobre la línea base.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU mediante sherpa-onnx. Cualquier GPU compatible con ONNX Runtime podría utilizarse, pero no hay datos publicados.
- GPU de consumo: no hay requisitos publicados; el tamaño del paquete permite ejecución en CPU en equipos convencionales.
- Opciones de despliegue: sherpa-onnx (Python y C++), con los ficheros `encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx` y `tokens.txt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles de forma cuantitativa; la model card solo indica que el paquete int8 es más pequeño y rápido que el fp32.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER inglés (FLEURS) | WER español (FLEURS) | Licencia | Formato |
|---|---|---|---|---|---|---|
| parakeet-tdt-0.6b-v3 int8 (este paquete) | ~0,6B | 25 | 11,16 | 4,55 | CC BY 4.0 | ONNX int8 |
| parakeet-tdt-0.6b-v2 | ~0,6B | Inglés | 6,48 | No disponible | CC BY 4.0 | ONNX (según proyecto) |
| parakeet-tdt-0.6b-v3 Ultra | No disponible | Multilingüe | 8,56 (clips ≤15 s) | 3,81 | CC BY 4.0 | ONNX (según proyecto) |

Los tres modelos pertenecen al mismo ecosistema y familia; v2 es la opción más precisa en inglés, mientras que Ultra supera a v3 en alemán, francés y español. v3 es la opción que cubre los 25 idiomas en un único paquete. No se dispone de datos de benchmarks de modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- El audio largo debe segmentarse por silencios en fragmentos de 15-20 s; la decodificación de un clip completo degrada gravemente el WER y aumenta el consumo de memoria. No deben usarse ventanas de longitud fija.
- El paquete int8 es más pequeño y rápido, pero su salida puede diferir ligeramente de la del paquete fp32 de referencia.
- El modelo transcribe pero no identifica el idioma detectado; no es un identificador de lengua.
- Las entradas de volumen muy bajo se ven afectadas por un problema del frontend registrado aguas arriba (k2-fsa/sherpa-onnx#4024); conviene normalizar la ganancia antes de la inferencia.
- El inglés es el idioma donde más difieren los tres modelos; si la precisión en inglés sobre enunciados largos es prioritaria, v2 es la opción recomendada.
- Riesgo de alucinación y errores en audio ruidoso o con acentos no representados en el entrenamiento; no se documentan sesgos específicos.
- Licencia CC BY 4.0: permite uso comercial con atribución a NVIDIA y al proyecto sherpa-onnx. NVIDIA no respalda este paquete exportado.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta el dimensionamiento en producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emerald7664/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8
- Modelo base de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Script de exportación: https://github.com/k2-fsa/sherpa-onnx/tree/master/scripts/nemo/parakeet-tdt-0.6b-v3
- Flujo de trabajo de exportación: https://github.com/k2-fsa/sherpa-onnx/blob/master/.github/workflows/export-nemo-parakeet-tdt-0.6b-v2.yaml
- Incidencia del frontend para audio de bajo volumen: https://github.com/k2-fsa/sherpa-onnx/issues/4024
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache-2.0 de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/blob/master/LICENSE
