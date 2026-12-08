# cameronbedard/Yi-Coder-9B-Chat-GGUF

## Resumen

Yi-Coder-9B-Chat-GGUF es una conversión no oficial a formato GGUF del modelo 01-ai/Yi-Coder-9B-Chat, publicada por el usuario cameronbedard como parte de un proyecto de clase denominado CodePRISM. El modelo original lo desarrolla 01.AI y está especializado en generación de código, con capacidad conversacional (sufijo Chat) y una licencia permisiva Apache 2.0. Esta ficha describe principalmente el artefacto GGUF publicado, que no aporta pesos nuevos sino una cuantización de los pesos originales.

El modelo base cuenta con 8.829.407.232 parámetros (aproximadamente 8,8 mil millones) y está orientado a tareas de programación: generación, explicación y razonamiento sobre código en múltiples lenguajes. La conversión a GGUF permite ejecutar el modelo en entornos con llama.cpp y herramientas compatibles, incluyendo hardware de consumo, algo que el repositorio original en safetensors no facilita de forma directa.

La relevancia de este repositorio es acotada: al no existir una publicación oficial de GGUF por parte de 01.AI, esta conversión cubre un hueco práctico para quien quiera desplegar Yi-Coder-9B-Chat con llama.cpp, Ollama u otros runners compatibles con GGUF. Sin embargo, al ser una conversión de terceros con muy poca tracción (1 descarga, 0 likes en el momento de la consulta), conviene verificar la integridad de los ficheros mediante los hashes SHA-256 publicados antes de usarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Yi-Coder-9B-Chat); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 8.829.407.232 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16, Q4_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16, Q4_K_M, Q8_0); el modelo base en safetensors |

## Arquitectura y entrenamiento

El artefacto publicado es una conversión a GGUF del modelo 01-ai/Yi-Coder-9B-Chat, realizada con el script `convert_hf_to_gguf.py` de llama.cpp (commit f6d944f6d5d3fd08e21414811d592a68d1f2c558) en modo `--outtype f16`, y posteriormente cuantizada con `llama-quantize` (build 12849, commit 84250b88e) a partir del GGUF F16. No se modifican los pesos más allá de la conversión de formato y la cuantización. El modelo base es un transformer decoder-only de aproximadamente 8,8 mil millones de parámetros, pero la información proporcionada no detalla su arquitectura interna (número de capas, dimensiones, mecanismos de atención) ni los datos de entrenamiento.

No se dispone de información sobre el corpus de entrenamiento del modelo original, el número de tokens utilizados, la composición del dataset ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. Tampoco se documentan innovaciones técnicas específicas en la model card de esta conversión. Para esos datos habría que consultar la model card oficial de 01-ai/Yi-Coder-9B-Chat, que no forma parte de la información proporcionada.

## Capacidades

- Generación de código en múltiples lenguajes de programación, heredada del modelo base Yi-Coder-9B-Chat.
- Conversación multi-turno (variante Chat), con soporte para diálogos de seguimiento.
- Explicación y razonamiento sobre fragmentos de código.
- Ejecución local mediante llama.cpp y runners compatibles con GGUF.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible` en el repositorio).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local: desplegar el fichero Q4_K_M con llama.cpp u Ollama en una estación de trabajo para autocompletar y explicar código sin enviar datos a servicios externos, aprovechando el tamaño reducido del GGUF cuantizado (5,3 GB).
- Revisión de código en pipelines de CI: integrar el modelo vía API compatible con OpenAI (endpoints_compatible) para generar comentarios automáticos sobre diffs y detectar patrones problemáticos antes del merge.
- Generación de tests unitarios: usar el modelo para producir casos de prueba a partir de firmas de funciones y documentación, con revisión humana posterior.
- Soporte a desarrolladores en entornos con GPU de consumo: el formato Q4_K_M permite ejecución en GPUs con 8-12 GB de VRAM, adecuado para equipos de desarrollo individuales.
- Prototipado de herramientas educativas: al ser una conversión ligera y con licencia Apache 2.0, sirve para construir asistentes de enseñanza de programación en entornos académicos.
- Migración y traducción de código entre lenguajes: emplear el modelo para reescribir fragmentos de un lenguaje a otro y validar el resultado con tests automatizados.
- Documentación técnica automatizada: generar docstrings y comentarios a partir del código fuente en repositorios con licencia compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de fichero y overhead de llama.cpp):
  - Q4_K_M (5,3 GB): aproximadamente 6-8 GB de VRAM para contexto moderado.
  - Q8_0 (9,4 GB): aproximadamente 10-12 GB de VRAM.
  - F16 (17,7 GB): aproximadamente 18-20 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M; RTX 4090 (24 GB) o A100/H100 para F16.
- Cabe en GPU de consumo: sí, Q4_K_M en tarjetas de 8 GB o más; Q8_0 en tarjetas de 12 GB o más.
- Opciones de despliegue: llama.cpp (versión build 12849 o superior, usada para la cuantización), Ollama, y cualquier runner compatible con GGUF; también servidores con API compatible con OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Yi-Coder-9B-Chat (GGUF, este repo) | 8,83 B | no disponible | Apache 2.0 | GGUF (F16, Q4_K_M, Q8_0) | Conversión de terceros, sin benchmarks publicados |
| 01-ai/Yi-Coder-9B-Chat (original) | 8,83 B | no disponible | Apache 2.0 | safetensors | Modelo oficial de referencia |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con otros modelos de código de tamaño similar (por ejemplo, variantes de Qwen-Coder o DeepSeek-Coder) dentro de los datos proporcionados.

## Limitaciones y advertencias

- Conversión no oficial: no está publicada por 01.AI, por lo que no cuenta con el respaldo del autor original; verificar los hashes SHA-256 antes de usar los ficheros.
- Tracción mínima: 1 descarga y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria del artefacto.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en código que parece plausible pero es incorrecto; requiere revisión y tests.
- Sesgos conocidos: no documentados en la información proporcionada.
- Limitaciones de contexto e idioma: no documentadas en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se debe mantener la atribución a 01.AI y conservar el aviso de licencia.
- Al ser una cuantización, puede haber una ligera degradación de calidad respecto al modelo original en F16, especialmente en Q4_K_M.
- No se documentan garantías de soporte ni mantenimiento del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cameronbedard/Yi-Coder-9B-Chat-GGUF
- Modelo base: https://huggingface.co/01-ai/Yi-Coder-9B-Chat
- Revisión del modelo base usada: `356a1f8d4e4a606d0b879e54191ca809918576b8`
- llama.cpp (conversor y cuantizador): https://github.com/ggerganov/llama.cpp
- Commit del conversor: f6d944f6d5d3fd08e21414811d592a68d1f2c558
- Commit del cuantizador: 84250b88e (build 12849)
