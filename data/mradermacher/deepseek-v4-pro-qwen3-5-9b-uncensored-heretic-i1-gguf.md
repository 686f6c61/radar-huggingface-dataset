# mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF es una cuantizacion en formato GGUF del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, publicada por el usuario mradermacher. Se trata de un modelo de 9.197.093.888 parametros (aproximadamente 9,2 mil millones) que combina una base derivada de la familia Qwen 3.5 con tecnicas de destilacion de DeepSeek, entrenamiento supervisado (SFT), aprendizaje por refuerzo con GSPO y capacidades de razonamiento y uso de herramientas. La variante "heretic/uncensored/abliterated" indica que se ha aplicado un proceso de eliminacion de rechazos (abliteration) para reducir las negativas del modelo ante ciertas peticiones.

El modelo esta pensado para generacion de texto, razonamiento, matematicas, STEM y function calling, con soporte declarado para seis idiomas: ingles, chino, coreano, japones, espanol y ruso. La model card menciona que se trata de un modelo de vision, con archivos mmproj disponibles en el repositorio estatico del autor. El repositorio incluye un amplio conjunto de cuantizaciones con etecnica imatrix, desde IQ1_S (3,3 GB) hasta Q6_K y superiores, lo que permite desplegarlo en hardware muy diverso.

Su relevancia actual radica en que ofrece un modelo de ~9B con capacidades de razonamiento y tool use en un formato GGUF optimizado para inferencia local, con licencia Apache 2.0 y una comunidad activa (mas de 435.000 descargas y 68 likes). La combinacion de destilacion, RL y decensurado lo hace atractivo para experimentacion e investigacion, aunque con caveats importantes sobre sesgos y seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Qwen 3.5, con destilacion de DeepSeek; detalles completos no disponibles) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, Q2_K, IQ2_M, Q2_K_S, IQ3_XXS, Q3_K_S, IQ3_S, IQ3_M, IQ3_XS, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, entre otras (con imatrix) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna completa. Los tags indican que se trata de un transformer de la familia Qwen 3.5 (tag `qwen3_5`) con destilacion de DeepSeek (`distillation`, `deepseek`), entrenado mediante SFT y aprendizaje por refuerzo con GSPO (`gspo`), e incluye `mtp` (multi-token prediction) como posible innovacion. Tambien aparece `unsloth` como herramienta de entrenamiento. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO mas alla de las referencias a SFT y RL.

La variante "heretic/uncensored/abliterated" sugiere que se ha aplicado abliteration para eliminar direcciones de rechazo en el espacio de activaciones, reduciendo la tendencia del modelo a negarse a responder. Las cuantizaciones i1 de mradermacher emplean un fichero imatrix para preservar mejor la calidad en tamanos pequenos. No se dispone de informacion sobre atencion lineal, decodificacion especulativa u otras innovaciones mas alla de las etiquetas mencionadas.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento (reasoning) con posible modo de pensamiento mediante etiquetas think.
- Matematicas y tareas STEM.
- Generacion de codigo y uso de herramientas (tool-use, function-calling).
- Capacidades de agente y razonamiento multi-paso.
- Multilingue: ingles, chino, coreano, japones, espanol y ruso.
- Vision (la model card indica que es un modelo de vision; archivos mmproj en el repositorio estatico).
- Variante decensurada/abliterated que reduce los rechazos ante peticiones.

## Casos de uso

- Asistente de razonamiento local: desplegar la cuantizacion Q4_K_S (~5,6 GB) en una GPU de consumo para tareas de razonamiento y matematicas sin depender de la nube.
- Generacion de codigo en pipelines de CI/CD: gracias al soporte de function calling, puede integrarse en herramientas que invocan APIs o ejecutan comandos estructurados.
- Agentes multi-paso: su capacidad de tool use y razonamiento multi-paso permite construir agentes que planifican y ejecutan subtareas con llamadas a herramientas.
- Atencion al cliente multilingue: cubre seis idiomas (incluido espanol) para conversaciones de soporte, con la salvedad de que la longitud de contexto no esta documentada.
- Analisis de documentos con vision: al ser un modelo de vision, puede procesar imagenes junto con texto si se cargan los archivos mmproj correspondientes.
- Investigacion sobre alineacion y seguridad: la variante abliterated es util para estudiar el comportamiento de modelos sin rechazos y comparar con la version original.
- Prototipado en hardware limitado: las cuantizaciones IQ2/IQ3 (3,3-4,8 GB) permiten ejecutar el modelo en equipos con poca VRAM o incluso en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ1_S ~3,3 GB; IQ2_S ~3,9 GB; IQ3_S ~4,6 GB; Q4_K_S ~5,6 GB; Q5_K_M y Q6_K no incluidos en el fragmento, pero previsiblemente 6-8 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones Q4/Q5; RTX 4090 o A100/H100 para mayor contexto y throughput.
- Cabe en GPU de consumo: si, con cuantizaciones IQ3/Q4 en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (tag `text-generation-inference`), transformers con soporte GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (este) | ~9,2B | no disponible | Apache 2.0 | Destilado, abliterated, GGUF |
| Qwen 3.5 9B (base de referencia) | ~9B | no disponible | no disponible | Base sin decensurar |
| Modelos 8-9B de la familia Llama/Qwen | ~8-9B | variable | variable | Alternativas generalistas; datos concretos no disponibles |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored/abliterated" puede generar contenido inapropiado o danino; no recomendada para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de ~9B, especialmente en tareas de conocimiento factual.
- Longitud de contexto no documentada; puede limitar casos de uso con documentos largos.
- Sesgos derivados de los datos de entrenamiento y de la destilacion; no se documentan evaluaciones de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y su proceso de abliteration pueden conllevar riesgos legales o reputacionales.
- La model card no detalla el dataset de entrenamiento ni las evaluaciones de seguridad; usar con cautela en entornos regulados.
- El repositorio es una cuantizacion de terceros; la calidad depende del fichero imatrix y del proceso de cuantizacion.

## Enlaces

- Hugging Face (cuantizacion i1): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Repositorio estatico de cuantizaciones: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Pagina de descargas del autor: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
