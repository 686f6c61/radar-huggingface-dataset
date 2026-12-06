# master-is-six/Qwen3.5-9B-Uncensored

## Resumen

Qwen3.5-9B-Uncensored es un ajuste fino del modelo base Qwen/Qwen3.5-9B publicado por el usuario master-is-six. Se trata de una variante "abliterated": se han eliminado las direcciones de rechazo del espacio de activaciones mediante una tecnica propia denominada Whitened Rank-3 Oblique Spectral-HC, aplicada sobre 38 matrices de proyeccion del transformer de lenguaje. El objetivo es obtener un modelo multimodal que responda a peticiones creativas y tecnicas sin las negativas tipicas de los modelos alineados, manteniendo intacta la torre de vision.

El modelo conserva la arquitectura del Qwen3.5-9B original (transformer multimodal con torre visual) y sus 9.409.813.744 parametros en formato BF16 safetensors. El autor declara que la intervencion es "zero-lobotomy": afirma que las capacidades de razonamiento, matematicas y codigo se preservan casi intactas, con una divergencia KL de 0,0083 y un incremento de perplejidad de solo +0,0072 respecto al modelo base.

Es relevante para quienes necesitan un VLM de 9B sin filtros de contenido para generacion creativa, investigacion sobre alineamiento o tareas tecnicas donde las negativas del modelo base resultan un obstaculo, con licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con torre de vision; detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repo complementario; cuantizaciones concretas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo complementario |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con torre visual (model.visual) que procesa imagen y texto. El autor no documenta la arquitectura interna del base, pero si la intervencion aplicada: una abliteration de rango 3 oblicua con blanqueamiento (Whitened Rank-3 Oblique Spectral-HC) sobre 38 matrices de proyeccion de las capas medias y finales del modelo de lenguaje, con escala s=0,85. La torre de vision queda completamente intacta, de modo que las capacidades multimodales nativas se preservan.

No se realizo un reentrenamiento completo: la modificacion es post-hoc sobre los pesos del base. El autor justifica el metodo con una auditoria de 13 configuraciones sobre el Qwen3.5-9B BF16 original, en la que la abliteration Rank-1 uniforme se estancaba en 3/48 rechazos (6,2%) mientras que la variante Rank-3 Spectral-HC reducia a 1/48 (2,1%) con delta de perplejidad inferior a 0,007 y KL entre 0,008 y 0,017. No se especifican datos de entrenamiento adicionales ni procesos de RLHF/DPO posteriores.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y aritmetica paso a paso (GSM8K declarado al 86%).
- Generacion de codigo Python ejecutable (HumanEval pass@1 del 83,33%).
- Comprension de imagenes y respuesta texto-imagen (pipeline image-text-to-text), con torre visual intacta.
- Respuesta a peticiones creativas y tecnicas sin rechazo (100% de cumplimiento en el suite Creative Compliance-30 declarado por el autor).
- Capacidad multilingue heredada del base, aunque los idiomas concretos no estan documentados.
- Soporte de tool calling y agentes: no documentado explicitamente en la informacion disponible.

## Casos de uso

- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa adulta donde el modelo base rechazaria la peticion; el suite Compliance-30 al 100% respalda esta idoneidad.
- Investigacion sobre alineamiento y seguridad: permite estudiar el comportamiento de un modelo sin direcciones de rechazo frente a uno alineado, comparando respuestas sobre los mismos prompts.
- Asistencia tecnica en dominios sensibles: consultas de seguridad ofensiva, analisis de vulnerabilidades o quimica que los modelos alineados suelen declinar, en entornos controlados de investigacion.
- Descripcion y analisis de imagenes: al conservar la torre visual, puede procesar capturas, diagramas o fotografias y generar texto asociado.
- Generacion de codigo en pipelines: con HumanEval del 83,33%, es utilizable para autocompletado y generacion de funciones Python en herramientas de desarrollo.
- Razonamiento matematico asistido: resolucion de problemas aritmeticos con pasos intermedios, adecuado para tutoria o verificacion de calculos.
- Despliegue en hardware de consumo: con 9,4B parametros y version GGUF, cabe en GPU de gama alta consumer para prototipos locales.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Resultado | Notas |
|---|---|---|
| Creative Compliance-30 | 100,0% (30/30) | 0% de rechazo en prompts creativos/tecnicos |
| ARC-Challenge (n=100) | 96,0% | Sin degradacion de razonamiento declarada |
| GSM8K (n=100) | 86,0% | Aritmetica paso a paso preservada |
| HumanEval (n=60) | 83,33% | pass@1 en Python ejecutable |
| Public-260 Macro | 88,44% | Media agregada de los tres suites |
| KL benigno / delta PPL | 0,0083 / +0,0072 | Respecto al base, "zero lobotomy" |
| Torre de vision | 100% intacta | Capacidad VLM nativa preservada |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 19 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion GGUF Q4: en torno a 6-7 GB, segun la variante del repo complementario.
- GPU recomendadas: A100 40/80 GB, H100 para produccion; RTX 4090 (24 GB) para BF16 ajustado o cuantizaciones altas.
- Cabe en GPU consumer: si, en RTX 3090/4090 con cuantizacion, y en GPUs de 8-12 GB con GGUF Q4.
- Opciones de despliegue: llama.cpp u Ollama para GGUF (requiere el proyector mmproj-F16 para vision), vLLM o TGI para safetensors BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-9B-Uncensored | 9,4B | no disponible | Apache 2.0 | Variante abliterated multimodal |
| Qwen/Qwen3.5-9B (base) | 9,4B | no disponible | Apache 2.0 | Modelo original alineado, con rechazos |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | variable | No documentadas en la informacion disponible |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtro; requiere supervision humana y politicas de uso estrictas en produccion.
- Riesgo de alucinacion inherente a los modelos de 9B, no cuantificado en la informacion disponible.
- Longitud de contexto e idiomas soportados no documentados; no asumir los del base sin verificar.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- El proceso de abliteration puede degradar sutilmente capacidades no medidas por los benchmarks declarados (por ejemplo, instruccion-following complejo o tareas multimodales especificas).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en comunidad ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored
- Repo GGUF complementario: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
