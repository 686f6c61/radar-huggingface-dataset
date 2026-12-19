# iNdioNicarao/Qwen3-TTS-12Hz-0.6B-Base-ONNX

## Resumen
Qwen3-TTS-12Hz-0.6B-Base-ONNX es una exportación cuantizada a ONNX Runtime del modelo de síntesis de voz Qwen/Qwen3-TTS-12Hz-0.6B-Base, publicada por el usuario iNdioNicarao. Se trata de un pack de pesos en formato ONNX con cuantización Q8 (operador MatMulNBits, block_size=128, simétrica, accuracy_level=4) orientado a inferencia en CPU, incluyendo ARM64 (Snapdragon X Elite) y x64. El modelo base pertenece a la familia Qwen3-TTS de Alibaba/Qwen y está especializado en text-to-speech con clonación de voz zero-shot.

La relevancia de esta variante radica en que elimina la dependencia de PyTorch, librosa y numba, reduciendo el uso de memoria a unos 1,73 GiB en pico (frente a ~9,6 GiB en PyTorch según el autor) y acelerando la inferencia entre 2,6× y 3,1× en CPU x64. Soporta diez idiomas (inglés, chino, japonés, coreano, alemán, francés, ruso, portugués, español e italiano) y dos modos de clonación: ICL (con transcripción de referencia) y x-vector (sin transcripción, apto para clonación cross-lingual). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS de Qwen3-TTS (arquitectura exacta del backbone no detallada en la model card); exportado a ONNX Runtime |
| Parametros totales | 0.6B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8 weight-only con MatMulNBits (block_size=128, is_symmetric=True, accuracy_level=4); etiquetado como int8 |
| Idiomas soportados | en, zh, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (repo de 2.1 GB); audio de salida a 24 kHz |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna del modelo base Qwen3-TTS-12Hz-0.6B-Base más allá de su naturaleza como sistema de text-to-speech con capacidad de clonación zero-shot. El sufijo "12Hz" hace referencia a la tasa de tokens de audio del modelo base. Esta variante concreta es una exportación a ONNX Runtime con cuantización weight-only Q8 mediante el operador MatMulNBits (block_size=128, simétrica, accuracy_level=4), calibrada por el autor para preservar la calidad de clonación.

El pipeline de inferencia incluido (run_clone_onnx.py) emplea únicamente numpy, onnxruntime, tokenizers y scipy, calculando espectrogramas log-mel Slaney en NumPy puro. Soporta dos modos de clonación: ICL (in-context learning, que requiere un clip de referencia de 3–15 s más su transcripción exacta) y x-vector (sin transcripción, recomendado para clonación cross-lingual). No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF/DPO en el modelo base.

## Capacidades
- Síntesis de voz (text-to-speech) en diez idiomas: inglés, chino, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- Clonación de voz zero-shot en modo ICL: a partir de un clip de referencia de 3–15 s y su transcripción, preserva timbre y cadencia.
- Clonación de voz zero-shot en modo x-vector: sin necesidad de transcripción, adecuada para clonación cross-lingual (por ejemplo, referencia en inglés y salida en francés o español).
- Salida de audio a 24 kHz.
- Inferencia en CPU sin dependencias de PyTorch, librosa ni numba.
- Ejecución en x64 y ARM64 (Snapdragon X Elite).
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de clonación.

## Casos de uso
- Audiolibros locales: conversión de EPUB/PDF a M4B con múltiples voces y clonación de personajes, ejecutándose íntegramente en CPU con ~1,7 GiB de RAM, lo que permite procesar libros completos en portátiles sin GPU.
- Doblaje automático de vídeo: el modo x-vector permite clonar la voz de un hablante en un idioma y generar la locución en otro (por ejemplo, inglés a español) sin transcripción de referencia, útil para localización de contenido.
- Asistentes de voz offline en dispositivos: al ejecutarse en ARM64 (Snapdragon X Elite) con RTF de 1,51×–2,13×, es viable integrarlo en aplicaciones de escritorio o portátiles con Snapdragon para lectura de notificaciones o respuestas habladas sin conexión.
- Generación de locuciones para vídeo y podcasts: producción de narraciones con voces personalizadas a partir de unos segundos de audio de referencia, manteniendo coherencia de timbre entre tomas.
- Accesibilidad: síntesis de voz para lectores de pantalla o comunicación aumentativa en español y otros idiomas europeos, con la ventaja de funcionar sin red y con requisitos de memoria reducidos.
- Prototipado de interfaces conversacionales: integración en pipelines de CI o pruebas automatizadas que necesiten generar audio de forma determinista y reproducible en CPU, sin depender de servicios en la nube.
- Sistemas de atención al cliente con voz sintética personalizada: clonación de la voz de un agente corporativo para mensajes pregrabados dinámicos en varios idiomas.

## Benchmarks y rendimiento
Datos publicados por el autor en la model card (Windows 11 x64, onnxruntime 1.24.4, 46 clips emparejados en EN/ES/ZH/JA/RU/FR, WER medido con whisper-large-v3-turbo):

| Modo | Clips | PT RTF | ONNX RTF | Aceleración | PT WER | ONNX WER | Similitud de hablante (PT / ONNX / Δ) | RAM pico (PT / ONNX) |
|---|---|---|---|---|---|---|---|---|
| x_vector_only | 20 | 7,07× | 2,27× | 3,11× | 0,00% | 0,00% | 0,9853 / 0,9858 (+0,0005) | 8.133,7 / 1.601,2 MiB |
| icl | 20 | 8,00× | 3,05× | 2,63× | 0,00% | 0,00% | 0,9872 / 0,9876 (+0,0004) | 9.617,3 / 1.776,0 MiB |
| pt_profile | 6 | 8,07× | 2,94× | 2,75× | 1,43% | 0,00% | 0,9863 / 0,9867 (+0,0004) | 6.434,1 / 1.654,8 MiB |
| Overall | 46 | 7,59× | 2,69× | 2,82× | 0,18% (1/556) | 0,00% (0/556) | 0,9862 / 0,9867 (+0,0005) | 9.617,3 / 1.776,0 MiB |

En Snapdragon X Elite ARM64 (X1E80100, onnxruntime nativo ARM64, 20 clips multilingües), el autor reporta carga en frío de 2,69 s para el modo x_vector_only y un RTF agregado de 1,51×–2,13×. La información disponible no incluye el resto de métricas de esa tabla.

## Requisitos de hardware
- VRAM: no requiere GPU; el pack está diseñado para CPU. El uso de memoria en pico es de aproximadamente 1,73 GiB (1.776 MiB) en modo ICL y 1,56 GiB en modo x-vector.
- GPU recomendadas: no aplica para esta variante; el modelo está optimizado para CPU x64 y ARM64.
- Cabe en cualquier portátil con al menos ~2 GiB de RAM libre; no necesita GPU dedicada.
- Despliegue: onnxruntime (CPU, x64 y ARM64), con el script run_clone_onnx.py incluido. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 2,27×–3,05× en CPU x64 (menor es mejor) y 1,51×–2,13× en Snapdragon X Elite ARM64; carga en frío de 2,69 s en ARM64 para x_vector_only.
- Dependencias: numpy, onnxruntime, tokenizers, scipy y huggingface_hub (sin PyTorch, librosa ni numba).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-Base-ONNX (este) | 0,6B | No disponible | Apache-2.0 | ONNX Q8 (MatMulNBits) | Clonación zero-shot en CPU, 10 idiomas, ~1,7 GiB RAM |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base (original) | 0,6B | No disponible | Apache-2.0 | PyTorch | Modelo base; requiere PyTorch y ~9,6 GiB RAM según el autor |
| Otras variantes ONNX de Qwen3-TTS | No disponible | No disponible | Apache-2.0 | ONNX | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre alternativas de otros desarrolladores (por ejemplo, modelos TTS de otros proveedores) en la documentación consultada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la model card; al ser una cuantización del modelo base, hereda los sesgos de este, que no se detallan.
- Riesgo de alucinación: en TTS el riesgo se manifiesta como artefactos de pronunciación o prosodia; el autor reporta 0,00% WER en su conjunto de prueba, pero no hay evaluación independiente.
- Limitaciones de contexto o idioma: no se especifica la longitud máxima de texto por inferencia; el modo ICL requiere transcripción exacta de la referencia, y errores en ella degradan la clonación.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3-TTS.
- Caveats para producción: la model card promociona una aplicación de terceros (QWEN TTS Studio) y los benchmarks son autoinformados por el autor; no hay validación independiente. El repo tiene pocas descargas (103) y 0 likes en el momento de la consulta, lo que indica adopción limitada. El modelo está etiquetado como cuantizado int8, con la posible pérdida de calidad asociada frente al modelo base en PyTorch.
- La clonación de voz plantea riesgos de uso indebido (suplantación); no se mencionan mecanismos de mitigación en la documentación.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-0.6B-Base-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Aplicación QWEN TTS Studio (Microsoft Store): https://apps.microsoft.com/detail/9NGTVKWXGGVB
- Script de inferencia: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-0.6B-Base-ONNX/resolve/main/run_clone_onnx.py
- Muestras de audio: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-0.6B-Base-ONNX/resolve/main/samples/
