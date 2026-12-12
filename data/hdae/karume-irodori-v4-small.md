# hdae/karume-irodori-v4-small

## Resumen

Karume Irodori TTS v4 Small es una distribución del modelo de síntesis de voz japonesa Irodori-TTS v4 Small, convertido al formato de contenedor `.krm` del runtime de inferencia WebGPU Karume. El modelo original lo desarrolla Aratako y se basa en una arquitectura DiT (Diffusion Transformer) con flujo rectificado, apoyada en un backbone de texto ModernBERT en japonés y un códec neuronal DACVAE. Esta conversión, realizada por el usuario hdae, no está afiliada ni respaldada por Aratako ni por SB Intuitions.

La relevancia de esta distribución radica en que permite ejecutar un sistema completo de text-to-speech en el navegador, en Node y en Deno mediante WebGPU, sin depender de infraestructura de servidor. El contenedor incluye tanto los pesos del modelo como el grafo de cómputo, de modo que la inferencia se realiza desde un único repositorio. La cadena de inferencia se compone de nueve grafos que cubren la proyección de texto, la codificación del hablante de referencia, la predicción de duración, el DiT y el códec.

El paquete incorpora cuantización de los pesos en series `f32`/`f16`/`i8`, con una variante `i4` para el DiT calibrada con GPTQ. El repositorio ocupa 21,6 GB y se distribuye bajo licencia MIT, aunque los pesos del códec derivan de facebook/dacvae-watermarked, con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con flujo rectificado, backbone ModernBERT-JA y códec DACVAE |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `f32`, `f16`, `i8`, `i8-a8`, `i8+dit4` (DiT en i4 con calibración GPTQ); por defecto `i8-a8` |
| Idiomas soportados | japonés |
| Licencia | MIT (componentes del códec derivados de Apache 2.0) |
| Formato de pesos | contenedor Karume `.krm` (secuencia de partes con grafo y descriptores embebidos) |

## Arquitectura y entrenamiento

La cadena de inferencia se articula en nueve grafos: un backbone compartido ModernBERT en japonés (`sbintuitions/modernbert-ja-310m`), los proyectores de condición `text_proj` y `caption_proj`, el codificador de latentes de referencia `speaker`, el predictor de `duration`, el DiT dividido en `dit_context` (claves y valores de condicionamiento, calculados una vez por generación) y `dit` (una pasada por paso de Euler, más una por rama de classifier-free guidance), y el códec DACVAE en sus variantes `codec_decoder` y `codec_encoder`.

El modelo original es un DiT de flujo rectificado entrenado para síntesis de voz en japonés, con capacidad de clonación de voz a partir de audio de referencia. Esta distribución no reentrena ni ajusta los pesos: únicamente los convierte al contenedor Karume y los cuantiza. El exportador utilizado es `karume/0.25.0` y el manifiesto de distribución corresponde a `karume/6`. El decodificador se ejecuta por teselas para respetar el límite por defecto de 128 MiB de buffer de almacenamiento en GPUs, y el autor indica que el teselado es bit-exacto respecto a una decodificación de una sola pasada. El codificador del códec no está teselado, por lo que una referencia larga puede superar ese límite.

## Capacidades

- Síntesis de voz a partir de texto en japonés, con salida de muestras mono en f32 a la frecuencia del códec, listas para `encodeWav`.
- Clonación de voz mediante audio de referencia en mono f32 o directamente mediante un latente DACVAE.
- Predicción explícita de duración, integrada como grafo independiente en la cadena.
- Control de condicionamiento mediante proyector de texto y proyector de caption.
- Ejecución en navegador, Node (con implementación WebGPU provista) y Deno.
- Inferencia con cuantización seleccionable entre cinco variantes.
- No se documentan en esta distribución capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Síntesis de voz en aplicaciones web sin backend: el modelo se ejecuta íntegramente en el navegador mediante WebGPU, de modo que la generación de audio ocurre en el cliente y no requiere enviar texto a un servidor.
- Clonación de voz para locuciones personalizadas: se pasa una muestra de audio de referencia a 48 kHz y el `codec_encoder` la convierte en un latente que condiciona la generación, útil para mantener una identidad de voz consistente en series de contenido.
- Generación de audiolibros y contenido narrado en japonés: la predicción de duración y el control por caption permiten ajustar el ritmo y el estilo de la locución por segmentos.
- Prototipado de asistentes conversacionales en japonés: al ejecutarse en Node o Deno, puede integrarse en servicios de mensajería o en pipelines de generación de respuestas habladas.
- Pruebas de accesibilidad y lectura de contenido: conversión de texto de interfaces o documentos a voz dentro del propio navegador, sin dependencias de red.
- Evaluación comparativa de cuantizaciones: las variantes `f32`, `f16`, `i8`, `i8-a8` e `i8+dit4` permiten medir el compromiso entre calidad y requisitos de memoria en el mismo runtime.
- Investigación en TTS sobre WebGPU: el contenedor con grafo embebido facilita reproducir la cadena completa sin montar el entorno de entrenamiento original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 21,6 GB, pero el autor no publica cifras de memoria por cuantización.
- El runtime asume por defecto un límite de buffer de almacenamiento de 128 MiB por asignación; el decodificador se tesela para respetarlo, lo que sugiere compatibilidad con GPUs de gama media y con límites de WebGPU habituales.
- GPU recomendadas: no disponible. Al ejecutarse sobre WebGPU, depende de la implementación del navegador o del entorno; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el teselado del decodificador está diseñado para encajar en GPUs con el límite por defecto de 128 MiB.
- Opciones de despliegue: runtime Karume con pipeline `irodori/1`, en navegador, Node (con implementación WebGPU provista) y Deno. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Ejecución en navegador |
|---|---|---|---|---|---|
| hdae/karume-irodori-v4-small | TTS DiT + DACVAE cuantizado | japonés | MIT | `.krm` (Karume) | Sí, vía WebGPU |
| Aratako/Irodori-TTS-v4-Small | TTS DiT + DACVAE original | japonés | MIT | checkpoint original | No documentado |
| sbintuitions/modernbert-ja-310m | Modelo de lenguaje (backbone) | japonés | MIT | safetensors | No aplica |
| Aratako/Semantic-DACVAE-Japanese-32dim | Códec neuronal | japonés | MIT (derivado de Apache 2.0) | no disponible | No aplica |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés; no se documentan otros idiomas.
- El audio de referencia debe estar a 48 kHz y en mono f32: no hay remuestreador y una frecuencia distinta se rechaza en lugar de convertirse.
- El `codec_encoder` no está teselado, por lo que referencias largas pueden superar el límite de 128 MiB de buffer de almacenamiento.
- El contenedor no es legible por la implementación original de Aratako; requiere un lector que implemente `irodori/1`.
- Es una conversión no oficial, sin afiliación ni respaldo de Aratako ni de SB Intuitions.
- Los pesos del códec derivan de facebook/dacvae-watermarked (Apache 2.0) y el `codec_decoder` omite la rama de watermarking; conviene revisar las implicaciones de atribución y de marcado de audio.
- El autor remite a las model cards originales para capacidades, limitaciones, uso previsto, evaluaciones y seguridad; esta distribución no las reproduce.
- No se publican datos de sesgos, tasas de alucinación ni evaluaciones de calidad de audio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/hdae/karume-irodori-v4-small
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4-Small
- Backbone de texto: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Códec: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Códec de origen: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese
- Códec original de Facebook: https://huggingface.co/facebook/dacvae-watermarked
- Repositorio de implementación original: https://github.com/Aratako/Irodori-TTS
