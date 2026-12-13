# mradermacher/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-i1-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF del modelo Qwen4-35B-A3B-ja-clean-Uncensored-Heretic, una variante "abliterated" o "uncensored" del supuesto Qwen4-35B-A3B, publicada por el usuario OS-Software y convertida a formato GGUF por mradermacher. El nombre sugiere una arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones de parametros activos, con especial enfasis en el idioma japones ("ja-clean") y con los mecanismos de rechazo eliminados ("uncensored-heretic").

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio presenta inconsistencias graves entre los metadatos de Hugging Face y la model card. Los metadatos declaran 99.759.009 parametros totales en safetensors y un tamano de repo de 0.4 GB, cifras incompatibles con un modelo de 35B en cualquier cuantizacion. La model card, por su parte, solo documenta el proceso de cuantizacion (quants ponderados con imatrix) y no aporta informacion sobre arquitectura, entrenamiento, licencia ni idiomas.

Se trata, por tanto, de un artefacto de cuantizacion derivado, no de un modelo original documentado. Esta ficha describe lo que se puede verificar y marca explicitamente como "no disponible" todo aquello que la informacion proporcionada no permite confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE tipo A3B) |
| Parametros totales | no disponible (metadatos inconsistentes: 99.759.009 en safetensors frente a 35B en el nombre) |
| Parametros activos | no disponible (el nombre sugiere ~3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, small-IQ4_NL |
| Idiomas soportados | no disponible (el sufijo "ja" sugiere japones) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors segun convert_type: hf |

## Arquitectura y entrenamiento

No se dispone de informacion verificable sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens procesados ni las tecnicas de alineacion (RLHF, DPO u otras). El nombre del modelo sugiere una arquitectura transformer con mezcla de expertos, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, pero este dato no aparece confirmado en la model card ni en los metadatos.

La unica informacion tecnica concreta es el proceso de cuantizacion: la model card indica quantize_version 2, output_tensor_quantised 1 y convert_type hf, y lista un conjunto amplio de cuantizaciones K-quant e I-quant generadas con pesos ponderados e importance matrix (imatrix). El modelo base citado es OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic, del que no se aportan detalles adicionales. El sufijo "Heretic" y "Uncensored" indica que se ha aplicado alguna tecnica de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones), aunque no se documenta el metodo concreto en este repositorio.

## Capacidades

- Generacion de texto en formato GGUF, ejecutable en llama.cpp y derivados.
- Presunta capacidad multilingue con enfasis en japones, segun el sufijo "ja" del nombre; no confirmada.
- Presunta capacidad de razonamiento y generacion de codigo heredada del modelo base; no confirmada.
- Comportamiento "uncensored": se espera menor tasa de rechazos ante peticiones que el modelo base rechazaria, aunque el alcance real no esta documentado.
- Soporte de tool calling, agentes y modos de razonamiento extendido: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Despliegue local en entornos con recursos limitados: las cuantizaciones IQ2 e IQ3 permiten ejecutar un modelo nominal de 35B en equipos de gama alta de consumo, aunque la calidad en esas cuantizaciones es reducida.
- Experimentacion con tecnicas de abliteration: util para investigadores que estudian como la eliminacion de direcciones de rechazo afecta al comportamiento del modelo y a sus capacidades generales.
- Procesamiento de texto en japones en pipelines offline: si el enfasis en japones se confirma, podria emplearse en tareas de traduccion o resumen en ese idioma sin conexion a servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de veinte variantes, lo que permite medir el impacto de cada nivel de cuantizacion en perplejidad y calidad de generacion sobre un mismo modelo base.
- Prototipado de asistentes sin filtros editoriales: para casos donde se requiere explorar respuestas sin las capas de rechazo habituales, siempre en entornos controlados y con supervision.
- Investigacion sobre sesgos y seguridad: el modelo puede usarse como objeto de estudio para medir que tipo de contenido problemático genera un modelo sin alineacion de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, dado que los metadatos de parametros son inconsistentes. Para un modelo nominal de 35B, las cuantizaciones Q4_K_M requeririan del orden de 20-22 GB y las Q2_K en torno a 12-14 GB, pero estas cifras son estimaciones basadas en el nombre y no en datos verificados del repositorio.
- GPU recomendadas: no disponible. Para el escenario nominal de 35B, serian necesarias GPU con 24 GB o mas (RTX 3090, RTX 4090, A100, H100) segun la cuantizacion.
- Cabe en GPU de consumo: probablemente en cuantizaciones bajas (IQ2, IQ3, Q2_K) si el modelo es realmente de 35B, pero no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI requeririan los pesos originales en safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Qwen4-35B-A3B-ja-clean-Uncensored-Heretic i1 GGUF) | no disponible (nombre sugiere 35B/A3B) | no disponible | no disponible | GGUF | Hugging Face, 0 descargas |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B totales / ~3B activos | no disponible | no disponible | GGUF | Hugging Face |
| mradermacher/Qwen4-35B-A3B-heretic-uncensored-GGUF | 35B totales / ~3B activos (segun nombre) | no disponible | no disponible | GGUF | Hugging Face, ~20.1K descargas |

## Limitaciones y advertencias

- Inconsistencia grave de metadatos: los 99.759.009 parametros declarados en safetensors y el tamano de 0.4 GB del repositorio no cuadran con un modelo de 35B; el artefacto podria no corresponder al modelo que sugiere el nombre.
- Ausencia total de documentacion sobre entrenamiento, datos, licencia e idiomas: no es posible verificar el origen ni las condiciones de uso.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; en la practica, esto bloquea su adopcion en produccion.
- Riesgo de alucinacion elevado y no caracterizado: al no haber benchmarks ni evaluaciones publicadas, no hay forma de estimar la fiabilidad de las respuestas.
- Modelo "uncensored": la eliminacion de mecanismos de rechazo incrementa el riesgo de generar contenido danino, ilegal o sesgado; requiere filtros externos y supervision humana.
- Cuantizaciones muy agresivas (IQ1, IQ2): degradacion notable de calidad y coherencia, especialmente en tareas de razonamiento y codigo.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad, lo que aumenta la incertidumbre sobre su calidad real.
- Fecha de creacion futura (2026-12-13) en los metadatos: posible error de registro que conviene tener en cuenta al evaluar la trazabilidad del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-i1-GGUF
- Modelo base citado: https://huggingface.co/OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic
- Repositorio relacionado (heretic-uncensored): https://abliteration.org/models/mradermacher/Qwen4-35B-A3B-heretic-uncensored-GGUF
- Repositorio relacionado (Qwen3-30B-A3B-abliterated): https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del autor: https://github.com/mradermacher
- Perfil del autor en aimodels.fyi: https://www.aimodels.fyi/creators/huggingFace/mradermacher
