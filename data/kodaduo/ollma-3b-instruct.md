# kodaduo/Ollma-3B-Instruct

## Resumen

Ollma-3B-Instruct es un modelo de generacion de texto de la clase 3B, ajustado por instrucciones para el idioma uzbeko, desarrollado por kodaduo. Se construye sobre el modelo base `uzlm/alloma-3B-Instruct` mediante un ajuste fino con LoRA y PEFT usando Unsloth. El modelo esta orientado a tareas conversacionales y de generacion de texto, con soporte para uzbeko (uz) e ingles (en).

La relevancia principal del modelo radica en su enfoque en el uzbeko, un idioma con relativamente pocos recursos en el ecosistema de modelos abiertos, y en su disponibilidad en formatos GGUF (incluida una cuantizacion Q4_K_M de aproximadamente 1,88 GB) que facilitan su despliegue en entornos locales mediante Ollama o llama.cpp. El repositorio tiene un tamano de 2,2 GB y cuenta con 168 descargas.

No se dispone de informacion detallada sobre la arquitectura interna, el numero exacto de parametros, la longitud de contexto maxima ni la licencia en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: uzlm/alloma-3B-Instruct) |
| Parametros totales | no disponible (clase 3B segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de Unsloth usa max_seq_length=2048) |
| Tipos de cuantizacion | Q4_K_M (GGUF), F16 (GGUF) |
| Idiomas soportados | uzbeko (uz), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que Ollma-3B-Instruct es un modelo de la clase 3B construido sobre `uzlm/alloma-3B-Instruct` mediante ajuste fino con LoRA y PEFT utilizando Unsloth. No se especifica la arquitectura concreta (transformer, MoE, hibrida, etc.) ni el numero exacto de parametros totales o activos.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas mas alla del uso de Unsloth para el ajuste fino eficiente en memoria. La model card menciona etiquetas relacionadas con llama, ollama y gguf, pero no confirma detalles arquitectonicos.

## Capacidades

- Generacion de texto conversacional en uzbeko e ingles.
- Ajuste por instrucciones (instruction-tuned) para tareas de seguimiento de instrucciones.
- Soporte de despliegue en formato GGUF mediante Ollama y llama.cpp.
- Compatibilidad con la libreria transformers y con Unsloth para inferencia.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (thinking).
- Capacidades multilingues limitadas a uzbeko e ingles segun los metadatos.

## Casos de uso

- Atencion al cliente en uzbeko: el modelo puede gestionar conversaciones multi-turno en uzbeko gracias a su ajuste por instrucciones, adecuado para entornos donde el uzbeko es el idioma principal y se requiere un modelo ligero desplegable en local.
- Generacion de contenido en uzbeko: redaccion de textos, resumenes y respuestas en uzbeko para aplicaciones editoriales o de comunicacion, aprovechando su especializacion idiomatica.
- Despliegue local con Ollama: gracias a la cuantizacion Q4_K_M (aproximadamente 1,88 GB), puede ejecutarse en equipos con recursos modestos mediante `ollama run hf.co/kodaduo/Ollma-3B-Instruct:Q4_K_M`, util para prototipado rapido.
- Traduccion y asistencia bilingue uzbeko-ingles: el soporte de ambos idiomas permite tareas de traduccion o asistencia en contextos bilingues, aunque no se documenta calidad especifica.
- Integracion en pipelines de Python con transformers: el modelo puede cargarse con la libreria transformers o Unsloth para integrarse en aplicaciones de generacion de texto existentes.
- Educacion y experimentacion: modelo de clase 3B adecuado para investigacion sobre ajuste fino en idiomas de bajos recursos y para experimentos con LoRA/PEFT en uzbeko.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, la cuantizacion Q4_K_M ocupa aproximadamente 1,88 GB en disco y la F16 aproximadamente 5,99 GB, lo que orienta sobre el espacio de pesos, pero no se confirma el consumo total de VRAM.
- GPU recomendadas: no disponible. Por el tamano de los pesos, un modelo de clase 3B en Q4_K_M podria caber en GPU de consumo, pero no se proporcionan recomendaciones oficiales.
- Cabe en consumer GPU: no confirmado en la informacion disponible.
- Opciones de despliegue: Ollama (`ollama run hf.co/kodaduo/Ollma-3B-Instruct:Q4_K_M`), llama.cpp (via GGUF), transformers y Unsloth.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ollma-3B-Instruct | no disponible (clase 3B) | no disponible | no disponible | Hugging Face (safetensors, GGUF) |
| uzlm/alloma-3B-Instruct (modelo base) | no disponible (clase 3B) | no disponible | no disponible | Hugging Face |
| Otros modelos de clase 3B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas; la informacion proporcionada no incluye benchmarks ni especificaciones detalladas de modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan analisis de sesgos.
- Riesgo de alucinacion: no documentado, pero es un riesgo inherente a modelos de generacion de texto de clase 3B; se recomienda validacion en produccion.
- Limitaciones de contexto o idioma: el soporte se limita a uzbeko e ingles; no se especifica la longitud maxima de contexto (el ejemplo de Unsloth usa 2048 tokens).
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin verificacion adicional.
- Caveats para produccion: el modelo tiene un numero bajo de descargas (168) y ningun like, lo que sugiere poca validacion comunitaria; el recuento de parametros no esta verificado y no se deben inferir tamano de pesos ni VRAM a partir de el; la fecha de creacion indicada (2026) es inusual y conviene verificar la procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/kodaduo/Ollma-3B-Instruct
- Modelo base: https://huggingface.co/uzlm/alloma-3B-Instruct
- GGUF F16: https://huggingface.co/kodaduo/Ollma-3B-Instruct-F16-GGUF
- Archivo central: https://huggingface.co/kodaduo/kodaduo-models
- Notebook de demostracion en Colab: https://colab.research.google.com/github/kodaduo/colab/blob/main/Ollma_3B_Instruct_Demo.ipynb
