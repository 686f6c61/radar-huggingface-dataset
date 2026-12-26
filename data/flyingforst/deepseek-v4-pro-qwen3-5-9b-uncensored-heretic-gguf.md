# flyingforst/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF es una distribucion de pesos cuantizados en formato GGUF del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic. El repositorio, publicado por el usuario flyingforst con cuantizaciones generadas por mradermacher, permite ejecutar el modelo en CPU y GPU de consumo mediante llama.cpp y derivados. El modelo base combina la familia Qwen3.5 con destilacion de DeepSeek-V4-Pro, segun los tags y la nomenclatura.

Se trata de un modelo de 9.197.093.888 parametros de pesos completos (aproximadamente 9,2 mil millones), orientado a generacion de texto, razonamiento, matematicas, STEM, uso de herramientas y function calling, con soporte declarado para seis idiomas: ingles, chino, coreano, japones, espanol y ruso. La variante "UNCENSORED-heretic" indica que se ha aplicado una modificacion de tipo abliteration o decensoring para reducir rechazos.

El repositorio ofrece 14 ficheros GGUF con distintos niveles de cuantizacion, desde Q2_K (4,0 GB) hasta f16 (18,5 GB), junto con dos ficheros mmproj (proyector multimodal) en Q8_0 y f16. Es relevante ahora porque actualiza el ec
osistema de modelos cuantizados en el momento en que se publica (26 de diciembre de 2026), aunque la informacion disponible sobre evaluacion y contexto es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Archivo GGUF con carpeta multimodal tipo mmproj, indicio de arquitectura vision-lenguaje; arquitectura base no documentada explícitamente (etiquetada como qwen3_5) |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16; quants weighted/imatrix en repositorio i1-GGUF |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko), japonés (ja), español (es), ruso (ru) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors disponibles en el modelo base xtools-at) |

## Arquitectura y entrenamiento

La informacion disponible no documenta en detalle la arquitectura interna. Los tags del repositorio y del modelo base apuntan a una base qwen3_5 con técnicas de destilación desde deepseek, entrenamiento supervisado (sft), aprendizaje por refuerzo (rl) y gspo, así como mtp (probablemente multi-token prediction). La existencia de ficheros mmproj sugiere que el modelo base tiene soporte de entrada multimodal (vision), aunque la model card no lo describe explicitamente. El modelo tambien incluye etiquetas para capacidades de razonamiento y uso de herramientas.

Respecto a los datos de entrenamiento, no se indican número de tokens, composición del dataset ni si hubo RLHF o DPO en la información proporcionada. Adicionalmente, el sufijo "UNCENSORED-heretic" indica que el modelo base ha sido modificado mediante una tecnica de decensoring/abliteration, cuyo metodo exacto no se describe.

## Capacidades

- Generacion de texto en seis idiomas (en, zh, ko, ja, es, ru).
- Razonamiento con soporte de etiquetas think (segun los tags "reasoning").
- Matematicas y tareas STEM (tags "math", "stem").
- Generacion de codigo (implicito en los tags de destilacion y function-calling, sin detalle adicional).
- Tool calling y function calling (tags "tool-use", "function-calling").
- Uso en agentes y razonamiento multi-paso (derivado del soporte de tool calling y razonamiento).
- Entrada multimodal (inferida de la presencia de los archivos mmproj; la model card no lo describe explicitamente).
- Variante decensored: reduccion de rechazos por contenido sensible (tag "heretic/uncensored").
- Compatibilidad con text-generation-inference y endpoints (tag "endpoints_compatible").

## Casos de uso

- Atencion al cliente multilingue: con soporte para Español, ingles, chino, coreano, japones y ruso, el modelo puede gestionar conversaciones en las seis lenguas, y su cuantizacion Q4_K_M (5,9 GB) permite despliegue local.
- Asistente local de razonamiento matematico y STEM: el modelo está etiquetado para math y stem; su tamano de 9B lo hace viable en GPUs de consumo de 8-12 GB, ejecutando ejercicios y explicaciones paso a paso, con etiquetas think si se integra en un framework que las respete.
- Automatizacion con tool calling: etiquetado para tool-use y function-calling, puede conectarse a APIs para consultas, cálculo de operaciones o recuperacion de datos en flujos de agentes.
- Prototipado local de agentes: al estar cuantizado en GGUF y ser compatible con llama.cpp/Ollama, se puede usar para developar y depurar agentes en una sola máquina antes de pasar a despliegues mayores.
- Investigacion sobre seguridad y abliteration: la variante "heretic/uncensored" permite estudiar el comportamiento del modelo ante contenido sensible en comparacion con la version alineada del modelo base.
- Inferencia en entornos sin GPU: las versiones Q2_K (4,0 GB) y Q3 permiten ejecutar el modelo en CPU y portatiles modestos, aunque con menor calidad.
- Evaluacion multimodal en local: el modelo incluye archivos mmproj para integrar entrada de imagen en llama.cpp, útil si se confirma el soporte de vision en pruebas empíricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~4-5 GB; Q3_K_S/M/L ~4,5-5,5 GB; IQ4_XS ~5,5-6,5 GB; Q4_K_S/M ~5,6-7 GB; Q5_K_S/M ~6,6-8 GB; Q6_K ~7,7-9 GB; Q8_0 ~10-11 GB; f16 ~18,5-20 GB (mas overhead de contexto).
- Ficheros multimodales mmproj: añaden 0,7 GB (Q8_0) o 1,0 GB (f16) si se usa entrada de imagen.
- GPU recomendadas: modelos de 8 GB (RTX 3070/4060 Ti) pueden ejecutar Q4_K_S/M con contexto moderado; 12-16 GB (RTX 4070/4080, RTX A4000) soportan Q5 y Q6 con margen; 24 GB (RTX 3090/4090) permiten Q8_0 y f16 con contexto amplio; en datacenter, A100/H100 no son necesarios para un 9B y el modelo funciona en L4/A10/L40S.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante, con Q4 o inferiores tambien en tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp, Ollama (derivado de GGUF), LM Studio, llama-cpp-python, y el modelo base en safetensors con transformers/TGI; textos mencionan compatibilidad "endpoints_compatible" y text-generation-inference.
- Latencia y throughput estimados: no disponible. No hay cifras publicadas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF (este) | ~9,2 B | No disponible | Apache 2.0 | GGUF (12 cuants + 2 mmproj) | Variante decensored, seis idiomas |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (modelo base) | ~9,2 B | No disponible | Apache 2.0 | safetensors | Base de la cuantizacion; no documentado en detalle en la info disponible |
| mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF | ~9,2 B | No disponible | Apache 2.0 | GGUF (weighted/imatrix) | Cuantizaciones alternativas con imatrix |
| Otros 9B de codigo abierto (p. ej. familias Qwen o Llama) | ~8-9 B | No disponible | Variable | GGUF y safetensors | No hay datos de benchmark disponibles para comparar el rendimiento de esta variante |

No se dispone de datos de rendimiento publicado para este modelo, por lo que no es posible comparar numéricamente con alternativas.

## Limitaciones y advertencias

- La model card no documenta contexto, datos de entrenamiento ni evaluaciones; el despliegue deberia validarse empiricamente.
- Al ser una variante "UNCENSORED/decensored/abliterated", el modelo puede generar contenido sensible o inapropiado que la version alineada rechazaria; se requiere filtrado y moderacion adicional en entornos de produccion.
- Riesgo de alucinacion no cuantificado: no existen benchmarks publicados para estimar la tasa de errores.
- Idiomas soportados limitados a seis (en, zh, ko, ja, es, ru); el rendimiento en Español no está cuantificado.
- La cuantizacion introduce perdida de calidad no medida; los ficheros de baja precision (Q2_K, Q3) tienen calidad reducida segun las notas de la tabla (por ejemplo, Q3_K_M marcado como "lower quality").
- El soporte multimodal se infiere de los archivos mmproj pero no aparece documentado en la model card; conviene verificarlo antes de confiar en ello.
- Licencia apache-2.0 en el repositorio de cuantizacion, pero la model card no incluye avisos especificos sobre el uso comercial del modelo base; conviene revisar la licencia del propio modelo base.
- Repositorio sin descargas ni likes en el momento de la publicacion; la madurez y el soporte de la comunidad son nulos.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/flyingforst/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Pagina de resumen de cuantizaciones (mradermacher): https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ de solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
