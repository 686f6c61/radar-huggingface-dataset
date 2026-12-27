# kkrishnan90/whispr-asr-packs

## Resumen

Whispr ASR Packs es un repositorio de modelos de reconocimiento automático del habla (ASR) empaquetados en formato ONNX y comprimidos para su ejecución en dispositivos móviles. Lo publica el usuario kkrishnan90 y contiene dos modelos distintos: una variante en bielorruso derivada de sheptai/whisper-small-belarusian-v2 y un modelo multilingüe de 14 idiomas derivado de CohereLabs/cohere-transcribe-2.0-nano.

El repositorio resuelve el problema de desplegar transcripción de voz en entornos con recursos limitados: los pesos se cuantizan a 4 y 8 bits y se exportan a ONNX para ejecutarse con ONNX Runtime 1.17 o superior, incluido ONNX Runtime Web. El paquete ocupa aproximadamente 0,5 GB en total y cubre 15 idiomas (bielorruso, árabe, griego, japonés, coreano, vietnamita, chino, inglés, francés, alemán, español, italiano, portugués, neerlandés y polaco).

Es relevante porque demuestra una vía práctica de portar modelos ASR grandes a navegador y móvil sin entrenamiento adicional. No obstante, se trata de conversiones no oficiales, sin aval de los autores originales, con licencia mixta y sin métricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Whisper Small y Cohere Transcribe 2.0 Nano; detalles del backbone no especificados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sean modelos MoE) |
| Longitud de contexto | ventana de audio de 15 s en la variante bielorrusa; no disponible para la variante Horizon |
| Tipos de cuantizacion | 4 bits (encoder de la variante bielorrusa y encoder/decoder de Horizon) y 8 bits (decoder con cache de la variante bielorrusa); ademas un grafo extra `horizon-decoder.cpu.int4.onnx` en 4 bits para CPU |
| Idiomas soportados | bielorruso (variante `belarusian-small-*`); 14 idiomas en `horizon-*`: ar, el, ja, ko, vi, zh, en, fr, de, es, it, pt, nl, pl |
| Licencia | mixta: MIT para la variante bielorrusa, Apache 2.0 para Horizon, con fichero LICENSES.md adicional en el repo |
| Formato de pesos | ONNX (INT4 e INT8) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: son conversiones de modelos existentes a ONNX con cuantizacion. La variante bielorrusa proviene de sheptai/whisper-small-belarusian-v2, un Whisper Small ajustado al bielorruso, exportado a ONNX y comprimido sin entrenamiento adicional; usa un encoder de 4 bits y un decoder de 8 bits con cache, con ventana de audio de 15 s.

La variante Horizon parte de CohereLabs/cohere-transcribe-2.0-nano, con encoder y decoder en 4 bits. Respecto al original se han introducido dos cambios funcionales: se eliminan las salidas de marcas de tiempo a nivel de palabra y se sustituye la operación GroupQueryAttention del decoder por operaciones básicas para permitir la ejecución en runtimes más antiguos, manteniendo la misma salida. Adicionalmente se incluye `horizon-decoder.cpu.int4.onnx`, un grafo pequeño para uso sin GPU que lee sus pesos de `horizon-decoder.webgpu.int4.onnx`, por lo que ambos ficheros deben permanecer en la misma carpeta. No se especifican datos de entrenamiento, volumen de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en bielorruso mediante la variante `belarusian-small-*`, con ventana de audio de 15 s.
- Transcripción multilingüe en 14 idiomas (árabe, griego, japonés, coreano, vietnamita, chino, inglés, francés, alemán, español, italiano, portugués, neerlandés y polaco) mediante la variante `horizon-*`.
- Ejecución en navegador mediante ONNX Runtime Web y en dispositivos móviles con ONNX Runtime 1.17 o superior.
- Ejecución en CPU sin GPU mediante el grafo `horizon-decoder.cpu.int4.onnx`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.
- Las marcas de tiempo a nivel de palabra no están disponibles en la variante Horizon, ya que se eliminaron en la conversión.

## Casos de uso

- Transcripción de voz en navegador: el paquete Horizon puede cargarse con ONNX Runtime Web para dictado o subtitulado en aplicaciones web sin backend de inferencia, gracias a su cuantización de 4 bits y a su tamaño reducido.
- Aplicaciones móviles de captura de notas: la variante bielorrusa, con ventana de 15 s y pesos de 4/8 bits, permite transcribir segmentos cortos de audio en el propio dispositivo para apps de notas o mensajería en bielorruso.
- Subtitulado de vídeo multilingüe: con 14 idiomas cubiertos, la variante Horizon puede generar transcripciones en apps de edición o plataformas de vídeo en cliente, evitando enviar audio a servidores externos.
- Asistentes de voz sin conexión: el grafo `horizon-decoder.cpu.int4.onnx` permite ejecutar el decoder en CPU en equipos sin GPU, útil para asistentes locales en portátiles o dispositivos embebidos.
- Transcripción en entornos de privacidad estricta: al ejecutarse localmente con ONNX Runtime, el audio no sale del dispositivo, lo que encaja en aplicaciones sanitarias, legales o corporativas con requisitos de confidencialidad.
- Integración en extensiones de navegador: ONNX Runtime Web y el tamaño del paquete permiten añadir transcripción en una extensión para accesibilidad o dictado en formularios.
- Prototipado de pipelines ASR multilingües: investigadores pueden evaluar el rendimiento de un Whisper Small ajustado y de un modelo nano de 14 idiomas en el mismo runtime ONNX sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,5 GB, por lo que una cuantización de 4 bits en encoder y decoder debería caber en menos de 1 GB de memoria, aunque la cifra exacta no se documenta.
- GPU recomendadas: no se especifican; el diseño orientado a dispositivos móviles y ONNX Runtime Web sugiere ejecución en GPUs integradas o aceleración WebGPU, sin requisitos de GPU de datacenter.
- Ejecución en GPU de consumo: previsiblemente sí en cualquier GPU con soporte de ONNX Runtime, pero no se publican requisitos mínimos.
- Opciones de despliegue: ONNX Runtime 1.17 o superior y ONNX Runtime Web; se incluye un grafo específico para CPU (`horizon-decoder.cpu.int4.onnx`) y pesos pensados para WebGPU (`horizon-decoder.webgpu.int4.onnx`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whispr ASR Packs (este repo) | no disponible | 15 s (bielorruso); no disponible (Horizon) | 15 (1 + 14) | Mixta (MIT + Apache 2.0) | ONNX, 0,5 GB |
| sheptai/whisper-small-belarusian-v2 | Whisper Small (no se detalla cifra) | no disponible | bielorruso | MIT | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | 14 | Apache 2.0 | Hugging Face |
| Whisper Small original (OpenAI) | 244 M (dato de referencia general, no de la model card) | 30 s | multilingüe | MIT | Hugging Face |

La comparativa se limita a los modelos de origen citados en la model card; no se han proporcionado datos de rendimiento para comparar calidad de transcripción.

## Limitaciones y advertencias

- Conversiones no oficiales: el autor indica explícitamente que no están hechas ni avaladas por los autores originales.
- Licencia mixta: conviene revisar `LICENSES.md` antes de uso comercial, ya que cada submodelo tiene condiciones distintas (MIT y Apache 2.0) y el repositorio declara licencia "other".
- Sin marcas de tiempo por palabra en la variante Horizon, lo que limita aplicaciones de alineación fina o subtitulado sincronizado.
- Ventana de audio de 15 s en la variante bielorrusa: los audios más largos requieren segmentación previa.
- Riesgo de alucinación propio de modelos ASR, especialmente en audio ruidoso o idiomas poco representados; no se documentan evaluaciones de error (WER).
- Dependencia de versión: requiere ONNX Runtime 1.17 o superior; en Horizon se sustituyó GroupQueryAttention para compatibilidad con runtimes antiguos, lo que puede afectar al rendimiento frente al original.
- El grafo `horizon-decoder.cpu.int4.onnx` depende de `horizon-decoder.webgpu.int4.onnx`; si se separan los ficheros, la ejecución en CPU falla.
- Sin descargas ni valoraciones en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su fiabilidad.
- No se documentan sesgos conocidos ni cobertura detallada por idioma dentro de los 14 de Horizon.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kkrishnan90/whispr-asr-packs
- Fichero de licencias: https://huggingface.co/kkrishnan90/whispr-asr-packs/blob/main/LICENSES.md
- Modelo original bielorruso: https://huggingface.co/sheptai/whisper-small-belarusian-v2
- Modelo original Horizon: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
