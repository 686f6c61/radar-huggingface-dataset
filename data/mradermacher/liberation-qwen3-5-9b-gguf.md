# mradermacher/Liberation-Qwen3.5-9B-GGUF

## Resumen

Liberation-Qwen3.5-9B-GGUF es la version cuantizada en formato GGUF del modelo Liberation-Qwen3.5-9B, un modelo de lenguaje de 9.197 millones de parametros derivado de Qwen3.5 y publicado por TeskesLab, con cuantizacion realizada por mradermacher. Se trata de un modelo ajustado por instrucciones y sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) para reducir las restricciones de contenido, etiquetado como "uncensored".

El modelo esta disenado para generacion de texto conversacional en ingles y se distribuye bajo licencia Apache 2.0. Su relevancia practica radica en que la version GGUF permite ejecutar un modelo de ~9.200 millones de parametros en hardware de consumo mediante llama.cpp, Ollama y herramientas compatibles, con opciones de cuantizacion desde Q2_K (4,1 GB) hasta f16 (18,5 GB), incluyendo suplementos multimodales mmproj.

La ficha se centra en la version GGUF; los detalles de arquitectura, entrenamiento y capacidades del modelo base no estan documentados en la informacion disponible y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base derivado de Qwen3.5; detalles de arquitectura no documentados) |
| Parametros totales | 9.197.093.888 (~9,2 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; suplementos multimodales mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion estatica); modelo base en transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base TeskesLab/Liberation-Qwen3.5-9B. Por el nombre y la ascendencia declarada (Qwen3.5), se trata de un transformer de ~9,2 mil millones de parametros, pero no se documentan en la informacion proporcionada el numero de capas, dimensiones, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

Respecto al entrenamiento, la model card solo indica que el modelo es "instruction-tuned" y que ha sido sometido a "abliteration", una tecnica que identifica y elimina direcciones de activacion asociadas al rechazo de peticiones para reducir los filtros de contenido. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion GGUF es estatica, realizada por mradermacher con la herramienta de conversion a formato GGUF; existe ademas una version con cuantizacion ponderada/imatrix en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles, con ajuste por instrucciones.
- Modo multimodal: el repositorio incluye suplementos mmproj (Q8_0 y f16) que habilitan entrada de imagenes en clientes compatibles con llama.cpp.
- Comportamiento "uncensored": el proceso de abliteration reduce los rechazos del modelo ante peticiones sensibles.
- Capacidad de razonamiento, codigo y matematicas: no documentada explicitamente en la informacion disponible; heredada presumiblemente de Qwen3.5, pero sin datos verificables.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse en un portatil con GPU de consumo usando Q4_K_M (5,9 GB), gestionando conversaciones multi-turno sin depender de APIs externas.
- Generacion de texto sin filtros en entornos de investigacion: la abliteration permite estudiar el comportamiento del modelo ante peticiones que otros modelos rechazan, util en estudios de seguridad y alineacion.
- Procesamiento de imagenes con preguntas en lenguaje natural: los suplementos mmproj permiten usar el modelo como asistente visual en clientes como llama.cpp o servidores compatibles con la API de OpenAI.
- Prototipado de chatbots de dominio especifico: al ser instruction-tuned y con licencia Apache 2.0, puede ajustarse o integrarse en productos comerciales sin restricciones de licencia.
- Inferencia en el borde (edge) y sin conexion: las cuantizaciones Q3_K_S (4,5 GB) y Q2_K (4,1 GB) permiten desplegar el modelo en equipos con 8 GB de RAM o VRAM.
- Evaluacion comparativa de tecnicas de abliteration: investigadores pueden comparar el modelo con su base Qwen3.5 original para medir el impacto de la eliminacion de rechazos en calidad y coherencia.
- Servidor de inferencia compatible con OpenAI: el repositorio esta marcado como endpoints_compatible, lo que facilita su integracion en pipelines existentes mediante llama.cpp server u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~4,1 GB; Q3_K_S ~4,5 GB; Q3_K_M ~4,9 GB; Q3_K_L ~5,3 GB; IQ4_XS ~5,5 GB; Q4_K_S ~5,6 GB; Q4_K_M ~5,9 GB; Q5_K_S ~6,6 GB; Q5_K_M ~6,8 GB; Q6_K ~7,7 GB; Q8_0 ~9,9 GB; f16 ~18,5 GB. Anadir 1-2 GB adicionales para la cache KV segun longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB o RTX 4090 24 GB para cuantizaciones Q4-Q6 con contexto amplio; A100 40/80 GB o H100 para f16 y cargas concurrentes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando Q3_K_S/Q4_K_S; en 12 GB o mas con Q4_K_M o Q5_K_M y contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama.cpp server (API compatible con OpenAI), y cualquier runtime que soporte GGUF. La version transformers del modelo base permite despliegue con vLLM o TGI, pero no para los ficheros GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Liberation-Qwen3.5-9B-GGUF | ~9,2 B | No disponible | Apache 2.0 | GGUF | Version uncensored por abliteration de Qwen3.5; solo ingles |
| Qwen3.5-9B (base original) | ~9,2 B | No disponible | No disponible | transformers / GGUF | Modelo original sin abliteration; presumiblemente con filtros de seguridad |
| TeskesLab/Liberation-Qwen3.5-9B | ~9,2 B | No disponible | Apache 2.0 | transformers (safetensors) | Modelo base sin cuantizar del que deriva esta ficha |

No se dispone de datos de benchmarks ni de comparativas oficiales con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3.5 y aplicar abliteration, puede presentar sesgos del modelo original y una menor calibracion en temas sensibles.
- Riesgo de alucinacion: no se han publicado evaluaciones; como todo modelo de ~9 B, es propenso a inventar hechos, especialmente en contextos largos o dominios especializados.
- Limitaciones de idioma: solo ingles segun los metadatos; el rendimiento en castellano no esta garantizado ni evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la abliteration puede implicar riesgos legales o reputacionales si se usa para generar contenido danino; el usuario asume la responsabilidad del uso.
- Caveat de produccion: al ser un modelo "uncensored", no es adecuado para aplicaciones orientadas al publico sin filtros adicionales; ademas, la cuantizacion Q2_K y Q3_K_M degradan notablemente la calidad segun la propia model card.
- La informacion sobre contexto, tool calling y capacidades de razonamiento no esta disponible, lo que dificulta su evaluacion para casos de uso avanzados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Liberation-Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/TeskesLab/Liberation-Qwen3.5-9B
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Liberation-Qwen3.5-9B-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Liberation-Qwen3.5-9B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
