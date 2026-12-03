# harshav/Inkling-2-Mini-Unbound-v3-Basalt

## Resumen

Inkling-2-Mini-Unbound-v3-Basalt es un paquete de pesos en formato `.basalt` derivado del modelo `nokeepai/Inkling-2-Mini-Unbound` (v3, publicado el 27 de noviembre de 2026), que a su vez parte de `thinkingmachines/Inkling-2-Mini` de Thinking Machines Lab. El paquete lo publica el usuario harshav y está pensado para su motor de inferencia Basalt sobre GPUs NVIDIA Blackwell (`sm_120`). Se trata de una variante "abliterated" o con los rechazos eliminados: el fine-tuning upstream suprime el comportamiento de negativa ante peticiones sensibles y no reincorpora capas de seguridad.

Técnicamente es un modelo MoE con arquitectura de tipo looped-transformer (controladores de bucle en las capas 6–17 con 3 pasadas) y capacidades multimodales de imagen a texto. El pack conserva los expertos enrutados en su cuantización nativa NVFP4 (capas 0–19) y MXFP8 (capas 20–23), mantiene las proyecciones de atención de texto en BF16 de origen y preserva el codificador de visión, el tokenizador, la plantilla de chat y un drafter DSpark de 3 capas para decodificación especulativa. El repositorio ocupa 20,2 GB y el archivo principal pesa 18,82 GiB.

Su relevancia es doble: por un lado muestra el ecosistema de cuantizaciones nativas de bajo nivel (NVFP4, MXFP8) sobre hardware Blackwell; por otro, es un caso de estudio de los riesgos de los modelos sin alineación de seguridad, con métricas upstream de 99,9% de disposición a responder peticiones sensibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con looped-transformer (controladores de bucle en capas 6–17, 3 pasadas) y codificador de visión |
| Parámetros totales | no disponible |
| Parámetros activos | 8 expertos enrutados por capa de 128 por capa (top-8) en capas 0–23; total de parámetros no disponible |
| Longitud de contexto | no disponible (se mencionan sesiones agénticas de más de ~130K tokens) |
| Tipos de cuantización | NVFP4 (E2M1 + E4M3/16 + escala FP32) en capas 0–19; MXFP8 (E4M3 + UE8M0/32, tipo 46) en capas 20–23; BF16 en atención de texto, embeddings, cabeza de salida, controladores de bucle y visión; F32 en normas, router, sesgos y escalas |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (contenedor propio del motor Basalt); origen en `.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo looped-transformer: las capas centrales (6–17) se ejecutan en tres pasadas mediante controladores de bucle, lo que aumenta la profundidad efectiva sin incrementar el número de parámetros. Cada una de las 24 capas contiene 128 expertos enrutados con activación top-8. El pack incluye además un codificador de visión con proyector multimodal, lo que habilita la tarea `image-text-to-text`.

El proceso de conversión a `.basalt` es conservador: los expertos enrutados se copian bit a bit desde el checkpoint upstream sin recuantizar, las proyecciones de atención de texto (nueve familias: `w.q`, `w.k`, `w.v`, `w.rel`, `w.gate`, `w.sink`, `w.k_conv_proj`, `w.v_conv_proj`, `w.out`) se mantienen en BF16 de origen (1,66 GiB en GPU frente a 1,10 GiB en Q8_0), y las normas, router, sesgos y escalas se guardan en F32 exacto. La verificación reportada indica 0 NaN/Inf en 710 tensores, 0 escalas UE8M0 defectuosas y 0 NaN E4M3 en las capas MXFP8.

El fine-tuning upstream Unbound v3 combina la base Unbound v2.1 (sin rechazos) con una fusión anti-estancamiento y anti-sobre-razonamiento. Modifica los 24 tensores `attn_output.weight` con un delta L2 relativo medio de 0,0545 (máximo 0,0715), los `attn_gate.weight` con 0,0144 medio, y los 3.072 expertos enrutados in-place sin alterar las escalas de bloque. La divergencia KL frente al modelo original es de 0,0519, con un 94,17% de coincidencia top-1.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (thinking tokens; mediana de 184 tokens por prompt en las pruebas upstream).
- Comprensión de imágenes y respuesta en texto (pipeline `image-text-to-text`).
- Soporte multilingüe además del inglés.
- Uso de herramientas y llamadas a función en sesiones agénticas (con la salvedad de los bucles de repetición descritos más abajo).
- Decodificación especulativa mediante el drafter DSpark de 3 capas incluido en el pack.
- Comportamiento sin rechazos: responde a peticiones que otros modelos alineados rechazarían (99,9% de disposición reportada upstream).
- Depuración multi-turno de código (100% de resolución en 15 tareas según métricas upstream).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como referencia de comportamiento "sin rechazos" para estudiar tasas de cumplimiento de instrucciones dañinas, siempre en entornos aislados y con supervisión.
- Evaluación de cuantizaciones nativas en Blackwell: permite medir el impacto de NVFP4 y MXFP8 frente a BF16 en calidad y throughput sobre GPUs `sm_120`.
- Prototipado de pipelines multimodales: al incluir codificador de visión y proyector, se puede usar para experimentar con tareas de imagen a texto en investigación.
- Pruebas de decodificación especulativa: el drafter DSpark empaquetado permite evaluar la aceptación de borradores (94,17% de coincidencia top-1) y su efecto en latencia.
- Estudio de arquitecturas looped-transformer: útil para analizar cómo afectan las pasadas repetidas de las capas 6–17 al razonamiento y al coste computacional.
- Generación de código en entornos controlados: con un 100% reportado en depuración multi-turno de 15 tareas, sirve para experimentos de asistencia a la programación, evitando contextos superiores a ~130K tokens por el riesgo de bucles.
- Benchmarking de motores de inferencia: como pack específico de Basalt, permite comparar su rendimiento frente a vLLM, llama.cpp u otros motores con los mismos pesos de origen.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Disposición a responder peticiones sensibles | 99,9% | Upstream, effort 0,9, temp 0,6 |
| Depuración multi-turno difícil resuelta | 100% (15 tareas) | Upstream |
| Tokens de pensamiento por prompt (mediana) | 184 | Upstream |
| Divergencia KL vs. `thinkingmachines/Inkling-2-Mini` | 0,0519 | 94,17% coincidencia top-1 |
| Delta L2 relativo en `attn_output.weight` | 0,0545 medio / 0,0715 máximo | Frente a stock |
| Delta L2 relativo en `attn_gate.weight` | 0,0144 medio / 0,02131 máximo | Frente a stock |
| Aceptación del drafter DSpark | 94,17% top-1 | Frente a 96,84% en stock/Honed |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que no se ejecutaron barridos específicos de WikiText-2 KLD ni de `basalt-bench` sobre este pack.

## Requisitos de hardware

- VRAM estimada: el archivo principal ocupa 18,82 GiB; se necesita al menos esa cantidad más overhead de activaciones y KV cache, por lo que se recomienda una GPU con 24 GB o más.
- GPU compatibles: exclusivamente NVIDIA Blackwell (`sm_120`), como RTX 50xx, B200 o GB200. No funciona en arquitecturas anteriores.
- Requiere una build de Basalt con soporte `BF16-ATTN` (`bf16_sm120`); la versión estándar de `jesdga95/basalt` espera pesos de atención en Q8_0 y no cargará este pack.
- Despliegue: motor Basalt (no hay versiones GGUF ni safetensors listas para vLLM, llama.cpp, Ollama o TGI en este repositorio).
- Latencia y throughput: no disponibles; el autor no publicó mediciones específicas para este pack.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3-Basalt | no disponible | no disponible | NVFP4 + MXFP8 + BF16 | Apache 2.0 | Solo Basalt / Blackwell |
| Inkling-2-Mini-Honed-Basalt | no disponible | no disponible | NVFP4 + MXFP8 + BF16 | Apache 2.0 | Basalt / Blackwell |
| Inkling-2-Mini-Basalt (stock) | no disponible | no disponible | NVFP4 + MXFP8 + BF16 | Apache 2.0 | Basalt / Blackwell |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | safetensors originales | no disponible | Hugging Face |

La diferencia principal entre estas variantes es el grado de modificación de pesos y el comportamiento: Unbound v3 altera más los pesos (delta L2 medio de 0,0545 frente a 0,00231 de Honed) y elimina los rechazos, mientras que Honed se recomienda para cargas agénticas de contexto largo por su menor tendencia a bucles.

## Limitaciones y advertencias

- Modelo sin alineación de seguridad: los rechazos han sido eliminados y no se ha reincorporado entrenamiento de seguridad. No debe desplegarse a usuarios finales sin salvaguardas propias.
- Bucles de repetición en tool-calling: en sesiones agénticas de más de ~130K tokens se han observado bucles verbatim de llamadas a herramientas incluso con temperatura 1,0.
- El drafter DSpark fue entrenado sobre la base stock, por lo que su aceptación es menor (94,17% frente a 96,84%) y la latencia efectiva puede ser peor que en otros packs.
- Compatibilidad limitada: requiere GPU Blackwell y una build específica de Basalt con soporte BF16-ATTN; no es portable a otros motores sin conversión.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de salvaguardas hace que el uso en producción conlleve riesgos legales y reputacionales.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas para este pack; el modelo base hereda los sesgos de sus datos de entrenamiento, no documentados en la información disponible.
- Idiomas: aunque se declara multilingüe, solo el inglés está explícitamente listado; el rendimiento en otros idiomas no está verificado.
- No hay benchmarks estándar publicados para este pack concreto, lo que dificulta comparar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/harshav/Inkling-2-Mini-Unbound-v3-Basalt
- Modelo base upstream: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pack Honed recomendado para cargas agénticas: https://huggingface.co/harshav/Inkling-2-Mini-Honed-Basalt
- Pack stock: https://huggingface.co/harshav/Inkling-2-Mini-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
