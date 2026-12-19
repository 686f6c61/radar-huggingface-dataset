# Enntity/Drama-3-NVFP4-Sparkle

## Resumen

Drama-3-NVFP4-Sparkle es un paquete de pesos del modelo de síntesis de voz (text-to-speech) Drama 3 de Fish Audio, convertido por Enntity para ejecutarse en Glitter sobre una única NVIDIA DGX Spark. El modelo base es `fishaudio/drama-3`, un sistema TTS con clonación de voz a partir de grabaciones de referencia de hasta 29 segundos. La conversión cuantiza las capas densas a NVFP4 y mantiene en BF16 la torre de codebook y las cabezas de salida, mientras que el códec de audio (Fish DAC) se compila como motores TensorRT separados: decodificador en FP16 y codificador en FP32.

La relevancia de esta ficha radica en que es un despliegue optimizado para hardware concreto (GPU GB10 de DGX Spark) con motores TensorRT precompilados, lo que limita su portabilidad pero ofrece métricas de rendimiento verificadas: 12,5 ms por frame de audio (3,7 veces más rápido que tiempo real) y 72 ms de latencia de arranque de frase con la voz en caché. El repositorio ocupa 19,1 GB y no incluye voces predefinidas: el usuario debe aportar una grabación o generar una voz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de síntesis de voz (TTS) basado en Fish Audio Drama 3; capas densas en NVFP4, torre de codebook y cabezas de salida en BF16; códec de audio Fish DAC en TensorRT (decodificador FP16, codificador FP32) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la grabación de referencia para clonación admite hasta 29 segundos) |
| Tipos de cuantización | NVFP4 (capas densas), BF16 (torre de codebook y cabezas), FP16 (decodificador de códec), FP32 (codificador de códec) |
| Idiomas soportados | no disponible |
| Licencia | Fish Audio Community License 1.0 |
| Formato de pesos | `.glit` (formato propietario de Glitter), motores TensorRT `.plan`, `tokenizer.json`, manifiesto `sparkle.json` |

## Arquitectura y entrenamiento

El paquete se construye sobre Drama 3 de Fish Audio, un modelo text-to-speech con capacidad de clonación de voz. En esta conversión, las capas densas se almacenan en NVFP4 y la torre de codebook junto con las cabezas de salida permanecen en BF16, lo que sugiere una arquitectura de generación de tokens de audio (codebook) decodificados posteriormente por el códec Fish DAC. El códec se divide en dos motores TensorRT: un decodificador FP16 que convierte códigos en audio y un codificador FP32 que transforma una grabación de hasta 29 segundos en los códigos usados para clonar una voz (ruta `POST /v1/audio/encode` introducida en la versión 1.1.0 del paquete).

Los motores TensorRT se compilaron específicamente para la GPU GB10 de DGX Spark con TensorRT 10.13.3.9, la versión presente en la imagen `nvcr.io/nvidia/pytorch:25.10-py3` sobre la que se construye la imagen Docker de Glitter. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa u otras técnicas de atención.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto.
- Clonación de voz a partir de una grabación de referencia de hasta 29 segundos mediante la ruta `POST /v1/audio/encode`.
- Generación de voces nuevas ("una que el modelo genera"), según la model card.
- Integración con SparkLive, que usa el modelo como voz para avatares y dispone de un estudio para crear voces.
- Ejecución en una única DGX Spark con otros cinco modelos cargados en el mismo proceso.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada distinto al de referencia ni multilingüismo.

## Casos de uso

- Atención al cliente automatizada con voz sintética: el modelo puede generar respuestas habladas en tiempo real (12,5 ms por frame, 3,7 veces más rápido que tiempo real) a partir de texto, con una latencia de arranque de frase de 72 ms cuando la voz está en caché, adecuada para diálogos interactivos.
- Avatares hablados en SparkLive: el paquete incluye el códec y el codificador necesarios para que el estudio de SparkLive cree una voz por avatar a partir de una grabación del usuario, y el modelo la use para locutar.
- Generación de audiolibros y narración: la síntesis de voz a partir de texto con voces clonadas permite narrar documentos largos, siempre que la licencia lo permita (uso no comercial o comercial por debajo de 500.000 USD de ingresos anuales).
- Prototipado de asistentes de voz en local: al ejecutarse en una DGX Spark con Glitter, permite desplegar un TTS sin depender de servicios en la nube, útil para investigación y desarrollo.
- Accesibilidad y lectura de contenido: convertir texto en audio para personas con discapacidad visual o para consumo de contenido en formato audio, usando voces propias o con consentimiento.
- Pruebas de doblaje y preproducción: generar pistas de voz temporales para vídeo o animación usando una voz grabada por el propio equipo, antes de contratar locución profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de rendimiento de inferencia: 12,5 ms por frame de audio y 3,7 veces más rápido que tiempo real en una DGX Spark con cinco modelos adicionales cargados en el mismo proceso, y 72 ms de latencia de arranque de frase con la voz en caché.

## Requisitos de hardware

- GPU: NVIDIA DGX Spark (GPU GB10). Los motores TensorRT se compilaron para GB10 con TensorRT 10.13.3.9 y no cargan en otras GPU ni en otras versiones de TensorRT.
- VRAM estimada: no disponible; el repositorio ocupa 19,1 GB, pero no se desglosa el consumo en memoria durante la inferencia.
- GPU de consumo: no compatible, ya que los motores TensorRT `.plan` están atados a la GPU GB10 y a la versión de TensorRT indicada.
- Despliegue: Glitter (`glitter install drama3`), con imagen Docker basada en `nvcr.io/nvidia/pytorch:25.10-py3`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12,5 ms por frame de audio (3,7x tiempo real); 72 ms de arranque de frase con voz en caché.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El único punto de referencia es el modelo base `fishaudio/drama-3`, del que este paquete es una conversión cuantizada y optimizada para DGX Spark; no se aportan datos de parámetros, contexto ni benchmarks de ninguno de los dos.

## Limitaciones y advertencias

- Los motores TensorRT están compilados exclusivamente para la GPU GB10 de DGX Spark con TensorRT 10.13.3.9; no son portables a otras GPU ni a otras versiones de TensorRT.
- El paquete no incluye voces: es necesario aportar una grabación o generar una voz.
- La licencia Fish Audio Community License 1.0 permite uso gratuito para investigación y uso no comercial; el uso comercial solo se permite con ingresos anuales inferiores a 500.000 USD, y ofrecer el modelo como servicio de TTS o clonación de voz requiere una licencia de Fish Audio.
- La licencia prohíbe imitar la voz de una persona real sin su consentimiento o con fines engañosos.
- Enntity modificó los materiales de Fish Audio; el archivo `NOTICE` documenta cómo.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por parte de terceros.
- La ruta `POST /v1/audio/encode` requiere Glitter 1.1.0 o posterior; versiones anteriores cargan el paquete pero ignoran el codificador.

## Enlaces

- Hugging Face: https://huggingface.co/Enntity/Drama-3-NVFP4-Sparkle
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Repositorio Glitter: https://github.com/Enntity/glitter
- Repositorio SparkLive: https://github.com/Enntity/sparklive
- Licencia (referenciada en la model card): `LICENSE.md` del repositorio
