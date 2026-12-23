# dsq163/SC117-Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

SC117-Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF de la variante "abliterated" (sin censura) del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura del propio identificador. El modelo base es `unsloth/Qwen4-35B-A3B-GGUF`, y esta ficha corresponde a una redistribucion publicada por el usuario `dsq163` bajo el esquema de cuantizacion "UD" (dynamic, de Unsloth).

La relevancia de esta publicacion radica en que combina tres elementos: una arquitectura MoE de contexto largo orientada a razonamiento, una modificacion de tipo abliteration que elimina los mecanismos de rechazo del modelo original, y un empaquetado en multiples niveles de cuantizacion GGUF (el autor menciona "all 9 tiers") para ejecucion local con llama.cpp. El pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal imagen-texto, aunque la informacion disponible no detalla la arquitectura del componente de vision.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, publicado el 23 de diciembre de 2026. Su publico objetivo son investigadores de red-teaming, evaluacion de seguridad y desarrolladores que necesitan un modelo local sin filtros de contenido para analisis de robustez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; arquitectura exacta del bloque no disponible |
| Parametros totales | 35.000 millones (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | Aproximadamente 3.000 millones (segun la nomenclatura A3B; no verificado) |
| Longitud de contexto | No disponible (el tag `long-context` sugiere ventana extendida, sin cifra concreta) |
| Tipos de cuantizacion | GGUF dinamica "UD" (Unsloth Dynamic), 9 niveles declarados por el autor |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste computacional de inferencia comparable al de un modelo denso de 3.000 millones de parametros pese a la capacidad representacional de un modelo de 35.000 millones. Los tags indican soporte de razonamiento y contexto largo, aunque no se dispone de detalles sobre el mecanismo de atencion, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO.

La modificacion "abliterated" consiste en una intervencion sobre las direcciones de rechazo del modelo (tipicamente mediante ortogonalizacion de pesos en las capas de atencion y MLP) para eliminar los comportamientos de negativa ante solicitudes sensibles. El autor menciona tambien "tensor-transplant" y "P3 LoRA live", lo que sugiere que la fusion de pesos se realizo mediante transplante de tensores y la integracion de un adaptador LoRA de terceros, sin que se especifique la naturaleza exacta de esos tensores ni del LoRA. La cuantizacion UD (Unsloth Dynamic) aplica precisiones mixtas por capa, reservando mayor precision a las capas mas sensibles.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento de multiples pasos y modo de pensamiento (el tag `reasoning` esta presente; no se detalla si usa etiquetas think).
- Procesamiento multimodal imagen-texto segun el pipeline declarado (`image-text-to-text`).
- Soporte de contexto largo (tag `long-context`, sin cifra concreta).
- Capacidad de ejecucion local mediante llama.cpp y el formato GGUF.
- Comportamiento sin censura por la modificacion abliteration, orientado a red-teaming.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no confirmadas explicitamente en la informacion disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas que el modelo original rechazaria, lo que lo hace util para auditar sesgos, jailbreaks y robustez de filtros en pipelines propios.
- Investigacion academica sobre alineacion: sirve como referencia de control para comparar el comportamiento de un modelo alineado frente a su version abliterated en tareas de evaluacion de rechazo.
- Despliegue local en estaciones de trabajo: al estar cuantizado en GGUF con 9 niveles, puede ejecutarse con llama.cpp en equipos sin GPU dedicada o con GPU de consumo, segun el nivel elegido.
- Generacion de codigo y texto tecnico en entornos aislados: la arquitectura MoE reduce el coste por token activo, permitiendo inferencia en hardware modesto para tareas de generacion de codigo sin requisitos de censura.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer y razonar sobre contenido visual en ingles y chino, util para digitalizacion de documentacion tecnica.
- Analisis de conversaciones multilingues en ingles y chino: el soporte bilingue cubre casos de soporte o analisis de contenido en ambos idiomas.
- Experimentacion con cuantizacion dinamica: el repositorio sirve como caso de estudio de la tecnica UD de Unsloth aplicada a un MoE de 35.000 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El tamano del repositorio (272,4 GB) corresponde al conjunto de los 9 niveles de cuantizacion, no a un unico archivo; no debe inferirse de el el tamano de un nivel concreto.
- GPU recomendadas: no disponible. Al tratarse de un MoE con aproximadamente 3.000 millones de parametros activos, la inferencia puede beneficiarse de GPUs con suficiente VRAM para el nivel de cuantizacion elegido, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado; depende del nivel de cuantizacion seleccionado, que no se detalla.
- Opciones de despliegue: llama.cpp (libreria declarada `gguf` y tag `llama-cpp`). Otras opciones como vLLM, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SC117-Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / ~3B activos | No disponible | Apache-2.0 | GGUF, llama.cpp |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B totales / ~3B activos | No disponible | Apache-2.0 | GGUF |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / ~3B activos | No disponible | Apache-2.0 | GGUF |
| SC117/Qwen4-35B-A3B-abliterated-Strata | 35B totales / ~3B activos | No disponible | Apache-2.0 | No disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La modificacion abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o sensible sin filtros; no es apto para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al tratarse de una cuantizacion agresiva en 9 niveles, los niveles mas bajos pueden degradar la calidad respecto al modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: solo ingles y chino; no hay soporte declarado para castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por la variante abliterated recae en el desplegador.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Modelo con cero descargas y cero likes: no existe validacion comunitaria de su calidad ni de la fidelidad de la cuantizacion.
- La informacion sobre el componente multimodal es minima; no se detalla que encoder de vision utiliza ni su resolucion de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/dsq163/SC117-Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
