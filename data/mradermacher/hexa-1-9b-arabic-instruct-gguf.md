# mradermacher/Hexa-1-9B-Arabic-Instruct-GGUF

## Resumen

Hexa-1-9B-Arabic-Instruct-GGUF es la version cuantizada en formato GGUF del modelo Hexa1-9B-Arabic-Instruct, desarrollado por HexaAiCompany y convertida por mradermacher. Se trata de un modelo de lenguaje de 9B parametros especializado en arabe y ajustado para instrucciones ("instruct"), distribuido bajo licencia Apache 2.0. El modelo esta pensado para tareas conversacionales en arabe y se ofrece en multiples cuantizaciones GGUF para facilitar su despliegue en hardware de consumo.

Esta ficha describe la variante GGUF, que permite ejecutar el modelo con llama.cpp y herramientas compatibles sin necesidad de GPU de gran capacidad. El repositorio ocupa 27,2 GB e incluye cuantizaciones que van desde Q2_K (4,0 GB) hasta f16 (18,0 GB), pasando por Q4_K_S (5,5 GB), lo que permite elegir el equilibrio entre calidad y requisitos de memoria segun el hardware disponible.

La relevancia actual del modelo radica en su enfoque especifico al arabe dentro de un tamano medio (9B) y una licencia permisiva, lo que lo hace util para aplicaciones en produccion que requieren inferencia local o en entornos con recursos limitados. No se dispone de informacion publica sobre el entrenamiento detallado ni sobre resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer; detalles no publicados) |
| Parametros totales | no disponible (el identificador indica 9B, dato no verificado) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q4_K_S, Q2_K, Q8_0, Q6_K, Q3_K_M, Q3_K_S, Q3_K_L, Q4_K_M, Q5_K_S, Q5_K_M, IQ4_XS (segun metadatos de la model card; enlaces disponibles para Q2_K, Q4_K_S y f16) |
| Idiomas soportados | arabe (ar) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base HexaAiCompany/Hexa1-9B-Arabic-Instruct es un modelo de lenguaje ajustado para instrucciones en arabe. La model card de la version GGUF no proporciona detalles sobre la arquitectura interna (tipo de atencion, uso de RoPE, GQA, etc.), el numero exacto de parametros ni la longitud de contexto. El identificador sugiere 9B parametros, pero este dato no esta verificado en la informacion disponible.

Los datasets mencionados en los metadatos son AdaMLLab/smolkalam-arabic-conversational-sft y CohereLabs/aya_dataset, lo que indica que el ajuste se realizo sobre datos conversacionales en arabe y un corpus multilingue de instrucciones. La model card menciona la etiqueta "lora", lo que sugiere que el ajuste instruct se realizo mediante LoRA sobre un modelo base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion GGUF fue realizada por mradermacher mediante conversion desde el formato Hugging Face (convert_type: hf) con cuantizacion estatica de tensores (output_tensor_quantised). En la model card se indica que no se han generado cuantizaciones con imatrix (weighted/imatrix quants) en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en arabe.
- Ajuste para instrucciones (instruct), orientado a responder a peticiones del usuario.
- Capacidad multilingue limitada: el modelo esta etiquetado exclusivamente para arabe (ar), aunque el dataset aya_dataset incluye contenido multilingue.
- Soporte de tool calling / function calling: no disponible segun la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible segun la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible segun la informacion proporcionada.

## Casos de uso

- Atencion al cliente en arabe: el modelo puede gestionar conversaciones multi-turno en arabe gracias a su ajuste instruct y a los datasets conversacionales utilizados; su tamano de 9B permite desplegarlo en infraestructura moderada.
- Generacion de respuestas para chatbots locales: al estar disponible en GGUF, puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo sin GPU de datacenter, adecuado para prototipos y despliegues en entornos con restricciones de conectividad.
- Traduccion y adaptacion de contenido al arabe: aunque no se documenta explicitamente la capacidad de traduccion, el modelo esta entrenado en arabe y puede utilizarse para reformular o generar texto en ese idioma en tareas de localizacion.
- Procesamiento de consultas en arabe en sistemas internos: integrable via API compatible con endpoints (la model card incluye la etiqueta endpoints_compatible), util para asistentes internos con requisitos de privacidad.
- Educacion y tutoria en arabe: generacion de explicaciones y respuestas a preguntas en arabe para plataformas educativas, con la ventaja de la licencia Apache 2.0 que permite uso comercial.
- Investigacion en PLN arabe: al ser un modelo de 9B ajustado en arabe con licencia permisiva, sirve como base para experimentos de fine-tuning adicional o evaluacion comparativa en tareas arabes.
- Despliegue en edge o entornos con poca memoria: las cuantizaciones Q2_K (4,0 GB) y Q4_K_S (5,5 GB) permiten ejecutar el modelo en GPUs de consumo o incluso en CPU con suficiente RAM, facilitando pruebas offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion):
  - Q2_K: ~4,0 GB de pesos; con overhead de contexto, aproximadamente 5-6 GB de VRAM/RAM.
  - Q4_K_S: ~5,5 GB de pesos; con overhead, aproximadamente 6,5-8 GB de VRAM/RAM.
  - f16: ~18,0 GB de pesos; con overhead, aproximadamente 20 GB de VRAM/RAM.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, cabria en GPUs de consumo con 8 GB o mas para cuantizaciones Q4_K_S hacia abajo (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090), aunque no hay datos oficiales de compatibilidad.
- Cabe en consumer GPU: si, para cuantizaciones Q2_K y Q4_K_S en GPUs con 8 GB o mas; la version f16 requiere hardware de mayor capacidad o uso de RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la model card indica endpoints_compatible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoria y tamano. Como referencia, se podria comparar con otros modelos de 7B-9B ajustados para arabe (por ejemplo, variantes de Jais o AceGPT), pero no se han encontrado datos en la informacion proporcionada que permitan una comparacion verificable. Por tanto, la comparativa se considera no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hexa-1-9B-Arabic-Instruct-GGUF | no disponible (orientativo 9B) | no disponible | no disponible | apache-2.0 | GGUF (este repo) |
| Alternativas de 7B-9B en arabe | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; todo modelo entrenado en datos conversacionales y web puede reflejar sesgos de esos corpus.
- Riesgo de alucinacion: no cuantificado; como modelo de lenguaje generativo, puede producir informacion incorrecta o inventada, especialmente fuera de dominio.
- Limitaciones de contexto o idioma: el modelo esta etiquetado exclusivamente para arabe (ar); su rendimiento en otros idiomas no esta garantizado. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, con obligacion de incluir la licencia y avisos de cambios; no se describen restricciones adicionales.
- Caveats para produccion: las cuantizaciones Q2_K y similares de baja precision degradan la calidad de generacion; para produccion se recomienda Q4_K_S o superior. No hay benchmarks publicados que respalden el rendimiento en tareas concretas. La cuantizacion es estatica (sin imatrix), lo que puede implicar menor calidad en comparacion con cuantizaciones pesadas por importancia.
- El recuento de parametros del identificador (9B) no esta verificado en la informacion proporcionada; no se deben inferir requisitos de hardware a partir de ese dato sin confirmacion.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Hexa-1-9B-Arabic-Instruct-GGUF
- Modelo base: https://huggingface.co/HexaAiCompany/Hexa1-9B-Arabic-Instruct
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Hexa-1-9B-Arabic-Instruct-GGUF
- Dataset: https://huggingface.co/datasets/AdaMLLab/smolkalam-arabic-conversational-sft
- Dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- FAQ de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
