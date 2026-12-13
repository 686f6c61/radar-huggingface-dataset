# getwavery/primeline-whisper

## Resumen

primeline-whisper es una conversión al formato GGUF del modelo primeline/whisper-large-v3-turbo-german, un sistema de reconocimiento automático del habla (ASR) derivado de Whisper large-v3-turbo y especializado en alemán. Lo publica el usuario getwavery como artefacto listo para su uso con transcribe.cpp 0.6.0, el motor de inferencia empleado por Wavery Studio.

El modelo resuelve la transcripción de audio a texto en alemán con un tamaño contenido: 808.904.208 parámetros según los safetensors del repositorio, lo que corresponde a una variante turbo de Whisper (arquitectura encoder-decoder transformer con atención estándar y decodificación autorregresiva). El repositorio ocupa 0,7 GB e incluye un único fichero cuantizado en Q6_K de 692.537.088 bytes.

Su relevancia es práctica: ofrece una ruta de despliegue ligera y reproducible para transcripción en alemán dentro de transcribe.cpp, con versionado inmutable por nombre de fichero y verificación por SHA-256. No es un modelo nuevo entrenado desde cero, sino una redistribución cuantizada del trabajo de primeline, publicada bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Whisper large-v3-turbo) |
| Parametros totales | 808.904.208 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no especificada en la informacion) |
| Tipos de cuantizacion | Q6_K (unico fichero publicado) |
| Idiomas soportados | aleman (modelo base especializado); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para transcribe.cpp 0.6.0) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3-turbo: un encoder que procesa espectrogramas de audio y un decoder autorregresivo que genera tokens de texto, con atención multi-cabeza estándar. La variante turbo reduce el numero de capas del decoder respecto a large-v3, lo que baja el coste de inferencia a cambio de una ligera pérdida de precisión. El modelo base, primeline/whisper-large-v3-turbo-german, es un ajuste fino de Whisper large-v3-turbo orientado al alemán.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La contribución de este repositorio es exclusivamente la conversión a GGUF y la cuantización a Q6_K, que no altera la licencia ni la arquitectura. Cada fichero es una versión inmutable identificada por nombre y verificable mediante SHA-256 (`197d3cae1eab07ecefb20b144afe728297b2e21d35eb2801543090531e200656`), lo que facilita la reproducibilidad en producción.

## Capacidades

- Reconocimiento automático del habla en alemán: transcripción de audio a texto.
- Conversión a GGUF optimizada para transcribe.cpp 0.6.0, con soporte nativo en ese runtime.
- Ejecución ligera: el fichero Q6_K ocupa unos 0,69 GB, adecuado para entornos con recursos limitados.
- Versionado inmutable por fichero, con hash SHA-256 para verificación de integridad.
- No se documentan capacidades de tool calling, agentes, visión, audio adicional ni modo de razonamiento extendido.
- Capacidades multilingües: el modelo base está especializado en alemán; no hay datos sobre otros idiomas en la información disponible.

## Casos de uso

- Transcripción de reuniones en alemán: el modelo convierte grabaciones de voz en texto dentro de pipelines basados en transcribe.cpp, con un fichero de menos de 1 GB fácil de distribuir.
- Subtitulado automático de vídeo en alemán: integrado en un flujo de postproducción, genera transcripciones que se alinean con la pista de audio para producir subtítulos.
- Actas y notas de voz: aplicaciones de productividad que transcriben dictados o notas de voz en alemán en local, sin depender de servicios en la nube.
- Atención al cliente con análisis de llamadas: transcripción de grabaciones para su posterior análisis de calidad o extracción de temas, aprovechando el tamaño reducido para despliegue en servidores modestos.
- Investigación en ASR: punto de partida reproducible (hash verificado) para experimentos de evaluación o comparación de cuantizaciones en alemán.
- Despliegue en dispositivos con recursos limitados: al ocupar 0,69 GB en Q6_K, puede ejecutarse en máquinas sin GPU dedicada o en entornos embebidos compatibles con transcribe.cpp.
- Archivado y búsqueda de audio: transcripción masiva de archivos de audio en alemán para indexación y búsqueda textual posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el fichero Q6_K ocupa 692.537.088 bytes (unos 0,69 GB), por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre debería ser suficiente para el fichero Q6_K; no se especifican modelos concretos.
- Cabe en GPU consumer: sí, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores, así como en CPU.
- Opciones de despliegue: transcribe.cpp 0.6.0 (runtime objetivo declarado). No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| primeline-whisper (este) | 808.904.208 | no disponible | Apache 2.0 | GGUF Q6_K | Especializado en alemán, para transcribe.cpp |
| primeline/whisper-large-v3-turbo-german | no disponible | no disponible | Apache 2.0 | safetensors (upstream) | Modelo base sin cuantizar |
| Whisper large-v3-turbo (OpenAI) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible | Referencia general de la familia turbo |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en alemán: su uso en otros idiomas puede degradar gravemente la calidad; no hay lista oficial de idiomas soportados.
- Riesgo de alucinación en pasajes de audio con ruido, silencios largos o habla solapada, comportamiento habitual en la familia Whisper.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Whisper, puede heredar sesgos de sus datos de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los pesos pertenecen a sus autores originales (primeline) y deben conservarse la atribución y el aviso de licencia.
- Compatibilidad limitada: el fichero está pensado para transcribe.cpp 0.6.0; otros runtimes pueden no cargarlo correctamente.
- Un único fichero publicado (Q6_K): no hay alternativas de cuantización para ajustar el equilibrio precisión/tamaño.
- Sin datos de benchmarks ni de latencia: la idoneidad para producción debe validarse con pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/getwavery/primeline-whisper
- Modelo base: https://huggingface.co/primeline/whisper-large-v3-turbo-german
- Revisión concreta del modelo base: https://huggingface.co/primeline/whisper-large-v3-turbo-german/tree/9e7012dad9247f07553aac8a99c4d50ad7c3d36d
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
