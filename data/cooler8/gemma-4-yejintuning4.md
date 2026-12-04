# cooler8/Gemma-4-yejintuning4

## Resumen

Gemma-4-yejintuning4 (identificador interno `v4C_soup_5050`) es un modelo de lenguaje y vision de 29.901.352.796 parametros (29,9014B), derivado de `VIDraft/JGOS-31B-VID` y de `google/gemma-4-31B-it`, y ajustado mediante el pipeline propietario "Yejin Post-Training v4". El autor del ajuste es el usuario de Hugging Face `cooler8`. El modelo esta especializado en razonamiento, linguistica y seguimiento verificable de instrucciones en coreano, con soporte secundario de ingles.

El modelo parte de una arquitectura transformer de tipo Gemma 4 con 60 capas de lenguaje y 60 bloques de atencion, y aplica una reduccion controlada del ancho intermedio GeGLU (de 21.504 a 20.608) para mantenerse estrictamente por debajo de los 30.000 millones de parametros. El ajuste combina dos ramas de preferencia ancladas (DPO anclado y DPO anclado con normalizacion de longitud) fusionadas mediante un task-vector soup 50:50, seleccionado entre 21 candidatos controlados en tres rondas experimentales.

Es relevante ahora porque se publica bajo licencia Apache-2.0, se distribuye en formato FP8 dinamico mediante `compressed-tensors` (31,39 GB) compatible con vLLM, y porque su model card reporta una verificacion local de 8 ejes (8.209 items) con mejoras medibles en IFEval-Ko, Hard-STEM-500 y Multi-Marker-600 respecto a sus versiones anteriores. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 (60 capas de lenguaje, 60 bloques de atencion, activacion GeGLU) |
| Parametros totales | 29.901.352.796 (29,9014B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso configura `max_model_len=8192`) |
| Tipos de cuantizacion | FP8 dinamico (`FP8_DYNAMIC` via `compressed-tensors`) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; pesos cuantizados con compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de tipo Gemma 4 con 60 capas de lenguaje y 60 bloques de atencion. El pipeline de post-entrenamiento "Yejin Post-Training v4" aplica tres etapas. Primero, una reduccion de rango multi-ridge Cholesky-Wanda en `float64` que adapta el ancho intermedio GeGLU de 21.504 a 20.608 sobre 86.302 tokens coreanos balanceados por licencia, preservando las 60 capas y los 60 bloques de atencion intactos, con un error relativo MLP medio en held-out del 1,2403%. La plantilla de chat (`chat_template.jinja`) establece `enable_thinking=false` por defecto.

Segundo, un aprendizaje de preferencias verificable en una sola etapa y 100% on-policy, entrenado sobre 1.908 pares de preferencia autogenerados, sin mezcla de pesos externos ni SFT off-policy, y con 0 solapamientos de 13-gramas frente a los 1.170.030 13-gramas de 14 benchmarks de evaluacion (KMMLU-Pro, CLIcK, SNU_Ko-MuSR, Com2, KoBALT-700, allganize/IFEval-Ko, KMMLU, HAE-RAE, KoBEST, entre otros). Se combinan dos ramas: DPO anclado (`r=16`, `beta=0.12`, `lam_nll=0.40`, `lr=2.0e-6`) y DPO anclado con normalizacion de longitud (`r=32`, `lam_nll=0.45`, `lr=1.8e-6`), fusionadas con un task-vector soup 50:50. Tercero, una defensa "zero-loss" con cuantizacion FP8 dinamica que, segun el autor, mantiene perdida exacta cero en 4 benchmarks nucleo frente a `cooler8/Gemma-4-yejintuning2`.

## Capacidades

- Generacion de texto y razonamiento en coreano e ingles.
- Razonamiento linguistico y tareas de comprension lectora y conocimiento (KMMLU-Pro, CLIcK, HAE-RAE, KoBEST).
- Razonamiento multi-paso (evaluado en SNU_Ko-MuSR).
- Seguimiento verificable de instrucciones (IFEval-Ko con metrica prompt-strict y mean4).
- Razonamiento STEM de dificultad alta (Hard-STEM-500).
- Capacidad multimodal de entrada imagen-texto segun el `pipeline_tag` (`image-text-to-text`), aunque la model card no detalla el modulo de vision.
- Modo de pensamiento desactivable: la plantilla de chat fija `enable_thinking=false` por defecto.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso orquestado: no documentado en la informacion disponible.
- Capacidades multilingues limitadas a coreano e ingles segun la etiqueta de idiomas.

## Casos de uso

- Evaluacion de razonamiento en coreano: el modelo puede emplearse como referencia para medir conocimiento y comprension lectora en coreano (KMMLU-Pro, CLIcK, HAE-RAE) gracias a su ajuste especifico sobre tokens coreanos y a su ventana de contexto configurable.
- Generacion de respuestas con instrucciones estrictas: su entrenamiento en IFEval-Ko lo hace adecuado para tareas donde el formato de salida debe cumplir restricciones verificables (longitud, estructura, palabras prohibidas).
- Razonamiento STEM en coreano: util para resolver problemas de matematicas y ciencia de dificultad alta (Hard-STEM-500) en entornos educativos o de evaluacion automatizada.
- Asistencia linguistica y correccion: el ajuste sobre linguistica coreana permite tareas de analisis gramatical, normalizacion y deteccion de errores en textos coreanos.
- Despliegue en produccion con vLLM: al distribuirse en FP8 dinamico (31,39 GB) y con ejemplo de uso para vLLM, encaja en pipelines de inferencia de baja latencia en GPU de datacenter.
- Clasificacion y marcado multiple: su rendimiento en Multi-Marker-600 lo hace util para tareas de etiquetado multiple y extraccion estructurada sobre textos coreanos.
- Prototipado multimodal: al declarar `image-text-to-text`, puede usarse en experimentos de descripcion de imagenes o respuesta a preguntas visuales, aunque el autor no documenta el modulo de vision.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (verificacion local de 8 ejes, 8.209 items):

| Benchmark | v2 | v3 | v4 | Delta vs v2 |
|---|---|---|---|---|
| KMMLU-Pro (2.822) | 0,7158 | 0,7105 | 0,7158 | +0,0000 |
| CLIcK (1.995) | 0,9855 | 0,9820 | 0,9855 | +0,0000 |
| Ko-MuSR (750) | 0,7520 | 0,7453 | 0,7520 | +0,0000 |
| Com2-main(ko) (500) | 0,7860 | 0,7900 | 0,7860 | +0,0000 |
| KoBALT-700 strict (700) | 0,6229 | 0,6443 | 0,6214 | -0,0015 |
| IFEval-Ko prompt-strict / mean4 (342) | 0,8129 / 0,8416 | 0,8246 / 0,8546 | 0,8333 / 0,8601 | +0,0204 / +0,0185 |
| Hard-STEM-500 (500) | 0,7820 | 0,7860 | 0,8000 | +0,0180 |
| Multi-Marker-600 (600) | 0,8083 | 0,8133 | 0,8150 | +0,0067 |
| 7-Axis Proxy (kai7_strict) | 0,6760 | 0,6792 | 0,6794 | +0,0034 |

No se han publicado resultados de benchmarks frente a modelos externos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 31,4 GB y los pesos FP8 dinamicos 31,39 GB, por lo que se necesita al menos ~32 GB de VRAM solo para pesos, mas margen para KV cache y activaciones.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada 48 GB para inferencia comoda en FP8.
- Cabe en GPU consumer: no de forma holgada; una RTX 4090 de 24 GB no admite los pesos FP8 completos. Seria necesario cuantizar adicionalmente a 4 bits (no documentado por el autor) o usar offloading de CPU.
- Opciones de despliegue: vLLM (ejemplo oficial con `max_model_len=8192` y `gpu_memory_utilization=0.90`), transformers con `compressed-tensors`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma-4-yejintuning4 | 29,9014B | No disponible (ejemplo a 8192) | Apache-2.0 | Hugging Face (0 descargas) | Ajuste coreano, FP8 dinamico |
| Gemma-4-yejintuning2 | No disponible | No disponible | Apache-2.0 | Hugging Face | Version previa; base de comparacion del autor |
| Gemma-4-yejintuning3 | No disponible | No disponible | Apache-2.0 | Hugging Face | Version previa; mejor en KoBALT-700 strict (0,6443) |
| google/gemma-4-31B-it | 31B (aproximado) | No disponible | Apache-2.0 (segun la model card) | Hugging Face | Modelo base upstream |

No se dispone de datos de benchmarks frente a alternativas externas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar ajustado sobre 86.302 tokens coreanos balanceados por licencia, el sesgo de dominio y registro puede estar acotado pero no se cuantifica.
- Riesgo de alucinacion: no se reportan tasas de alucinacion ni evaluaciones de factualidad; el ajuste con DPO anclado y `lam_nll` busca mitigar el olvido, pero no garantiza veracidad.
- Limitaciones de contexto o idioma: solo se declaran coreano e ingles; el rendimiento en otros idiomas no esta evaluado. La longitud de contexto no esta documentada y el ejemplo oficial usa 8.192 tokens.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor indica que el modelo no esta respaldado por los autores upstream (VIDraft ni Google) y hereda las condiciones de estos.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes, sin validacion externa independiente; los benchmarks son autoevaluados por el autor con conjuntos proxy locales, no con suites oficiales completas.
- El modo de razonamiento esta desactivado por defecto (`enable_thinking=false`); activarlo requiere modificacion de la plantilla de chat.
- La capacidad multimodal (`image-text-to-text`) no esta documentada en detalle, por lo que su uso en vision deberia validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cooler8/Gemma-4-yejintuning4
- Modelo base: https://huggingface.co/VIDraft/JGOS-31B-VID
- Modelo upstream: https://huggingface.co/google/gemma-4-31B-it
- Version previa v2: https://huggingface.co/cooler8/Gemma-4-yejintuning2
- Version previa v3: https://huggingface.co/cooler8/Gemma-4-yejintuning3
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
