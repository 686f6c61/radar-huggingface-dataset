# hdae/karume-irodori-v4.1-small

## Resumen

Karume Irodori v4.1 Small es una distribución del modelo de síntesis de voz (TTS) en japonés Irodori-TTS v4.1 Small, convertido al formato de contenedor `.krm` del runtime de inferencia WebGPU Karume. El modelo original lo desarrolla Aratako y se basa en una arquitectura rectified-flow DiT (Diffusion Transformer) con un backbone de texto ModernBERT en japonés (sbintuitions/modernbert-ja-310m) y un códec de audio Semantic-DACVAE-Japanese-32dim. Esta conversión la publica el usuario hdae y no está afiliada ni respaldada por Aratako ni por SB Intuitions.

El objetivo de esta distribución es ejecutar TTS japonés directamente en el navegador, en Node (con una implementación de WebGPU) y en Deno, sin necesidad de infraestructura de servidor GPU dedicada. La cadena de inferencia se compone de nueve grafos: backbone ModernBERT compartido, proyectores de condición (`text_proj`, `caption_proj`), codificador de altavoz de referencia, predictor de duración, DiT dividido en `dit_context` y `dit`, y códec DACVAE como `codec_decoder` / `codec_encoder`.

La relevancia actual radica en que permite clonación de voz y generación de audio en el cliente con un modelo de tamaño pequeño, cuantizado a f32/f16/i8 e i4 (GPTQ) en el DiT, y con un decodificador por teselas que respeta el límite por defecto de 128 MiB de buffer de almacenamiento de WebGPU. La licencia es MIT. No se han publicado datos de benchmarks ni especificaciones de parámetros en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rectified-flow DiT (Diffusion Transformer) con backbone de texto ModernBERT-ja y codec Semantic-DACVAE-Japanese-32dim |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f32, f16, i8; i4 con calibracion GPTQ en el DiT (`dit` / `dit_context`) |
| Idiomas soportados | japones (etiqueta `japanese` de la model card) |
| Licencia | MIT (pesos originales, backbone y codec); codec derivado de facebook/dacvae-watermarked, Apache-2.0 |
| Formato de pesos | Contenedor Karume `.krm` (secuencia de partes con grafo y descriptores embebidos); no legible por la implementación upstream |
| Frecuencia de muestreo de salida | 48000 Hz, mono, f32 |
| Runtime | Karume 0.25.0 (exportador), manifiesto `karume/6`, pipeline `irodori/1` |
| Tamano del repositorio | 15.4 GB |
| Backbone de texto | sbintuitions/modernbert-ja-310m (fine-tuned) |
| Codec de audio | Aratako/Semantic-DACVAE-Japanese-32dim |

## Arquitectura y entrenamiento

La arquitectura es un rectified-flow DiT para síntesis de voz, con condicionamiento por texto y por referencia de altavoz. El texto se procesa con un backbone ModernBERT en japonés de 310M parámetros, afinado para la tarea. La generación de audio se realiza mediante integración de Euler sobre el DiT, con dos ramas por paso por classifier-free guidance: `dit_context` calcula las claves y valores de condicionamiento una vez por generación, y `dit` ejecuta un forward por paso de Euler y por rama de CFG. Un predictor de duración determina la longitud de la secuencia de salida. El códec DACVAE convierte latentes en forma de onda y viceversa, con 32 dimensiones semánticas y una frecuencia de muestreo de 48 kHz.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La model card indica explícitamente que no se ha realizado reentrenamiento ni fine-tuning en esta conversión: solo conversión de formato y cuantización. Las innovaciones técnicas destacables de esta distribución son la división del DiT en dos grafos para reutilizar el condicionamiento, la decodificación por teselas del códec (bit-exacta frente a una decodificación de una sola pasada) para respetar el límite de 128 MiB de WebGPU, y la cuantización i4 con calibración GPTQ en el DiT. El `codec_encoder` no está teselado, por lo que referencias de audio largas pueden exceder ese límite.

## Capacidades

- Síntesis de voz en japonés a partir de texto, con salida de audio mono f32 a 48 kHz lista para `encodeWav`.
- Clonación de voz mediante referencia de altavoz, aceptada como audio mono f32 (lo que devuelve `decodeWav`) o como latente DACVAE directamente.
- Condicionamiento por caption además de por texto, a través de `caption_proj`.
- Predicción de duración para control de la longitud de la locución.
- Ejecución en navegador (WebGPU), Node (con implementación de WebGPU inyectada) y Deno.
- No se documentan en esta distribución capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de altavoz.
- El audio de referencia debe estar ya a 48 kHz: no hay remuestreador y una frecuencia distinta se rechaza en lugar de convertirse silenciosamente.

## Casos de uso

- Síntesis de voz en aplicaciones web sin backend: el modelo se ejecuta en el navegador mediante WebGPU, de modo que la generación de audio ocurre en el cliente y no requiere enviar texto a un servidor.
- Clonación de voz para accesibilidad: un usuario puede proporcionar una muestra de referencia a 48 kHz y generar locuciones con esa voz para lectores de pantalla o interfaces de voz personalizadas.
- Doblaje y localización de contenido japonés: integrado en una herramienta de escritorio o Node, permite generar pistas de voz para vídeos o presentaciones a partir de guiones de texto.
- Prototipado rápido de asistentes conversacionales en japonés: al ejecutarse en Deno o Node, se puede incorporar en un pipeline de desarrollo sin aprovisionar GPUs en la nube.
- Generación de audiolibros y pódcasts: el predictor de duración y el condicionamiento por caption permiten controlar la longitud y el estilo de la locución por segmentos.
- Pruebas de UX de voz en entornos con recursos limitados: el decodificador por teselas permite ejecutar la síntesis en GPUs con el límite por defecto de 128 MiB de buffer de almacenamiento de WebGPU.
- Investigación en TTS en el navegador: sirve como referencia de implementación de un pipeline rectified-flow DiT completo con códec DACVAE en WebGPU, con cuantización i4 GPTQ en el DiT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las fichas de los modelos upstream (Irodori-TTS v4.1 Small, modernbert-ja-310m y Semantic-DACVAE-Japanese-32dim) para evaluaciones, que no se incluyen en esta distribución.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 15.4 GB, pero la inferencia usa pesos cuantizados (f32/f16/i8, e i4 en el DiT), por lo que la huella en memoria es menor que el tamaño del repo.
- GPU recomendadas: no disponibles en la información proporcionada. El runtime está diseñado para WebGPU, por lo que requiere una GPU con soporte de WebGPU.
- GPU de consumo: el decodificador está teselado para caber en GPUs con el límite por defecto de 128 MiB de buffer de almacenamiento de WebGPU, lo que sugiere compatibilidad con GPUs de consumo modernas; no se especifican modelos concretos.
- El `codec_encoder` no está teselado: referencias de audio largas pueden superar el límite de 128 MiB.
- Opciones de despliegue: runtime Karume (navegador con WebGPU, Node con implementación de WebGPU, Deno). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato de contenedor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Karume Irodori v4.1 Small (esta ficha) | no disponible | no disponible | japones | MIT | `.krm`, Karume/WebGPU |
| Aratako/Irodori-TTS-v4.1-Small (upstream) | no disponible | no disponible | japones | MIT | checkpoint original, implementación PyTorch |
| sbintuitions/modernbert-ja-310m | 310M (backbone de texto) | no disponible | japones | MIT | safetensors (backbone) |
| Aratako/Semantic-DACVAE-Japanese-32dim | no disponible | no disponible | japones | MIT (derivado de Apache-2.0) | checkpoint de códec |

La comparación se limita a los componentes referenciados en la información disponible; no se dispone de datos de rendimiento ni de otros modelos TTS japoneses comparables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo soporta japonés según la etiqueta de la model card; no se documentan otros idiomas.
- El audio de referencia debe estar a 48 kHz exactos; no hay remuestreo y se rechaza cualquier otra frecuencia.
- El `codec_encoder` no está teselado, por lo que referencias de audio largas pueden exceder el límite de 128 MiB de WebGPU.
- Los pesos están cuantizados (incluido i4 GPTQ en el DiT) respecto al modelo original; puede haber degradación de calidad frente al checkpoint sin cuantizar, no cuantificada en la información disponible.
- El contenedor `.krm` no es legible por la implementación upstream de Irodori-TTS; no es interoperable con el ecosistema PyTorch estándar.
- La distribución no está afiliada ni respaldada por Aratako ni por SB Intuitions; es una conversión no oficial.
- El códec omite la rama de watermarking en `codec_decoder`, por lo que el audio generado no lleva la marca de agua del modelo base facebook/dacvae-watermarked.
- La licencia del códec deriva de Apache-2.0 (facebook/dacvae-watermarked) además de MIT; conviene revisar `LICENSE.md` para los componentes del códec en uso comercial.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad en esta distribución; la model card remite a las fichas upstream.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hdae/karume-irodori-v4.1-small
- Modelo base (pesos): https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Implementación upstream: https://github.com/Aratako/Irodori-TTS
- Backbone de texto: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Códec: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Códec predecesor: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese
- Modelo base del códec: https://huggingface.co/facebook/dacvae-watermarked
- Contenedores de backbone y códec referenciados: https://huggingface.co/hdae/karume-irodori-v4-small
