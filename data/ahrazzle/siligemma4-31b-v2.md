# ahrazzle/siligemma4-31b-v2

## Resumen
SiliGemma-4 31B v2 es una copia comprimida y empaquetada del modelo instructivo google/gemma-4-31B-it, publicada por el usuario ahrazzle en Hugging Face. El autor repackea los pesos originales en un unico archivo binario con formato propietario `.slqw` v5 de 7,2410 GiB (7.774.921.920 bytes), disenado para ejecutarse en un entorno de 8 GiB de VRAM y 31 GiB de RAM del host. El objetivo declarado es ofrecer un modelo de clase 31B en una GPU pequena, asumiendo una perdida de precision derivada de la compresion.

La arquitectura subyacente es la del modelo base: un transformer denso con 60 capas, dimension oculta de 5376 y vocabulario de 262.144 tokens. La compresion emplea codecs de red D4 con tasas de 1,5625 bits por peso en las proyecciones MLP y 2,125 bits por peso en las proyecciones de atencion, embeddings y LM head atados en MXFP8_G32, y 421 tensores sensibles conservados en FP32_RAW. Se eliminaron 356 tensores de vision y del proyector multimodal, por lo que el paquete es solo texto.

Su relevancia es experimental: propone una via para reducir un modelo de 31B a un archivo de ~7,2 GiB, pero el propio autor advierte que el ajuste real en 8 GiB de VRAM, el rendimiento en decodificacion, el comportamiento de la cache KV y la exactitud de extremo a extremo no estan verificados. La verificacion publicada se limita a comprobaciones en CPU de cabecera, CRC-32, SHA-256 y SQNR de descompresion zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base google/gemma-4-31B-it); 60 capas, hidden 5376, vocab 262.144 |
| Parametros totales | No disponible de forma explicita; clase 31B segun el modelo base |
| Parametros activos | No aplica (denso) |
| Longitud de contexto | 16384 tokens (no verificado en Stage-2) |
| Tipos de cuantizacion | Codecs D4_4D4STAR_H64 (1,5625 bpw), D4_SHIFT256_H64 (2,125 bpw), E8_H64 y E8_PLE_OFFLINE (4,125 bpw), MXFP8_G32 (8,25 bpw), FP32_RAW; modo KV objetivo nvfp4 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (heredada del modelo base; ver LICENSE y NOTICE_UPSTREAM_LICENSE.txt) |
| Formato de pesos | Archivo binario `.slqw` v5 (`siligemma4_31b_v2.slqw`), libreria custom-cuda |

## Arquitectura y entrenamiento
El modelo es un repackaging cuantizado del checkpoint google/gemma-4-31B-it (commit fijado `842da3794eaa0b77d5f08bae87a17459d91ff475`), no un entrenamiento nuevo. La geometria de cabecera es de 60 capas, hidden 5376 y vocabulario 262.144. Se empaquetaron 832 tensores y se eliminaron 356 tensores correspondientes a vision y multimodal_projector, dejando un paquete solo texto. El histograma de codecs activos es: D4_4D4STAR_H64 en 180 tensores, D4_SHIFT256_H64 en 230, FP32_RAW en 421 y MXFP8_G32 en 1.

Las innovaciones tecnicas del empaquetado son: compresion mas agresiva en las proyecciones MLP mediante D4_4D4STAR_H64 a 1,5625 bpw (25 bytes por cada 128 pesos); mayor precision en atencion con D4_SHIFT256_H64 a 2,125 bpw (17 bytes por cada 64 pesos); embeddings de entrada y LM head atados en un unico tensor MXFP8_G32 (8,25 bpw, 33 bytes por cada 32 valores); KV global compartido con `k_eq_v` en las capas de atencion global, que segun el autor reduce aproximadamente a la mitad la memoria por token; y 421 tensores pequenos o sensibles (como normas) conservados en FP32_RAW. Los codecs D4 redondean grupos de numeros a la red D4 y almacenan el punto de red elegido mas un byte de escala. No se documenta el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades
- Generacion de texto en modo instruccion, heredada de gemma-4-31B-it.
- Razonamiento, codigo y matematicas: capacidades del modelo base, no verificadas tras la compresion.
- Sin vision, audio ni video: los 356 tensores de vision y proyector multimodal fueron eliminados.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; el modelo card no declara idiomas.
- Modo thinking: no documentado.
- Contexto objetivo de 16384 tokens, marcado como no verificado.

## Casos de uso
- Evaluacion experimental de cuantizacion extrema: investigar la viabilidad de codecs D4 a 1,5625-2,125 bpw sobre un modelo de 31B, midiendo perplejidad, SQNR y calidad frente al checkpoint original.
- Prototipado en estaciones con GPU de 8 GiB: probar prompts y flujos de texto en equipos consumer (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060) antes de migrar a un despliegue con el modelo sin comprimir.
- Investigacion sobre empaquetado y formatos binarios: estudiar el formato `.slqw` v5, la cabecera, el almacenamiento por bloques y el esquema de escalas como referencia para diseno de codecs.
- Generacion de texto offline en portatiles con 31 GiB de RAM de host: ejecutar inferencia de texto sin depender de servicios en la nube, aceptando la perdida de precision.
- Benchmarking de latencia y consumo en hardware Ampere de 8 GiB: el autor deja pendiente la evaluacion de Stage-3 (VRAM real, throughput, cache KV), por lo que el modelo sirve como objeto de esas mediciones.
- Pruebas de integracion de runtimes CUDA personalizados: validar que un runtime que entiende `.slqw` carga correctamente el archivo, verifica SHA-256 y ejecuta decodificacion.
- Comparacion de estrategias de KV compartido (`k_eq_v`) frente a KV estandar en capas de atencion global, midiendo memoria por token y efectos en calidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de calidad publicado es el SQNR de descompresion zero-shot medido en CPU: minimo de 7,1843 dB (suelo calibrado >= 6,0 dB) y media solo para tensores cuantizados de 16,4715 dB, sobre 4 tensores no escalares que cubren todos los codecs activos. El autor indica que la perplejidad del modelo completo, la exactitud, la velocidad y el comportamiento real en 8 GiB de VRAM no estan verificados.

## Requisitos de hardware
- VRAM objetivo: 8 GiB (envelope declarado por el autor); el ajuste real no esta verificado.
- RAM de host objetivo: 31 GiB.
- GPU recomendadas: hardware Ampere de 8 GiB segun el autor; no se especifican modelos concretos.
- Cabe en GPU consumer de 8 GiB (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060) segun el diseno, pendiente de verificacion.
- Opciones de despliegue: runtime CUDA personalizado que entienda el formato `.slqw` v5, con el repositorio completo junto al binario; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no registrados.
- Consumo energetico: no registrado (telemetria NVML ausente); estado `UNCONTROLLED_LAPTOP_NOT_CLAIMED`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGemma-4 31B v2 | Clase 31B (denso) | 16384 (no verificado) | `.slqw` v5, 7,2410 GiB | apache-2.0 | Hugging Face, 101 descargas |
| google/gemma-4-31B-it | Clase 31B (denso) | No disponible | Safetensors (upstream) | Gemma 4 license (apache-2.0 segun el paquete) | Hugging Face, modelo base |
| Alternativas cuantizadas de 31B en GGUF/AWQ/GPTQ | Clase 31B | Depende del runtime | GGUF, AWQ, GPTQ | Segun modelo base | Amplia disponibilidad |

La comparativa con alternativas cuantizadas estandar no se puede cerrar con datos de la informacion proporcionada: no hay cifras de rendimiento ni de perplejidad para ninguno de los modelos. La diferencia clave de SiliGemma-4 31B v2 es el formato propietario `.slqw` v5 y su objetivo de 8 GiB de VRAM, frente a los formatos convencionales que requieren runtimes ampliamente soportados.

## Limitaciones y advertencias
- Perdida de precision por compresion: SQNR minimo de 7,1843 dB en descompresion zero-shot, lo que indica degradacion notable en algunos tensores.
- Perplejidad, exactitud y calidad end-to-end no verificadas; el propio autor califica el modelo como no evaluado en Stage-3.
- Comportamiento real en 8 GiB de VRAM, throughput de decodificacion y cache KV no verificados.
- Solo texto: se eliminaron 356 tensores de vision y proyector multimodal; no admite imagenes, video ni audio.
- Requiere un runtime CUDA personalizado que entienda `.slqw` v5; no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- El repositorio completo debe mantenerse junto al binario (config.json, LICENSE, NOTICE_UPSTREAM_LICENSE.txt, receipts, SHA256SUMS).
- Idiomas soportados no declarados; riesgo de comportamiento deficiente fuera de los idiomas del modelo base.
- Licencia apache-2.0 heredada, pero el modelo base remite a la Gemma 4 license; revisar ambas antes de uso comercial.
- Riesgo de alucinacion no cuantificado; sin benchmarks publicados no hay evidencia de robustez.
- Sesgos conocidos: no documentados en la informacion disponible.
- Consumo energetico y eficiencia no medidos; no se puede usar como referencia de eficiencia.

## Enlaces
- Hugging Face: https://huggingface.co/ahrazzle/siligemma4-31b-v2
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Commit upstream fijado: `842da3794eaa0b77d5f08bae87a17459d91ff475`
