# lrq3000/Magenta-RealTime-2-GGUF-quantized

## Resumen

Magenta RealTime 2 es un modelo de generación musical en tiempo real desarrollado por Google DeepMind, capaz de producir audio estéreo a 48 kHz a partir de indicaciones de texto y audio de estilo. Esta ficha describe la publicación `lrq3000/Magenta-RealTime-2-GGUF-quantized`, que no es el modelo original sino un conjunto de cuantizaciones GGUF K-quant e IQ-quant derivadas de las conversiones oficiales a audio.cpp, con el objetivo de reducir el tamaño de descarga y el conjunto de pesos residentes en memoria manteniendo la salida de audio.

El paquete cubre dos variantes del modelo base: Small (230M de parámetros en el generador) y Base (2,4B), empaquetadas en ficheros GGUF autocontenidos. Solo se cuantizan las matrices del generador de 2 a 6 bits; el códec SpectroStream, el codificador de estilo MusicCoCa, el mapper, el codebook del cuantizador vectorial residual y los tensores de normalización, sesgo, escala y attention-sink permanecen en F32. Por tanto, el ahorro real depende del peso relativo del generador dentro de cada variante.

La relevancia de esta publicación es práctica: permite ejecutar Magenta RealTime 2 en hardware más modesto con el motor audio.cpp (v0.9.7), manteniendo la arquitectura, el vocabulario y la configuración del modelo original sin modificaciones. No es un lanzamiento oficial de Google ni de audio.cpp, y hereda la licencia CC BY 4.0 del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de generación de audio con códec SpectroStream, codificador MusicCoCa y generador transformer) |
| Parametros totales | 2.673.898.968 (dato de safetensors del repo; el generador de Base es de 2,4B y el de Small de 230M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K, Q5_K, IQ4_NL, Q4_K, IQ4_XS, IQ3_S, Q3_K, IQ3_XXS, Q2_K, IQ2_S (generador a 2-6 bits; resto de tensores en F32/F16) |
| Idiomas soportados | No disponible |
| Licencia | CC BY 4.0 (heredada de google/magenta-realtime-2) |
| Formato de pesos | GGUF (un fichero autocontenido por variante) |

## Arquitectura y entrenamiento

El modelo original combina varios componentes: un códec de audio SpectroStream que opera a 48 kHz en estéreo, un codificador de texto/estilo MusicCoCa, un mapper intermedio y un generador transformer con atención temporal y cruzada que incluye attention sinks. Las cuantizaciones de esta publicación solo alteran las matrices del generador; el resto de tensores se conservan byte a byte respecto a la conversión del publicador.

La conversión se realizó con el convertidor `audiocpp_gguf` de audio.cpp v0.9.7 (commit `b913f2e4cfc731eb97712af5545d80f3dbd68cad`), que emplea `ggml_quantize_chunk` de ggml con cuantización por filas. Se fijaron explícitamente en F32 dos grupos que el convertidor habría reescrito: el codebook del cuantizador residual de MusicCoCa (`musiccoca/quantizer.0..11.weight`) y los embeddings de attention sink (`generator/temporal.*.{self,cross}.sink_{key,value}_embeddings`, 48 tensores en Small y 80 en Base). No se añadió, eliminó, renombró ni reformó ningún tensor, y la configuración, el vocabulario y la especificación del modelo se mantienen sin cambios. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de audio musical a partir de indicaciones de texto (text-to-audio) a 48 kHz en estéreo.
- Condicionamiento por estilo mediante el codificador MusicCoCa, que acepta referencias de texto y audio.
- Generación en tiempo real, orientada a síntesis musical interactiva.
- Dos variantes de capacidad: Small (230M en el generador) y Base (2,4B).
- Ejecución con el motor audio.cpp, con backends Vulkan y CPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Síntesis musical interactiva en directo: el modelo genera audio estéreo a 48 kHz en tiempo real, adecuado para instalaciones artísticas o herramientas de improvisación asistida por texto.
- Prototipado de bandas sonoras: generar bocetos musicales a partir de descripciones textuales y referencias de estilo antes de pasar a producción.
- Aplicaciones de escritorio con GPU de consumo: las variantes Small cuantizadas (desde 1,09 GiB) permiten desplegar generación musical local en equipos modestos mediante audio.cpp.
- Investigación en generación de audio: el paquete permite comparar el impacto de distintas cuantizaciones (Q2_K a Q6_K) sobre la calidad de salida con el mismo códec y configuración.
- Herramientas educativas de música: explorar la relación entre indicaciones de texto y resultados sonoros en entornos con recursos limitados.
- Integración en pipelines de creación de contenido: usar la variante Base Q4_K (2,31 GiB) para generar fragmentos musicales en servidores sin GPU de gran capacidad, reduciendo el peso residente frente al Q8_0 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta datos de tamaño y estado de ejecución (pruebas con `mrt2_probe` en Windows x64 con audio.cpp v0.9.7, backends Vulkan y CPU), sin métricas de calidad de audio.

## Requisitos de hardware

- VRAM estimada: depende de la variante. Small cuantizado ocupa entre 1,09 GiB (IQ2_S) y 1,19 GiB (Q6_K); Base cuantizado entre 1,78 GiB (IQ2_S) y 2,88 GiB (Q6_K). Hay que sumar el overhead del motor y los tensores F32 no cuantizados.
- GPU recomendadas: no especificadas en la información disponible. El motor audio.cpp soporta backends Vulkan y CPU, lo que amplía la compatibilidad más allá de CUDA.
- GPU de consumo: las variantes Small (desde ~1,1 GiB) caben en GPUs de consumo con suficiente VRAM libre; las variantes Base Q4_K/IQ4 (2,3 GiB) también son viables en tarjetas de gama media-alta.
- Opciones de despliegue: audio.cpp v0.9.7 (probado con `mrt2_probe`, backends Vulkan y CPU). No se documentan otros motores como llama.cpp, Ollama, vLLM o TGI para este modelo.
- Latencia y throughput: no disponibles. La model card indica que algunos ficheros no fueron ejercitados en ciertos backends ("not run"), lo que no implica fallo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Magenta RealTime 2 Base (Q8_0 original) | 2,4B en generador | No disponible | GGUF (audio.cpp) | CC BY 4.0 | 3,67 GB; referencia de calidad sin cuantizar |
| Magenta RealTime 2 Base Q4_K (esta publicacion) | 2,4B en generador | No disponible | GGUF | CC BY 4.0 | 2,48 GB; ahorro del 32,31 % |
| Magenta RealTime 2 Small Q4_K (esta publicacion) | 230M en generador | No disponible | GGUF | CC BY 4.0 | 1,22 GB; ahorro del 8,18 % |
| Otras alternativas de generación musical | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- No es un lanzamiento oficial: son cuantizaciones de terceros derivadas de la conversión de audio.cpp, no los pesos originales de Google.
- Solo se cuantiza el generador; el códec, MusicCoCa y otros tensores fijos en F32 imponen un suelo de tamaño, por lo que la variante Small apenas ahorra un 8-12 % frente al Q8_0.
- Las cuantizaciones agresivas (Q2_K, IQ2_S) pueden degradar la calidad de audio; no se aportan métricas objetivas de calidad en la model card.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; el condicionamiento textual depende del codificador MusicCoCa original.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución a Google LLC; deben respetarse los términos de uso del modelo upstream.
- El estado de ejecución de algunos ficheros en ciertos backends figura como "not run", por lo que la compatibilidad no está verificada para todas las combinaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lrq3000/Magenta-RealTime-2-GGUF-quantized
- Modelo base original: https://huggingface.co/google/magenta-realtime-2
- Revisión upstream citada: https://huggingface.co/google/magenta-realtime-2/tree/010aa0dcb0dfd27b24f0ad07b4dad63e8f9521cc
- Conversión GGUF de audio.cpp: https://huggingface.co/audio-cpp/Magenta-RealTime-2-GGUF/tree/16ebc99233e394fdb673ca1de94f1c81b560b5a0
