# k41ch3n/cohere-transcribe-2.0-GGUF-ANE

## Resumen

Cohere Transcribe 2.0 (GGUF-ANE) es una distribución cuantizada y verificada del modelo CohereLabs/cohere-transcribe-2.0, un sistema de reconocimiento automático del habla (ASR) de aproximadamente 2.126 millones de parámetros (2,1 B) publicado por Cohere. El paquete lo mantiene el usuario k41ch3n y su objetivo es doble: ofrecer pesos GGUF listos para usar con el motor FlashASR y proporcionar un encoder compilado en Core ML que se ejecuta en la Apple Neural Engine (ANE) de los chips Apple Silicon, combinando inferencia concurrente en Metal GPU y ANE.

El modelo base resuelve el problema de transcripción multilingüe de audio a texto en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino). Esta variante añade cuantizaciones Q3_K_S y Q4_0 en GGUF, además de paquetes Core ML de 6 etapas con cuantización per-channel W8A16 que alcanzan un 99,839 % de colocación de operaciones en la ANE.

La relevancia actual reside en su enfoque de despliegue local en hardware de consumo: según las pruebas del autor en un Apple M2 Max, la combinación híbrida Metal + ANE logra velocidades de hasta 156,3× tiempo real con Q8_0 y 124,2× con Q3_K_S, con una huella de memoria moderada (~1,65 GB de footprint de proceso más 2,27 GB de GGUF mapeado). Está pensado para transcripción local, privada y de alto rendimiento en macOS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ASR basado en encoder Transformer (encoder de 6 etapas en Core ML); detalles completos del modelo base no disponibles |
| Parámetros totales | 2.126.060.560 (~2,1 B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (procesa audio en chunks; 139 chunks para 4.509,80 s en la prueba) |
| Tipos de cuantización | Q3_K_S (GGUF, ~923 MB), Q4_0 (GGUF, ~1,29 GB), Q8_0 (referenciado desde cstr/cohere-transcribe-2.0-GGUF), Core ML W8A16 per-channel |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, Core ML (.mlmodelc compilado), safetensors (modelo base BF16) |

## Arquitectura y entrenamiento

La información disponible describe el artefacto de despliegue, no los detalles de entrenamiento del modelo base. Se sabe que el encoder se compila en Core ML como un grafo de 6 etapas (`encoder-m3500.mlmodelc`) con cómputo 4D NCHW en FP16 y cuantización per-channel W8A16, lo que permite delegar el 99,839 % de las operaciones a la Apple Neural Engine. El decodificador y las cabezas de alineación se ejecutan en GGUF sobre Metal.

Las cuantizaciones GGUF se generaron localmente a partir de los safetensors BF16 del modelo base. Las versiones Q3_K_S y Q4_0 eliminan las cabezas de CTC y de alineación por límites de palabra, por lo que son aptas únicamente para transcripción pura (no para timestamps por palabra ni alineación forzada). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Transcripción de audio a texto (ASR) en 14 idiomas.
- Modo de transcripción verbatim (literal) y modo compacto, configurables mediante `--transcript-mode`.
- Decodificación greedy y control de alineación mediante `--align none` (las cabezas de alineación fueron eliminadas en las cuantizaciones Q3_K_S y Q4_0).
- Ejecución híbrida concurrente en Metal GPU + Apple Neural Engine para maximizar throughput.
- Ejecución en modo Pure Metal (`--no-ane`) como alternativa.
- Procesamiento por chunks de audio (139 chunks para 75 minutos de audio a 16 kHz).
- Perfiles de ejecución configurables (`--profile throughput`).
- Verificación de integridad mediante SHA-256 por fichero y validación de `source_gguf_sha256` en el manifiesto Core ML.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción local de reuniones y entrevistas: el modelo procesa audio largo por chunks (más de 75 minutos en la prueba) y mantiene los datos en el dispositivo, sin enviar audio a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado y generación de actas en macOS: con velocidades de 124× a 156× tiempo real en un M2 Max, un audio de una hora se transcribe en menos de un minuto, lo que permite flujos de postproducción ágiles.
- Investigación en ASR multilingüe: los 14 idiomas soportados y la licencia Apache 2.0 permiten usar el modelo como línea base reproducible en experimentos académicos.
- Integración en aplicaciones de notas de voz: el consumo de memoria (~1,65 GB de footprint con Q8_0 híbrido) cabe en portátiles Apple Silicon de gama alta, lo que posibilita transcripción en tiempo real en apps de escritorio.
- Procesamiento por lotes en servidores Mac: el modo Pure Metal con Q4_0 (60,7× tiempo real) permite desplegar pipelines de transcripción masiva en granjas de Mac mini o Mac Studio.
- Archivado y búsqueda de contenido audiovisual: la transcripción verbatim con CER en torno al 13,6-13,7 % en chino permite indexar grabaciones y habilitar búsqueda textual sobre audio.
- Evaluación comparativa de cuantizaciones: los artefactos Q3_K_S, Q4_0 y Q8_0 con métricas de CER y velocidad publicadas facilitan estudios de compromiso precisión/rendimiento en hardware Apple.

## Benchmarks y rendimiento

Resultados verificados por el autor en Apple M2 Max (macOS 27.2.1, 64 GB de memoria unificada) sobre una grabación en chino de 75 minutos (4.509,80 s, 139 chunks, 18.792 caracteres de referencia):

| Configuración | Modo | Mediana en caliente (s) | Aceleración tiempo real | Ediciones / 18.792 | CER |
|---|---|---:|---:|---:|---:|
| Q8_0 + coreml/q8_0-s6-w8a16 | Híbrido Metal + ANE | 28,854 | 156,3× | 2.575–2.579 | 13,70–13,72 % |
| Q8_0 (cstr) | Pure Metal | 56,804 (53,37 en frío) | 79,4× (84,5×) | 2.587 | 13,77 % |
| Q3_K_S + coreml/q3_k_s-s6-w8a16 | Híbrido Metal + ANE | 36,297 | 124,2× | 2.557–2.569 | 13,61–13,67 % |
| Q3_K_S | Pure Metal | 87,579 (62,35 en frío) | 51,5× (72,3×) | 2.570 (2.567 compacto) | 13,68 % |
| Q4_0 | Pure Metal | 74,254 (53,75 en frío) | 60,7× (83,9×) | 2.577 | 13,71 % |

Latencia del encoder ANE de 6 etapas con W8A16 per-channel en M2 Max: 201–203 ms/chunk (unión de hardware ANE) y 213,5–216,6 ms/chunk (p50 en caliente de Core ML). Huella pico durante la ejecución híbrida con Q8_0: ~1,65 GB de footprint físico de proceso (~400 MB RSS) más 2,27 GB de GGUF residente en mmap.

## Requisitos de hardware

- VRAM/memoria: al ser Apple Silicon con memoria unificada, se requiere al menos ~4 GB libres para el conjunto Q8_0 híbrido (1,65 GB de proceso + 2,27 GB de GGUF mapeado). Para Q3_K_S y Q4_0 el requisito es menor (~1-2 GB).
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). Las pruebas se realizaron en un M2 Max con 64 GB. No se documenta soporte para GPU NVIDIA o AMD.
- ¿Cabe en GPU de consumo? Sí, en cualquier Mac con chip Apple Silicon; los modelos Q3_K_S y Q4_0 caben incluso en configuraciones de 8 GB de memoria unificada.
- Opciones de despliegue: FlashASR (motor principal, con soporte de `--ane` y `--no-ane`), Core ML para el encoder ANE. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 124,2× tiempo real con Q3_K_S híbrido y 156,3× con Q8_0 híbrido en M2 Max; 60,7× con Q4_0 Pure Metal. Latencia del encoder ANE de ~201-216 ms por chunk.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (GGUF-ANE) | ~2,1 B | 14 | Apache 2.0 | FlashASR, Core ML (Apple Silicon) | Optimizado para ANE; CER ~13,6-13,7 % en chino |
| CohereLabs/cohere-transcribe-2.0 (base) | ~2,1 B | 14 | Apache 2.0 | Safetensors BF16 | Modelo original; incluye cabezas de CTC y alineación |
| cstr/cohere-transcribe-2.0-GGUF | ~2,1 B | 14 | Apache 2.0 | GGUF (llama.cpp/FlashASR) | Cuantización Q8_0 de referencia usada en las pruebas |

No se dispone de datos de benchmarks comparativos con otros modelos ASR (como Whisper) en la información proporcionada, por lo que no se incluyen cifras de terceros.

## Limitaciones y advertencias

- Las cuantizaciones Q3_K_S y Q4_0 eliminan las cabezas de CTC y de alineación por límites de palabra: no permiten timestamps por palabra ni alineación forzada.
- El CER del 13,6-13,7 % en chino verbatim es relativamente alto; la precisión puede variar según el idioma, la calidad del audio y el dominio.
- El despliegue está limitado a Apple Silicon y al motor FlashASR; no hay soporte documentado para CUDA, ROCm ni otros backends.
- El paquete Core ML `q8_0-s6-w8a16` no incluye el GGUF Q8_0: debe descargarse del repositorio cstr/cohere-transcribe-2.0-GGUF y verificarse su SHA-256.
- No se han publicado datos sobre sesgos del modelo base, riesgo de alucinación en ASR (inserciones o sustituciones) ni comportamiento en audio con ruido o acentos no representados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre los artefactos cuantizados; se recomienda validar el CER en el dominio de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es mínima.
- El modelo base no documenta en esta ficha el número de tokens de entrenamiento ni la composición del dataset, lo que dificulta evaluar su cobertura lingüística real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/k41ch3n/cohere-transcribe-2.0-GGUF-ANE
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio GGUF de referencia (cstr): https://huggingface.co/cstr/cohere-transcribe-2.0-GGUF
