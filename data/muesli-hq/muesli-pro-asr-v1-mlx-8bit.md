# Muesli-HQ/muesli-pro-asr-v1-mlx-8bit

## Resumen

Muesli Pro ASR v1 (MLX 8-bit) es un decodificador de reconocimiento automatico del habla (ASR) en ingles, disenado para dictado en un solo paso con limpieza automatica del texto, optimizado para Apple Silicon mediante el framework MLX. Lo desarrolla Muesli-HQ y deriva de `LiquidAI/LFM3-Audio-2B` (clase `Lfm3ForCausalLM`), que actua como base del decodificador.

El bundle contiene unicamente el decodificador cuantizado a 8 bits en modo afin (`group_size: 64`), con pesos de aproximadamente 1,84 GB en `model.safetensors`. El codificador de audio no forma parte del repositorio: se empareja en tiempo de ejecucion con el `AudioEncoder-fp16` en formato CoreML publicado por FluidInference (`FluidInference/lfm3-audio-2b-coreml`).

Su relevancia radica en que ofrece un pipeline de dictado local en Mac con cuantizacion de 8 bits y una unica pasada (transcripcion mas limpieza), sin depender de servicios en la nube. Esta distribuido bajo la LFM Open License v1.0 y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer (`Lfm3ForCausalLM`), derivado de `LiquidAI/LFM3-Audio-2B` |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir del tamano de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit afin (`bits: 8`, `group_size: 64`, `mode: affine`) en MLX |
| Idiomas soportados | Ingles (`en`) |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | `safetensors` (MLX), ~1,84 GB |
| Tamano del repositorio | 1,9 GB |
| Libreria | MLX |
| Pipeline | `automatic-speech-recognition` |
| Codificador de audio | CoreML `AudioEncoder-fp16` externo (`FluidInference/lfm3-audio-2b-coreml`) |

## Arquitectura y entrenamiento

El modelo es un decodificador de tipo causal (`Lfm3ForCausalLM`) heredado de `LiquidAI/LFM3-Audio-2B`, cuantizado en MLX a 8 bits con cuantizacion afin por grupos de 64. El repositorio solo incluye el decodificador; el codificador de audio se carga por separado en formato CoreML fp16, de modo que el pipeline completo combina un encoder de audio CoreML y un decoder MLX.

La model card indica que se trata de un "ASR-only, one-pass English dictation and cleanup decoder": realiza transcripcion y limpieza del texto en una sola pasada, en lugar de encadenar un modelo ASR y un modelo de post-procesado. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles, orientado a dictado.
- Limpieza automatica del texto dictado en la misma pasada que la transcripcion (eliminacion de muletillas, puntuacion, formato).
- Ejecucion local en Apple Silicon mediante MLX y Metal.
- Cuantizacion de 8 bits para reducir huella de memoria en dispositivos Apple.
- Emparejamiento con un codificador de audio CoreML fp16 para inferencia en dispositivo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo esta restringido a ASR).
- Capacidades multilingues: no; solo ingles.
- Modo thinking, vision o audio de salida: no disponible.

## Casos de uso

- Dictado en escritorio Mac: el modelo transcribe voz a texto y limpia el resultado en una sola pasada, lo que reduce la latencia percibida frente a pipelines de dos etapas (ASR + modelo de limpieza).
- Aplicaciones de notas por voz: integracion en apps nativas de macOS que necesitan transcripcion local sin enviar audio a la nube, usando MLX para el decodificador y CoreML para el encoder.
- Accesibilidad: entrada de texto por voz para usuarios con dificultades motoras, con procesamiento completamente en dispositivo y sin dependencia de conectividad.
- Documentacion clinica o legal dictada: transcripcion de dictados en ingles con limpieza de muletillas y formato, siempre que se cumplan los terminos de la LFM Open License v1.0.
- Subtitulado y actas de reuniones en ingles: generacion de transcripciones limpias a partir de audio grabado, ejecutandose en un Mac sin GPU dedicada.
- Prototipado de asistentes de voz locales: base para experimentar con pipelines de voz a texto en Apple Silicon antes de escalar a modelos mayores o multilingues.
- Evaluacion comparativa de cuantizacion: el bundle de 8 bits permite medir el impacto de la cuantizacion MLX en calidad de transcripcion frente al modelo base `LiquidAI/LFM3-Audio-2B`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza dos articulos del blog de Muesli sobre el ajuste fino para dictado en una pasada y sobre benchmarks de MLX y Metal 4 en Apple Silicon, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos del decodificador ocupan aproximadamente 1,84 GB en 8 bits; el codificador de audio CoreML fp16 se suma en tiempo de ejecucion (su tamano no esta disponible en la informacion proporcionada).
- GPU recomendadas: Apple Silicon (serie M) con soporte MLX y Metal; no se indica compatibilidad con GPU NVIDIA o AMD.
- Cabe en equipos consumer Apple: si, en Mac con Apple Silicon, dado el tamano de pesos de ~1,84 GB mas el encoder.
- Opciones de despliegue: MLX (libreria nativa), con el codificador CoreML de FluidInference; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card remite a benchmarks de MLX y Metal 4 en Apple Silicon sin cifras en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Muesli Pro ASR v1 (MLX 8-bit) | No disponible | No disponible | Ingles | LFM Open License v1.0 | MLX safetensors 8-bit | Hugging Face (Muesli-HQ) |
| LiquidAI/LFM3-Audio-2B (base) | No disponible (nombre sugiere 2B, sin verificar) | No disponible | No disponible | LFM Open License v1.0 | Safetensors | Hugging Face (LiquidAI) |
| FluidInference/lfm3-audio-2b-coreml | No disponible | No disponible | No disponible | No disponible | CoreML fp16 (encoder) | Hugging Face (FluidInference) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para transcripcion en castellano u otros idiomas.
- El modelo es exclusivamente ASR: no debe usarse para generacion de texto general, razonamiento o codigo.
- El repositorio contiene solo el decodificador; sin el codificador CoreML `AudioEncoder-fp16` de FluidInference el pipeline no es funcional.
- La licencia LFM Open License v1.0 es de tipo "other": es necesario revisar `LICENSE` antes de cualquier uso comercial.
- Al ser una obra derivada de `LiquidAI/LFM3-Audio-2B`, se heredan las condiciones de la licencia del modelo base.
- Riesgo de alucinacion y errores de transcripcion en audio ruidoso o con acentos no ingleses: no se han publicado tasas de error (WER) en la informacion disponible.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir requisitos de memoria a partir de el.
- No se documentan sesgos conocidos ni limitaciones de contexto en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Muesli-HQ/muesli-pro-asr-v1-mlx-8bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Codificador de audio CoreML: https://huggingface.co/FluidInference/lfm3-audio-2b-coreml
- Repositorio Muesli: https://github.com/Muesli-HQ
- Blog sobre dictado en una pasada: https://muesli.works/blog/one-pass-dictation-mac/
- Blog sobre benchmarks MLX y Metal 4: https://muesli.works/blog/metal-4-dictation-apple-silicon/
