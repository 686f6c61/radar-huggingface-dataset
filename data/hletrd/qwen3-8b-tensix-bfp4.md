# hletrd/Qwen3-8B-Tensix-BFP4

## Resumen

Qwen3-8B-Tensix-BFP4 es una cuantización del modelo denso Qwen3-8B de Alibaba Qwen, publicada por el usuario hletrd (asociado a Xylolabs) y optimizada específicamente para las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint cuantizado en formato block floating point (BFP) que empaqueta los pesos como tiles nativos de Tensix, de modo que puedan cargarse directamente en hardware Blackhole mediante el runtime tensix-runner. El objetivo es hacer viable la inferencia de un transformer de 8.000 millones de parámetros en aceleradores Tensix con una pérdida de calidad medida y acotada.

La aportación principal es la cuantización mixta: las capas MLP se almacenan en bfloat4_b (4 bits por bloque) mientras que la atención se mantiene en bfloat8_b, y el resto de parámetros permanece en bf16. Esta configuración reduce el tamaño del checkpoint a 7,164 GB empaquetados, con una divergencia KL media de 0,0342 frente al modelo en BF16 sobre 16.240 posiciones de texto en inglés y coreano. Existe además una variante BFP8 de 9,881 GB con KL de 0,00100 para quienes priorizan fidelidad sobre compresión.

El modelo hereda todas las capacidades del Qwen3-8B original: modo thinking y no-thinking conmutables, razonamiento matemático, generación de código, soporte de agentes y más de 100 idiomas. Es relevante ahora porque demuestra que la cuantización de 4 bits por bloque es viable en silicio Tensix con métricas de calidad publicadas y un runtime reproducible, abriendo la puerta a desplegar modelos de 8B en hardware de inferencia de bajo consumo (59,5 W en decodificación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos empaquetados como tiles Tensix (block floating point) |
| Parametros totales | 8B (modelo base Qwen3-8B; recuento no verificado en esta ficha) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del Qwen3-8B base) |
| Tipos de cuantizacion | bfloat4_b en MLP, bfloat8_b en atencion, bf16 en el resto (variante BFP4); bfloat8_b en atencion y MLP, bf16 en el resto (variante BFP8) |
| Idiomas soportados | No disponibles en la model card de la cuantizacion; el Qwen3-8B base soporta mas de 100 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); convertible a bf16 para Transformers |

## Arquitectura y entrenamiento

La cuantizacion parte del Qwen3-8B denso, un transformer decoder-only con atención completa y capas MLP estándar. El proceso de cuantización aplica block floating point con granularidad de bloque: los pesos de las capas MLP se comprimen a bfloat4_b (4 bits más exponente compartido por bloque) y los de atención a bfloat8_b. El resto de tensores (embeddings, normalizaciones, cabezas) se conservan en bf16. Los pesos resultantes se empaquetan como bytes de tile Tensix, un formato nativo que evita la conversión en tiempo de carga en la NPU.

No se ha realizado un entrenamiento nuevo ni un ajuste fino adicional: es una transformación post-entrenamiento del checkpoint original. La model card reporta la fidelidad de la cuantización mediante divergencia KL sobre 16.240 posiciones (WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat): 0,0342 para BFP4 y 0,00100 para BFP8. Además, se verifica que en dispositivo 32 tokens greedy coinciden con transformers sobre los mismos pesos y que las capas 0, 18 y 35 alcanzan un PCC de al menos 0,99998, lo que respalda que la tabla de precisión se mantiene en hardware Blackhole real. El Qwen3-8B base fue entrenado con datos multilingües a gran escala e incluye alineamiento por preferencias humanas, según la model card upstream citada.

## Capacidades

- Generación de texto y diálogo multi-turno con alineamiento a preferencias humanas.
- Razonamiento complejo en modo thinking y respuestas eficientes en modo no-thinking, conmutables dentro del mismo modelo.
- Razonamiento matemático y resolución de problemas de lógica y sentido común.
- Generación de código y tareas de programación.
- Capacidades de agente: integración con herramientas externas y razonamiento multi-paso, tanto en modo thinking como no-thinking.
- Soporte multilingüe amplio (más de 100 idiomas y dialectos según el modelo base).
- Escritura creativa, role-playing e instrucciones complejas.
- Inferencia en NPU Tensix (Blackhole) con runtime tensix-runner; conversión a bf16 para uso en Transformers.

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole: cargar el checkpoint `bfp4-packed/` con tensix-runner para servir un modelo de 8B en una NPU con consumo de decodificación de 59,5 W, útil en entornos con restricciones energéticas.
- Servicio de chat de bajo consumo: usar la variante BFP4 para atención al cliente o asistentes conversacionales donde el throughput de 30,9 tok/s en decodificación (batch 1) es suficiente y el coste por vatio es prioritario.
- Razonamiento por lotes en el borde: ejecutar tareas de matemáticas o lógica en modo thinking sobre hardware Tensix local, sin depender de GPUs en la nube.
- Generación de código asistida en pipelines internos: aprovechar las capacidades de código del Qwen3-8B base, con la cuantización BFP8 cuando se requiera mayor fidelidad (KL de 0,00100) para reducir errores sintácticos.
- Evaluación comparativa de cuantizaciones: emplear las dos variantes (BFP4 y BFP8) para medir el impacto de la compresión en tareas concretas antes de fijar una configuración de producción.
- Prototipado de agentes con herramientas: el modelo base soporta tool calling; en Tensix se puede integrar en flujos multi-paso con prompts largos (prefill de 4.727 tok/s para 512 tokens) para tareas de recuperación y planificación.
- Investigación en eficiencia de inferencia: usar el checkpoint como referencia reproducible de cuantización BFP sobre silicio Tensix, comparando KL y PCC con otras técnicas.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), variante BFP4, un chip p300c, batch 1, decodificación trazada, relojes de fábrica, media de 3 ejecuciones:

| Metrica | Valor |
|---|---|
| Prefill pp512 (tok/s) | 4.727 |
| Primer token con prompt de 512 tokens (ms) | 108,3 |
| Decodificacion tg128 (tok/s) | 30,9 |
| Decodificacion a profundidad 4096 (tok/s) | 28,7 |
| Potencia en decodificacion (W) | 59,5 |

Calidad de cuantizacion (KL media frente a BF16 sobre 16.240 posiciones):

| Variante | Tamano empaquetado (GB) | KL media |
|---|---|---|
| BFP4 | 7,164 | 0,0342 |
| BFP8 | 9,881 | 0,00100 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, concretamente un chip Blackhole de una placa p300c (TT-QuietBox 2). No está pensado para GPU convencional sin conversión previa.
- VRAM estimada: no aplica en el formato empaquetado; requiere memoria del dispositivo Tensix. El checkpoint BFP4 ocupa 7,164 GB y el BFP8 9,881 GB en disco.
- GPU recomendadas: no disponibles para el formato empaquetado; tras desempaquetar a bf16 se puede usar con Transformers en GPUs de 24 GB o más (estimación no confirmada en la informacion proporcionada).
- Cabe en GPU de consumo: solo tras desempaquetar a bf16 y cuantizar de nuevo; el formato nativo no.
- Opciones de despliegue: tensix-runner (versión e4361257 o posterior) para Tensix; desempaquetado a bf16 con `tensix_bfp.packed` de tensix-bfp-gptq para Transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token en 108,3 ms con prompt de 512 tokens; 30,9 tok/s en decodificación y 28,7 tok/s a profundidad 4096; 4.727 tok/s en prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Tensix-BFP4 (este) | 8B | No disponible | KL 0,0342 (BFP4) | Apache 2.0 | Tensix / bf16 tras desempaquetar |
| Qwen3-8B-Tensix-BFP8 | 8B | No disponible | KL 0,00100 (BFP8) | Apache 2.0 | Tensix / bf16 tras desempaquetar |
| Qwen/Qwen3-8B (base) | 8B | No disponible en esta ficha | Referencia BF16 | Apache 2.0 | Transformers, GPU |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo con otras cuantizaciones (GPTQ, AWQ, GGUF) en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda los sesgos y limitaciones del Qwen3-8B base, no evaluados en esta ficha.
- La variante BFP4 introduce una divergencia KL de 0,0342, superior a la de BFP8; puede degradar tareas sensibles a precisión numérica como matemáticas o código.
- El formato empaquetado solo es utilizable con tensix-runner en hardware Tensix; requiere desempaquetar a bf16 para otros entornos, lo que elimina la ventaja de compresión.
- Los pesos empaquetados presentan una diferencia menor: el cero negativo (-0.0) se carga como cero positivo (+0.0).
- La model card no documenta la longitud de contexto efectiva de esta cuantización ni los idiomas soportados específicamente.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene revisar el archivo NOTICE por los cambios respecto al modelo original.
- Requiere tensix-runner e4361257 o posterior; versiones anteriores no cargan los tiles empaquetados.
- El rendimiento medido corresponde a un solo chip Blackhole con batch 1; no hay datos de escalado multi-chip ni de concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- README upstream del Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (BENCHMARKS.md): https://huggingface.co/hletrd/Qwen3-8B-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper de block floating point (arXiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper de Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
