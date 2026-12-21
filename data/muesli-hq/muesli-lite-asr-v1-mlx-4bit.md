# Muesli-HQ/muesli-lite-asr-v1-mlx-4bit

## Resumen

Muesli Lite ASR v1 (MLX 4-bit) es un modelo de reconocimiento automático del habla (ASR) en inglés, orientado a dictado y limpieza de texto en una sola pasada, desarrollado por Muesli-HQ para ejecutarse en Apple Silicon mediante MLX. Se trata de un derivado cuantizado a 4 bits del modelo LiquidAI/LFM3-Audio-2B, concretamente del decodificador Lfm3ForCausalLM, empaquetado como un bundle MLX de tipo decoder-only.

El modelo no incluye el codificador de audio: en tiempo de ejecución se empareja con el AudioEncoder-fp16 en formato CoreML publicado por FluidInference (lfm3-audio-2b-coreml). El repositorio contiene únicamente los pesos del decodificador cuantizados en safetensors (~0,97 GB), la configuración de cuantización MLX, el tokenizador y la licencia.

Su relevancia radica en que ofrece una alternativa compacta y de baja memoria para dictado local en Mac, con cuantización affine de 4 bits (group_size 64), pensada para aplicaciones de escritorio donde la latencia y el consumo de memoria son críticos. El modelo está limitado al idioma inglés y su licencia derivada es LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer (Lfm3ForCausalLM), cuantizado MLX 4-bit affine |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine, group_size 64 (modo MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors (MLX), ~0,97 GB; repo total 1,0 GB |
| Modelo base | LiquidAI/LFM3-Audio-2B |
| Libreria | mlx |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo es un decodificador de tipo causal (Lfm3ForCausalLM) derivado de LiquidAI/LFM3-Audio-2B, cuantizado a 4 bits en modo affine con group_size 64 para MLX. El bundle incluye config.json, model.safetensors, tokenizer.json y LICENSE. No se especifica en la informacion disponible el numero de capas, dimensiones ocultas ni el numero de tokens de entrenamiento.

El flujo de inferencia es hibrido: el decodificador MLX (este repositorio) se empareja en tiempo de ejecucion con un codificador de audio CoreML en fp16 (FluidInference/lfm3-audio-2b-coreml). El modelo esta disenado para dictado y limpieza automatica en una sola pasada (one-pass dictation and cleanup). No se detallan en la informacion disponible datos sobre composicion del dataset, RLHF, DPO u otras tecnicas de alineamiento.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles.
- Dictado en una sola pasada con limpieza de texto integrada (one-pass dictation and cleanup).
- Decodificacion causal (decoder-only) sobre representaciones de audio producidas por el codificador CoreML emparejado.
- Ejecucion en Apple Silicon mediante MLX y Metal (se mencionan benchmarks de Metal 4 en el blog del autor).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Dictado de escritorio en macOS: el modelo procesa audio capturado por el microfono y devuelve texto limpio en una sola pasada, adecuado por su baja huella de memoria (~1 GB de pesos) y su integracion con MLX en Apple Silicon.
- Limpieza automatica de transcripciones: al combinar dictado y cleanup en un solo paso, evita una segunda etapa de postprocesado para eliminar muletillas o corregir puntuacion.
- Aplicaciones de notas por voz: integrable en apps nativas de Mac que requieran transcripcion local sin enviar audio a la nube.
- Accesibilidad y entrada por voz: para usuarios que necesitan introducir texto hablado en editores o formularios en entornos de escritorio.
- Transcripcion de reuniones o apuntes en ingles: util en flujos personales donde el audio es en ingles y se prioriza privacidad y ejecucion local.
- Prototipado de pipelines ASR hibridos: sirve como ejemplo de emparejamiento decodificador MLX + codificador CoreML para desarrolladores que quieran construir variantes propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor enlaza articulos de blog sobre el ajuste fino y sobre benchmarks de MLX y Metal 4 en Apple Silicon, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- Pesos del decodificador: ~0,97 GB en safetensors (4-bit affine, group_size 64).
- Hardware objetivo: Apple Silicon (MLX + Metal); se mencionan benchmarks de Metal 4 en el blog del autor.
- Codificador de audio: CoreML AudioEncoder-fp16 emparejado en tiempo de ejecucion (FluidInference/lfm3-audio-2b-coreml); su huella de memoria no se detalla en la informacion disponible.
- VRAM/RAM estimada para inferencia: no disponible de forma precisa; los pesos del decodificador ocupan menos de 1 GB, pero debe sumarse el codificador CoreML y los buffers de ejecucion.
- GPU recomendadas: no disponible (el modelo esta orientado a Apple Silicon, no a GPU NVIDIA).
- Opciones de despliegue: MLX en Apple Silicon; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Muesli Lite ASR v1 (MLX 4-bit) | No disponible (base 2B, cuantizado 4-bit) | No disponible | Ingles | LFM Open License v1.0 | safetensors MLX + CoreML encoder |
| LiquidAI/LFM3-Audio-2B | 2B (segun nombre del modelo base) | No disponible | No disponible | No disponible en la informacion | No disponible |
| FluidInference/lfm3-audio-2b-coreml | No disponible | No disponible | No disponible | No disponible en la informacion | CoreML (encoder de audio) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta soporte multilingue.
- Es un derivado cuantizado a 4 bits: la cuantizacion puede degradar la precision frente al modelo base en dominios ruidosos o acentos no representados.
- Requiere emparejamiento con un codificador de audio CoreML externo; no es un paquete autonomo completo.
- Licencia LFM Open License v1.0: es necesario revisar los terminos del archivo LICENSE antes de uso comercial, ya que la licencia es de tipo "other".
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, solapamiento de hablantes o vocabulario tecnico no visto en entrenamiento; no se documentan tasas de error (WER).
- No se documentan mecanismos de mitigacion de sesgos ni evaluaciones de robustez.
- El recuento de parametros del Hub no esta verificado; no debe inferirse el tamano real a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Muesli-HQ/muesli-lite-asr-v1-mlx-4bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Codificador de audio CoreML: https://huggingface.co/FluidInference/lfm3-audio-2b-coreml
- Repositorio Muesli: https://github.com/Muesli-HQ
- Blog (ajuste fino para dictado en una pasada): https://muesli.works/blog/one-pass-dictation-mac/
- Blog (benchmarks MLX y Metal 4 en Apple Silicon): https://muesli.works/blog/metal-4-dictation-apple-silicon/
