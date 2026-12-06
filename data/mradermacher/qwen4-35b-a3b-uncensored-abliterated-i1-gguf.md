# mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-i1-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B-Uncensored-Abliterated, publicada por el usuario mradermacher. Se trata de una version "abliterated" (es decir, con las capas de rechazo eliminadas mediante tecnicas de edicion de pesos) del modelo base Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del nombre del modelo. El repositorio contiene unicamente pesos cuantizados en multiples niveles de precision, generados con el metodo imatrix (importance matrix) para preservar la calidad en cuantizaciones agresivas.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio no incluye model card descriptiva, no declara licencia, idiomas ni pipeline, y no cuenta con descargas ni likes en el momento de la consulta. El dato de parametros totales reportado en safetensors (56.376.690.560) no coincide con los 35.000 millones que sugiere el nombre, lo que indica una discrepancia que el usuario debe verificar antes de usar el modelo en produccion. La fecha de creacion (diciembre de 2026) y la ausencia de documentacion sugieren un artefacto experimental o de reciente publicacion.

El modelo esta pensado para inferencia local o en servidores con llama.cpp y derivados (Ollama, LM Studio, etc.), gracias a la disponibilidad de cuantizaciones desde IQ1_S hasta Q6_K. No obstante, al tratarse de una variante "uncensored" y "abliterated", su uso conlleva riesgos adicionales de contenido no filtrado y de degradacion de capacidades tras la edicion de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun nomenclatura del nombre; detalles no disponibles |
| Parametros totales | 56.376.690.560 (reportado en safetensors); el nombre indica 35B, discrepancia no resuelta |
| Parametros activos | 3B (segun sufijo A3B del nombre); no confirmado en documentacion |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix); repo de 89,3 GB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El nombre del modelo indica una arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos, pero esta informacion no esta respaldada por documentacion en el repositorio. La variante "abliterated" implica que se han aplicado tecnicas de edicion de pesos (tipicamente abliteration, que proyecta fuera las direcciones de activacion asociadas al rechazo) para eliminar los comportamientos de negativa del modelo base; el proceso concreto no esta documentado.

La cuantizacion se ha realizado con el metodo imatrix (importance matrix), que calcula una matriz de importancia a partir de un corpus de calibracion para ponderar la cuantizacion de cada tensor y reducir la perdida de calidad en niveles bajos de bits. El autor no especifica el corpus de calibracion ni la herramienta exacta empleada, aunque el formato de los comentarios del README es compatible con llama.cpp.

## Capacidades

- Generacion de texto conversacional (tag "conversational" en el repositorio).
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que sugiere uso en servidores de inferencia compatibles con la API de OpenAI.
- Razonamiento y codigo: no confirmado por documentacion; se infiere del modelo base, pero no hay evidencia en el repositorio.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Al ser una variante "uncensored" y "abliterated", se espera que no aplique filtros de rechazo, pero esto no esta verificado ni documentado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration en las respuestas y comparar con el modelo base, siempre en entornos controlados y con supervision humana.
- Experimentacion local con cuantizaciones: las 24 variantes de cuantizacion permiten probar el equilibrio entre calidad y VRAM en hardware de consumo, desde IQ1_S hasta Q6_K.
- Pruebas de robustez de pipelines de moderacion: al carecer de filtros de rechazo, sirve para evaluar si los sistemas de moderacion externos detectan contenido inapropiado.
- Desarrollo de prototipos conversacionales sin restricciones de contenido: en entornos de investigacion donde se necesita generar respuestas sin negativas, con revision posterior.
- Evaluacion de degradacion por cuantizacion: comparar las salidas de las distintas cuantizaciones imatrix frente al modelo original para medir la perdida de calidad.
- Benchmarking de infraestructura de inferencia: al ser un MoE con 3B activos, permite medir throughput y latencia en llama.cpp y servidores compatibles con endpoints en distintas GPUs.
- Fine-tuning o destilacion sobre respuestas sin censura: como generador de datos sinteticos para experimentos de investigacion, con las cautelas eticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Para un modelo de ~35B totales, Q4_K_M ronda los 20-22 GB, Q6_K los 28-30 GB, y las variantes IQ2/IQ1 pueden bajar de 12-15 GB; no hay mediciones oficiales en el repositorio.
- GPU recomendadas: para cuantizaciones altas (Q5_K_M, Q6_K), GPU de 24-48 GB (RTX 4090, A6000, A100 40GB); para cuantizaciones bajas (IQ2, IQ3), GPU de 12-16 GB (RTX 3060 12GB, RTX 4070 Ti).
- Cabe en GPU de consumo: si, en cuantizaciones IQ2/IQ3/Q4 en GPUs de 12-24 GB, con posible offload a CPU/RAM si se excede la VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con endpoints (vLLM no soporta GGUF de forma nativa; TGI tampoco).
- Latencia y throughput estimados: no disponibles; al ser MoE con 3B activos, se espera un throughput superior al de un denso de 35B, pero no hay datos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Abliterated (este, GGUF) | 35B totales / 3B activos (segun nombre); 56,4B en safetensors | no disponible | no disponible | GGUF | Variante abliterated, sin documentacion |
| Qwen4-35B-A3B (base, si existe) | 35B / 3B activos | no disponible | no disponible | safetensors | Modelo base del que deriva; no verificado en esta busqueda |
| Modelos MoE abliterated similares | variable | variable | variable | GGUF | No se dispone de comparativas publicadas |

No se dispone de datos de rendimiento ni de modelos comparables verificados en la informacion proporcionada.

## Limitaciones y advertencias

- La discrepancia entre el nombre (35B) y los parametros reportados en safetensors (56,4B) debe resolverse antes de cualquier uso en produccion; puede tratarse de un error de etiquetado o de un modelo distinto.
- Ausencia total de model card, licencia e idiomas declarados: no se puede garantizar el uso comercial ni la procedencia de los datos de entrenamiento.
- La abliteration puede degradar capacidades de razonamiento, coherencia y seguridad; no hay evaluaciones que cuantifiquen esta perdida.
- Riesgo elevado de generar contenido inapropiado, ofensivo o danino al haber eliminado los filtros de rechazo; se requiere moderacion externa en cualquier despliegue publico.
- Riesgo de alucinacion no evaluado; sin benchmarks no se puede estimar la fiabilidad factual.
- Las cuantizaciones IQ1/IQ2 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso serio.
- Sin descargas ni likes, el repositorio no tiene validacion comunitaria; tratar como artefacto experimental.
- La fecha de creacion (2026) y la falta de pipeline dificultan verificar la autenticidad del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-i1-GGUF
- Modelo de origen citado en el README: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
