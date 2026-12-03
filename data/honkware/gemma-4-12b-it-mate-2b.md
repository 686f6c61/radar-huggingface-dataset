# Honkware/gemma-4-12B-it-MATE-2b

## Resumen

gemma-4-12B-it-MATE-2b es una cuantizacion de 2 bits del modelo multimodal google/gemma-4-12B-it, publicada por Honkware bajo el metodo propietario MATE (CPTC-TQIR con trellis de 2 bits). El objetivo es reducir un modelo de 12.000 millones de parametros con atencion hibrida y torre de vision a un checkpoint de 4,61 GB que quepa en GPUs de 8 GB de VRAM manteniendo un contexto de 32K tokens. Es, por tanto, una pieza orientada a despliegue en hardware de consumo, no un modelo nuevo entrenado desde cero.

La relevancia actual reside en la agresividad de la compresion: 2,00 bits por peso (bpw) sobre las proyecciones lineales del texto, mientras que embeddings, normas, `lm_head` y el codificador de vision se conservan en BF16/FP16. El autor reporta una perplejidad de 18,504 en wikitext-2 (frente a 13,295 del modelo base en BF16), una divergencia KL de 0,6316 y un acierto top-1 del 72,47%, lo que situa esta variante claramente por debajo de las versiones de 3 y 4 bits del mismo autor en cuanto a fidelidad.

El modelo hereda del base la licencia Gemma, el pipeline de text-generation y el soporte unicamente de ingles segun la model card. La libreria de ejecucion es `mate-llm`, con backend CUDA nativo para arquitecturas NVIDIA desde Ampere hasta Blackwell, ademas de rutas en CPU x86-64/ARM64 y un runtime en C++20.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion por ventana deslizante y global, multimodal (torre de vision) |
| Parametros totales | 12B (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de referencia) |
| Tipos de cuantizacion | MATE 2-bit CPTC-TQIR trellis (`trellis_depth=10`), 2,00 bpw; torre de vision en BF16; KV cache 4-bit R4KV |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma |
| Formato de pesos | MATE (checkpoint propietario de la libreria `mate-llm`); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-12B-it es un transformer hibrido que combina capas de atencion por ventana deslizante con capas de atencion global, e incorpora una torre de vision para entrada multimodal. Sobre esa arquitectura, Honkware aplica una cuantizacion post-entrenamiento de 2 bits con precision mixta selectiva: las proyecciones lineales del texto se comprimen con transformada 2D-FWHT de bloque `B=64` y CPTC-TQIR con profundidad de trellis 10, mientras que `lm_head`, embeddings, normas y el codificador visual permanecen en BF16/FP16.

El pipeline de cuantizacion descrito en la model card encadena GPTAQ asimetrico secuencial con LDLQ, una aproximacion de Hessiano 2D de Kronecker (YAQA), refinamiento JARQ, plegado Hadamard V-O por cabeza (`R2`), suavizado AWQ sin perdida en las MLP y destilacion de escala puramente KL. En el lado de la inferencia, el autor introduce una cache KV compacta de 640 filas `k_eq_v` con alias de capas compartidas entre atencion deslizante y global, complementada con R4KV de 4 bits y un kernel de decodificacion `trellis_gemv_v3` capturado con CUDA Graphs. No se documenta en la informacion disponible ningun reentrenamiento, RLHF o DPO adicional sobre el checkpoint cuantizado.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat propia del tokenizer.
- Razonamiento y respuesta a instrucciones heredados del ajuste del modelo base.
- Entrada multimodal: la torre de vision se preserva en BF16, por lo que se mantiene la capacidad de procesar imagenes del base.
- Contexto largo de hasta 32K tokens gracias a la cache KV compacta y R4KV.
- Decodificacion especulativa configurable de forma automatica por `mate run`.
- Servidor compatible con las APIs de OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`).
- Ejecucion en GPU NVIDIA (Ampere, Ada, Hopper, Blackwell), CPU x86-64/ARM64 y runtime C++20 `mate-serve`.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional en estaciones de trabajo con GPU de 8 GB: el checkpoint de 4,61 GB y la cache KV comprimida permiten mantener conversaciones multi-turno con contexto de hasta 32K tokens sin salir de una RTX 3060 Ti o similar.
- Procesamiento de documentos largos en local: resumen y extraccion de informacion sobre contratos o articulos de hasta 32K tokens en un equipo de consumo, aprovechando el contexto extendido y la compresion de KV.
- Analisis de imagenes con descripcion textual: al conservarse la torre de vision en BF16, se puede usar para captioning, respuesta a preguntas sobre capturas o extraccion de datos de graficos en entornos sin GPU de datacenter.
- Prototipado de agentes y pipelines de IA en portatiles con GPU: el servidor compatible con OpenAI permite conectar frameworks externos (LangChain, LlamaIndex) apuntando a `127.0.0.1:8000` sin coste de API.
- Evaluacion de tecnicas de cuantizacion extrema: util como referencia practica para investigadores que comparan 2, 3 y 4 bpw sobre el mismo modelo base con metricas de PPL, KLD y top-1.
- Despliegue en CPU para entornos sin GPU: la ruta Mojo/MAX y el runtime C++20 permiten servir el modelo en servidores x86-64 con AVX-512 VNNI o ARM64 con NEON, a costa de latencia mayor.
- Generacion de codigo asistida en local: el modelo base esta ajustado para instrucciones y puede usarse para autocompletado y explicacion de fragmentos, aunque la fidelidad a 2 bits es limitada.

## Benchmarks y rendimiento

Evaluacion sobre `wikitext-2-raw-v1:test` con `seq_len=2048` y referencia BF16 con PPL 13,295, segun la model card del autor:

| Variante | bpw | Tamano | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| Base BF16 (referencia) | 16,00 | no disponible | 13,295 | 0,0000 | 100% |
| MATE 4b | 4,00 | 7,14 GB | 13,283 (-0,013) | 0,0682 | 90,97% |
| MATE 3b | 3,00 | 5,88 GB | 14,011 (+0,715) | 0,1704 | 85,79% |
| MATE 2b (este modelo) | 2,00 | 4,61 GB | 18,504 (+5,208) | 0,6316 | 72,47% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM minima: 8 GB para contexto de 32K con la variante 2b, segun el autor.
- Desglose de memoria a 32K: 4,89 GB de pesos cuantizados mas torre de vision en BF16, mas la cache KV compacta con R4KV.
- GPUs recomendadas: NVIDIA Blackwell (`sm_120a`), Ada/Hopper (`sm_89`/`sm_90`) y Ampere (`sm_80`/`sm_86`) con soporte nativo de `trellis_gemv_v3`, `r4kv` y `t2tc`.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB como RTX 3060 Ti, RTX 3070 o RTX 4060; en 12 GB (RTX 3060 12 GB, RTX 4070) con mayor margen.
- CPU: x86-64 con AVX-512 VNNI o AVX2, y ARM64 con NEON, mediante Mojo 1.2 / MAX 26.7 sin dependencia de `libmax.so`.
- Opciones de despliegue: `mate run` (CLI con autoconfiguracion), API Python `HybridFastDecodeRunner`, servidor `mate-serve` en C++20 con batching (`--max-batch 64`, `--max-kv-pages 1024`), y endpoints compatibles con OpenAI y Anthropic.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gemma-4-12B-it-MATE-2b | 12B | 32K | 2,00 bpw MATE | 4,61 GB | Gemma | Hugging Face, libreria `mate-llm` |
| gemma-4-12B-it-MATE-3b | 12B | 32K | 3,00 bpw MATE | 5,88 GB | Gemma | Hugging Face, libreria `mate-llm` |
| gemma-4-12B-it-MATE-4b | 12B | 32K | 4,00 bpw MATE | 7,14 GB | Gemma | Hugging Face, libreria `mate-llm` |
| google/gemma-4-12B-it (base) | 12B | no disponible | BF16 | no disponible | Gemma | Hugging Face |

Las tres variantes MATE comparten base, contexto y licencia; la eleccion depende del presupuesto de VRAM y de la tolerancia a la perdida de fidelidad: 4b es la opcion por defecto para 12-16 GB, 3b para 12 GB y 2b para 8 GB. No se dispone de datos de benchmarks estandar que permitan comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Perdida de calidad notable: PPL de 18,504 frente a 13,295 del base (+5,208) y top-1 del 72,47%, con KLD de 0,6316; el autor recomienda mantener temperatura igual o inferior a 0,6 para suprimir tokens de cola raros.
- Mayor riesgo de alucinacion y degradacion en generaciones largas o tareas que requieran precision factual, derivado de la cuantizacion a 2 bits.
- Solo ingles segun la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google para la familia Gemma, que deben revisarse antes de desplegar en produccion.
- Formato propietario MATE: no es compatible con vLLM, llama.cpp, Ollama ni TGI; la inferencia requiere `mate-llm` o el runtime `mate-serve`.
- Dependencia de hardware NVIDIA para el rendimiento optimo; en CPU la latencia sera considerablemente mayor.
- Modelo con muy poca traccion (165 descargas, 0 likes en el momento de la consulta), sin validacion independiente de las metricas reportadas por el autor.
- No se documentan sesgos especificos del checkpoint cuantizado; los sesgos del base Gemma-4 no se mitigan con la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/gemma-4-12B-it-MATE-2b
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio de la libreria MATE: https://github.com/Honkware/mate-llm
- Coleccion MATE Quants: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
- Variante 4b: https://huggingface.co/Honkware/gemma-4-12B-it-MATE-4b
- Variante 3b: https://huggingface.co/Honkware/gemma-4-12B-it-MATE-3b
