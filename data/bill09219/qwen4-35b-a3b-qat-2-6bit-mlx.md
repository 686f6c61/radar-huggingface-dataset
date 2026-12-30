# Bill09219/Qwen4-35B-A3B-QAT-2.6bit-MLX

## Resumen

Qwen4-35B-A3B-QAT-2.6bit-MLX es una cuantización extrema en formato MLX del modelo multimodal Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parámetros totales con 3.000 millones activos), publicada por el usuario Bill09219 bajo licencia Apache 2.0. El objetivo declarado es ejecutar un modelo de 35B con capacidades de visión y texto en Macs de Apple Silicon con 16 GB e incluso 8 GB de memoria unificada, algo inviable con los pesos en BF16 o en cuantizaciones de 4 bits convencionales.

La técnica empleada combina QAT (quantization-aware training) asimétrico con destilación KL, DPO y RFT sobre el modelo base, dejando los expertos en 2,60 bits por peso de media y el backbone en 2,82 bpw, con todas las escalas en BF16 nativo (876/876, ninguna en F16). El repositorio ocupa 25,1 GB en disco, pero el backbone multimodal residente se reduce a 13,56 GB y los expertos a 10,45 GB, con una tabla `ple4` de 11,52 GB transmitida desde SSD.

Su relevancia ahora es que demuestra que una cuantización agresiva bien calibrada (protegiendo el 100% de las capas `down_proj` a 3 y 4 bits) puede mantener calidad cercana a BF16 en la mayoría de dominios mientras reduce el requisito de memoria a un tercio, habilitando inferencia local de un modelo de frontera en portátiles de gama de entrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parámetros totales | 35B (según nombre del modelo base Qwen4-35B-A3B; recuento no verificado) |
| Parámetros activos | 3B (A3B en el nombre del modelo base) |
| Longitud de contexto | 64K en perfiles 16 GB (según matriz de benchmarks) |
| Tipos de cuantización | 2,6-bit MLX con QAT asimétrico (expertos 2,60 bpw, backbone 2,82 bpw; escalas BF16 nativas) |
| Idiomas soportados | No disponible (la model card menciona pruebas en chino e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, con capacidad multimodal (pipeline `image-text-to-text`). Sobre él se ha aplicado una cuantización con entrenamiento consciente de la cuantización (QAT) asimétrica y destilación KL respecto al profesor BF16, además de DPO y RFT (reinforcement fine-tuning) según los tags y el texto de la model card.

La innovación principal es la protección asimétrica de `down_proj`: todas esas capas se mantienen a 3 y 4 bits (37 capas `3b_g128`, 2 `3b_g64` y 1 `4b_g128`), mientras que `gate_proj` y `up_proj` de los expertos bajan a 2 bits, con `lm_head` a 5 bits. El resultado son 876 escalas BF16 nativas sin ninguna en F16. Adicionalmente, la tabla `ple4` de embeddings de 11,52 GB (4-bit `g64`) se transmite desde SSD con una caché en RAM de 32-64 MB, lo que permite mantener residentes solo 13,56 GB de backbone y 10,45 GB de expertos.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y texto (image-text-to-text), con OCR de visión verificado en perfiles de 16 GB y 8 GB.
- Razonamiento de varios pasos con modo de esfuerzo (`effort=high` en las pruebas de LiveCodeBench).
- Generación de código, incluido soporte de function calling y flujos agénticos (etiqueta `agentic`).
- Decodificación especulativa mediante modelo borrador (recomendado `incoai/Qwen4-35B-A3B-DFlash2`) para aumentar el throughput.
- Capacidades multilingües parciales: la model card reporta métricas diferenciadas en inglés, chino y otros dominios.
- Ejecución en cuantización de 2 bits con degradación controlada en tareas de algoritmia complejas.

## Casos de uso

- Asistente local en MacBook Air de 8 GB: el modelo se ejecuta con pico de 11-12 GB y cero OOM según la model card, lo que permite ofimática, resumen de correos y redacción en equipos sin GPU dedicada.
- Análisis de documentos escaneados en local: el pipeline multimodal hace OCR de visión y razona sobre el texto extraído sin enviar datos a la nube, relevante para documentos confidenciales.
- Agentes de desarrollo en portátil: con soporte de function calling y decodificación especulativa (147,2 tok/s en perfil 16 GB), puede actuar como copiloto en tareas de refactorización y generación de tests.
- Prototipado de aplicaciones de visión por lenguaje: la pipeline image-text-to-text permite validar ideas de captioning, VQA o extracción de tablas desde imagen antes de invertir en infraestructura.
- Servidor MCP personal en Apple Silicon: integrar el modelo como backend de un asistente de escritorio que llame a herramientas locales (calendario, archivos, terminal), con latencia medida de 39 tok/s en perfil 8 GB.
- Generación de código en CI para tareas triviales: con LiveCodeBench v6 del 57,14% en el subconjunto de 35 problemas, es adecuado para autocompletado y revisión básica más que para algoritmia competitiva.
- Inferencia a bordo en despliegues donde la privacidad manda y no hay conectividad: sin dependencias de API externa y con pesos Apache 2.0.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (temperatura 0 salvo indicación):

| Benchmark | Resultado |
|---|---|
| Hard30 (16 GB cap) | 30/30 (100,0%) |
| LiveCodeBench v6 (subconjunto 35, effort=high) | 20/35 (57,14%) — Easy 11/12, Medium 6/8, Hard 3/15 |
| Dominios con PPL inferior al profesor BF16 | 6 de 8 |
| Top-1 en 8 dominios | 88,89% (KL64 = 0,1100) |
| Throughput M5 Pro 307 GB/s, perfil 16 GB, texto | 147,2 tok/s |
| Throughput M5 Pro 307 GB/s, perfil 16 GB, multimodal | 120,9 tok/s |
| Throughput M5 Pro 307 GB/s, perfil 8 GB, texto | 39,0 tok/s |
| Throughput M5 Pro 307 GB/s, perfil 8 GB, multimodal | 33,6 tok/s |
| M5 real 24 GB (153 GB/s), perfil 16 GB | 51,8 tok/s |
| M5 real 24 GB (153 GB/s), perfil 8 GB | 18,1 tok/s |

Las cifras no son comparables directamente con benchmarks generales (MMLU, HumanEval, GSM8K) porque el autor no los publica; Hard30 y LiveCodeBench son evaluaciones propias o de subconjuntos acotados.

## Requisitos de hardware

- VRAM/memoria unificada: 11-12 GB para el perfil 16 GB y ~10-11 GB para el perfil 8 GB (con la tabla `ple4` en SSD).
- Almacenamiento: 25,1 GB de repo completo; 13,56 GB de backbone residente más 10,45 GB de expertos.
- GPU recomendadas: Apple Silicon con memoria unificada (M4 Pro 273 GB/s, M5 Pro 307 GB/s, M1-M3 ~100 GB/s según proyecciones del autor).
- Cabe en consumer GPU: en el ecosistema Apple, sí en Mac de 8 GB y 16 GB; no hay datos para NVIDIA ni ROCm, ya que el formato es MLX.
- Despliegue: librería `mlx` con runtime Splash (versión 1.8.1 en los benchmarks, 1.9.2 en verificación posterior). No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Decodificación especulativa: se recomienda el borrador `incoai/Qwen4-35B-A3B-DFlash2` para elevar el throughput.
- Latencia y throughput: ver tabla de benchmarks; el perfil 8 GB mantiene 39 tok/s en texto y 33,6 tok/s en multimodal en M5 Pro.

## Comparativa con modelos similares

| Modelo | Parámetros | Disco | Hard30 | LCB-35 | Throughput (M5 Pro) |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DPO-4.5bit-MLX | 35B MoE | 35,02 GB | 30/30 | 108/175 (61,71%) | 144,1 tok/s |
| Qwen4-35B-A3B-QAT-3.5bit-MLX | 35B MoE | 28,76 GB | 29/30 | 27/35 (77,14%) | 170,8 tok/s texto |
| Qwen4-35B-A3B-QAT-2.6bit-MLX (este) | 35B MoE | 25,08 GB | 30/30 | 20/35 (57,14%) | 147,2 tok/s |
| Community Q4 22,5 GB | no disponible | 22,5 GB | 29/30 | no disponible | no disponible |

Todas las variantes son cuantizaciones MLX del mismo modelo base y comparten licencia Apache 2.0. El punto diferencial de este repositorio es la huella de memoria (13,56 GB de backbone frente a 23,50 GB del 4.5-bit), a costa de menor rendimiento en problemas de algoritmia difíciles de LiveCodeBench.

## Limitaciones y advertencias

- Los 2 bits en `gate_proj`/`up_proj` degradan el rendimiento en algoritmia competitiva: solo 3/15 en problemas Hard de LiveCodeBench v6.
- Las métricas de la model card (Hard30, KL64, PPL por dominio) son benchmarks internos del autor sin validación independiente.
- La tabla `ple4` de 11,52 GB se transmite desde SSD; en almacenamiento lento el throughput real será inferior al reportado (medido con 307 GB/s de memoria unificada).
- Requiere el runtime Splash, no estándar y con versiones muy específicas (1.8.1/1.9.2), lo que reduce portabilidad.
- Formato exclusivamente MLX: no ejecutable en CUDA ni en GPUs de escritorio.
- No se han publicado datos de sesgo, toxicidad ni evaluación multilingüe detallada; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinación inherente a un modelo de 2 bits: el autor recomienda usar cuantizaciones mayores (3,5-bit o 4,5-bit) para tareas críticas.
- Licencia Apache 2.0 permisiva, pero el modelo base Qwen4-35B-A3B debe verificarse por separado en cuanto a sus términos.
- Los datos de VRAM y rendimiento son proyecciones del autor para M4 Pro, M5 y M1-M3; solo hay verificación física en M5 de 24 GB.

## Enlaces

- Hugging Face: https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-2.6bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección "Qwen4-35B-A3B Apple Silicon Precision Suite": https://huggingface.co/collections/Bill09219/qwen4-35b-a3b-apple-silicon-precision-suite-6b310aed16faac3c93c276db
- Repositorio GitHub del toolkit: https://github.com/heerte869-droid/qwen4-mlx-qat
- Hermano 3.5-bit: https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-3.5bit-MLX
- Hermano 4.5-bit: https://huggingface.co/Bill09219/Qwen4-35B-A3B-DPO-4.5bit-MLX
- Modelo borrador recomendado: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
