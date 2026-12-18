# mradermacher/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-GGUF` es una cuantizacion en formato GGUF, generada por mradermacher, del modelo base `PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS`. El modelo original pertenece a la familia Qwen4 en su variante MoE (mixture-of-experts) con 35B parametros totales y 3B parametros activos, segun el propio identificador del repositorio. Se trata de una variante "abliterated" y "uncensored", es decir, con reduccion deliberada de rechazos (refusal reduction) respecto al modelo original.

El repositorio publica un unico archivo cuantizado en precision f16 del proyector multimodal (`mmproj-f16.gguf`, 1,0 GB), etiquetado como "multi-modal supplement" en la model card. El tamano total del repositorio es de 1,5 GB, por lo que los quants de los pesos del modelo principal no aparecen publicados en el momento de la consulta, a pesar de que la model card lista una bateria de tipos de cuantizacion previstos (Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS y x-f16).

Su relevancia es limitada pero concreta: sirve como puente para ejecutar un modelo MoE multimodal de la familia Qwen4 en llama.cpp y entornos compatibles con GGUF, con la particularidad de que el modelo base ha sido modificado para reducir rechazos. La licencia declarada es Apache-2.0 y el idioma soportado declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), multimodal; segun tags del repo |
| Parametros totales | 35B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el identificador del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Listados en la model card: x-f16, Q4_K_S, Q2_K, Q8_0, Q6_K, Q3_K_M, Q3_K_S, Q3_K_L, Q4_K_M, Q5_K_S, Q5_K_M, IQ4_XS. Publicado en el repo: mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en transformers/bf16 |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es un Qwen4 MoE multimodal con 35B parametros totales y 3B activos, etiquetado con los tags `qwen4_moe`, `mixture-of-experts` y `multimodal`. El repositorio actual es una conversion a GGUF del modelo base `PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS`, realizada por mradermacher con `convert_type: hf` y `quantize_version: 2`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo base. La unica modificacion destacable documentada es la naturaleza "abliterated" y "uncensored" del modelo base, orientada a la reduccion de rechazos (refusal reduction), junto con la publicacion de un proyector multimodal (`mmproj-f16.gguf`) que habilita el procesamiento de imagenes en llama.cpp.

## Capacidades

- Generacion de texto en ingles.
- Capacidad multimodal declarada (tag `multimodal` y archivo `mmproj-f16.gguf` como "multi-modal supplement"), lo que sugiere soporte de entrada de imagen.
- Razonamiento y generacion de codigo: no documentado en la informacion disponible; el modelo pertenece a la familia Qwen4, pero no se confirma ninguna capacidad concreta.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Modo "thinking" o etiquetas think: no disponible.
- Reduccion de rechazos (refusal reduction) por la modificacion abliterated del modelo base.

## Casos de uso

- Inferencia local de un MoE multimodal en llama.cpp: el archivo `mmproj-f16.gguf` permite cargar el proyector visual junto a los quants del modelo principal para tareas de descripcion de imagenes o preguntas sobre imagenes en equipos locales, siempre que se descarguen tambien los quants de pesos del modelo base (no presentes en este repo).
- Evaluacion de modelos abliterated en investigacion de seguridad: util para estudiar el efecto de la reduccion de rechazos sobre tasas de cumplimiento, alucinacion y calidad en tareas de generacion en ingles.
- Prototipado de asistentes conversacionales en ingles sin restricciones de contenido: el modelo base esta disenado para reducir rechazos, lo que puede interesar en entornos de investigacion controlados.
- Integracion en pipelines con llama.cpp u Ollama: el formato GGUF permite desplegar el modelo en servidores con CPU o GPU consumer, siempre que se disponga de los quants de pesos completos.
- Benchmarking de cuantizaciones: el repositorio permite comparar el impacto de distintas cuantizaciones (Q2_K a Q8_0) sobre la calidad del modelo, aunque en el momento de la consulta solo se publica el proyector multimodal.
- Experimentacion con modelos MoE de gran tamano en hardware limitado: con 3B parametros activos, el modelo puede ejecutarse con menor coste computacional por token que un modelo denso de 35B, si bien el requisito de memoria para cargar todos los expertos sigue siendo elevado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio solo publica el proyector multimodal (`mmproj-f16.gguf`, 1,0 GB); los quants de pesos del modelo principal no estan presentes en el repo.
- GPU recomendadas: no disponible. Para un MoE de 35B totales y 3B activos, el requisito de memoria vendria dominado por el peso total de los expertos, no por los activos; no se confirma ningun dato.
- Cabe en GPU consumer: no disponible; depende del quant de pesos que se utilice (no publicado aqui).
- Opciones de despliegue: llama.cpp (formato GGUF nativo), y por extension Ollama o servidores compatibles con GGUF; el modelo base usa transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos verificados de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a la categoria:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS (GGUF) | 35B totales / 3B activos (no verificado) | no disponible | apache-2.0 | GGUF en este repo (solo mmproj-f16 publicado) |
| Modelo base PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS | 35B totales / 3B activos (no verificado) | no disponible | apache-2.0 | transformers/bf16 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio solo publica el proyector multimodal (`mmproj-f16.gguf`); sin los quants de pesos del modelo principal no es posible ejecutar el modelo completo desde este repo.
- Modelo "abliterated" y "uncensored": la reduccion de rechazos puede aumentar la probabilidad de generar contenido danino, sesgado o inapropiado; requiere filtros y politicas de uso en produccion.
- Idioma limitado al ingles (`language: en`); no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Los parametros (35B totales, 3B activos) provienen del identificador del modelo y no han sido verificados; no deben usarse para estimar VRAM sin comprobacion.
- No hay datos de benchmarks, contexto, entrenamiento ni evaluaciones de seguridad publicados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base modificado (abliterated) puede conllevar riesgos legales y reputacionales que deben evaluarse antes de su despliegue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en modelos abliterated suele ser relevante y debe medirse en el caso de uso concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-GGUF
- Modelo base: https://huggingface.co/PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
