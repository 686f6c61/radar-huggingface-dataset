# hf-index-slots/asr-codec-shift-harbour-red6e6b16

## Resumen

El modelo `hf-index-slots/asr-codec-shift-harbour-red6e6b16`, titulado en su model card como "Pelham Harbour VHF log recogniser", es un reconocedor de voz a nivel de carácter basado en CTC (Connectionist Temporal Classification) diseñado para audio de registradores VHF a 8 kHz. Lo publica el usuario `hf-index-slots` en Hugging Face y se distribuye como un único fichero `model.onnx` que se ejecuta con ONNX Runtime en CPU con dos hilos, sin dependencias adicionales.

El problema que aborda es acotado y específico: transcribir grabaciones de audio VHF de bajo muestreo (8 kHz, mono, 16 bits) a texto, lo que resulta relevante para digitalización de registros de radio marítima o de comunicaciones VHF. El repositorio ocupa 0,0 GB según los metadatos, no tiene descargas ni likes, y la model card no especifica arquitectura interna, número de parámetros, contexto, idiomas ni licencia.

La información disponible es muy escasa: se desconoce el pipeline declarado, los idiomas soportados, la licencia y cualquier dato de entrenamiento o evaluación. Esta ficha recoge únicamente lo que aparece en la model card y en los metadatos de Hugging Face, señalando explícitamente los datos no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor CTC a nivel de carácter (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye un único `model.onnx`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

La model card describe el modelo como un "character-level CTC speech recogniser", es decir, un sistema de reconocimiento automático del habla que emite secuencias de caracteres alineadas mediante CTC, sin necesidad de segmentación previa. No se detalla la topología de red (transformer, CNN, RNN o híbrido), ni si se trata de un modelo pequeño de tipo CTC-head sobre un encoder convolucional o de otra familia.

Tampoco se especifican datos de entrenamiento: no hay número de horas de audio, composición del dataset, ni si hubo ajuste fino supervisado o técnicas de aumento de datos. La model card únicamente indica el formato de entrada (WAV de 8 kHz, mono, 16 bits) y el flujo de inferencia mediante `python predict.py --input <dir> --output <file>`, que lee ficheros `<id>.wav` de un directorio y escribe una línea JSON `{"id": ..., "text": ...}` por fichero. La ejecución se realiza con ONNX Runtime en CPU y dos hilos.

## Capacidades

- Reconocimiento de voz a texto a nivel de carácter mediante CTC sobre audio VHF a 8 kHz.
- Procesamiento por lotes de directorios de ficheros WAV con salida JSONL (`id`, `text`) mediante el script `predict.py`.
- Inferencia en CPU con ONNX Runtime, sin dependencias externas más allá de ONNX Runtime.
- No hay información sobre soporte multilingüe; la model card sugiere un dominio acotado a registros VHF de Pelham Harbour.
- No consta soporte de tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Digitalización de registros de radio VHF marítima: el modelo puede procesar directorios completos de grabaciones a 8 kHz y emitir transcripciones JSONL para archivo o auditoría, aprovechando el flujo por lotes de `predict.py`.
- Indexación y búsqueda de comunicaciones: al generar un JSON por fichero con `id` y `text`, los registros transcritos pueden indexarse en un motor de búsqueda de texto para localizar llamadas concretas.
- Supervisión de tráfico portuario: transcripción automática de la banda VHF para detectar mensajes relevantes en operaciones de puerto (atraques, avisos meteorológicos, coordinación de remolcadores).
- Análisis posterior de incidentes: conversión de grabaciones históricas de 8 kHz a texto para elaborar informes o cronologías de un incidente marítimo.
- Pipelines de archivado en entornos con recursos limitados: al ejecutarse en CPU con ONNX Runtime y dos hilos, encaja en servidores sin GPU o en despliegues embebidos que procesan grabaciones de forma asíncrona.
- Etiquetado y creación de datasets: las transcripciones automáticas pueden servir como preetiquetado para revisión humana en la construcción de corpus de voz VHF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo documentado; la model card especifica ejecución en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles; el flujo oficial no usa GPU.
- Cabe en consumer GPU: sí, en el sentido de que ni siquiera requiere GPU; se ejecuta en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, 2 hilos) mediante `predict.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no hay información en la model card sobre modelos comparables, ni datos de parámetros o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La información publicada es mínima: no consta licencia, por lo que el uso comercial no puede asumirse y debe verificarse con el autor antes de cualquier despliegue.
- No se especifican idiomas soportados; la model card sugiere un dominio restringido a registros VHF de Pelham Harbour, por lo que la generalización a otros dominios o acentos no está garantizada.
- El modelo está entrenado o diseñado para audio de 8 kHz mono 16 bits; audio con otras frecuencias de muestreo o canales requeriría remuestreo previo.
- Al ser un reconocedor CTC a nivel de carácter, es previsible un mayor riesgo de errores ortográficos y de puntuación que en modelos a nivel de subpalabra o token, aunque no hay evaluación publicada que lo cuantifique.
- No hay datos de sesgos, robustez frente a ruido o tasas de error (WER/CER) publicadas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el 2026-12-25; no hay evidencia de uso en producción ni de mantenimiento.
- El tamaño del repositorio figura como 0,0 GB en los metadatos, lo que puede indicar que los pesos no están realmente disponibles o que el redondeo oculta su tamaño real; conviene verificarlo antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/asr-codec-shift-harbour-red6e6b16
