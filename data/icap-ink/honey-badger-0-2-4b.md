# icap-ink/HONEY-BADGER-0.2-4b

## Resumen

HONEY-BADGER-0.2-4b es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por el equipo icap.ink, orientado a matematicas y logica en ruso e ingles. Mantiene la arquitectura Qwen3ForCausalLM con 4.022.468.096 parametros, 36 capas, dimension oculta de 2560 y atencion GQA (32 cabezas de consulta, 8 de clave/valor, head_dim 128), sin modo de razonamiento explicito (non-thinking).

El modelo deriva de un linaje concreto: el Qwen3-4B-Instruct-2507 original fue ajustado con QLoRA SFT sobre el corpus sintetico math_logic_v2 y fusionado a BF16 para producir HONEY-BADGER-0.1-4b; la version 0.2 no anade entrenamiento adicional, sino que aplica una edicion dirigida de 256 pesos BF16 en `model.layers.20.mlp.down_proj.weight` (un paso BF16 por peso, con norma relativa de cambio de 5,97e-5).

Es relevante como experimento reproducible de edicion minima de pesos sobre un modelo pequeno de 4B con contexto nativo de 262.144 tokens, licencia Apache-2.0 y distribucion en safetensors y GGUF. El propio autor califica el estado como PROMISING_EXPERIMENTAL y no como CONFIRMED_GAIN: la mejora principal se observa en matematicas (+9,1 puntos porcentuales en un benchmark externo), mientras que en la prueba ciega interna la diferencia queda dentro del ruido estadistico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only), 36 capas, hidden 2560, intermediate 9728, GQA 32 Q / 8 KV, head_dim 128 |
| Parametros totales | 4.022.468.096 (incluyendo embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; limite practico de inferencia local 4096-8192 |
| Tipos de cuantizacion | BF16 en safetensors; GGUF; 4-bit NF4 via BitsAndBytes |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 2 shards, ~8,04 GB) y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only Qwen3ForCausalLM con 36 capas, dimension oculta 2560, dimension intermedia 9728 y atencion con query grouping (32 cabezas de consulta y 8 de clave/valor, head_dim 128). El vocabulario tiene 151.936 tokens y el tokenizer y la plantilla de chat provienen de Qwen3. El contexto nativo es de 262.144 tokens, aunque el autor advierte que el limite practico en inferencia local se situa entre 4096 y 8192 tokens.

El entrenamiento tiene tres etapas: primero se parte de Qwen/Qwen3-4B-Instruct-2507 (revision cdbee75f17c01a7cc42f958dc650907174af0554); despues se aplica QLoRA SFT sobre el corpus sintetico math_logic_v2 y se fusiona a BF16, dando lugar a HONEY-BADGER-0.1-4b; finalmente, la version 0.2 realiza una edicion directa de 256 pesos BF16 en `model.layers.20.mlp.down_proj.weight`, un paso BF16 por peso, sin entrenamiento adicional. El resto de tensores es identico al checkpoint padre. El modelo funciona en modo non-thinking, sin bloques de razonamiento, y debe invocarse con `enable_thinking=False`. No se proporciona informacion sobre numero de tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ruso e ingles con estilos instruct.
- Resolucion de problemas matematicos: aritmetica, algebra y problemas tipo GSM8K, MATH-500 y ruMATH-500.
- Razonamiento logico sobre tareas tipo LogiQA y FOLIO.
- Generacion de codigo evaluada con HumanEval (n=60).
- Conocimiento general y cientifico (cinco benchmarks de conocimiento general y SciQ).
- Capacidades multilingues limitadas a ruso e ingles.
- No dispone de modo de razonamiento explicito ni de bloques think.
- El soporte de tool calling, function calling y uso como agente no esta documentado en la informacion disponible.

## Casos de uso

- Tutoria de matematicas en ruso: el modelo puede resolver ecuaciones y problemas aritmeticos paso a paso, con mejoras medidas en GSM8K, MATH-500 y ruMATH-500, lo que lo hace adecuado para asistentes educativos en centros escolares.
- Ejercicios de logica formal: tareas de deduccion e inferencia en LogiQA y FOLIO, utilisable en plataformas de practicas de razonamiento logico.
- Generacion de codigo en entornos con pocos recursos: con 4B de parametros y formato GGUF, puede ejecutarse en portatiles o GPUs de consumo para autocompletado y scripts sencillos, evaluado en HumanEval.
- Asistente conversacional en ruso para atencion al usuario: moderado por el contexto nativo de 262.144 tokens, aunque en la practica conviene limitar a 4096-8192 tokens por coste y calidad.
- Clasificacion y resolucion de preguntas de conocimiento general: uso en pruebas de opcion multiple en ruso e ingles para evaluacion interna o generacion de bancos de preguntas.
- Pipeline de evaluacion reproducible de ediciones de pesos: permite comparar checkpoint base frente a version editada en mineria de experimentos sobre modelos pequenos con licencia permisiva.
- Generacion de material didactico en ruso: explicaciones de conceptos matematicos y cientificos, aprovechando SciQ y ruMMLU.

## Benchmarks y rendimiento

Resultados del benchmark externo independiente (2.675 preguntas de opcion multiple y 230 tareas generativas, BF16, decodificacion greedy, 0-shot):

| Perfil | Qwen3-4B-Instruct-2507 | HONEY-BADGER-0.2-4b | Diferencia (pp, IC 95%) |
|---|---:|---:|---|
| Conocimiento general (5 benchmarks) | 73,9% | 74,4% | +0,5 [−0,5; +1,4] |
| Matematicas (GSM8K + MATH-500 + ruMATH-500) | 69,2% | 78,3% | +9,1 [+3,0; +15,3], p=0,003 |
| Logica (LogiQA + FOLIO) | 53,8% | 54,9% | +1,2 [−1,7; +4,2] |
| Codigo / CS (HumanEval, n=60) | 80,0% | 81,7% | +1,7 [−5,0; +8,3] |
| Ciencia (SciQ) | 93,5% | 93,5% | 0,0 |
| Ruso (ruMMLU + TERRa) | 76,3% | 76,2% | −0,1 [−1,8; +1,6] |
| Compuesto global | 74,2% | 75,7% | +1,4 [+0,3; +2,6] |
| Media de 14 benchmarks | 72,2% | 74,6% | +2,4 [+0,9; +4,0] |

Prueba ciega interna sellada (blind_v3, 480 tareas):

| Metrica | Qwen3-4B-Instruct-2507 | HONEY-BADGER-0.2-4b | Diferencia |
|---|---:|---:|---|
| Estricto | 434/480 (90,42%) | 436/480 (90,83%) | +0,42 pp (McNemar p=0,727; IC 95% [−0,84; +1,69]) |
| Bruto | 445/480 (92,71%) | 444/480 (92,50%) | dentro del ruido |

El veredicto del autor es PROMISING, no CONFIRMED_GAIN; las regresiones reales se documentan en EVALUATION.md y LIMITATIONS.md.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 8,04 GB solo de pesos (2 shards), mas overhead de activaciones y cache KV; se recomienda al menos 10-12 GB para una ejecucion comoda con 4096 tokens de contexto.
- VRAM en 4-bit NF4: aproximadamente 2,5-3,5 GB de pesos, adecuado para GPUs de 6-8 GB.
- GGUF: permite descargar en cuantizaciones de menor precision para CPUs y GPUs de consumo.
- GPU recomendadas: RTX 4090, RTX A6000, L40S o A100/H100 para mayor throughput; en cuantizacion 4-bit funciona en RTX 3060 12 GB, RTX 4070 o incluso una RTX 3090/4080 con margen amplio.
- Cabe en GPU de consumo en 4-bit y, con cuantizacion agresiva, en GPUs de 6-8 GB; en BF16 requiere al menos 12 GB.
- Opciones de despliegue: Hugging Face Transformers, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), llama.cpp y Ollama mediante GGUF, vLLM para BF16 con superposicion de tensores.
- Latencia y throughput: no disponibles; el autor usa greedy dof=0 y max_new_tokens=448 en sus evaluaciones, sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HONEY-BADGER-0.2-4b | 4,022B | 262.144 nativos (4096-8192 practico) | Apache-2.0 | Hugging Face, GGUF, safetensors |
| Qwen3-4B-Instruct-2507 | 4,0B aprox. | 262.144 nativos | Apache-2.0 | Hugging Face, safetensors |
| Qwen3-4B-Thinking-2507 | 4,0B aprox. | 262.144 nativos | Apache-2.0 | Hugging Face, safetensors |
| HONEY-BADGER-0.1-4b | 4,022B | 262.144 nativos | Apache-2.0 | Checkpoint padre no redistribuido; hashes en PROVENANCE.md |

El modelo hereda las caracteristicas base de Qwen3-4B-Instruct-2507 (arquitectura, tokenizer, licencia) y solo difiere en la edicion de 256 pesos tras el ajuste QLoRA sobre math_logic_v2. Frente al Qwen3-4B-Thinking-2507 no hay comparativa publicada en los datos disponibles.

## Limitaciones y advertencias

- Estado experimental: el autor lo etiqueta como PROMISING_EXPERIMENTAL; los incrementos en la prueba ciega interna estan dentro del ruido estadistico (McNemar p=0,727).
- Sesgos conocidos: no disponibles en la documentacion proporcionada.
- Riesgo de alucinacion: presente como en cualquier modelo de 4B; no se han publicado estudios especificos.
- Limitacion de contexto: aunque el contexto nativo es de 262.144 tokens, el limite practico recomendado es de 4096-8192 tokens.
- Idiomas: solo ruso e ingles; no se recomienda su uso en otras lenguas.
- Licencia Apache-2.0 con atribucion a Qwen3-4B-Instruct-2507; el autor indica que el linaje debe respetarse.
- Generacion: `generation_config.json` hereda los valores de muestreo de Qwen3 (do_sample=true, T=0.7, top_k=20, top_p=0.8); para decodificacion greedy hay que pasar `do_sample=False` explicitamente.
- Modo non-thinking: no genera bloques de razonamiento; usar `enable_thinking=False` en la plantilla de chat.
- No entrenado desde cero: es un derivado ajustado, no una arquitectura nueva.
- Las regresiones detectadas en la prueba ciega interna se documentan en EVALUATION.md y LIMITATIONS.md, no incluidas en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/icap-ink/HONEY-BADGER-0.2-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Documentacion del autor referenciada en la model card (no enlazada directamente): EVALUATION.md, LIMITATIONS.md, PROVENANCE.md, INDEPENDENT_BENCHMARKS.md, model_manifest.json, figures/fig_overview.png, assets/cover.png
- Script de inferencia incluido en el repositorio: inference.py
