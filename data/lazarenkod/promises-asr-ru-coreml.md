# lazarenkod/promises-asr-ru-coreml

## Resumen

`lazarenkod/promises-asr-ru-coreml` es una conversión a Core ML en precisión fp16 del modelo de reconocimiento automático del habla en ruso GigaAM-v3, en su variante `e2e_rnnt`, publicado por el usuario lazarenkod y derivado del modelo original de la empresa ai-sage. El objetivo es ejecutar reconocimiento de voz en ruso directamente sobre dispositivos Apple (Mac con Apple Silicon, iPhone, iPad) mediante el runtime Core ML, sin necesidad de GPU dedicada ni de servicios en la nube.

El modelo resuelve el problema de la transcripción de audio en ruso en local, aprovechando el Neural Engine y la GPU integrada de los chips Apple. Es relevante ahora porque GigaAM-v3 es uno de los modelos ASR rusos más reconocidos y su empaquetado en Core ML facilita el despliegue en aplicaciones nativas de escritorio y móvil con privacidad de datos.

El repositorio ocupa 0,9 GB y se publica bajo licencia MIT. No dispone de descargas ni likes en el momento de la consulta, y la model card entregada por el autor es mínima: únicamente indica licencia, modelo base, idioma, librería y variante fp16. Los parámetros concretos de arquitectura no están documentados en esa tarjeta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ASR end-to-end con decodificación RNNT (según variante `e2e_rnnt`); detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16 (cuantización a 16 bits en formato Core ML) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | Core ML (.mlpackage / .mlmodel), librería `coreml` |

## Arquitectura y entrenamiento

La model card identifica la variante como `e2e_rnnt`, lo que indica un modelo de reconocimiento automático del habla end-to-end con decodificación RNNT (Recurrent Neural Network Transducer). Este tipo de arquitectura predice secuencias de caracteres o subpalabras directamente desde el audio, sin un decodificador de lenguaje separado. Los detalles concretos de capas, número de parámetros y diseño de encoder/decoder no están disponibles en la información proporcionada.

El modelo deriva de `ai-sage/GigaAM-v3`, el modelo base de ai-sage, sobre el que se ha realizado una conversión a Core ML en fp16. No constan en la información disponible el tamaño del dataset de entrenamiento, la composición de los datos, ni si hubo RLHF, DPO o fine-tuning adicional. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso a partir de audio.
- Transcripción end-to-end mediante decodificación RNNT.
- Ejecución local en dispositivos Apple mediante Core ML (Neural Engine y GPU integrada).
- Inferencia en fp16 sobre hardware de consumo Apple.
- No consta soporte de tool calling, agents ni capacidades multimodales más allá del audio.
- Capacidad multilingüe: únicamente ruso.

## Casos de uso

- Aplicaciones de notas de voz en macOS o iOS: transcripción local de grabaciones en ruso sin enviar audio a la nube, gracias a la ejecución nativa en Core ML.
- Subtitulado de reuniones y conferencias en ruso: procesado por lotes de segmentos de audio con el modelo ASR en dispositivos Apple, manteniendo la privacidad de los datos.
- Asistentes por voz para apps rusas: integración en pipelines de reconocimiento de órdenes de voz en tiempo casi real dentro de apps móviles.
- Transcripción de audio para accesibilidad: generación de texto a partir de audio para usuarios con dificultades auditivas en un entorno local.
- Análisis de llamadas de atención al cliente en ruso: transcripción de grabaciones para búsqueda posterior, en despliegues de escritorio con chips Apple.
- Automatización de archivos de podcasts o medios en ruso: generación de transcripciones mediante procesado por lotes en Mac con Apple Silicon.
- Prototipado en investigación: ejecución de pruebas ASR en ruso sin requisitos de GPU dedicada ni de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER, CER ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM equivalente: modelo convertido a fp16; el repositorio ocupa 0,9 GB, por lo que la huella en memoria será del orden de 1 GB al cargar los pesos, aunque no hay mediciones publicadas.
- GPU recomendadas: hardware Apple con Neural Engine y GPU integrada, como Apple Silicon (familia M) y chips A en dispositivos iPhone/iPad.
- Compatibilidad con GPU de consumo de otras marcas: no disponible; el formato Core ML está orientado a Apple.
- Opciones de despliegue: runtime Core ML en macOS/iOS; no consta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que no utilizan este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| lazarenkod/promises-asr-ru-coreml | Core ML (fp16) | ruso | MIT | Hugging Face |
| ai-sage/GigaAM-v3 (modelo base) | no disponible | ruso | no disponible | Hugging Face |
| Otros ASR rusos en Core ML | no disponible | no disponible | no disponible | no disponible |

El principal comparable documentado es el modelo base `ai-sage/GigaAM-v3`, del que esta conversión deriva; no se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en ruso; no apto para otros idiomas.
- La cuantización fp16 puede introducir pequeñas diferencias de precisión frente al modelo base, aunque no hay mediciones publicadas.
- Riesgo de errores de transcripción en audio con ruido, acentos marcados o vocabulario específico del dominio.
- La ejecución depende del runtime Core ML, limitada al ecosistema Apple.
- Escasa documentación: la model card no detalla parámetros, contexto ni entrenamiento, lo que dificulta la validación técnica.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero conviene verificar la licencia del modelo base `ai-sage/GigaAM-v3`, que no consta en la información recibida.
- Modelo recién publicado con 0 descargas y 0 likes: escaso historial de uso y validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lazarenkod/promises-asr-ru-coreml
- Modelo base GigaAM-v3: https://huggingface.co/ai-sage/GigaAM-v3
