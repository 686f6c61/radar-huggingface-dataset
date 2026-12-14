# mradermacher/Qwen4-35B-A3B-Unbound-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-GGUF es la version cuantizada en formato GGUF del modelo nokeepai/Qwen4-35B-A3B-Unbound, una variante afinada (fine-tune) del modelo Qwen4 en configuracion MoE (Mixture of Experts) con 35B de parametros totales y aproximadamente 3B activos por token. La cuantizacion ha sido realizada por mradermacher, un conocido creador de quants GGUF para modelos open source, y publicada bajo licencia Apache 2.0.

El modelo base pertenece a la familia Qwen4 de Alibaba y ha sido adaptado por nokeep-labs como variante "Unbound", orientada a casos de uso sin censura (uncensored), generacion creativa, roleplay, tool calling, programacion y razonamiento multilingue. Los tags de la model card indican soporte para modo thinking, es decir, etiquetas think para razonamiento explicito, y capacidades multimodales, evidenciadas por la presencia de ficheros mmproj en el repositorio.

La relevancia actual de esta ficha radica en que ofrece una via de despliegue local en hardware de consumo mediante cuantizaciones que van desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), con opciones recomendadas como Q4_K_M (36,7 GB) que equilibran calidad y velocidad. El repositorio acumula 6.453 descargas, lo que indica adopcion activa en la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 56.376.690.560 (metadatos Hub; el nombre del modelo indica 35B) |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer con capas de mezcla de expertos (MoE), lo que permite activar solo una fraccion de los parametros por token (aproximadamente 3B activos de 35B totales). Esta configuracion reduce el coste computacional en inferencia manteniendo la capacidad representacional de un modelo denso de mayor tamano. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La variante "Unbound" de nokeep-labs sugiere un afinado orientado a eliminar restricciones de contenido (uncensored) y potenciar tareas creativas y de roleplay. Los tags del modelo tambien mencionan soporte para tool calling, coding y thinking, lo que indica que el modelo base incorpora capacidades de razonamiento explicito mediante etiquetas think y puede invocar herramientas externas. La cuantizacion realizada por mradermacher es estatica (static quants), sin cuantizacion ponderada por imatrix, aunque existe un repositorio separado con quants i1 en https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-i1-GGUF.

## Capacidades

- Generacion de texto en ingles, chino y otros idiomas (multilingue).
- Razonamiento explicito mediante modo thinking (etiquetas think).
- Programacion y generacion de codigo.
- Tool calling y function calling.
- Capacidades multimodales (vision) segun los ficheros mmproj incluidos.
- Escritura creativa y roleplay, potenciados por el afinado "Unbound" sin censura.
- Razonamiento multi-paso y soporte para agentes.
- Conversacion multi-turno.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y, gracias a su soporte multilingue (ingles, chino y otros), atender usuarios en distintos idiomas con un unico despliegue. Su naturaleza MoE reduce el coste por token frente a un modelo denso equivalente.
- Generacion de codigo en produccion: soporta tool calling, lo que permite integrarlo en pipelines de CI/CD para autocompletar codigo, generar tests o invocar herramientas de analisis estatico.
- Agentes autonomos y razonamiento multi-paso: el modo thinking y el soporte de function calling lo hacen adecuado para orquestar agentes que descomponen tareas complejas en pasos y llaman a APIs externas.
- Analisis de imagenes y documentos: los ficheros mmproj-Q8_0 y mmproj-f16 habilitan entrada multimodal, util para extraer informacion de capturas, diagramas o documentos escaneados.
- Escritura creativa y roleplay: el afinado "Unbound" sin censura lo orienta a generacion de narrativa, dialogos de personajes y contenido creativo sin las restricciones tipicas de modelos alineados.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (36,7 GB) y Q5_K_M (41,6 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta o en servidores con VRAM moderada, sin depender de APIs en la nube.
- Prototipado rapido de asistentes multilingues: al soportar ingles, chino y otros idiomas, sirve para validar productos conversacionales antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~25,7 GB; Q3_K_M ~29,6 GB; Q4_K_S ~35,3 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. A estas cifras hay que sumar el overhead de contexto KV cache, que depende de la longitud de contexto configurada.
- GPU recomendadas: para Q4_K_M se necesita una GPU con al menos 40 GB de VRAM (A100 40GB, A6000 48GB, RTX 6000 Ada 48GB) o varias GPUs de consumo en paralelo. Para Q2_K o Q3_K_S puede caber en una RTX 4090 (24 GB) solo si se reparte entre GPU y RAM del sistema.
- Cabe en consumer GPU: si, en configuraciones multi-GPU (por ejemplo, dos RTX 4090) o mediante offloading parcial a RAM del sistema con llama.cpp. En una unica RTX 4090 de 24 GB no cabe completo ni en Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF experimental), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles. Al ser un modelo MoE con ~3B activos, el throughput por token deberia ser notablemente superior al de un modelo denso de 35B, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-GGUF (este) | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Variante uncensored, multimodal, thinking |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | 35B totales / ~3B activos | No disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| mradermacher/Qwen4-35B-A3B-Unbound-i1-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF (imatrix) | Quants ponderados por imatrix, mayor calidad por tamano |
| Qwen4-35B-A3B (familia oficial) | 35B totales / ~3B activos | No disponible | Apache 2.0 | safetensors | Version oficial sin afinado uncensored |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Al ser una variante "uncensored", el modelo puede generar contenido que otros modelos alineados rechazarian; en produccion conviene aplicar filtros de salida y politicas de contenido.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con ventanas largas.
- El numero de parametros reportado en los metadatos del Hub (56.376.690.560) no coincide con el nombre del modelo (35B); conviene verificar el tamano real antes de dimensionar hardware.
- La licencia Apache 2.0 permite uso comercial, pero el afinado "Unbound" puede incluir datos o comportamientos que requieran revision legal segun el caso de uso.
- El repositorio ocupa 413 GB, lo que implica descargar solo los ficheros de la cuantizacion deseada y no el repositorio completo.
- No se han publicado resultados de benchmarks, por lo que no es posible validar el rendimiento frente a alternativas.
- El modelo esta orientado principalmente a ingles y chino; el soporte en otros idiomas puede ser desigual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Quants i1 (imatrix): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Qwen4-35B-A3B-Unbound-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del cuantizador: https://www.nethype.de/
