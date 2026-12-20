# mradermacher/Euphoria-9B-Base-GGUF

## Resumen

Euphoria-9B-Base-GGUF es la version cuantizada en formato GGUF del modelo base ProjectEuphoria/Euphoria-9B-Base, un modelo de lenguaje de 8.953.803.264 parametros (aproximadamente 9B) especializado en escritura creativa mediante continued pretraining sobre el corpus ProjectEuphoria/Euphoria-Writing-Corpus-70M. La cuantizacion ha sido realizada por mradermacher, un autor conocido en el ecosistema de cuantizaciones GGUF para llama.cpp y derivados.

El modelo esta disenado para generacion de texto en ingles con enfasis en escritura creativa, y se distribuye en multiples niveles de cuantizacion que van desde Q3_K_L (5,1 GB) hasta f16 (18,0 GB), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo hasta estaciones de trabajo. El repositorio incluye tambien ficheros mmproj (multi-modal supplement) en Q8_0 y f16, lo que sugiere soporte para proyeccion multimodal en el modelo base.

Su relevancia actual radica en que ofrece una alternativa cuantizada y ligera para tareas de escritura creativa en ingles, con un peso de 5,5 GB en Q4_K_S que cabe en GPUs de consumo de gama media-alta, y con compatibilidad con endpoints y herramientas del ecosistema GGUF. La licencia no esta especificada en la informacion disponible, lo que supone una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido por el formato GGUF y la libreria transformers) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_L, Q4_K_S, f16 (listados en la tabla de quants proporcionados); el comentario de metadatos menciona ademas Q2_K, Q3_K_M, Q3_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS y x-f16, aunque no todos aparecen en la tabla de ficheros |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Por el formato GGUF, la libreria transformers y el tamano de ~9B parametros, se trata presumiblemente de un transformer decoder-only, pero no se confirma en la model card. El modelo ha sido sometido a continued pretraining sobre el dataset ProjectEuphoria/Euphoria-Writing-Corpus-70M, un corpus orientado a escritura creativa, segun las etiquetas `creative-writing` y `continued-pretraining`.

No se dispone de datos sobre el numero total de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o instruction tuning. El modelo se etiqueta como `base` y `conversational`, lo que sugiere que puede usarse en conversacion, aunque no se especifica si ha recibido alineamiento. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, con especializacion en escritura creativa (ficcion, narrativa, prosa) segun las etiquetas del modelo.
- Capacidad conversacional (etiqueta `conversational`).
- Soporte multimodal potencial: el repositorio incluye ficheros mmproj-Q8_0 y mmproj-f16 descritos como "multi-modal supplement", lo que indica que el modelo base podria aceptar entradas de vision, aunque no se detalla en la model card.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Generacion de ficcion y narrativa: el modelo ha sido entrenado con continued pretraining sobre un corpus de escritura creativa de 70M, por lo que es adecuado para generar relatos, dialogos y prosa en ingles con estilo literario.
- Asistencia a escritores en borradores: con 5,5 GB en Q4_K_S, puede ejecutarse en local en una GPU de consumo para iterar sobre textos sin depender de la nube.
- Prototipado de chatbots conversacionales en ingles: la etiqueta `conversational` y la compatibilidad con endpoints permiten integrarlo en backends de chat para pruebas de concepto.
- Generacion de contenido para videojuegos o mundos narrativos: su enfasis en escritura creativa lo hace util para descripciones de personajes, misiones y dialogos.
- Experimentacion academica con continued pretraining: al estar disponible el modelo base y sus cuantizaciones, sirve como punto de partida para investigar tecnicas de adaptacion a dominios creativos.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q3_K_L (5,1 GB) y Q4_K_S (5,5 GB) permiten inferencia en GPUs de 8 GB o incluso en CPU con llama.cpp, para tareas de generacion de texto sin requisitos de baja latencia.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece varios niveles (Q3_K_L, Q4_K_S, f16) para comparar calidad y rendimiento en tareas de escritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano de los ficheros GGUF y el overhead tipico de llama.cpp):
  - Q3_K_L (5,1 GB): ~6-7 GB de VRAM.
  - Q4_K_S (5,5 GB): ~6,5-7,5 GB de VRAM.
  - f16 (18,0 GB): ~19-20 GB de VRAM.
- GPU recomendadas:
  - Q4_K_S: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 (holgada).
  - f16: A100 40 GB, H100, o GPUs de 24 GB como RTX 3090/4090 con margen ajustado.
- Cabe en GPU de consumo: si, en Q3_K_L y Q4_K_S en GPUs de 8-12 GB; f16 requiere GPU profesional o de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama (a partir de GGUF), y servidores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors, pero esta version GGUF esta orientada a llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Euphoria-9B-Base-GGUF | ~9B | no disponible | no disponible | GGUF | Especializado en escritura creativa, solo ingles |
| Modelos base de ~9B (p. ej. Llama-3.1-8B, Mistral-7B) | 7-8B | 8K-128K (segun modelo) | variable (Llama Community, Apache 2.0) | safetensors, GGUF | Generales, multilingues, con benchmarks publicados |
| Qwen2.5-7B | 7B | 128K | Apache 2.0 | safetensors, GGUF | Multilingue, con benchmarks publicados |

No se han identificado modelos comparables especificos de escritura creativa en la informacion proporcionada; la comparativa con modelos generales es orientativa y no se basa en datos de rendimiento de Euphoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar el modelo base ProjectEuphoria/Euphoria-9B-Base antes de usarlo en produccion.
- Solo soporta ingles, lo que limita su uso en entornos multilingues.
- Modelo base: al etiquetarse como `base`, es probable que no este alineado con instrucciones ni con preferencias humanas, por lo que puede requerir fine-tuning o prompting cuidadoso para tareas conversacionales.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; como modelo generativo de ~9B, es esperable que alucine en tareas factuales.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que dificulta planificar aplicaciones con documentos largos.
- Cuantizaciones: las cuantizaciones de baja precision (Q3_K_L) pueden degradar la calidad de la prosa; se recomienda Q4_K_S o superior para escritura creativa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion comunitaria del modelo.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Euphoria-9B-Base-GGUF
- Modelo base: https://huggingface.co/ProjectEuphoria/Euphoria-9B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Writing-Corpus-70M
- Pagina de resumen de cuantizaciones del autor: https://hf.tst.eu/model#Euphoria-9B-Base-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
