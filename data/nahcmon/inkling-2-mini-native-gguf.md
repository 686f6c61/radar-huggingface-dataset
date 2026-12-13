# nahcmon/Inkling-2-Mini-native-GGUF

## Resumen

Inkling-2-Mini native GGUF es una conversión a formato GGUF del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario nahcmon. Se trata de una arquitectura Mixture of Experts (MoE) de 26.070 millones de parámetros totales, cuyo rasgo distintivo es que conserva los pesos de los expertos tal como los publicó el autor original: 4 bits NVFP4 en las capas 0-19 y FP8 en las capas 20-23, sin una segunda cuantización. El objetivo es ofrecer una inferencia prácticamente sin pérdida sobre una única GPU NVIDIA de 12 GB, algo imposible con el modelo en precisión completa.

La conversión no funciona con llama.cpp estándar: requiere un motor modificado, inkling-fast-llama.cpp, que implementa una caché de expertos en VRAM respaldada por RAM paginada y transferencias por PCIe bajo demanda. Se distribuyen dos variantes: una "Lossless" (Q8_0 en el resto de tensores, 17,5 GB) y una "Exact" (BF16 en el resto, 19,0 GB), ambas con soporte multimodal de imagen mediante un proyector separado.

El modelo resuelve el problema clásico de los MoE grandes: el conjunto completo de expertos (15 GB) no cabe en una GPU de consumo, pero un subconjunto caliente puede residir en VRAM mientras el resto se sirve desde RAM. Con 64k de contexto, decodificación de 43,5 tok/s en modo Lossless y una concordancia top-1 del 98,34 % con la referencia en coma flotante, es relevante para quienes quieren ejecutar un MoE de 26B en hardware de gama alta de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con capas core repetidas tres veces por token |
| Parametros totales | 26.070.390.272 (26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (64k) en esta conversion; 32k en modo Exact con mayor velocidad |
| Tipos de cuantizacion | Expertos NVFP4 (capas 0-19) y FP8 (capas 20-23) sin recuantizar; resto en Q8_0 (Lossless) o BF16 (Exact); KV cache q8_0 o F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp modificado), proyector multimodal mmproj GGUF |

## Arquitectura y entrenamiento

Inkling-2-Mini es un transformer de tipo Mixture of Experts en el que las capas core se ejecutan tres veces por token generado, un esquema de recirculación que amplía la profundidad efectiva sin incrementar el número de parámetros. Los pesos se publicaron originalmente con los expertos ya cuantizados a 4 bits NVFP4 en las capas 0-19 y a FP8 en las capas 20-23; esta conversión los copia byte a byte, de modo que la única diferencia respecto al original es el formato del resto de tensores (trunk, embeddings, cabezas) y el motor de inferencia.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card de esta conversión se centra en los aspectos de ingeniería de inferencia: caché de expertos compartida entre las tres pasadas de las capas core, expertos en memoria paginada con subida a plena tasa PCIe 4.0 (24 GiB/s), dos planos de activación de 8 bits para aproximar precisión de ~15 bits con kernels enteros, y matmuls estrictos en F32 (cuBLAS sin TF32) para las capas no-expertas. Estas técnicas reducen el coste por visita de capa de 215 a 15 microsegundos y elevan la decodificación de 34 a 43,5 tok/s en modo Lossless.

## Capacidades

- Generación de texto conversacional de un solo chat a la vez en esta conversión (sin multiplexación de sesiones).
- Entrada de imágenes mediante el proyector mmproj-Inkling-2-Mini-Q8_0.gguf (346 MB), activado por defecto en el launcher y desactivable con -NoVision.
- Razonamiento multi-paso implícito en la arquitectura de capas recirculadas.
- Procesamiento de prompts largos: hasta 64k tokens de contexto, con decodificación estable tras prompts de 29k-35,6k tokens.
- Compatibilidad con endpoints (tag endpoints_compatible) para servir vía API.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local con contexto largo: con 64k tokens de ventana y decodificación de 40-43 tok/s, permite mantener conversaciones multi-turno con documentos extensos adjuntos en una sola GPU de 12 GB.
- Análisis de documentos e imágenes en puesto de trabajo: el proyector multimodal permite introducir capturas, diagramas o páginas escaneadas junto a texto; el coste es de 2 a 4 tok/s de decodificación por la VRAM que ocupa la torre de visión (400 MiB).
- Procesamiento por lotes de prompts largos en local: el procesamiento de prompt alcanza 1.076-1.128 tok/s con lotes de 2.048 tokens, adecuado para resumir o clasificar corpus de decenas de miles de tokens sin depender de la nube.
- Prototipado e investigación sobre MoE con cuantización mixta: sirve para estudiar el impacto de NVFP4/FP8 en la calidad (KLD 0.0009-0.0030) y para validar técnicas de caché de expertos en hardware de consumo.
- Evaluación de calidad de cuantizaciones: las métricas de concordancia top-1 (98,34 % Lossless, 98,96 % Exact) y KLD permiten comparar variantes de cuantización contra una referencia en coma flotante.
- Servicio de inferencia privado y air-gapped: al ejecutarse íntegramente en una estación de trabajo con 12 GB de VRAM y 32 GB de RAM, es apto para entornos sin conectividad externa donde los datos no pueden salir del equipo.
- Generación asistida de código o texto técnico en local: no hay benchmarks publicados que confirmen rendimiento específico en código, por lo que su idoneidad en ese dominio queda por validar.

## Benchmarks y rendimiento

Mediciones del autor en RTX 3080 Ti 12 GB, Ryzen 5 5600X, 32 GB RAM, Windows 11, contexto 64k:

| Metrica | Lossless (native-q8) | Exact (native-mix) |
|---|---:|---:|
| Concordancia top-1 con la referencia (decodificación) | 98,34 % | 98,96 % |
| Concordancia top-1 (procesamiento de prompt, lotes 512/256) | 98,15 % | 98,98 % / 99,11 % |
| KLD media en procesamiento de prompt | 0,0030 | 0,0009 |
| Decodificación, prompt corto | 43,5 tok/s | 31,6 tok/s |
| Decodificación tras prompt de 29k tokens | 40,7 tok/s | 30,1 tok/s |
| Procesamiento de prompt, 5,7k / 29k tokens | 1.076 tok/s | 833 / 889 tok/s |
| VRAM | 11,3 GB | 11,2 GB |
| KV cache | q8_0 | F16 |
| Con imagen: decodificación corto / tras 8,9k / tras 35,6k | 40-44 / 38,5 / 35,9 tok/s | 28-31 / 27,6 / 26,7 tok/s |
| Con imagen: procesamiento de prompt, 8,9k / 35,6k | 1.084 / 1.128 tok/s | 845 / 892 tok/s |

El techo de concordancia con la referencia en coma flotante es del 99,15 %, medido variando el tamaño de lote (el orden de las sumas en coma flotante cambia el resultado). El modo Exact (KLD 0,0009-0,0011) queda dentro de ese ruido. A 32k de contexto, el modo Exact alcanza 37 tok/s porque el menor KV cache libera memoria para la caché de expertos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU NVIDIA con 12 GB de VRAM como mínimo (probado en RTX 3080 Ti); el motor requiere CUDA.
- 32 GB de RAM del sistema, con unos 17 GB libres para los expertos paginados.
- Para entrada de imagen, restar 400 MiB de VRAM a la caché de expertos (coste de 2-4 tok/s) y añadir el proyector mmproj de 346 MB.
- No funciona con llama.cpp estándar: es necesario compilar inkling-fast-llama.cpp desde el repositorio del autor.
- Opciones de despliegue: llama-server del motor modificado, launcher de Windows run-inkling-native.ps1, servidor compatible con endpoints. Alternativas del mismo autor: cuantización de 9,2 GB (Uncensored-fast-GGUF, ~82 tok/s, 128k contexto, 8 chats) y EXL3 de 2,83 bpw (100 tok/s, 64k contexto) para ExLlamaV3.
- Throughput: 43,5 tok/s (Lossless) y 31,6 tok/s (Exact) en decodificación corta; el límite es el coste por visita de capa (~0,31 ms) más ~0,19 ms por experto ausente, con el enlace PCIe saturado. Con 8,5 GB de expertos cacheados (96 % de aciertos) se llegarían a 54 tok/s, pero no cabe junto al trunk BF16 y el KV cache F16 en 12 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini native GGUF (esta conversion) | 26,07B | 64k | GGUF (motor modificado) | Apache 2.0 | Expertos NVFP4/FP8 originales; 43,5 tok/s en 12 GB |
| Inkling-2-Mini-Uncensored-fast-GGUF (mismo autor) | 26,07B (base) | 128k | GGUF | Apache 2.0 | 9,2 GB, ~82 tok/s, imágenes, 8 chats simultáneos |
| Inkling-2-Mini-fast-exl3 (mismo autor) | 26,07B (base) | 64k | EXL3 2,83 bpw | Apache 2.0 | 100 tok/s, imágenes, requiere ExLlamaV3 |
| thinkingmachines/Inkling-2-Mini (original) | 26,07B | no disponible | safetensors (NVFP4/FP8) | Apache 2.0 | Pesos de referencia sin conversión |

No se dispone de información sobre modelos de otros autores comparables en esta categoría.

## Limitaciones y advertencias

- No carga en llama.cpp estándar: requiere el motor inkling-fast-llama.cpp, lo que limita la portabilidad y añade mantenimiento.
- Un solo chat simultáneo en esta conversión (np 1); para concurrencia hay que usar la variante de 9,2 GB.
- El rendimiento depende críticamente del ancho de banda PCIe y de la RAM del sistema; en equipos con menos de 32 GB o PCIe 3.0 el throughput caerá.
- La concordancia top-1 no es del 100 %: el modo Lossless se queda en 98,34 % y el Exact en 98,96 % respecto a la referencia en coma flotante, con KLD de 0,0030 y 0,0009 respectivamente.
- La torre de visión reduce la caché de expertos y, por tanto, la velocidad de decodificación (2-4 tok/s).
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse por separado sobre el modelo base.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe uniforme.
- Licencia Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales del modelo base más allá de la licencia declarada.
- El repositorio tiene 0 likes y 1.647 descargas en el momento de la consulta; es una conversión de terceros, no oficial del autor original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nahcmon/Inkling-2-Mini-native-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor de inferencia: https://github.com/nahcmon/inkling-fast-llama.cpp
- Variante rapida de 9,2 GB: https://huggingface.co/nahcmon/Inkling-2-Mini-Uncensored-fast-GGUF
- Variante EXL3: https://huggingface.co/nahcmon/Inkling-2-Mini-fast-exl3
