# drakulavich/parakeet-tdt-0.6b-ultra-onnx

## Resumen
Este repositorio contiene una exportación a ONNX de Parakeet Ultra 0.6B, un modelo de reconocimiento automático del habla (ASR) derivado de nvidia/parakeet-tdt-0.6b-v3 mediante post-entrenamiento sobre la base de moondream/parakeet-ultra. Lo mantiene el usuario drakulavich como copia fijada para el proyecto kesha-voice-kit, con el fin de que las descargas ancladas sobrevivan a cambios en el repositorio original. El modelo emplea la arquitectura TDT (Token-and-Duration Transducer) de NVIDIA, con unos 0,6 mil millones de parámetros, y se distribuye en grafo ONNX listo para inferencia en CPU mediante ONNX Runtime.

El interés práctico reside en que permite transcripción de voz en local sin GPU, con variantes de cuantización propias del mantenedor que reducen el tiempo de carga y el tamaño de los pesos. El repositorio incluye tanto los ficheros fp32 originales (idénticos byte a byte a la revisión `99b09f030a5a6efeaa13cf2cf54592100ce2c3f1` del upstream Masterx/parakeet-tdt-0.6b-ultra-onnx) como dos artefactos adicionales: `encoder-model.int8.onnx` y `encoder-model.level2.onnx` con su fichero `.data`.

La licencia es CC-BY-4.0, heredada del upstream, y el tamaño total del repositorio es de 4,5 GB. No hay información publicada sobre el pipeline de Hugging Face ni sobre los idiomas soportados en la ficha, aunque las mediciones del mantenedor reportan evaluación en ruso e inglés.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) de NVIDIA Parakeet, exportada a ONNX |
| Parámetros totales | ~0,6 mil millones (según nombre del modelo y referencia a parakeet-tdt-0.6b-v3) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32 (original), int8 (cuantización dinámica de pesos MatMul y Conv), graph level 2 optimizado con pesos int8 |
| Idiomas soportados | no disponibles en la ficha; evaluado en `ru_ru` y `en_us` según mediciones del mantenedor |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder-model.onnx`, `encoder-model.int8.onnx`, `encoder-model.level2.onnx`, `decoder_joint-model.onnx`) |

## Arquitectura y entrenamiento
El modelo base es nvidia/parakeet-tdt-0.6b-v3, un modelo ASR con arquitectura Token-and-Duration Transducer (TDT), que predice simultáneamente tokens e intervalos de duración para transcribir audio. Sobre esa base, moondream/parakeet-ultra es el resultado de un post-entrenamiento sobre el checkpoint v3, manteniendo la misma arquitectura y tokenizador. La exportación a ONNX toma los grafos de istupakov/parakeet-tdt-0.6b-v3-onnx y sustituye cada inicializador por los pesos de Parakeet Ultra, re-plegando las BatchNorm en las convoluciones depthwise y reordenando las puertas LSTM al orden ONNX, de modo que nombres de ficheros, nombres de tensores, interfaces de entrada/salida y comportamiento en DirectML son idénticos al export v3.

El mantenedor añade dos variantes propias: `encoder-model.int8.onnx` (655 MB), cuantizado dinámicamente desde el encoder fp32 con pesos MatMul en int8 con signo de 7 bits y Conv en uint8 (excluyendo 29 nodos Conv de depthwise y pre-encode que permanecen en fp32), y `encoder-model.level2.onnx` + `.data` (grafo de 1 MB y pesos int8 de 654 MB), resultado de aplicar las optimizaciones de grafo de ONNX Runtime hasta nivel 2 para evitar recomputarlas en cada arranque. No hay datos publicados en la ficha sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades
- Reconocimiento automático del habla (ASR) offline en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Transcripción de audio en ruso e inglés según las mediciones reportadas (WER ~4,8% en FLEURS `ru_ru` y `en_us`).
- Inferencia de baja latencia en procesadores x86-64 con AVX-512, VNNI y AMX (296 ms para una petición de 10 s en Xeon con VNNI/AMX).
- Carga acelerada con `encoder-model.level2.onnx` (~0,6 s frente a 1,4–1,8 s en máquinas Linux de 4 núcleos).
- Compatibilidad con onnx-asr, WinSTT y ONNX Runtime (CPUExecutionProvider y DirectML en el export v3 original).
- No se han documentado capacidades de generación de texto, tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso
- Transcripción en local de notas de voz: el modelo se integra en herramientas de escritorio que pasan audio PCM al grafo ONNX y devuelven texto, con la variante int8 reduciendo el consumo de memoria y el tiempo de carga en equipos sin GPU.
- Subtitulado offline en ruso e inglés: puede usarse para generar subtítulos a partir de audio grabado en lotes, aprovechando que el encoder level2 mantiene el WER en ~4,8% y reduce la carga de inicialización en pipelines que abren y cierran sesiones con frecuencia.
- Asistentes de voz en servidores sin GPU: la ejecución íntegra en CPU con ONNX Runtime permite desplegar transcripción en máquinas Xeon con VNNI/AMX a 296 ms por petición de 10 s, adecuado para dictado por voz.
- Dictado en aplicaciones de accesibilidad: transcripción continua de voz a texto en tiempo real en equipos de usuario con CPU moderna, sin requerir aceleración gráfica.
- Integración en kits de voz open source como kesha-voice-kit: el repositorio existe precisamente para servir de fuente fijada y reproducible a este kit, garantizando hashes verificables (SHA-256 publicados para los artefactos int8 y level2).
- Evaluación comparativa de cuantizaciones ONNX: útil para ingenieros que quieran reproducir el recetario de cuantización dinámica (MatMul int8 con signo de 7 bits, Conv uint8) y medir el impacto en WER y latencia.
- Procesamiento por lotes de grabaciones de reuniones: al ser un modelo TDT de 0,6B y formato ONNX, puede ejecutarse en servidores de CPU de forma económica para transcribir horas de audio sin infraestructura GPU.

## Benchmarks y rendimiento
Los únicos datos de rendimiento disponibles proceden de las mediciones del mantenedor en el kit kesha, con WER sobre FLEURS:

| Prueba | Variante | WER |
|---|---|---|
| FLEURS `ru_ru` (con AVX-512) | `encoder-model.int8.onnx` | 4,77% |
| FLEURS `ru_ru` (con AVX-512) | `encoder-model.level2.onnx` | 4,76% |
| FLEURS `ru_ru` (sin AVX-512) | `encoder-model.int8.onnx` | 4,82% |
| FLEURS `ru_ru` (sin AVX-512) | `encoder-model.level2.onnx` | 4,83% |
| FLEURS `en_us` (con AVX-512) | `encoder-model.int8.onnx` | 4,84% |
| FLEURS `en_us` (con AVX-512) | `encoder-model.level2.onnx` | 4,85% |
| FLEURS `en_us` (sin AVX-512) | `encoder-model.int8.onnx` | 4,92% |
| FLEURS `en_us` (sin AVX-512) | `encoder-model.level2.onnx` | 4,89% |

Además, la revisión anterior del int8 (`2358d15a`) reportó, en un Xeon con VNNI y AMX y ONNX Runtime 1.32: FLEURS `ru_ru` 4,81% frente a 4,77% de la revisión nueva, `en_us` 4,91% frente a 4,84%, y una latencia de 296 ms frente a 491 ms para una petición de 10 s.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es de ASR y no de lenguaje.

## Requisitos de hardware
- VRAM: no aplica; la inferencia está pensada para `CPUExecutionProvider` de ONNX Runtime, sin requisito de GPU.
- Tamaño en disco y memoria: encoder int8 de 655 MB en un solo fichero; encoder level2 con grafo de 1 MB y pesos de 654 MB (dos ficheros, mapeados desde disco); los ficheros fp32 originales completan un repositorio de 4,5 GB. El decoder joint se usa en fp32.
- CPU recomendada: x86-64 con AVX-512; para el int8 se recomienda VNNI y AMX, con ONNX Runtime 1.32 o superior (la 1.31 puede dar resultados incorrectos en algunas CPUs con AMX según onnxruntime#33247). En CPUs sin VNNI los pesos int8 de 7 bits evitan el desbordamiento que devolvía texto vacío.
- Cabe en cualquier portátil o mini-PC x86-64 moderno; no requiere GPU de consumo.
- Opciones de despliegue: ONNX Runtime (versión 1.32 o posterior para el int8 y level2), onnx-asr, WinSTT y DirectML en el export v3 original.
- Latencia y throughput: ~0,6 s de carga con level2 frente a 1,4–1,8 s con el int8 en máquinas Linux de 4 núcleos; 296 ms para una petición de 10 s en Xeon con VNNI y AMX (ONNX Runtime 1.32). No hay más datos de throughput publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Idiomas evaluados | Licencia | Notas |
|---|---|---|---|---|---|
| drakulavich/parakeet-tdt-0.6b-ultra-onnx (este) | ~0,6B | ONNX (fp32, int8, level2) | `ru_ru`, `en_us` en mediciones | CC-BY-4.0 | Copia fijada para kesha-voice-kit con variantes de cuantización propias |
| Masterx/parakeet-tdt-0.6b-ultra-onnx | ~0,6B | ONNX | no disponible | CC-BY-4.0 (heredada) | Upstream del que este repositorio copia los fp32 |
| istupakov/parakeet-tdt-0.6b-v3-onnx | ~0,6B | ONNX | no disponible | no disponible | Grafos base usados para el export |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6B | checkpoint NVIDIA | no disponible | no disponible | Modelo original sin post-entrenamiento |

La comparativa se limita a los repositorios citados en la ficha; no se dispone de datos suficientes para comparar con otros modelos ASR de tamaño equivalente.

## Limitaciones y advertencias
- El modelo es de reconocimiento del habla, no un modelo de lenguaje: no genera texto libre, no soporta tool calling ni razonamiento multi-paso.
- Los idiomas evaluados documentados son ruso e inglés; no hay lista oficial de idiomas soportados en la ficha, por lo que el comportamiento en otros idiomas es desconocido.
- Riesgo de errores de transcripción (WER ~4,8% en las condiciones medidas) que puede aumentar con ruido, acentos o dominio técnico.
- Licencia CC-BY-4.0: permite uso comercial con atribución obligatoria al upstream y a los autores originales.
- `encoder-model.level2.onnx` y su `.data` deben mantenerse juntos en la misma carpeta con esos nombres exactos; el grafo sí puede renombrarse.
- El level2 debe cargarse con la optimización de grafo desactivada (`ORT_DISABLE_ALL`); la precisión medida se obtuvo así y el nivel por defecto de ONNX Runtime da cifras ligeramente distintas.
- Con CPUs con AMX es obligatorio ONNX Runtime 1.32 o superior; la 1.31 puede producir resultados incorrectos con pesos int8 con signo.
- `encoder-model.int8.onnx` de este repositorio no es el fichero del mismo nombre del upstream: es una cuantización propia del mantenedor, reproducible con el recetario publicado.
- La generación del grafo level2 depende de la plataforma: los ficheros se generaron en Linux x86-64 y Windows/macOS escriben otro grafo distinto.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/drakulavich/parakeet-tdt-0.6b-ultra-onnx
- Upstream Masterx: https://huggingface.co/Masterx/parakeet-tdt-0.6b-ultra-onnx/tree/99b09f030a5a6efeaa13cf2cf54592100ce2c3f1
- Proyecto kesha-voice-kit: https://github.com/drakulavich/kesha-voice-kit
- Issue de fijado de descargas: https://github.com/drakulavich/kesha-voice-kit/issues/1740
- Mediciones int8 vs level2: https://github.com/drakulavich/kesha-voice-kit/issues/1976
- Mediciones revisión anterior: https://github.com/drakulavich/kesha-voice-kit/issues/1907
- Modelo base moondream/parakeet-ultra: https://huggingface.co/moondream/parakeet-ultra
- Modelo original NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Export ONNX de referencia istupakov: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Issue de ONNX Runtime sobre AMX: https://github.com/microsoft/onnxruntime/issues/33247
