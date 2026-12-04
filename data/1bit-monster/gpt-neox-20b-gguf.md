# 1bit-MONSTER/gpt-neox-20b-GGUF

## Resumen

GPT-NeoX-20B es un modelo de lenguaje autorregresivo de tipo transformer denso desarrollado por EleutherAI, publicado originalmente en 2022 como uno de los mayores modelos abiertos de su generación. Este repositorio concreto, alojado por 1bit-MONSTER, no contiene un modelo nuevo: es un re-host del archivo GGUF cuantizado a Q4_K_M generado por mradermacher a partir de los pesos oficiales de EleutherAI/GPT-NeoX-20B, sin instrucción adicional (modelo base, no instruction-tuned).

El interés de esta ficha reside en que documenta una cuantización de 4 bits con medición de degradación explícita: el autor reporta un 87,3 % de coincidencia en top-1 y una divergencia KL media de 0,0698 frente al BF16 original, por debajo del umbral de calidad del 95 % que el propio autor considera aceptable. Es, por tanto, un artefacto útil para experimentación y despliegue con recursos limitados, pero no recomendado para producción sensible a la calidad.

Con 20.554.567.680 parámetros (aproximadamente 20,5 mil millones), el modelo conserva la arquitectura y el tokenizador originales de GPT-NeoX-20B. La licencia Apache 2.0 facilita su uso comercial, aunque sus capacidades quedan lejos de los modelos actuales al carecer de ajuste por instrucciones, tool calling o modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (GPT-NeoX, estilo GPT-3 con mejoras) |
| Parametros totales | 20.554.567.680 (~20,5 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (contexto nativo de GPT-NeoX-20B; no confirmado en la informacion del repo) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo) |
| Idiomas soportados | No disponible (el modelo base se entreno principalmente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `gpt-neox-20b.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es GPT-NeoX, un transformer decoder-only denso presentado por EleutherAI en el paper "GPT-NeoX-20B: An Open-Source Autoregressive Language Model" (2022). Incorpora innovaciones como rotary positional embeddings, atención con paralelismo de tensor y pipeline, capas de normalización en paralelo y un tokenizador BPE de 50.254 tokens. El modelo base fue preentrenado sobre el dataset The Pile (aproximadamente 825 GiB de texto diverso en inglés), sin fases posteriores de RLHF, DPO ni ajuste por instrucciones.

Este repositorio no aporta entrenamiento ni modificación de pesos: es una conversión a GGUF Q4_K_M realizada por mradermacher y re-alojada sin cambios por 1bit-MONSTER. No hay datos publicados en la información disponible sobre número exacto de tokens de entrenamiento, composición detallada del dataset ni procesos de alineación, más allá de lo que consta en la documentación original de EleutherAI.

## Capacidades

- Generación de texto autoregresiva en inglés, con capacidad de completar, continuar y redactar texto libre.
- Modelado de lenguaje base: no está ajustado por instrucciones, por lo que responde mejor a prompts de continuación que a preguntas directas.
- Razonamiento básico y conocimiento factual derivado del preentrenamiento en The Pile.
- Capacidad limitada de generación de código y matemáticas, sin garantías de corrección.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso estructurado.
- Multilingüismo muy limitado (entrenamiento predominantemente en inglés).
- Sin modo de razonamiento explícito, sin visión ni audio.

## Casos de uso

- Experimentación con cuantizaciones GGUF: sirve para comparar la degradación de Q4_K_M frente a BF16 en tareas de perplejidad y top-1, tal como documenta el propio autor con wikitext-2.
- Investigación sobre modelos base legacy: útil para estudiar el comportamiento de arquitecturas GPT-NeoX en entornos con memoria limitada, ya que el archivo Q4_K_M ocupa una fracción del BF16 original.
- Generación de texto creativo y completado de documentos: el modelo puede continuar textos largos en inglés, aunque requiere prompts bien construidos por su falta de ajuste instructivo.
- Pruebas de pipelines de inferencia en llama.cpp o motores compatibles GGUF: permite validar integraciones de serving con un modelo de 20B en hardware de consumo.
- Benchmarking de hardware: con 292 tok/s en prefill (pp512) y 14,6 tok/s en generación (tg128) medidos en Strix Halo con Vulkan, sirve como referencia de rendimiento para GPUs integradas.
- Docencia y divulgación: ejemplo práctico de cómo una cuantización de 4 bits afecta a la fidelidad de un modelo grande, con métricas reproducibles.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs BF16 | 87,3 % | 16 x 512 tokens de wikitext-2, CPU, 2026-11-29 |
| Divergencia KL media vs BF16 | 0,0698 | Mismas condiciones |
| Prefill (pp512) | 292 tok/s | Strix Halo, backend Vulkan (retirado) |
| Generacion (tg128) | 14,6 tok/s | Strix Halo, backend Vulkan (retirado) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para este archivo cuantizado. El autor advierte que la cuantización Q4_K_M queda por debajo de su umbral de calidad del 95 % de coincidencia top-1.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 13,1 GB (tamaño del repo), por lo que se requieren al menos ~14 GB de memoria disponible para cargarlo completo.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB), RTX 3090 (24 GB) para carga completa en GPU.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) y en GPUs integradas con memoria unificada amplia como Strix Halo (el autor reporta mediciones en esta plataforma).
- Opciones de despliegue: llama.cpp, motores compatibles con GGUF, y el motor propietario 1bit engine (`1bit serve -m gpt-neox-20b.Q4_K_M.gguf --device hrx`). vLLM y TGI no soportan GGUF de forma nativa para este modelo.
- Latencia y throughput: 292 tok/s en prefill y 14,6 tok/s en generación medidos en Strix Halo con Vulkan; no hay datos para GPU dedicadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GPT-NeoX-20B (este repo, Q4_K_M) | 20,5 B | 2048 | Apache 2.0 | GGUF | Cuantización con 87,3 % top-1 vs BF16 |
| EleutherAI/gpt-neox-20b (BF16) | 20,5 B | 2048 | Apache 2.0 | safetensors | Referencia de calidad, ~41 GB en BF16 |
| mradermacher/gpt-neox-20b-GGUF | 20,5 B | 2048 | Apache 2.0 | GGUF | Origen de la cuantización re-alojada aquí |
| Modelos actuales de ~20B (p. ej. familias abiertas recientes) | ~20 B | 8K-128K | Variable | safetensors/GGUF | Mejor rendimiento y contexto, pero fuera del alcance de la información disponible |

## Limitaciones y advertencias

- Calidad de cuantización insuficiente según el propio autor: 87,3 % de coincidencia top-1 frente al 95 % que considera aceptable; se recomienda Q8_0 o superior para uso sensible a la calidad.
- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable y puede requerir ingeniería de prompts específica.
- Riesgo elevado de alucinación y de contenido factual incorrecto, propio de un modelo de 2022 sin alineación.
- Sesgos conocidos derivados de The Pile: sesgos de género, raza, religión y sesgo ideológico en el corpus de entrenamiento.
- Contexto nativo de 2048 tokens, insuficiente para tareas de contexto largo actuales.
- Idiomas: entrenamiento predominantemente en inglés; rendimiento en castellano no garantizado ni documentado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el archivo cuantizado.
- Los números de rendimiento fueron medidos con un backend Vulkan ya retirado; las cifras actuales en HRX están pendientes de re-medición.
- No apto para producción crítica sin validación adicional y sin comparación contra el BF16 original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/gpt-neox-20b-GGUF
- Modelo base: https://huggingface.co/EleutherAI/gpt-neox-20b
- Cuantización original: https://huggingface.co/mradermacher/gpt-neox-20b-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
