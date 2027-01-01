# nbKPS/Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF es una cuantización y refinamiento publicado por nbKPS sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`. Se distribuye como GGUF con el formato propietario FITQ2 (`FTQ2`) de Kith Precision Services a 4,01 bits por peso (bpw), con un tamaño de repositorio de 14,1 GB y 679 descargas desde su publicación el 25 de diciembre de 2026. El modelo se orienta a generación de texto en inglés para código, reparación de software, uso de herramientas, matemáticas, ciencia y razonamiento de contexto largo en hardware local.

La pieza diferencial respecto al stock es un refinamiento quirúrgico: 623 de las 627 tensiones del GGUF son byte a byte idénticas al GGUF puro del autor, y solo se actualizan cuatro matrices `attn_output.weight` de las capas 48 a 51 (109.051.904 parámetros, mantenidas en Q8_0) mediante entrenamiento KL-anclado por turno completo. Además, se ofrece un sidecar opcional de 104,4 MiB que vuelve a ejecutar las capas 24 a 27 con una puerta aprendida de rango 64 y salida temprana adaptativa.

El modelo es relevante porque demuestra una ruta de cuantización de 4 bits con preservación funcional verificada y un mecanismo de refinamiento selectivo por capas a bajo coste de cómputo, aunque su uso queda restringido al runtime Annul (C++20): las builds estándar de `llama.cpp` no leen las tensiones FITQ2 ni los sidecars de bucle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención de ventana deslizante (SWA-2048) y atención global NoPE; 52 capas; GQA 32Q:2KV (ratio 16:1) |
| Parametros totales | 27,85 B en el modelo de lenguaje (627 tensores); 14.345.755.008 parámetros según metadatos del Hub |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | FITQ2 (`FTQ2`) trellis a 4,01 bpw; 208 matrices trellis a 3,5 bits y 52 a 2 bits (codebook k=256); atenciones K/V y `attn_output` en Q8_0; normas F32; embeddings/head Q6_K |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (FITQ2/FTQ2) + sidecar de bucle GGUF opcional |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 capas con atención híbrida: ventana deslizante de 2048 tokens (SWA-2048) combinada con atención global NoPE, y GQA con proporción 32Q:2KV (16:1). El encoder de percepción/visión del modelo original (~1,8 B) se omite en esta cuantización, de modo que el artefacto es exclusivamente de texto. La cuantización se realizó en Rust con `kith-incubator` sobre la revisión stock `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`, y el plan de cuantización fija las 52 capas de salida de atención y las 104 proyecciones K/V en Q8_0.

El refinamiento "Loomed" actualiza únicamente las matrices `attn_output.weight` de `blk.48` a `blk.51` (4.096 × 6.656 cada una) con entrenamiento KL-anclado sobre turnos completos verificados del propio modelo; la divergencia KL en held-out es 0,000726. El sidecar opcional de bucle (104,4 MiB, 27.369.472 parámetros, 52 tensores) re-ejecuta las capas 24 a 27 con una puerta de rango 64 y salida temprana adaptativa (`--loop-passes 4 --loop-min-passes 2 --loop-exit-eps 0.05`), aplicando hasta cuatro pasadas a tokens difíciles y dos a los rutinarios. La cuantización FITQ2 v2 a 4,01 bpw reporta KLD media frente a BF16 de 0,01837, coincidencia de top-1 del 95,09%, delta de perplejidad de +0,91% y deriva de logits de 0,0165, medidos sobre 16 prompts de uso de herramientas (5.074 tokens).

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento matemático y científico.
- Generación y reparación de código y software.
- Uso de herramientas y razonamiento agéntico multi-paso.
- Razonamiento de contexto largo gracias a la ventana nativa de 1M tokens.
- Modo de refinamiento iterativo opcional (bucle sobre capas 24-27) con salida temprana adaptativa, que acorta la longitud de razonamiento y mejora la precisión en tokens difíciles.
- Plantilla de chat y conductas de seguridad del modelo stock preservadas (5/5 rechazos ante daño real y 3/3 conformidades benignas verificadas en los ficheros publicados).
- No dispone de capacidades multimodales: el encoder de visión del upstream está excluido.

## Casos de uso

- Despliegue local de asistente de código: el modelo puede ejecutarse en estaciones de trabajo con GPU consumer o Apple Silicon mediante Annul, atendiendo tareas de generación y reparación de código en inglés con pesos de 4,01 bpw y 14,1 GB de repositorio.
- Reparación automática de software en pipelines internos: los datos reportados de la suite de 904 preguntas (150 de reparación de software, 150 de código) lo sitúan como candidato para tareas de SWE con validación humana o en CI, activando el sidecar de bucle para tokens difíciles.
- Agentes multi-paso con uso de herramientas: las 133 preguntas de uso de herramientas de la suite interna y la coincidencia top-1 del 95,09% tras cuantización son indicadores de viabilidad para integraciones con function calling.
- Análisis documental de contexto largo: la ventana de 1.048.576 tokens permite cargar documentos extensos completos en una sola pasada, aunque está limitada al inglés.
- Tutoría o resolución de problemas matemáticos y científicos: las categorías de la suite (171 de matemáticas, 150 de ciencia) respaldan un uso educativo o de asistencia a investigación en inglés.
- Evaluación de cuantización y benchmark interno: el artefacto es útil para equipos que quieran reproducir las métricas de fidelidad FITQ2 (KLD 0,01837, delta de perplejidad +0,91%) frente al modelo BF16.
- Investigación en mecanismos de bucle y salida temprana: el sidecar de capas 24-27 es un ejemplo práctico de refinamiento Iterativo con puerta aprendida, útil para experimentos de eficiencia en inferencia.

## Benchmarks y rendimiento

| Configuracion | Suite interna de 904 preguntas | Uso de tokens vs stock | GPQA Diamond (sin limite) |
|---|---|---|---|
| Refinado L48-51 + bucle (capas 24-27, 2-4 pasadas adaptativas, media 3,24) | 903/904 (99,9%): matemáticas 171/171, ciencia 150/150, código 150/150, SWE 150/150, agéntico 133/133 | -27.914 tokens (653.316 -> 625.402) | No disponible en esta tabla (medido en post-bake) |
| Bucle sobre stock puro (capas 24-27, 2-4 pasadas adaptativas) | 902/904 (99,8%) | -20.414 tokens | 175/191 (91,62%) frente a stock puro 174/191 (91,10%) |

Fidelidad de cuantización FITQ2 v2 4,01 bpw frente a BF16 (16 prompts de tool use, 5.074 tokens):

| Metrica | Valor |
|---|---|
| KLD media vs BF16 | 0,01837 (-48,6% frente a la release anterior de 3,03 bpw) |
| Coincidencia top-1 | 95,09% |
| Delta de perplejidad | +0,91% |
| Deriva de logits | 0,0165 |

Los datos de benchmark corresponden a una suite interna propia de 904 preguntas (171 matemáticas, 150 razonamiento, 150 ciencia, 150 código, 150 reparación de software y 133 uso de herramientas; temperatura 1,0, top_p 0,95, top_k 64) y a GPQA Diamond sin límite de tokens; no se comparan con modelos públicos de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF pesa 13,01 GiB (4,01 bpw) más 0,1 GiB del sidecar de bucle opcional; con caché KV en TurboQuant 4 bits (`--kv-quant tq4`) el consumo debe añadir la memoria de la ventana activa, cuyo tamaño depende del prompt y que no se detalla en la información disponible.
- GPU compatibles según el autor: AMD, NVIDIA, Intel y Apple Silicon mediante el servidor nativo `annul_muse_serve` en C++20.
- Cabida en GPU consumer: no se especifican modelos concretos; por el peso de 13,01 GiB, encaja teóricamente en GPU con 16 GB o más (por ejemplo RTX 4090 de 24 GB), pero no se confirma en la documentación disponible.
- Opciones de despliegue: únicamente Annul (`annul_muse_serve`). Las builds estándar de `llama.cpp` no leen las tensiones FITQ2 ni los sidecars de bucle. No se mencionan vLLM, TGI, Ollama ni otras.
- Latencia y throughput: no disponibles; no hay cifras publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF | 27,85 B (Lenguaje) / 14.345.755.008 según metadatos Hub | 1.048.576 | Apache-2.0 | Annul (no compatible con llama.cpp estándar) | 623/627 tensores idénticos al stock; sidecar opcional de bucle |
| Muse-Glimmer-1.5-30B-FITQ2-GGUF (stock del autor) | Mismo modelo base | 1.048.576 | Apache-2.0 | Annul | Referencia sin el refinamiento L48-51 ni el sidecar |
| meta-models/Muse-Glimmer-1.5-30B | 27,85 B + ~1,8 B de encoder de visión | 1.048.576 (según documentación del finetune) | No disponible en la información proporcionada | No disponible | Modelo base completo, multimodal |

No se dispone de datos de otros modelos comparables de categoría (mismo tamaño y tarea) en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo está etiquetado como monolingüe (`en`), por lo que no es adecuado para producción en castellano u otros idiomas sin validación adicional.
- Solo texto: el encoder de visión/percepción de ~1,8 B del modelo base se excluye en esta cuantización, de modo que no soporta entradas ni salidas multimodales.
- Compatibilidad restringida: requiere el servidor propietario Annul; no funciona en `llama.cpp` estándar ni en stacks habituales como vLLM, TGI u Ollama.
- Cuantización agresiva: aunque la fidelidad reportada es buena (KLD 0,01837, top-1 95,09%, perplejidad +0,91%), los datos provienen de una suite interna del autor y no de benchmarks independientes.
- Riesgo de alucinación: no se aporta información sobre tasas de alucinación; como todo modelo de 27 B de texto, es esperable en tareas abiertas.
- Sesgos: no se documentan sesgos conocidos en la model card; al ser una derivación del stock con ajustes mínimos, hereda los del modelo base.
- Licencia: Apache-2.0 permite uso comercial, pero el ecosistema de inferencia asociado (Annul, `kith-incubator`) no se detalla con términos propios en la información disponible.
- Validación limitada del refinamiento: solo se actualizan cuatro matrices por capa de salida de atención (109 M parámetros sobre 27,85 B); los efectos fuera de la suite evaluada no están caracterizados.
- Datos incompletos: faltan métricas de latencia, throughput, consumo real de VRAM por configuración y resultados independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF stock de referencia: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-FITQ2-GGUF
- Repositorio de cuantización y entrenamiento (Rust): https://github.com/Kith-Precision-Services/kith-incubator
- Runtime de inferencia (C++20): https://github.com/Kith-Precision-Services/annul
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
