# 1bit-MONSTER/Uni-Merge-Qwen3.5-9B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-General-10in1-GGUF es la distribucion en formato GGUF de Uni-Merge-Qwen3.5-9B-General-10in1, un modelo denso de 9.197.093.888 parametros (~9,2B) obtenido por inclusionAI mediante el merge de diez checkpoints comunitarios sobre la base Qwen/Qwen3.5-9B con el metodo CADS-Flow. La conversion a GGUF y la cuantizacion las realiza 1bit-MONSTER a partir de los safetensors BF16 originales (revision fijada `334aaf3b5d916b08c975b7cb8792aa9715b724d5`), sin reutilizar conversiones previas.

Arquitectura hibrida de tipo `Qwen3_5ForConditionalGeneration`: 32 capas, hidden size 4096, 16 cabezas de atencion con 4 KV heads, 32 cabezas de valor de atencion lineal, combinando atencion lineal gated delta-net con atencion completa. El vocabulario es de 248.320 tokens y la longitud de contexto declarada es de 262.144 tokens, con plantilla y tokenizador identicos a los de la base Qwen3.5.

Su relevancia practica reside en la cuantizacion verificada: el repo publica dos cuantizaciones (Q8_0 y Q4_K_M) con mediciones de fidelidad frente al BF16 de referencia mediante `llama-perplexity --kl-divergence`, y advierte explicitamente de que Q4_K_M queda por debajo del umbral de calidad del 95 % del autor (90,294 ± 0,656 % same top-1), mientras que Q8_0 lo supera (98,333 ± 0,284 %). Esto convierte al modelo en un caso util para desarrolladores que despliegan LLMs de ~9B en local y necesitan decidir con datos si merece la pena el ahorro de tamano de una cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida transformer: atencion lineal gated delta-net + atencion completa (`Qwen3_5ForConditionalGeneration`, `qwen35`), 32 capas, hidden 4096, 16 cabezas de atencion / 4 KV heads / 32 cabezas de valor de atencion lineal |
| Parametros totales | 9.197.093.888 (modelo denso, sin parametros activos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (9.786.060.576 B) y Q4_K_M (5.831.995.168 B); referencia BF16 de 18.407.321.376 B usada solo para medicion |
| Idiomas soportados | No disponible (el repo no declara lista de idiomas; hereda tokenizador y plantilla de Qwen3.5) |
| Licencia | Apache-2.0, sujeta a las licencias upstream de los checkpoints fusionados (incluye MIT para ornith-ai/Ornith-1.5-9B y microsoft/Sico-GUI-9B) |
| Formato de pesos | GGUF (tambien `transformers`, tag conversacional); el repo ocupa 15,6 GB |
| Vocabulario | 248.320 tokens |
| Modalidad | Solo texto (torre de vision multimodal excluida en los GGUF); bloque MTP base incluido en el GGUF |
| Revision del modelo base | `334aaf3b5d916b08c975b7cb8792aa9715b724d5` (5 shards safetensors, 19.306.303.880 B) |

## Arquitectura y entrenamiento

La arquitectura procede de la serie Qwen3.5: un backbone hibrido de 32 capas y 4096 dimensiones que intercala atencion lineal de tipo gated delta-net, con 32 cabezas de valor, y capas de atencion completa con 16 cabezas de consulta y 4 cabezas KV (agrupacion GQA). Este diseno reduce el coste de atencion a contextos largos frente a un transformer denso clasico, manteniendo la ventana declarada de 262.144 tokens. El tokenizador y la plantilla conversacional son byte a byte identicos a los de Qwen3.5 en la revision de origen.

El entrenamiento no es original: el modelo se obtiene fusionando diez checkpoints comunitarios abiertos sobre Qwen/Qwen3.5-9B con el metodo CADS-Flow, segun la model card del repo de cuantizacion. Entre los checkpoints fusionados se citan ornith-ai/Ornith-1.5-9B, microsoft/Sico-GUI-9B, inclusionAI/ZoomGain-9B y ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200. No se proporcionan datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre fases de RLHF o DPO. La model card indica que los archivos GGUF incluyen el bloque MTP base (multi-token prediction) sin archivo mmproj ni MTP separado, y que la torre de vision multimodal queda excluida.

## Capacidades

- Generacion de texto y conversacion multirrondo (pipeline `text-generation`, tag `conversational`).
- Razonamiento en cadena y modo de pensamiento: la plantilla es identica a la de Qwen3.5, cuyos checkpoints derivados citados incluyen variantes con etiquetas think y ajuste por GRPO sobre IFEval.
- Contexto largo de hasta 262.144 tokens, soportado por la combinacion de atencion lineal y atencion completa.
- Generacion multi-token prediction (bloque MTP presente en el GGUF).
- Capacidades multilingues: no disponible de forma detallada; dependen del tokenizador y el entrenamiento heredados de Qwen3.5.
- Capacidades de vision: excluidas en esta distribucion GGUF (solo texto).
- Tool calling y soporte de agentes: no disponible en la informacion del repositorio; no hay declaracion explicita.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Despliegue local en CPU o GPU de gama de consumo: con 9.786.060.576 B para Q8_0 y 5.831.995.168 B para Q4_K_M, el modelo entra en equipos con 16 GB de RAM/VRAM en Q4_K_M y con ~12 GB de VRAM en Q8_0, lo que permite asistencia de codigo y redaccion offline sobre portatiles y estaciones pequenas.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir o extraer informacion de contratos, informes tecnicos y libros completos en una sola pasada, aprovechando las capas de atencion lineal para controlar el coste de memoria.
- Chat conversacional self-hosted: integrable como backend de `llama-server` o del motor 1bit para asistentes con historial largo, donde el coste decrece frente a transformers densos de 9B con atencion cuadratica.
- Evaluacion de tecnicas de merge de modelos: dado que el repo documenta fidelidad frente a BF16 con `llama-perplexity --kl-divergence`, sirve como referencia para investigadores que comparan estrategias de merge y el impacto de la cuantizacion posterior.
- Prototipado de pipelines con modo de pensamiento: los checkpoints fusionados incluyen variantes ajustadas por RL (GRPO sobre IFEval) y con etiquetas think, utiles para tareas de instrucciones verificables y formateo estructurado en entornos locales.
- Inferencia en hardware AMD Strix Halo: el autor ofrece el motor `1bit` con ruta `--device hrx` para Ryzen AI MAX+ 395 (Radeon 8060S y NPU XDNA 2), orientado a LLMs locales en Linux.
- Base para fine-tuning experimental: los pesos GGUF no son el formato ideal para reentrenar, pero el checkpoint BF16 upstream en `inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1` sirve como punto de partida para LoRA o ajustes ligeros bajo licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato cuantitativo publicado es la fidelidad de las cuantizaciones frente a la conversion BF16 de referencia, medida con `llama-perplexity --kl-divergence` (CPU, 4 hilos, llama.cpp commit `ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df`, corpus wikitext-2, 8 chunks de 512 tokens = 2.040 tokens evaluados):

| Archivo | Tamano (B) | Same top-1 vs BF16 | Peor de los 8 chunks | Veredicto |
|---|---:|---:|---:|---|
| `Uni-Merge-Qwen3.5-9B-General-10in1-Q8_0.gguf` | 9.786.060.576 | 98,333 ± 0,284 % | 97,647 % | PASS; cuantizacion pico anunciada |
| `Uni-Merge-Qwen3.5-9B-General-10in1-Q4_K_M.gguf` | 5.831.995.168 | 90,294 ± 0,656 % | 90,294 % | FAIL, por debajo del umbral del 95 % |
| Ruta local Loom (Q4_K_M, no publicada) | no disponible | 94,39 % (505/535), 24 prompts x 24 tokens, greedy, pensamiento desactivado | no disponible | Por debajo del umbral del 95 %; no anunciada |
| Referencia BF16 GGUF | 18.407.321.376 | linea base | no disponible | no disponible |

El umbral de calidad del autor para anunciar una cuantizacion es del 95 % same top-1. La model card advierte de forma explicita que Q4_K_M no lo cumple y no recomienda el uso del paquete Loom, que no se sube al repositorio.

## Requisitos de hardware

- VRAM/RAM para Q8_0: archivo de 9.786.060.576 B (9.332,71 MiB); en inferencia real hay que sumar cache KV y overhead del runtime, por lo que se recomienda al menos 12 GB de memoria disponible.
- VRAM/RAM para Q4_K_M: archivo de 5.831.995.168 B (5.561,82 MiB); se maneja con comodidad en 8 GB de VRAM con contexto moderado, y en menos con contexto reducido.
- Contexto largo: la ventana declarada es de 262.144 tokens, pero con 4 KV heads la cache KV crece de forma lineal con el contexto; para contextos muy largos conviene calcular el presupuesto de memoria o usar cuantizacion de cache KV en llama.cpp.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q8_0 y contexto amplio, y en GPUs de 8-12 GB (RTX 3060 12 GB, 4060 Ti 16 GB, 4070) con Q4_K_M y contexto moderado.
- GPU de datacenter: aunque el modelo es pequeno para A100/H100, estas permiten Q8_0 con contexto muy largo y alto paralelismo.
- AMD Strix Halo: el autor documenta el motor `1bit` con `1bit serve -m ... --device hrx` sobre Ryzen AI MAX+ 395 (Radeon 8060S + NPU XDNA 2).
- Opciones de despliegue: llama.cpp (`llama-server -m <archivo> -c 4096`), el motor 1bit (Apache-2.0), y cargadores compatibles con GGUF; el repo declara `transformers` como libreria y compatibilidad con endpoints.
- Latencia y throughput: no disponibles; la model card no publica mediciones de tokens por segundo ni tiempos de primera respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad / notas |
|---|---:|---:|---|---|---|
| Uni-Merge-Qwen3.5-9B-General-10in1-GGUF (este) | 9,2B | 262.144 | Hibrida: atencion lineal gated delta-net + atencion completa | Apache-2.0 (con restricciones upstream MIT y pendientes) | GGUF Q8_0 y Q4_K_M; 1.396 descargas; calidad de cuantizacion medida |
| Qwen/Qwen3.5-9B (base upstream) | ~9B | 262.144 | Hibrida Qwen3.5 | Apache-2.0 | Modelo original; no disponible mas detalle en la informacion proporcionada |
| inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1 (BF16) | 9,2B | 262.144 | Hibrida Qwen3.5 | Apache-2.0 | Safetensors BF16 en 5 shards; origen de esta cuantizacion |
| Ornith-1.5-9B / Sico-GUI-9B / ZoomGain-9B (checkpoints fusionados) | ~9B | no disponible | Derivados de Qwen3.5 | MIT (los dos primeros), sin declarar (ZoomGain) | Componentes del merge; no disponibles como GGUF comparables en la informacion proporcionada |

El rendimiento relativo de tareas no se puede comparar porque no hay benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- Q4_K_M no alcanza el umbral de calidad del autor: 90,294 ± 0,656 % same top-1 frente al BF16, con una advertencia explicita en la model card; para maxima fidelidad debe usarse Q8_0 (98,333 %).
- La ruta local Loom sobre Q4_K_M queda en 94,39 % same top-1, por debajo del 95 %; no se anuncia ni se distribuye.
- El modelo es solo texto: la torre de vision multimodal ha sido excluida en esta conversion GGUF, por lo que no procesa imagenes.
- No hay datos publicados de sesgos, toxicidad, robustez ni evaluaciones de seguridad; el merge de diez checkpoints comunitarios sin documentar puede heredar sesgos heterogeneos de sus fuentes.
- Riesgo de alucinacion tipico de modelos de ~9B sin ajuste RLHF/DPO documentado; se recomienda verificacion en tareas factuales.
- Idiomas soportados no declarados; el comportamiento multilingue depende del tokenizador y del entrenamiento de Qwen3.5, sin garantias documentadas para castellano u otras lenguas.
- Licencia: Apache-2.0 en este repo, pero sujeta a las licencias upstream de los checkpoints fusionados; inclusionAI/ZoomGain-9B y ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200 no declaran tag de licencia explicito upstream, lo que supone un riesgo legal en produccion y obliga a preservar atribuciones al redistribuir.
- La model card indica que la plantilla y el tokenizador proceden de Qwen3.5; el uso del bloque MTP incluido en el GGUF depende de que el runtime lo explote.
- No hay mediciones de latencia ni throughput, por lo que las decisiones de dimensionamiento deben validarse con pruebas propias.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-9B-General-10in1-GGUF
- Modelo base en el Hub: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Repositorio del motor 1bit (Apache-2.0): https://github.com/1bit-MONSTER/engine
- Guia de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales de laboratorio (Space de Hugging Face): https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Checkpoints upstream citados en la model card:
  - https://huggingface.co/ornith-ai/Ornith-1.5-9B
  - https://huggingface.co/microsoft/Sico-GUI-9B
  - inclusionAI/ZoomGain-9B: no disponible la URL completa en la informacion proporcionada
  - ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200: no disponible la URL completa en la informacion proporcionada
