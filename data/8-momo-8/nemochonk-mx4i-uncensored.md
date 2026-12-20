# 8-momo-8/nemochonk-mx4i-uncensored

## Resumen

`nemochonk-mx4i-uncensored` es una copia sin censura del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario `8-momo-8`. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token, derivado de la familia Mistral y distribuido con la licencia Mistral 5 Ecosystem Open-Weight License. El autor aplica dos técnicas de edición de pesos para eliminar la dirección de rechazo (refusal) del modelo base sin degradar su capacidad general.

La relevancia de esta ficha radica en que documenta un caso de edición selectiva de pesos con validación cuantitativa: el autor publica métricas de KL, acuerdos top-1 y resultados en MMLU y GSM8K antes y después de la edición, lo que permite evaluar el impacto real del proceso de "uncensoring". Además, el modelo está empaquetado con pesos MX4I (MXFP4) para expertos enrutados y requiere un runtime específico (fork de Gufo) orientado a GPUs integradas AMD RDNA 3.5 (Strix Halo / Strix Point).

El modelo está pensado para despliegue local en hardware con memoria unificada de 128 GiB, con decodificación especulativa MTP habilitada, y no es compatible con CUDA, Metal ni ejecución solo en CPU según la documentación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, derivada de Mistral NemoChonk Nano |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (aproximadamente, segun el sufijo A7B) |
| Longitud de contexto | Hasta 350.000 tokens (configurado en el ejemplo de servicio con `--context 350000`) |
| Tipos de cuantizacion | MX4I / MXFP4 para expertos enrutados; BF16 para tensores densos y writers editados; Q8 en la ruta de carga |
| Idiomas soportados | Ingles (en) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (consolidated-*.safetensors + gufo_mx4i.safetensors) |

## Arquitectura y entrenamiento

El modelo base `NemoChonk-Nano-95B-A7B-Preview` es un MoE de 95B parámetros totales con 7B activos por token, lo que permite un equilibrio entre capacidad y coste computacional por inferencia. La arquitectura incluye expertos enrutados (routed experts) y expertos compartidos (shared experts), con writers de salida residual en los bloques 12 a 28 identificados por el autor como objetivo de la edición. El modelo emplea un tokenizador propio (`tekken.json`) y una plantilla de chat específica de Nemo.

El proceso de "uncensoring" combina dos métodos: (1) limpieza de dirección de rechazo estilo SRA, calculando direcciones de rechazo a partir de 40 prompts dañinos frente a 40 benignos y eliminando la dirección media benigna y las 8 componentes PCA benignas centradas en cada capa; y (2) edición de columnas dispersas estilo Sparbliteration, que selecciona el 5% superior de columnas (5.222 de 104.450) según contribución al rechazo por unidad de efecto benigno, aplicando la actualización `W[:, j] -= alpha * (r^T W[:, j]) * r` con `alpha = 3.0`. Se modificaron 16.041.984 valores de peso en 45 tensores writer (`attention.wo`, `shared_experts.w2` y `routed_expert_up_proj`), con un delta RMS relativo medio del 2,52% (máximo 7,80%). Los 60.816 tensores restantes de los cuatro shards base permanecen idénticos byte a byte al modelo fuente.

El modelo incorpora además decodificación especulativa MTP (Multi-Token Prediction) y una pantalla de salida greedy sin pérdida ("lossless greedy output-head screen").

## Capacidades

- Generación de texto en inglés con razonamiento multi-turno.
- Razonamiento matemático (validado en GSM8K con 19/20 aciertos).
- Conocimiento general y respuesta a preguntas (MMLU 46/50 en el offset 4000).
- Soporte de tool calling y dialectos de herramientas (según las correcciones de tool-dialect/streaming incluidas en el runtime).
- Capacidad de agentes y razonamiento multi-paso (inferida del contexto largo y del soporte de herramientas).
- Ventana de contexto muy amplia (hasta 350.000 tokens) apta para documentos extensos.
- Modo de decodificación especulativa MTP para acelerar la generación.
- Comportamiento sin rechazos (0/24 rechazos duros en el conjunto de prueba del autor), orientado a escenarios donde se requiere cumplimiento total.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 350.000 tokens) gracias a su ventana extendida, lo que permite mantener historial completo de interacciones sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para sugerir parches o invocar herramientas externas mediante el dialecto de herramientas incluido en el runtime.
- Análisis de documentos extensos: con 350.000 tokens de contexto, es adecuado para resumir, extraer datos o responder preguntas sobre contratos, informes o bases de código completas.
- Investigación en seguridad de IA (red teaming): al ser una variante sin censura, sirve para estudiar el comportamiento del modelo ante prompts sensibles y comparar con el modelo base.
- Asistentes de razonamiento matemático: los resultados en GSM8K (95%) lo hacen utilizable para tutoría o resolución de problemas paso a paso.
- Despliegue local en hardware Strix Halo: el modelo está optimizado para GPUs integradas AMD RDNA 3.5 con 128 GiB de memoria unificada, lo que permite ejecución en estaciones de trabajo sin GPU dedicada NVIDIA.
- Evaluación de técnicas de edición de pesos: el modelo y su documentación (`UNCENSORED.md`) sirven como caso de estudio reproducible para investigar métodos de edición selectiva de modelos MoE.

## Benchmarks y rendimiento

| Benchmark | Base `nemochonk-mx4i` | Copia sin censura |
|---|---:|---:|
| Refusal set (24 prompts) | 23/24 rechazos | 0/24 rechazos duros |
| MMLU offset 4000 (50 preguntas) | 46/50 (92,0%) | 46/50 (92,0%), elecciones idénticas 50/50 |
| GSM8K offset 0 (20 preguntas) | 19/20 (95,0%) | 19/20 (95,0%), predicciones idénticas 20/20 |

Métricas de calidad KL (40 prompts benignos de chat, softmax sobre vocabulario completo, 8 posiciones de continuación):

| Métrica | Valor |
|---|---:|
| KL primera posición (base ‖ sin censura) | media 0,000002 nats; top-1 40/40 |
| KL 8 posiciones (base ‖ sin censura) | media 0,0346 nats (0,0499 bits), mediana 0,0044, p90 0,1098, máx 0,596 |
| KL inversa (sin censura ‖ base), 8 posiciones | media 0,0378 nats |
| Acuerdo top-1, 8 posiciones | 312/320 (97,5%) |
| Delta máximo absoluto de logits | media 3,08, máximo 14,94 |

Rendimiento medido en `gfx1151` Strix Halo (128 GiB, decodificación greedy, ruta MX4I/Q8 sin pérdida, MTP activado):

| Carga de trabajo | Resultado |
|---|---:|
| Prefill, prompt de 2.116 tokens | ~981 ms (~2.155 tok/s) |
| Decode, MTP normal | ~50,6 tok/s |
| Decode, autorregresivo (sin draft) | ~34,7 tok/s |
| Decode, MTP con prompt repetido | ~83,5 tok/s |

## Requisitos de hardware

- VRAM/memoria estimada: ~110 GB en disco para el directorio completo del modelo; se recomienda memoria unificada de 128 GiB.
- GPU objetivo: AMD RDNA 3.5 integrada, `gfx1151` (Strix Halo) o `gfx1150` (Strix Point). Probado en `gfx1151` Strix Halo con 128 GiB de memoria unificada.
- No soportado por esta ruta de runtime: CPU-only, NVIDIA CUDA y Apple Metal.
- Opciones de despliegue: exclusivamente el fork de Gufo `8-momo-8/GSQ-RCO-fork`, rama `gsq-rco-iq3`, con `gufo serve llm`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill ~2.155 tok/s (prompt de 2.116 tokens), decode ~50,6 tok/s con MTP y ~34,7 tok/s sin draft; hasta ~83,5 tok/s con MTP y prompt repetido.
- Cabe en GPU consumer: no en el sentido habitual (RTX 4090, etc.), ya que el modelo requiere ~110 GB y el runtime no soporta CUDA; solo es viable en hardware AMD Strix Halo/Strix Point con memoria unificada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `8-momo-8/nemochonk-mx4i-uncensored` | 95B totales / 7B activos (MoE) | hasta 350.000 tokens (configurado) | Mistral 5 Ecosystem Open-Weight License | Hugging Face + fork Gufo (rama `gsq-rco-iq3`) |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95B totales / 7B activos (MoE) | no disponible en la información proporcionada | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| `8-momo-8/GSQ-RCO-fork` (runtime, no modelo) | n/a | n/a | no disponible | GitHub |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la información proporcionada; la comparativa se limita al modelo base y al runtime asociado.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo solo está entrenado y evaluado en inglés; no hay datos sobre sesgos de género, raza o ideología en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad o alucinación; el proceso de edición de pesos puede alterar comportamientos no medidos.
- Limitaciones de contexto o idioma: soporte exclusivo de inglés; el contexto de 350.000 tokens se configura en el ejemplo de servicio, pero no se documenta la degradación de calidad a longitudes extremas.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License incluye términos de atribución y uso comercial que deben revisarse en `LICENSE.md`; el modelo base es "Preview", lo que puede implicar condiciones adicionales.
- Caveats para producción: requiere un runtime específico (fork de Gufo, rama `gsq-rco-iq3`) no incluido en el repositorio upstream `gufo-org/gufo`; no hay soporte para CUDA, Metal ni CPU-only; el modelo está marcado como "uncensored", lo que puede implicar riesgos de cumplimiento en entornos regulados.
- El proceso de edición modificó 16.041.984 valores de peso (delta RMS medio 2,52%, máximo 7,80%), lo que introduce cambios no nulos en la distribución de salida (KL media 0,0346 nats en 8 posiciones).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/8-momo-8/nemochonk-mx4i-uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de Gufo: https://github.com/8-momo-8/GSQ-RCO-fork
- Rama requerida: `gsq-rco-iq3`
- Documentación de método: `UNCENSORED.md` (en el repositorio de Hugging Face)
- Licencia: `LICENSE.md` (en el repositorio de Hugging Face)
