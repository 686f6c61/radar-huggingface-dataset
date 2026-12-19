# iNdioNicarao/Qwen3-TTS-12Hz-1.7B-Base-ONNX

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-ONNX es una exportación cuantizada a ONNX Runtime del modelo de síntesis de voz Qwen/Qwen3-TTS-12Hz-1.7B-Base, publicada por el usuario iNdioNicarao. Se trata de un paquete de clonación de voz zero-shot con 1.700 millones de parámetros, cuantizado en Q8 mediante el operador MatMulNBits de ONNX Runtime (block_size=128, simétrico, accuracy_level=4), pensado para ejecutarse en CPU x64 y ARM64 sin dependencias de PyTorch, librosa ni numba.

El paquete resuelve un problema práctico de despliegue: el modelo original en PyTorch requiere alrededor de 12,77 GiB de RAM en pico, mientras que esta versión ONNX Q8 reduce el consumo a unos 2,77 GiB (2.833,3 MiB medidos en el peor caso), lo que permite ejecutar clonación de voz en portátiles de 8 GB. Según los datos del autor, la inferencia es 2,79 veces más rápida en CPU x64 y mantiene un WER idéntico (+0,00 puntos porcentuales) respecto al modelo original.

El modelo está orientado a aplicaciones de voz local y offline: audiolibros, doblaje, diseño de voces y scripts multi-hablante. Soporta diez idiomas (inglés, chino, japonés, coreano, alemán, francés, ruso, portugués, español e italiano) y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de síntesis de voz (text-to-speech) basado en Qwen3-TTS; arquitectura interna detallada no disponible en la información proporcionada |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; no se especifica ventana de contexto) |
| Tipos de cuantizacion | Q8 weight-only con `MatMulNBits` (block_size=128, is_symmetric=True, accuracy_level=4); int8 |
| Idiomas soportados | en, zh, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ONNX Runtime) |
| Tamano del repositorio | 3,1 GB |
| Frecuencia de muestreo | 24 kHz (según los ejemplos de audio publicados) |
| Modos de clonación | ICL (In-Context Learning) y x-vector (sin transcripción) |
| Librería | onnx |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base más allá de su naturaleza de sistema text-to-speech con 1.700 millones de parámetros. El nombre indica una tasa de generación de 12 Hz, lo que sugiere un modelo de generación de tokens de audio a baja frecuencia (12 tokens por segundo), pero no se dispone de más detalles técnicos en la información proporcionada.

La contribución de esta ficha es la exportación y cuantización: el autor ha convertido los pesos a ONNX y los ha cuantizado a int8 mediante `MatMulNBits` con block_size=128, cuantización simétrica y accuracy_level=4. El paquete incluye un script `run_clone_onnx.py` que implementa el pipeline completo en NumPy puro (espectrogramas log-mel Slaney), onnxruntime, tokenizers y scipy, descargando automáticamente los codificadores de prompt de un solo uso para mantener el pico de RAM por debajo de 3 GB. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz text-to-speech en diez idiomas: inglés, chino, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- Clonación de voz zero-shot en dos modos: ICL (con clip de referencia de 3 a 15 segundos más transcripción exacta) y x-vector (sin transcripción, usando solo el audio de referencia).
- Clonación de voz cross-lingual: permite usar una referencia en un idioma y generar voz en otro idioma distinto manteniendo el timbre.
- Generación de audio a 24 kHz.
- Ejecución 100% local y offline en CPU x64 y ARM64 (incluido Snapdragon X Elite).
- Soporte de scripts multi-hablante y asignación de personajes (voice design) según la aplicación asociada QWEN TTS Studio.
- Conversión de EPUB/PDF a audiolibro M4B y doblaje automático de vídeo (funcionalidades de la aplicación QWEN TTS Studio, no del modelo en sí).
- No se menciona soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Audiolibros locales: el modelo puede narrar capítulos completos con una voz clonada a partir de un clip de referencia de 3 a 15 segundos, manteniendo una cadencia estable y ejecutándose en portátiles de 8 GB gracias al pico de RAM de 2,77 GiB. La aplicación QWEN TTS Studio incluye conversión directa de EPUB/PDF a M4B.
- Doblaje de vídeo multilingüe: mediante el modo x-vector cross-lingual, se toma una referencia de voz en un idioma (por ejemplo, español) y se genera el doblaje en otro (por ejemplo, inglés) conservando el timbre del hablante, sin necesidad de transcripción de la referencia.
- Atención al cliente con voz personalizada: se puede clonar la voz de un agente o de una marca y generar respuestas habladas en cualquiera de los diez idiomas soportados, todo en local sin enviar audio a la nube.
- Accesibilidad y lectura de contenidos: conversión de documentos, artículos o libros a audio en español o en otros idiomas para usuarios con discapacidad visual, ejecutándose en CPU sin GPU.
- Producción de contenido para redes y pódcast: generación de locuciones multi-hablante con distintas voces clonadas a partir de referencias cortas, usando el modo ICL para máxima fidelidad de prosodia y acento.
- Prototipado de asistentes de voz en dispositivos ARM64: el paquete está optimizado para Snapdragon X Elite con un RTF de 1,67× a 2,23×, lo que permite integrar TTS en aplicaciones de escritorio Windows ARM64 sin dependencias de PyTorch.
- Investigación en clonación de voz: el script `run_clone_onnx.py` y los modos ICL/x-vector permiten reproducir experimentos de clonación zero-shot en CPU con un stack mínimo (numpy, onnxruntime, tokenizers, scipy).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Medición en Windows 11 x64 CPU con onnxruntime 1.24.4, 46 clips emparejados en EN/ES/ZH/JA/RU/FR, WER calculado con whisper-large-v3-turbo.

| Modo | Clips | PT RTF | ONNX RTF | Aceleración | PT WER | ONNX WER | Similitud de hablante (PT / ONNX / Δ) | RAM pico (PT / ONNX) |
|---|---|---|---|---|---|---|---|---|
| x_vector_only | 20 | 8,48× | 2,90× | 2,93× | 0,41% | 0,00% | 0,9830 / 0,9831 (+0,0001) | 11.481,2 / 2.639,4 MiB |
| icl | 20 | 9,91× | 3,73× | 2,66× | 0,82% | 1,23% | 0,9856 / 0,9849 (-0,0007) | 13.072,7 / 2.833,3 MiB |
| pt_profile | 6 | 11,18× | 3,78× | 2,96× | 1,43% | 1,43% | 0,9837 / 0,9843 (+0,0006) | 11.480,2 / 2.679,6 MiB |
| Overall | 46 | 9,41× | 3,37× | 2,79× | 0,72% (4/556) | 0,72% (4/556) | 0,9842 / 0,9840 (-0,0002) | 13.072,7 / 2.833,3 MiB |

En ARM64 (Snapdragon X Elite), el autor reporta un RTF de 1,67× a 2,23×, sin tabla detallada por modo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico de 2.639,4 a 2.833,3 MiB (aproximadamente 2,6 a 2,8 GiB) en CPU, frente a 11.480,2 a 13.072,7 MiB del modelo PyTorch original (reducción de 4,61×).
- GPU recomendadas: no se especifican; el paquete está optimizado para CPU (x64 y ARM64). No se proporcionan requisitos de GPU.
- Cabe en GPU de consumo: no se indica; el enfoque es ejecución en CPU. Cabe en portátiles de 8 GB de RAM.
- Opciones de despliegue: ONNX Runtime (versión probada 1.24.4), con el script `run_clone_onnx.py` (numpy, onnxruntime, tokenizers, scipy, huggingface_hub). También se menciona la aplicación de escritorio QWEN TTS Studio para Windows 11 (x64 y ARM64).
- Latencia y throughput: RTF de 2,90× a 3,78× en CPU x64 (valores mayores indican más rápido que tiempo real) y 1,67× a 2,23× en Snapdragon X Elite ARM64.
- Dependencias: sin PyTorch, librosa ni numba.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de otros modelos TTS en la información proporcionada, por lo que la comparativa con alternativas (por ejemplo, otros sistemas de clonación zero-shot) no está disponible. La única comparación documentada es frente al modelo base en PyTorch:

| Modelo | Parámetros | Formato | RAM pico | RTF (CPU x64) | WER | Licencia |
|---|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base (PyTorch) | 1.7B | PyTorch | 13.072,7 MiB | 9,41× | 0,72% | Apache-2.0 |
| Qwen3-TTS-12Hz-1.7B-Base-ONNX (Q8) | 1.7B | ONNX int8 | 2.833,3 MiB | 3,37× | 0,72% | Apache-2.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo de clonación de voz, existe riesgo de uso indebido para suplantación de identidad, por lo que conviene aplicar controles de consentimiento en producción.
- Riesgo de alucinación: en TTS se traduce en errores de pronunciación o contenido; el WER medido es de 0,72% en el conjunto de 46 clips, con un caso de 1,23% en modo ICL, superior al 0,82% del modelo PyTorch en ese modo.
- Limitaciones de contexto o idioma: el modelo soporta diez idiomas, pero no se documenta el rendimiento por idioma de forma individual; los benchmarks agregan EN/ES/ZH/JA/RU/FR. No se especifica la longitud máxima de texto por generación.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; el modelo base también es Apache-2.0.
- Caveats para producción: el paquete está mantenido por un usuario individual (iNdioNicarao) y no por el equipo de Qwen; la aplicación QWEN TTS Studio es un producto separado con tier gratuito. La cuantización Q8 introduce una ligera degradación en similitud de hablante en modo ICL (-0,0007) y un aumento de WER en ICL (de 0,82% a 1,23%). El repositorio tiene pocas descargas (88) y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria. No se proporcionan datos de entrenamiento ni detalles de arquitectura del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-Base-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Aplicación QWEN TTS Studio (Microsoft Store): https://apps.microsoft.com/detail/9NGTVKWXGGVB
- Script de ejemplo: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-Base-ONNX/resolve/main/run_clone_onnx.py
- Muestras de audio: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-Base-ONNX/resolve/main/samples/ref_ryan_en.wav (y resto de clips en la carpeta `samples/` del repositorio)
