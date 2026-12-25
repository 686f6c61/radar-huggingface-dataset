# arzaan789/qwen2.5-1.5b-instruct-data-analyst-merge

## Resumen

`arzaan789/qwen2.5-1.5b-instruct-data-analyst-merge` es un modelo derivado de Qwen2.5-1.5B, publicado por el usuario arzaan789 en Hugging Face el 24 de diciembre de 2026. Consiste en una mezcla lineal de pesos (model soup) con coeficiente alpha 0.5 entre dos ajustes finos LoRA de la misma serie: uno orientado a instrucciones y otro orientado a analisis de datos, ambos integrados de vuelta en los pesos del modelo base.

El modelo resuelve, en teoria, la necesidad de un asistente local pequeno que combine capacidades conversacionales con tareas de analisis de datos sobre hardware de consumo, en particular equipos Apple Silicon con memoria unificada limitada. Su relevancia es limitada: se trata de un experimento piloto generado con datos sinteticos y plantillas, sin evaluacion publicada de benchmarks.

Con 1.543.714.304 parametros (aproximadamente 1,54 mil millones), el modelo se distribuye en safetensors y GGUF (cuantizacion Q4_K_M incluida en el repositorio), con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2.5), inferida del modelo base; no se detalla en la ficha |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M incluido en el repositorio; el modelo base Qwen2.5-1.5B soporta otras cuantizaciones GGUF pero no se listan en esta ficha |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen2.5-1.5B, un transformer decoder-only de aproximadamente 1,54 mil millones de parametros. Sobre ese base se aplicaron dos ajustes finos con LoRA entrenados en un Apple M2 con 8 GB de memoria unificada; cada LoRA se fusiono de vuelta en los pesos del modelo base. Posteriormente, ambos resultados se combinaron mediante interpolacion lineal con alpha 0.5 (model soup) ejecutada en CPU, sin entrenamiento adicional.

Los datos de entrenamiento de los ajustes finos son pequenos, sinteticos y generados con plantillas, segun declara el autor. No se especifica el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. El autor califica explicitamente estos modelos como ajustes finos piloto y no como versiones optimizadas para benchmarks. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base Qwen2.5-1.5B.
- Ejecucion local en equipos con recursos limitados, incluido Apple Silicon con 8 GB de memoria unificada.
- Tareas de analisis de datos, segun la intencion declarada del ajuste fino "Data Analyst"; sin evaluacion publicada que lo respalde.
- Integracion con Ollama y llama.cpp, segun los comandos incluidos en la ficha del autor.
- Multilingue: no disponible (el modelo base Qwen2.5 es multilingue, pero esta ficha no lo documenta).
- Tool calling / function calling: no documentado en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no documentado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente local en portatiles Apple Silicon: el modelo puede ejecutarse con Ollama en un M2 de 8 GB unificados mediante el GGUF Q4_K_M, lo que permite prototipar conversaciones sin conexion a la nube.
- Limpieza y transformacion de datos en scripts: puede integrarse como componente de generacion de codigo para tareas como formatear CSV, renombrar columnas o sugerir expresiones de agregacion, aunque su tamano de 1,5B limita la fiabilidad en logica compleja.
- Generacion de resumenes de tablas y metadatos: el ajuste orientado a analisis de datos sugiere uso en la descripcion textual de esquemas, tipos de columnas y estadisticas basicas de un dataset.
- Educacion y prototipado de pipelines de ajuste fino: sirve como ejemplo practico de entrenamiento LoRA en hardware de consumo y de fusion de pesos tipo model soup.
- Clasificacion y etiquetado de texto corto en entornos con restricciones de privacidad: al ser ejecutable localmente con licencia Apache 2.0, es adecuado para prototipos donde los datos no pueden salir del equipo.
- Chat de soporte interno de baja exigencia: puede atender consultas simples y multi-turno, siempre que el contexto de la tarea sea corto y tolerable a errores por alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no realiza afirmaciones sobre benchmarks y que los ajustes finos son pilotos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,1 GB en FP16; en torno a 1 GB en cuantizacion Q4_K_M, aunque no se confirma oficialmente en la ficha.
- GPU recomendadas: GPUs de consumo como RTX 3060, RTX 4060 o superiores; tambien GPUs de datacenter (A100, H100) sobredimensionadas para el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Apple Silicon: entrenado y probado en un Apple M2 con 8 GB de memoria unificada, segun el autor.
- Opciones de despliegue: Ollama (`ollama run hf.co/arzaan789/qwen2.5-1.5b-instruct-data-analyst-merge`) y llama.cpp con el GGUF Q4_K_M del repositorio. Compatible con endpoints segun los tags del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arzaan789/qwen2.5-1.5b-instruct-data-analyst-merge | 1,54B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, Ollama, llama.cpp |
| Qwen/Qwen2.5-1.5B (base) | 1,54B | No disponible en la ficha | Recomendado consultar la ficha oficial del modelo base | Apache 2.0 | Hugging Face |
| arzaan789/qwen2.5-1.5b-instruct (ajuste fino de la serie) | 1,54B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (serie indicada por el autor) |
| arzaan789/qwen2.5-1.5b-data-analyst (ajuste fino de la serie) | 1,54B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (serie indicada por el autor) |

La comparativa se limita al modelo base y a los otros ajustes finos de la misma serie, mencionados en la ficha del autor; no se dispone de resultados comparativos medidos.

## Limitaciones y advertencias

- Entrenamiento con datos sinteticos y generados por plantillas: el rendimiento en tareas reales de analisis de datos puede degradarse respecto a lo que sugiere el nombre del modelo.
- Fusion sin evaluacion: la mezcla alpha 0.5 entre dos ajustes finos se realizo sin medicion de impacto; puede haber olvido catastrofico o deterioro en una de las dos capacidades.
- Sin benchmarks: no existe evidencia cuantitativa de calidad.
- Riesgo de alucinacion: al ser un modelo de 1,5B, es propenso a inventar esquemas, tipos de datos y explicaciones tecnicas.
- Sesgos: no disponibles; hereda los del modelo base Qwen2.5 no documentados en esta ficha.
- Idioma: no disponible en la ficha; puede no comportarse de forma optima en castellano.
- Tool calling y function calling: no verificados.
- Uso comercial: permitido por licencia Apache 2.0, comun a los modelos derivados con las mismas condiciones.
- Repositorio de autor individual con 0 descargas y 0 likes: no hay senales externas de validacion por la comunidad.
- Etiquetas think: no se mencionan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/arzaan789/qwen2.5-1.5b-instruct-data-analyst-merge
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
