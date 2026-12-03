# ggml-org/Flint-v1.1-GGUF

## Resumen

Flint-v1.1 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por RecursiveSI y distribuido en formato GGUF por ggml-org. Con 39.785.287.456 parámetros totales y aproximadamente 2.5B parámetros activos por token, se posiciona como un modelo de gran escala pero con un coste de inferencia comparativamente bajo gracias a su arquitectura de expertos enrutados. Utiliza 49 capas (2 densas y 47 MoE), 256 expertos enrutados con 6 activos por token más un experto compartido, y una ventana de contexto de 262.144 tokens.

El modelo resuelve el problema de equilibrar capacidad y eficiencia: al activar solo una fracción de sus parámetros por token, permite un rendimiento cercano a modelos densos de mayor tamaño con un coste computacional mucho menor. Es relevante ahora porque su distribución en GGUF a través de ggml-org facilita su ejecución en llama.cpp y en la aplicación Llama, con cuantizaciones que van desde BF16 hasta Q4_K_M y NVFP4, lo que lo hace accesible tanto en hardware de consumo como en servidores.

La ficha se centra en la versión GGUF, que es la disponible públicamente, y en las características técnicas declaradas por el autor. No se dispone de información sobre composición del dataset de entrenamiento, benchmarks publicados ni idiomas soportados más allá de lo indicado en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con 49 capas (2 densas + 47 MoE) |
| Parámetros totales | 39.785.287.456 (~39.8B) |
| Parámetros activos | ~2.5B por token |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantización | BF16, Q8_0, Q4_K_M, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Flint-v1.1 emplea una arquitectura transformer con mezcla de expertos (MoE). Consta de 49 capas: 2 capas densas y 47 capas MoE. Cada capa MoE dispone de 256 expertos enrutados, de los cuales se activan 6 por token, además de un experto compartido que se activa siempre. Esta configuración permite que, pese a tener ~39.8B parámetros totales, solo se activen ~2.5B por token, reduciendo el coste de cómputo y memoria en inferencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card no detalla innovaciones adicionales como decodificación especulativa o atención lineal. La versión GGUF es una conversión automática del modelo base `RecursiveSI/flint-v1.1` mediante la herramienta `ggml-org/convert`, y requiere una build de llama.cpp con soporte para Flint (PR #30928). En la cuantización Q4_K_M, los tensores pequeños no expertos (embeddings, atención, experto compartido) se mantienen en Q8_0 para preservar precisión. La variante NVFP4 utiliza los pesos nativos NVFP4 del modelo `RecursiveSI/flint-v1.1-nvfp4`, con el tensor `token_embd.weight` cuantizado a Q8_0. Es un modelo solo de texto: no incluye mmproj, MTP ni DFlash sidecars.

## Capacidades

- Generación de texto conversacional y de propósito general, según el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento multi-paso y agentes: la arquitectura MoE con 262K de contexto permite manejar cadenas largas de razonamiento y conversaciones multi-turno extensas.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible; la model card no lo menciona.
- Capacidades multilingües: no disponibles; no se especifican idiomas soportados.
- Modo thinking: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no soportadas (modelo solo de texto, sin mmproj).
- Ejecución en llama.cpp y en la aplicación Llama mediante `llama serve -hf ggml-org/Flint-v1.1-GGUF`.

## Casos de uso

- Asistentes conversacionales de contexto largo: el modelo puede mantener conversaciones multi-turno con hasta 262K tokens de contexto, adecuado para atención al cliente donde se requiere recordar historial extenso o documentación adjunta.
- Procesamiento de documentos largos: análisis y resumen de informes, contratos o artículos técnicos que superen los 100K tokens, aprovechando la ventana de contexto extendida.
- Generación de código en pipelines de CI/CD: aunque no se confirma tool calling, su naturaleza conversacional y su tamaño permiten integrarlo en herramientas de revisión o generación de parches, siempre que se valide su rendimiento en código.
- Razonamiento multi-paso en agentes: la combinación de MoE (bajo coste por token) y contexto largo lo hace apto para bucles de razonamiento y planificación en agentes autónomos.
- Despliegue en hardware de consumo: gracias a las cuantizaciones Q4_K_M y NVFP4, puede ejecutarse en GPUs de consumo con suficiente VRAM, ideal para prototipado y desarrollo local.
- Servicio de inferencia en servidores: con BF16 o Q8_0 y llama.cpp, puede desplegarse en entornos de producción con requisitos moderados de VRAM en comparación con modelos densos de 40B.
- Experimentación en investigación: al ser Apache 2.0 y estar disponible en GGUF, facilita la reproducción de experimentos y la evaluación de arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - BF16: ~80 GB (39.8B parámetros × 2 bytes).
  - Q8_0: ~40 GB.
  - Q4_K_M: ~22-24 GB (con tensores no expertos en Q8_0).
  - NVFP4: ~20 GB (pesos NVFP4, con embedding en Q8_0).
- GPU recomendadas:
  - BF16: A100 80GB, H100 80GB.
  - Q8_0: A100 40GB, A6000 48GB, RTX 4090 24GB no suficiente para Q8_0 completo.
  - Q4_K_M: RTX 4090 24GB, RTX 3090 24GB, A6000 48GB (holgado).
  - NVFP4: GPUs con soporte NVFP4 (por ejemplo, Blackwell) o cuantización equivalente en llama.cpp.
- ¿Cabe en GPU de consumo? Sí, en Q4_K_M y NVFP4 en GPUs de 24 GB o más (RTX 4090, RTX 3090). En 16 GB no cabe completo; requeriría offloading a CPU.
- Opciones de despliegue: llama.cpp (build con soporte Flint, PR #30928), aplicación Llama (`llama serve -hf ggml-org/Flint-v1.1-GGUF`). No se mencionan vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas.
- Limitaciones de contexto o idioma: contexto de 262K tokens, pero los idiomas soportados no están especificados; podría tener un rendimiento desigual fuera del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y distribución, siempre que se mantenga el aviso de licencia y se atribuya.
- Caveat importante: requiere una build específica de llama.cpp con soporte para Flint (PR #30928); sin ella, el modelo no cargará correctamente. La conversión es automática y puede introducir diferencias respecto al modelo original.
- Es un modelo solo de texto; no soporta visión, audio ni otras modalidades.
- No se confirma soporte de tool calling ni function calling; validar antes de usarlo en agentes que dependan de estas capacidades.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ggml-org/Flint-v1.1-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Modelo base NVFP4: https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4
- Aplicación Llama: https://llama.app
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/30928
- Herramienta de conversión: https://github.com/ggml-org/convert
