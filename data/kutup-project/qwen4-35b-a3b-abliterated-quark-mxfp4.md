# kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4

## Resumen

`kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4` es una cuantizacion en formato MXFP4 (OCP Microscaling Formats) del modelo Qwen4-35B-A3B en su variante "abliterated", es decir, con las capas de rechazo (refusal) suprimidas mediante tecnicas de abliteration. El modelo base es `Qwen/Qwen4-35B-A3B`, un modelo de arquitectura MoE (Mixture of Experts) de la familia Qwen4, y la variante abliterated procede de `orcarouter/Qwen4-35B-A3B-abliterated`.

La cuantizacion se ha realizado con AMD Quark, la herramienta de cuantizacion de AMD, empleando el formato MXFP4 del consorcio OCP (Open Compute Project). El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base es multimodal (acepta imagen y texto como entrada). El repositorio ocupa 66,2 GB y los metadatos del Hub reportan 40.654.219.923 parametros totales.

Es relevante ahora porque combina tres tendencias: modelos MoE eficientes en inferencia, cuantizacion microscaling (MXFP4) orientada a aceleradores modernos (incluidas GPUs AMD y NVIDIA con soporte FP4), y la eliminacion de filtros de seguridad via abliteration, algo que interesa a quienes investigan robustez, jailbreaks o necesitan modelos sin rechazos para tareas de red teaming. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) multimodal image-text-to-text |
| Parametros totales | 40.654.219.923 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (OCP Microscaling, via AMD Quark) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados MXFP4) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` emplea una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con soporte multimodal de entrada imagen-texto. El sufijo "A3B" sugiere aproximadamente 3.000 millones de parametros activos por token, aunque este dato no aparece de forma explicita en la informacion proporcionada y debe considerarse una inferencia a partir de la nomenclatura, no un dato confirmado. Los parametros totales reportados por el Hub son 40.654.219.923.

Sobre el modelo base se aplico un proceso de abliteration (supresion de direcciones de rechazo en el espacio de activaciones) que dio lugar a `orcarouter/Qwen4-35B-A3B-abliterated`. Posteriormente, `kutup-project` cuantizo esa variante con AMD Quark al formato MXFP4. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla de la propia cuantizacion microscaling.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, segun el pipeline `image-text-to-text`).
- Capacidad de procesamiento de imagenes combinada con texto, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y generacion de codigo: capacidades esperables en la familia Qwen4, aunque no se documentan de forma explicita en la informacion disponible.
- Comportamiento "uncensored": la variante abliterated elimina los mecanismos de rechazo, lo que permite respuestas sin filtros de seguridad en dominios sensibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no estan listados en la ficha del Hub).
- Modo thinking: no disponible.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo abliterated permite generar respuestas sin filtros para probar la robustez de sistemas de moderacion y estudiar jailbreaks en entornos controlados de investigacion.
- Investigacion sobre alineacion y refusal: util para analizar como la abliteration afecta al comportamiento del modelo y comparar con la version original de Qwen4-35B-A3B.
- Inferencia multimodal en hardware con soporte FP4: la cuantizacion MXFP4 reduce el ancho de banda de memoria y permite desplegar el modelo en aceleradores modernos (AMD MI300/MI325, NVIDIA Blackwell) con mayor throughput.
- Prototipado de asistentes visuales sin restricciones editoriales: para aplicaciones internas donde se requiere procesar imagenes y texto sin rechazos por contenido sensible (por ejemplo, analisis de contenido medico o forense).
- Evaluacion de cuantizacion: sirve como referencia para medir la perdida de calidad de MXFP4 frente al modelo en BF16/FP16 en tareas de generacion y vision.
- Despliegue en entornos con VRAM limitada: al ocupar 66,2 GB en el repo, el modelo cuantizado puede caber en configuraciones de 1-2 GPUs de gama alta, algo inviable en precision completa para 40.000 millones de parametros.
- Generacion de codigo y textos tecnicos en pipelines internos donde no se desea filtrado de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 66,2 GB en MXFP4, por lo que se necesita al menos ~70 GB de VRAM para cargar los pesos completos, mas overhead de KV cache y activaciones.
- GPU recomendadas: aceleradores con soporte nativo FP4/MXFP4 como AMD Instinct MI300X/MI325X o NVIDIA Blackwell (B200/GB200). En GPUs sin soporte FP4 nativo, la cuantizacion puede requerir de-cuantizacion a FP16/BF16, aumentando los requisitos a ~80-90 GB.
- Cabe en consumer GPU: no en una sola GPU consumer. Seria necesario repartir entre varias RTX 4090 (24 GB cada una) o usar offloading a CPU, con penalizacion severa de latencia.
- Opciones de despliegue: transformers (libreria declarada), potencialmente vLLM o TGI si soportan el formato MXFP4 y la arquitectura qwen4_moe; llama.cpp/Ollama no soportan MXFP4 de forma nativa en el momento de redactar esta ficha.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4 | 40,65 B (MoE, activos no disponibles) | no disponible | Apache 2.0 | Gated en HF |
| Qwen/Qwen4-35B-A3B (base) | ~35 B (MoE) | no disponible | Apache 2.0 | Publico en HF |
| orcarouter/Qwen4-35B-A3B-abliterated | ~35 B (MoE) | no disponible | no disponible | Publico en HF |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada. Frente al modelo base, la version cuantizada reduce el tamano en disco y memoria a costa de una posible perdida de precision; frente a la variante abliterated sin cuantizar, reduce el footprint pero mantiene la supresion de rechazos.

## Limitaciones y advertencias

- La abliteration elimina los filtros de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o ilegal. No es apta para produccion orientada al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas para esta cuantizacion; la cuantizacion MXFP4 puede introducir degradacion adicional en tareas de razonamiento y generacion larga.
- La cuantizacion MXFP4 es agresiva (4 bits) y puede degradar la calidad respecto al modelo en BF16, especialmente en tareas sensibles a precision como matematicas o codigo.
- Longitud de contexto e idiomas soportados no estan documentados en la ficha del Hub; no se puede asumir el contexto del modelo base sin verificacion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado y su redistribucion.
- Licencia Apache 2.0 permite uso comercial, pero la variante abliterated puede incumplir politicas de uso responsable del modelo base; revisar los terminos de Qwen antes de desplegar.
- El soporte de MXFP4 en herramientas de inferencia es limitado; puede requerir versiones especificas de transformers o kernels personalizados.
- El pipeline `image-text-to-text` implica que el modelo espera entradas multimodales; el uso solo de texto puede no estar optimizado.

## Enlaces

- Hugging Face: https://huggingface.co/kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- AMD Quark (herramienta de cuantizacion): no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
