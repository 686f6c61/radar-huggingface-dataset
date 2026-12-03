# frankmorales2020/qwen2.5-0.5b-topo-governed-cbp-fineweb-GGUF

## Resumen

El modelo `qwen2.5-0.5b-topo-governed-cbp-fineweb-GGUF` es una distribución cuantizada en formato GGUF del checkpoint `frankmorales2020/qwen2.5-0.5b-topo-governed-cbp-fineweb`, un transformer causal derivado de `Qwen/Qwen2.5-0.5B` que su autor, frankmorales2020, ha sometido a un proceso de entrenamiento continuo de 5.000 pasos sobre el corpus `HuggingFaceFW/fineweb-edu` (subconjunto `sample-10BT`). El interés del artefacto no radica en el modelo base —un Qwen2.5 de 0,5 mil millones de parámetros, ya ampliamente conocido— sino en la metodología experimental aplicada: un "gobernador topológico" (TOPO-2026) y una variante de retropropagación continua (Topo-CBP) que, según la model card, mantienen una deriva de coordenadas de 0,0000000000 con semilla fija.

Se trata por tanto de un modelo pequeño (494.032.768 parámetros según safetensors), orientado a generación de texto en inglés, con licencia Apache 2.0 y publicado exclusivamente en GGUF para su uso con llama.cpp y llama-cpp-python. La model card documenta tres cuantizaciones (F16, Q8_0 y Q4_K_M) con checksums SHA-256 y valores de perplejidad medidos, así como pruebas de rendimiento en Apple Silicon M1 y en Google Colab.

Su relevancia es acotada pero concreta: sirve como referencia reproducible para quienes investigan aprendizaje continuo sin olvido catastrófico (el dilema estabilidad-plasticidad) y como ejemplo de empaquetado GGUF determinista con métricas verificables. No está pensado como modelo de producción generalista, sino como artefacto de investigación con trazabilidad completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2), derivado de Qwen/Qwen2.5-0.5B |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de uso emplean `n_ctx=512` |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M |
| Idiomas soportados | inglés (`language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B: un transformer causal decoder-only con atención estándar, sin mezcla de expertos ni mecanismos híbridos SSM. Sobre ese punto de partida, el autor aplica un régimen de entrenamiento continuo en streaming de 5.000 pasos sobre `fineweb-edu` (`sample-10BT`), gobernado por lo que denomina TOPO-2026 Topological Governor y Topological Continual Backpropagation (Topo-CBP). La model card afirma explícitamente una deriva de coordenadas de `0.0000000000` con `seed=123`, lo que sugiere que el objetivo del experimento es la preservación de representaciones internas durante la actualización de pesos, un enfoque relacionado con la teoría espectral aritmética que el autor etiqueta en el repositorio.

No se documentan en la información disponible el número total de tokens procesados más allá de los 5.000 pasos de streaming, la composición exacta del dataset más allá de `fineweb-edu sample-10BT`, ni si hubo fases de RLHF, DPO o ajuste por preferencias. Tampoco se detalla la innovación técnica con suficiente profundidad como para replicarla a partir de la model card: el código completo se remite a un notebook en GitHub (`frank-morales2020/AST`). La conversión a GGUF y la cuantización se realizaron con `llama.cpp` y se verificaron con `llama-cpp-python` tanto en cloud como en Apple Silicon nativo.

## Capacidades

- Generación de texto autoregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Razonamiento básico y respuesta a prompts de continuación de texto, con énfasis declarado en temas de aprendizaje continuo, olvido catastrófico y gobernanza topológica.
- Inferencia determinista verificada: la model card reporta `Deterministic = True` con `seed=123` y decodificación greedy (`temperature=0.0`).
- Compatibilidad con `llama.cpp` (CLI `llama-cli`) y `llama-cpp-python`, incluyendo offload a GPU mediante `n_gpu_layers`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingüe limitada: solo inglés declarado.

## Casos de uso

- Investigación en aprendizaje continuo: el modelo sirve como checkpoint de referencia para estudiar si el régimen Topo-CBP preserva efectivamente las representaciones frente al olvido catastrófico, comparando la perplejidad F16 (5,0675) con la del modelo base original.
- Reproducibilidad de experimentos: gracias a los checksums SHA-256 publicados por cuantización y a la semilla fija, un investigador puede verificar que su descarga e inferencia coinciden bit a bit con las del autor.
- Pruebas de empaquetado GGUF: útil como caso de estudio de conversión y cuantización con `llama.cpp`, con métricas de tamaño y perplejidad por variante (F16 948,10 MiB; Q8_0 506,47 MiB; Q4_K_M 379,38 MiB).
- Evaluación de latencia en hardware de consumo: la model card aporta cifras reproducibles (100,53 tok/s en Q4_K_M y 79,42 tok/s en Q8_0 sobre MacBook Air M1 de 8 GB) que sirven como baseline para comparativas de runtime.
- Generación de texto de dominio acotado: para prototipos que necesiten continuaciones sobre vocabulario técnico de aprendizaje automático, el ajuste sobre `fineweb-edu` puede ofrecer un sesgo temático útil, siempre con validación.
- Docencia y demostraciones: su tamaño reducido (por debajo de 1 GB en Q4_K_M) permite desplegarlo en portátiles sin GPU y explicar en clase el flujo completo de cuantización, carga y generación con llama.cpp.
- Pruebas de determinismo en pipelines: útil para validar que un pipeline de inferencia produce salidas idénticas entre ejecuciones con la misma semilla, algo relevante en sistemas de CI que comparan outputs.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye perplejidad por cuantización y métricas de throughput:

| Metrica | F16 | Q8_0 | Q4_K_M |
|---|---:|---:|---:|
| Tamano (MiB) | 948,10 | 506,47 | 379,38 |
| Perplejidad | 5,0675 | 5,0727 | 5,2892 |
| Delta de perplejidad vs F16 | — | +0,0052 | +0,2217 |

| Hardware / runtime | Cuantizacion | n_gpu_layers | Throughput medio |
|---|---|---:|---:|
| MacBook Air M1 (2020, 8 GB) | Q4_K_M | 0 | 100,53 tok/s |
| MacBook Air M1 (2020, 8 GB) | Q8_0 | 0 | 79,42 tok/s |
| Google Colab Runtime | Q4_K_M | 0 | 55,63 tok/s |
| Google Colab Runtime | Q8_0 | 0 | 54,81 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F16 y por debajo de 400 MB en Q4_K_M; el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo, pero funcionarán con `n_gpu_layers=-1`.
- Cabe en GPU de consumo: sí, en todas las GPU modernas de NVIDIA, AMD o Apple Silicon; también funciona en CPU pura.
- Opciones de despliegue: `llama.cpp` (CLI), `llama-cpp-python`, y por extensión cualquier frontend compatible con GGUF (Ollama, LM Studio, text-generation-webui). No se documenta soporte nativo de vLLM o TGI para este artefacto GGUF concreto.
- Latencia y throughput: medidos y reproducibles en la model card (hasta 100,53 tok/s en M1 con Q4_K_M y CPU-only). En GPU el throughput será superior, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| qwen2.5-0.5b-topo-governed-cbp-fineweb-GGUF | 494 M | no disponible (ejemplos con 512) | Apache 2.0 | GGUF | Ajuste continuo experimental sobre fineweb-edu |
| Qwen/Qwen2.5-0.5B | 494 M | 32.768 tokens (según ficha oficial de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo base original, sin ajuste continuo |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (según ficha oficial de Qwen) | Apache 2.0 | safetensors, GGUF | Variante alineada para instrucciones; más adecuada para uso conversacional |
| SmolLM2-360M (HuggingFaceTB) | 360 M | 8.192 tokens (según ficha oficial) | Apache 2.0 | safetensors, GGUF | Alternativa de tamaño similar orientada a eficiencia en dispositivo |

La comparación directa con el modelo base es la más informativa: este artefacto no declara mejoras en benchmarks de calidad frente a Qwen2.5-0.5B, sino que documenta un régimen de entrenamiento continuo con preservación de coordenadas. Para uso práctico conversacional, Qwen2.5-0.5B-Instruct es probablemente una elección más segura.

## Limitaciones y advertencias

- Modelo de 0,5 mil millones de parámetros: capacidad de razonamiento, conocimiento factual y calidad de código muy limitadas en comparación con modelos de 7B o superiores.
- Solo inglés declarado; no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- La model card no documenta evaluación de sesgos; al entrenar sobre `fineweb-edu` hereda los sesgos del corpus web filtrado.
- Riesgo de alucinación alto, como es habitual en modelos de este tamaño; no debe usarse en producción sin validación humana.
- El ajuste continuo de 5.000 pasos sobre `fineweb-edu` puede haber degradado capacidades del modelo base; no se aportan benchmarks que confirmen lo contrario.
- La afirmación de "deriva de coordenadas 0,0000000000" es una métrica propietaria del autor y no está contrastada de forma independiente en la información disponible.
- Longitud de contexto no especificada en la model card; los ejemplos usan `n_ctx=512`, lo que sugiere que no se ha validado el contexto nativo de 32.768 tokens del modelo base tras el ajuste.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluación de calidad hace desaconsejable su uso en entornos productivos sin pruebas propias.
- Repositorio con 0 likes y 624 descargas en el momento de la consulta: no hay evidencia de adopción ni validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frankmorales2020/qwen2.5-0.5b-topo-governed-cbp-fineweb-GGUF
- Modelo base (safetensors): https://huggingface.co/frankmorales2020/qwen2.5-0.5b-topo-governed-cbp-fineweb
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Notebook con el código completo: https://github.com/frank-morales2020/AST/blob/main/qwen2dot5_0dot5b_topo_governed_cbp_fineweb_gguf.ipynb
- Telemetría de evaluación: https://huggingface.co/frankmorales2020/qwen2.5-0.5b-topo-governed-cbp-fineweb-GGUF/blob/main/qwen2.5-0.5b-topo-governed-cbp-fineweb-llama-cpp-eval.json
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
