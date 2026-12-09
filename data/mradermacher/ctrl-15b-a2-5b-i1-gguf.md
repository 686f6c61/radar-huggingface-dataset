# mradermacher/CTRL-15B-A2.5B-i1-GGUF

## Resumen

CTRL-15B-A2.5B-i1-GGUF es la versión cuantizada en formato GGUF del modelo CTRL-15B-A2.5B, desarrollado originalmente por expedient-ai. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, disenado especificamente para contextos largos y conversacion en ingles. La cuantizacion corre a cargo de mradermacher, un conocido generador de quants de la comunidad, que ofrece una amplia gama de niveles de compresion con calibracion imatrix para maximizar la calidad en cada tamano.

La relevancia de esta ficha radica en que la version GGUF permite ejecutar un modelo MoE de 15B totales con solo 2.5B activos en hardware de consumo, manteniendo una ventana de contexto extendida. Esto lo convierte en una opcion atractiva para despliegues locales donde el coste computacional por token es critico, ya que la activacion dispersa reduce drasticamente los requisitos de computo frente a un modelo denso de 15B.

El modelo base fue entrenado sobre el dataset NousResearch/arete-data-pairs, orientado a pares conversacionales, y se distribuye bajo licencia Apache 2.0. La version cuantizada mantiene esa licencia permisiva, lo que facilita su uso comercial y su integracion en pipelines de produccion sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 15.002.556.640 |
| Parametros activos | aproximadamente 2.500 millones (segun denominacion A2.5B) |
| Longitud de contexto | no disponible (etiquetado como long-context en la model card) |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base CTRL-15B-A2.5B emplea una arquitectura de tipo Mixture of Experts, en la que cada token activa aproximadamente 2.500 millones de parametros de un total de 15.000 millones. Esta dispersion reduce el coste de inferencia por token en comparacion con un modelo denso del mismo tamano total, manteniendo una capacidad de representacion elevada. La model card etiqueta el modelo como "long-context", lo que indica que fue disenado o ajustado para manejar secuencias extensas, aunque la longitud exacta de contexto no se especifica en la informacion disponible.

El entrenamiento se realizo sobre el dataset NousResearch/arete-data-pairs, compuesto por pares conversacionales. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni sobre si se aplicaron fases de RLHF o DPO. La model card del repositorio cuantizado no incluye detalles adicionales sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion i1 utiliza calibracion imatrix, que ajusta los pesos de cuantizacion en funcion de la importancia de cada tensor, mejorando la calidad frente a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento y respuesta a instrucciones dentro de un contexto conversacional.
- Capacidad de manejar contextos largos (etiqueta long-context), adecuada para documentos extensos o historiales de conversacion prolongados.
- Inferencia eficiente gracias a la activacion dispersa MoE (2.5B activos), lo que reduce el coste por token.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en ingles con un coste computacional reducido gracias a sus 2.5B parametros activos, lo que permite ejecutarlo en estaciones de trabajo sin GPU de datacenter.
- Procesamiento de documentos largos: la etiqueta long-context sugiere que puede resumir o extraer informacion de textos extensos, aunque la longitud exacta debe validarse empiricamente antes de desplegarlo en produccion.
- Chatbot de atencion al cliente en ingles: su naturaleza conversacional y su licencia Apache 2.0 permiten integrarlo en sistemas de soporte sin restricciones comerciales, manteniendo costes de inferencia bajos por la activacion dispersa.
- Generacion de codigo asistida: aunque no se documenta un rendimiento especifico en codigo, el modelo puede emplearse en tareas de autocompletado y explicacion de fragmentos, con la ventaja de su bajo coste por token en comparacion con modelos densos de 15B.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q4_K_M (9.2 GB) o i1-Q5_K_M (10.8 GB) caben en GPUs de consumo con 12-16 GB de VRAM, lo que permite ejecutar un MoE de 15B en equipos locales para prototipado y desarrollo.
- Investigacion sobre arquitecturas MoE: el modelo sirve como banco de pruebas para estudiar el equilibrio entre parametros totales y activos en tareas conversacionales, gracias a la disponibilidad de multiples niveles de cuantizacion que permiten analizar el impacto de la compresion en la calidad.
- Fine-tuning ligero sobre datos propios: la licencia Apache 2.0 y el formato GGUF facilitan adaptaciones mediante LoRA o QLoRA en entornos con recursos limitados, aprovechando la base conversacional del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: desde 3.3 GB (i1-IQ1_S) hasta 12.4 GB (i1-Q6_K). La cuantizacion recomendada i1-Q4_K_M ocupa 9.2 GB y la i1-Q5_K_M 10.8 GB.
- GPU recomendadas: para las cuantizaciones de 9-11 GB, una RTX 4070 Ti Super, RTX 4080 o RTX 4090 (16-24 GB) son suficientes. Para las cuantizaciones mas bajas (3-6 GB), una RTX 3060 de 12 GB o incluso GPUs de 8 GB pueden ejecutar el modelo.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones. Las versiones IQ2 e IQ3 caben en GPUs de 8 GB; las Q4 y Q5 requieren 10-12 GB; la Q6_K requiere al menos 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). Para el modelo base en safetensors, vLLM o TGI si se dispone de soporte MoE para esta arquitectura.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El throughput dependera del numero de parametros activos (2.5B) y del ancho de banda de memoria de la GPU; en una RTX 4090 se espera un rendimiento notablemente superior al de un modelo denso de 15B, pero no se dispone de cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| CTRL-15B-A2.5B (este) | 15.0B | ~2.5B | no disponible (long-context) | Apache 2.0 | GGUF, safetensors |
| Mixtral 8x7B | 46.7B | ~12.9B | 32K | Apache 2.0 | GGUF, safetensors |
| Qwen1.5-MoE-A2.7B | 14.3B | ~2.7B | 32K | Apache 2.0 | GGUF, safetensors |
| DeepSeek-MoE-16B | 16.4B | ~2.8B | 4K | DeepSeek License | safetensors |

La comparativa se basa en caracteristicas publicas de modelos de la misma categoria (MoE de ~15B totales con ~2.5-2.8B activos). No se dispone de datos de rendimiento comparativo del modelo CTRL-15B-A2.5B frente a estas alternativas, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un dataset conversacional en ingles, puede heredar sesgos de dicha fuente.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad para este modelo.
- Limitaciones de contexto o idioma: el modelo esta orientado al ingles y la longitud exacta de contexto no se especifica, por lo que debe validarse antes de usarlo con secuencias muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre que se mantenga el aviso de licencia y la atribucion correspondiente.
- Caveats para produccion: las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion. La informacion sobre soporte de tool calling y agentes no esta disponible, por lo que no debe asumirse su funcionamiento sin pruebas previas. El repositorio cuantizado tiene un tamano de 168.6 GB, lo que implica descargar solo el fichero de la cuantizacion deseada.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/CTRL-15B-A2.5B-i1-GGUF
- Modelo base: https://huggingface.co/expedient-ai/CTRL-15B-A2.5B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/CTRL-15B-A2.5B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#CTRL-15B-A2.5B-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
