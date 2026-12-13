# Enntity/Drama-3-NVFP4-Sparkle

## Resumen

Drama-3-NVFP4-Sparkle es una conversión del modelo de síntesis de voz (text-to-speech) Drama 3, desarrollado originalmente por Fish Audio, preparada por Enntity para ejecutarse en Glitter, su motor de inferencia propio, sobre una única NVIDIA DGX Spark. El paquete no es un modelo en el sentido convencional de pesos en safetensors o GGUF: es un artefacto empaquetado (`.glit`) con un manifiesto que Glitter descarga, verifica por checksum y carga directamente. Se trata de una finetune de conversión de precisión, no de un reentrenamiento: el modelo base sigue siendo `fishaudio/drama-3`.

La relevancia del artefacto es acotada y muy específica: demuestra el despliegue de un TTS de Fish Audio en hardware de escritorio de NVIDIA (arquitectura GB10) con cuantización NVFP4 en las capas densas y BF16 en la torre de codebook y las cabeceras de salida, más un decodificador de códec de audio compilado como motor TensorRT en FP16. El repo ocupa 18,1 GB y no incluye voces: la voz es una grabación de referencia corta que aporta el usuario.

No hay información pública sobre arquitectura interna, número de parámetros, contexto de audio ni idiomas soportados en la documentación proporcionada. Las cifras de rendimiento declaradas (12,5 ms por frame de audio, 3,7 veces más rápido que tiempo real, 72 ms de latencia de inicio de línea con voz en caché) proceden de la model card del autor y se midieron con cinco modelos más cargados en el mismo proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS de Fish Audio; pesos en capas densas NVFP4, codebook y cabeceras en BF16) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (capas densas) y BF16 (codebook tower y output heads); decodificador de audio en FP16 (TensorRT) |
| Idiomas soportados | no disponible |
| Licencia | Fish Audio Community License 1.0 |
| Formato de pesos | `.glit` (paquete propietario de Glitter) + `.plan` (motor TensorRT) + `tokenizer.json` + `sparkle.json` (manifiesto) |

Otros datos del repo: tamano de 18,1 GB, pipeline `text-to-speech`, creado el 2026-12-12, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Drama 3 (tipo de transformer, atencion, capas, regimen de entrenamiento ni volumen de datos). Lo que si documenta el autor es el proceso de conversion: las capas densas se cuantizan a NVFP4, mientras que la torre de codebook y las cabeceras de salida se mantienen en BF16 para preservar la calidad de la sintesis; el decodificador del codec de audio (denominado `fish_dac_dec_fp16.plan`) se compila como motor TensorRT en FP16.

Los motores TensorRT se construyeron especificamente para la GPU GB10 de la DGX Spark con TensorRT 10.13.3.9, la version incluida en la imagen `nvcr.io/nvidia/pytorch:25.10-py3` sobre la que se construye la imagen Docker de Glitter. Esto implica que los artefactos no son portables: no cargan en otras GPU ni con otras versiones de TensorRT. No se documenta si hubo RLHF, DPO ni detalles del dataset de entrenamiento original.

## Capacidades

- Sintesis de voz a partir de texto (text-to-speech) en el pipeline declarado.
- Clonacion de voz mediante grabacion de referencia corta: el paquete no incluye voces y el usuario debe aportar una muestra; el estudio de SparkLive genera una por avatar.
- Generacion de audio por frames con latencia de inicio de linea de 72 ms cuando la voz esta en cache.
- Ejecucion en un unico dispositivo DGX Spark junto a otros cinco modelos en el mismo proceso, segun la model card.
- Integracion con SparkLive como motor de voz del proyecto.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Doblaje y locucion automatizada en produccion de video: el modelo sintetiza lineas de guion con una voz de referencia concreta y arranca cada linea en 72 ms con la voz cacheada, lo que permite iterar sobre guiones largos sin esperas perceptibles por fragmento.
- Avatares conversacionales en SparkLive: al ser el motor de voz del proyecto, encaja en pipelines donde un avatar necesita responder en tiempo real; la velocidad de 3,7 veces tiempo real deja margen para el resto del pipeline (LLM, orquestacion) en el mismo equipo.
- Asistentes de voz en local para entornos con requisitos de privacidad: al ejecutarse en una DGX Spark sin dependencia de servicios externos, permite sintetizar respuestas sin enviar texto ni audio a terceros.
- Prototipado de interfaces de voz para desarrollo de producto: el comando `glitter install drama3` y el manifiesto con checksums simplifican la puesta en marcha y la verificacion de integridad de los artefactos en un equipo de desarrollo.
- Generacion de audiolibros y contenido narrado por lotes: la velocidad superior al tiempo real permite procesar horas de texto en menos tiempo del que duraria la reproduccion, siempre que la licencia cubra el uso previsto.
- Pruebas de calidad de sintesis y comparativas de cuantizacion: al mantener codebook y cabeceras en BF16 frente a capas densas en NVFP4, sirve para evaluar el impacto de la cuantizacion en la calidad percibida de la voz dentro de un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de velocidad medidas en una DGX Spark con cinco modelos mas cargados en el mismo proceso:

| Metrica | Valor declarado |
|---|---|
| Tiempo por frame de audio | 12,5 ms |
| Velocidad relativa | 3,7x tiempo real |
| Latencia de inicio de linea (voz en cache) | 72 ms |
| Hardware de medida | 1x NVIDIA DGX Spark (GPU GB10) |

No se aportan cifras de calidad (MOS, similitud de voz, WER) ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- GPU: exclusivamente NVIDIA DGX Spark (GB10). Los motores TensorRT se compilaron para esa GPU y no cargan en otras.
- Version de TensorRT: 10.13.3.9, la de la imagen `nvcr.io/nvidia/pytorch:25.10-py3`; otras versiones no son compatibles con los `.plan` incluidos.
- VRAM: no disponible de forma explicita; el repo pesa 18,1 GB y la model card indica que convive con otros cinco modelos en el mismo proceso en una sola DGX Spark.
- GPU de consumo: no es desplegable en GPU consumer (RTX 4090, etc.) por la compilacion especifica de los motores TensorRT para GB10.
- Opciones de despliegue: Glitter (`glitter install drama3`) o la imagen Docker de Glitter; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12,5 ms por frame de audio, 3,7x tiempo real y 72 ms para iniciar una linea con voz en cache, segun el autor.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos TTS comparables (parametros, contexto, rendimiento o licencia) que permitan una comparacion rigurosa. Como referencia interna, el unico punto de comparacion documentado es el modelo base `fishaudio/drama-3`, del que este paquete es una conversion de precision para Glitter; no se aportan metricas del base sin cuantizar.

## Limitaciones y advertencias

- Portabilidad nula: los motores TensorRT estan compilados para GB10 y TensorRT 10.13.3.9; no funcionan en otras GPU ni versiones.
- Formato propietario: los pesos van en `.glit`, no en safetensors ni GGUF, lo que ata el uso al ecosistema Glitter.
- Sin voces incluidas: requiere aportar una grabacion de referencia; la calidad depende de esa muestra.
- Licencia restrictiva: uso gratuito solo para investigacion y fines no comerciales; uso comercial permitido unicamente con ingresos anuales inferiores a 500.000 USD; ofrecerlo como servicio de TTS o clonacion de voz exige licencia de Fish Audio.
- Uso etico: prohibido imitar la voz de una persona real sin su consentimiento o con fines de engano.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue sin verificacion.
- Sin datos de sesgo ni de tasa de alucinacion (en TTS, errores de pronunciacion o prosodia) en la informacion disponible.
- Repo sin traccion publica (0 descargas, 0 likes) y creado recientemente: no hay evidencia de comunidad ni de validacion independiente.
- Enntity modifico los materiales de Fish Audio; el aviso de atribucion esta en `NOTICE` y conviene revisarlo antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Enntity/Drama-3-NVFP4-Sparkle
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Repositorio de Glitter: https://github.com/Enntity/glitter
- Proyecto SparkLive: https://github.com/Enntity/sparklive
- Licencia (archivo en el repo): LICENSE.md
- Atribucion (archivo en el repo): NOTICE
