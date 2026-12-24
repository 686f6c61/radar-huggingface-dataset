# julianvolodia/ace-step-1.5-onnx

## Resumen

ACE-Step 1.5 ONNX es una exportación a formato ONNX de los componentes del modelo generativo de música ACE-Step 1.5, publicado por el usuario julianvolodia y basado en los pesos de ACE-Music/Ace-Step1.5 (licencia MIT). El repositorio descompone el pipeline original en múltiples grafos ONNX independientes: el paso de denoising del DiT (transformer de difusión), el decodificador VAE, el codificador de condiciones, un codificador de texto Qwen3-Embedding-0.6B, y un language model de 5 Hz con 28 capas y KV cache. El objetivo es permitir la ejecución del pipeline de texto a audio sin depender de PyTorch.

El repositorio ocupa 58,8 GB e incluye versiones cuantizadas int8 y fp32 de cada componente. Es importante señalar que el autor lo describe explícitamente como un trabajo en progreso: no es un generador verificado de extremo a extremo, y la cadena completa texto → códigos de letras → DiT → VAE solo se ha ejecutado una vez con resultados todavía insuficientes. La cuantización int8 del DiT es la principal fuente de pérdida de calidad (error relativo de audio de 0,69), por lo que se recomienda usar fp32 o fp16 en esa etapa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión (DiT) + VAE + LM 5 Hz (28 capas, GQA, RoPE) + codificador de texto Qwen3-Embedding-0.6B |
| Parámetros totales | No disponible de forma agregada; componentes: Qwen3-Embedding-0.6B (0,6B), LM 5 Hz (1,7B según nombre `acestep-5Hz-lm-1.7B`), DiT y VAE sin cifra de parámetros publicada |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp32, fp16 (recomendado para DiT), int8 per-channel, int8 weight-only (MatMulNBits, bloque 128) para LM |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos y código originales); Qwen3-Embedding-0.6B sujeta a la licencia upstream |
| Formato de pesos | ONNX (grafos con ficheros `.data` externos) |

## Arquitectura y entrenamiento

El pipeline se compone de varios submodelos exportados por separado. El DiT ejecuta un paso de denoising con entrada `hidden_states [1, T, 64]`, `timestep [1]`, `encoder_hidden_states [1, L, 2048]` y `context_latents [1, T, 128]`, produciendo `vt [1, T, 64]`. El muestreo turbo emplea los timesteps `[1.0, 0.9545, 0.9, 0.8333, 0.75, 0.6429, 0.5, 0.3]` con actualización `x -= vt * (t_k - t_{k+1})` y paso final `x0 = x - vt * t_last`. El decodificador VAE transforma latentes `[1, 64, F]` en audio estéreo a 48 kHz de forma `[1, 2, 1920·F]`.

El LM de 5 Hz funciona con KV cache por capas (8 cabezas, dimensión 128 por cabeza, vocabulario de salida 217204) y su paso exportado solo calcula logits: el muestreo, la plantilla de prompt y la conversión de códigos a las pistas melódicas del DiT (`precomputed_lm_hints_25Hz`) no están exportados todavía. El codificador de condiciones integra proyector de texto, codificador de letras, codificador de timbre y empaquetado de secuencias; admite únicamente batch 1 y se ha eliminado la entrada `refer_order` del grafo. Para la exportación se aplicaron dos parches sobre transformers: expandir explícitamente `enable_gqa` en scaled-dot-product attention, y sustituir el desempaquetado de timbre y `pack_sequences` por equivalentes sin `bincount`, `.item()` ni `argsort(stable=True)`. No se describe en la información disponible el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de audio musical a partir de texto y letras (pipeline `text-to-audio`).
- Descomposición en grafos ONNX ejecutables por separado: DiT step, VAE decoder, text encoder, condition encoder y LM step.
- Ejecución con cuantización int8 por canal en DiT y condition encoder, y weight-only int8 en el LM.
- Decodificación del LM con KV cache por capa (28 capas, GQA, RoPE, cabeza atada).
- Generación de audio estéreo a 48 kHz mediante el VAE.
- Soporte de referencia de timbre mediante `refer_audio [1, 750, 64]`.
- Soporte de letras: el condition encoder procesa `lyric_hidden_states` con su máscara de atención.
- Tool calling / function calling: no disponible.
- Capacidades de agentes o multi-step reasoning: no disponible.
- Modo de razonamiento: no disponible.
- Idiomas: no disponible.

## Casos de uso

- Experimentación con inferencia sin PyTorch: el repositorio permite ejecutar cada componente en runtimes ONNX (ONNX Runtime) de forma aislada para validar grafos antes de integrarlos en un pipeline propio; el autor ha verificado cada pieza individualmente frente a PyTorch.
- Desarrollo de generadores de música en aplicaciones de escritorio o móvil: la exportación a ONNX y las cuantizaciones int8 reducen la huella de los componentes (DiT int8 1,58 GB, condition encoder int8 0,61 GB, LM weight-only int8 3,7 GB), lo que facilita el despliegue fuera de entornos CUDA.
- Integración en pipelines de creación musical asistida: el VAE y el DiT tienen interfaces documentadas en el README con formas de tensor concretas, adecuadas para ser invocadas desde código propio.
- Evaluación de cuantizaciones: el repositorio incluye comparativas fp32 vs int8 con errores relativos medidos (5 % en un paso de DiT, 1,2 % en condition encoder, 0,13–0,20 en logits del LM), útil como referencia para ingenieros que decidan qué componente cuantizar.
- Investigación sobre modelos generativos de audio: los grafos exportados permiten instrumentar y analizar pasos intermedios del proceso de difusión sin cargar el modelo completo en memoria.
- Pruebas de referencia de timbre: la entrada `refer_audio` del condition encoder permite experimentar con condicionamiento de timbre (el README menciona el latente de silencio como ejemplo de referencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El README aporta únicamente métricas de fidelidad numérica de la exportación ONNX frente a PyTorch, no de calidad musical:

| Componente | Métrica | Valor |
|---|---|---|
| DiT int8 per-channel (1 paso) | Error relativo vs fp32 | 5 % |
| DiT int8 per-channel (8 pasos, condición aleatoria) | Error relativo | 5,5 % latentes / 11–13 % audio |
| VAE decoder fp32 | Error relativo vs PyTorch | 1e-4 |
| Qwen3 text encoder fp32 | Error relativo vs PyTorch | 4e-6 |
| Condition encoder fp32 | Error relativo vs PyTorch | 2e-7 |
| Condition encoder int8 | Error relativo vs fp32 | 1,2 % |
| LM step fp32 (decodificación con caché) | Error vs forward completo | 7e-4 |
| LM weight-only int8 | Tokens greedy coincidentes | 16 / 16 |
| Cadena completa fp32 vs int8 todo | Error relativo de audio | 0,78 |
| Ablación int8 solo DiT | Error relativo de audio | 0,69 |
| Ablación int8 solo Qwen3 text encoder | Error relativo de audio | 0,40 |
| Ablación int8 solo condition encoder | Error relativo de audio | 0,04 |

## Requisitos de hardware

- VRAM estimada en fp32 para todos los componentes: DiT 6,3 GB + VAE 0,34 GB + Qwen3-Embedding 2,38 GB + condition encoder 2,43 GB + LM 9,2 GB ≈ 20,6 GB de pesos, más activaciones y KV cache durante la generación.
- VRAM estimada con cuantización int8 completa (se recomienda fp32/fp16 en el DiT): DiT int8 1,58 GB + VAE 0,34 GB + Qwen3 2,38 GB (sin versión int8 usable) + condition encoder 0,61 GB + LM weight-only int8 3,7 GB ≈ 8,6 GB de pesos.
- Opciones de cuantización no incluidas: encoder de texto Qwen3 int8 dinámico (error 28 %) y variantes int8 dinámicas del LM (error 95 %), descartadas por el autor por pérdida excesiva.
- GPU recomendadas: no se especifican en la información disponible; por volumen de memoria, un LM de 9,2 GB en fp32 o el conjunto completo en fp32 superan los 16 GB de una RTX 4080/4090, mientras que la configuración cuantizada completa (~8,6 GB de pesos) cabe en GPUs de 12 GB o superiores.
- Despliegue: ONNX Runtime es el runtime nativo; el repositorio incluye scripts de exportación, cuantización y prueba en `scripts/`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (son formatos PyTorch/GGUF, no aplicables directamente a esta exportación).
- Latencia y throughput: no disponibles.
- Restricción de batch: solo batch 1 en todos los grafos; DiT y LM ignoran máscaras de padding, por lo que debe usarse un clip por llamada sin relleno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| ACE-Step 1.5 ONNX (este repo) | Componentes: LM 1,7B, Qwen3-Embedding 0,6B, DiT y VAE sin cifra publicada | No disponible | ONNX | MIT (Qwen3 sujeta a licencia upstream) | Trabajo en progreso; cadena completa no verificada |
| ACE-Step 1.5 original (ACE-Music/Ace-Step1.5) | Mismos componentes | No disponible | PyTorch (safetensors) | MIT | Modelo de referencia del que se exporta este repo |
| Qwen3-Embedding-0.6B (citado como text encoder) | 0,6B | No disponible | PyTorch / ONNX | Licencia upstream Qwen | Componente verificado; error 4e-6 frente a PyTorch |

No se dispone en la información proporcionada de datos de parámetros, contexto ni rendimiento de ACE-Step 1.5 original más allá de lo indicado, ni de otras alternativas cuantitativas.

## Limitaciones y advertencias

- El propio autor describe el repositorio como un trabajo en progreso: no es un generador verificado de extremo a extremo. La cadena completa solo se ejecutó una vez y el resultado no es todavía bueno.
- La cuantización int8 del DiT es la principal fuente de pérdida de calidad (error relativo de audio de 0,69 en la ablación); se recomienda usar fp32 o fp16 en esa etapa hasta encontrar una cuantización mejor.
- En las pruebas las voces suenan como habla rápida: el modelo no produce un plan melódico sin los códigos del language model, y el texto del prompt por sí solo no cambió ese comportamiento.
- El paso del LM exportado solo calcula logits; faltan el muestreo, la plantilla de prompt y la conversión de códigos a las pistas melódicas del DiT (`precomputed_lm_hints_25Hz`).
- DiT y LM ignoran las máscaras de padding y solo soportan batch 1: usar un clip por llamada sin relleno.
- El encoder de texto Qwen3 no tiene versión int8 usable en este repositorio (la dinámica int8 descartada alcanza un error relativo del 28 %); las variantes int8 dinámicas del LM llegan al 95 % de error y también se omitieron.
- Los scripts de exportación contienen rutas locales del autor y requieren dos parches sobre `transformers` (expansión de `enable_gqa`, y sustitutos de `bincount`, `.item()` y `argsort(stable=True)` en el empaquetado de timbre y secuencias).
- Licencia: los pesos de ACE-Step 1.5 y su código son MIT; el Qwen3-Embedding-0.6B está sujeto a la licencia del modelo upstream de Qwen y debe revisarse antes de reutilizar. Las conversiones, cuantizaciones y scripts de Julian Volodia son MIT.
- Riesgo de alucinación y sesgos: no se documentan sesgos conocidos ni evaluación de alucinación en la información disponible.
- Idiomas soportados: no documentados.
- Atribución: el README indica que las conversiones, cuantizaciones, verificaciones y la redacción del propio README se realizaron con ayuda de Claude Haiku 5.5 (Anthropic), que no forma parte del pipeline de ejecución.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/julianvolodia/ace-step-1.5-onnx
- Modelo base ACE-Step 1.5: https://huggingface.co/ACE-Music/Ace-Step1.5
- Repositorio de código ACE-Step 1.5: https://github.com/ACE-Step/ACE-Step-1.5
