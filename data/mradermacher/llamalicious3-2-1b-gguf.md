# mradermacher/llamalicious3.2-1B-GGUF

## Resumen

`llamalicious3.2-1B-GGUF` es la version cuantizada en formato GGUF del modelo `haveanidia/llamalicious3.2-1B`, publicada por el usuario mradermacher. Se trata de un modelo de generacion de texto de tipo conversacional con aproximadamente 1.235 millones de parametros, etiquetado con la arquitectura `llama` y obtenido mediante tecnicas de SFT (supervised fine-tuning) con las librerias Unsloth, TRL y el ecosistema transformers. El autor de las cuantizaciones no es el autor original del modelo: su aportacion es la conversion a GGUF y la generacion de distintas variantes de cuantizacion estaticas.

El modelo es relevante para desarrolladores que necesitan ejecutar un modelo conversacional pequeno en hardware modesto: al ser una arquitectura de ~1,2 B de parametros, las cuantizaciones Q2_K a Q8_0 ocupan entre 0,7 GB y 1,4 GB, lo que permite inferencia en CPU o en GPU consumer con VRAM limitada. La licencia Apache 2.0 del modelo base facilita su uso comercial. No obstante, la informacion disponible sobre datos de entrenamiento, contexto y evaluaciones es escasa: el modelo card se limita a las plantillas de cuantizacion y no documenta el proceso de entrenamiento del modelo base.

La ficha se basa en los metadatos del Hub y en la model card del repositorio GGUF, que solo describe las variantes cuantizadas. Todo dato no documentado se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | llama (etiqueta de la model card; no se detalla tipo exacto: dense/MoE) |
| Parametros totales | 1.235.814.432 (~1,2 B) |
| Parametros activos | no disponible (no indicado que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (binario) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`*.gguf`); el modelo base es transformers (safetensors presumiblemente, no verificado) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como `llama` (familia Llama) y como resultado de un proceso SFT usando `unsloth`, `trl` y `transformers`. NO se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO, ni innovaciones especificas del modelo base `haveanidia/llamalicious3.2-1B`. El autor del GGUF solo indica que las cuantizaciones estaticas se obtuvieron con `vocab_type` vacio, `convert_type: hf` y `output_tensor_quantised: 1`.

Lo que si se conoce es el flujo de cuantizacion: mradermacher indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de publicar, y que las cuantizaciones IQ (como IQ4_XS) suelen preferirse sobre cuantizaciones no-IQ de tamano similar. La cuantizacion Q4_K_M ocupa 0,9 GB y la etiqueta como "fast, recommended"; Q8_0 ocupa 1,4 GB y se indica "fast, best quality".

## Capacidades

- Generacion de texto conversacional en ingles: el modelo esta etiquetado como `conversational` y con lib idio `en`.
- Fine-tuning tipo SFT: la model card menciona `sft` y `trl`, indicando que el modelo base fue ajustado con supervision.
- Inferencia con transformers y text-generation-inference: el repositorio declara compatibilidad con `text-generation-inference` y `transformers`.
- Despliegue mediante llama.cpp / Ollama: al estar en formato GGUF, se puede usar con runtimes de llama.cpp y derivados; la model card enlaza a los README de TheBloke para detalles de uso.
- Soporte de tool calling / function calling: no disponible (no documentado en la informacion proporcionada).
- Capacidades de agentes, multi-step reasoning, vision, audio, thinking mode o etiquetas think: no disponibles (no documentadas).
- Capacidades multilingues: solo se declara ingles (`en`); no hay evidencia de soporte de castellano.

## Casos de uso

- Chat conversacional ligero en produccion: el modelo puede gestionar dialogos de turnos multiples en ingles ejecutandose en CPU o GPU de gama media, gracias a que Q4_K_M ocupa 0,9 GB, adecuado para servidores de baja capacidad.
- Prototipado de asistentes en entornos con VRAM limitada (<= 2 GB): permite validar prompts y flujos antes de pasar a modelos mayores.
- Generacion de texto en aplicaciones de borde (edge): al ser un GGUF de ~1 GB, puede integrarse en dispositivos con recursos limitados usando llama.cpp.
- Clasificacion y etiquetado de textos cortos en ingles: el modelo puede usarse como clasificador zero-shot o few-shot via prompts, siempre que se valide su calidad (no hay benchmarks).
- Rellenado de plantillas y resumenes sencillos en ingles: util para tareas de preprocesado o generacion de borradores en pipelines de datos, con revision humana obligatoria.
- Experimentacion con pipelines de text-generation-inference: el tag `text-generation-inference` y `endpoints_compatible` indica que puede desplegarse en endpoints compatibles, util para configurar un servicio de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q2_K ~0,7 GB; Q3_K_S/M/L ~0,7–0,8 GB; IQ4_XS ~0,8 GB; Q4_K_S/M ~0,9 GB; Q5_K_S/M ~1,0 GB; Q6_K ~1,1 GB; Q8_0 ~1,4 GB; f16 ~2,6 GB. Anadir margen para el contexto KV cache, no cuantificado.
- GPU recomendadas: por el tamano (~1,2 B), cabe comodamente en GPU consumer con >= 4 GB de VRAM (por ejemplo, RTX 3060, GTX 1660, series RTX 40/50 de gama baja); tambien en GPU de centro de datos (A100, H100) que estaran ampliamente sobredimensionadas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con mas de 2–4 GB de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (via Modelfile con GGUF), text-generation-inference (el repo declara endpoints compatibles), transformers con librerias de cuantizacion, y otros runtimes que consumen GGUF.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| llamalicious3.2-1B-GGUF (este) | ~1,2 B | no disponible | GGUF | apache-2.0 | Cuantizaciones estaticas Q2_K–f16 |
| Llama 3.2 1B Instruct | ~1,2 B | 128k (segun documentacion oficial de Meta; no verificada en esta ficha) | safetensors/GGUF | Llama 3.2 Community License | Categoria equivalente en tamano; referencia comun de modelos 1B |
| Qwen2.5-1.5B-Instruct | ~1,5 B | no disponible en esta ficha | safetensors/GGUF | Apache-2.0 | Alternativa multilingue de ~1,5 B |

No se han encontrado en la informacion proporcionada comparativas directas ni benchmarks que relacionen este modelo con alternativas. La comparacion con Llama 3.2 1B y Qwen2.5-1.5B se ofrece solo por categoria de tamano; no se dispone de datos de rendimiento para el modelo evaluado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar entrenado solo en ingles y sin documentacion de dataset, el riesgo de sesgos y de baja cobertura multilingue es alto.
- Riesgo de alucinacion: no evaluado; cualquier uso en produccion debe incluir validacion humana y filtros.
- Limitaciones de contexto o idioma: el modelo solo declara ingles (`en`); la longitud de contexto no esta documentada, por lo que no se recomienda asumir ventanas largas.
- Restricciones de licencia: Apache 2.0 del modelo base, que permite uso comercial, modificacion y redistribucion con atribucion; no obstante, verificar las condiciones de la licencia del modelo original `haveanidia/llamalicious3.2-1B` antes de uso en produccion.
- Caveat de cuantizacion: las cuantizaciones mas bajas (Q2_K, Q3_K_M) degradan la calidad; el autor recomienda Q4_K_M como equilibrio velocidad/calidad. No habia cuantizaciones imatrix ponderadas disponibles en el momento de la publicacion.
- El repositorio es una cuantizacion de terceros: el autor mradermacher no es el creador original del modelo; la informacion sobre datos de entrenamiento y evaluacion del modelo base es muy escasa.
- En la model card no se documentan chats template, tokens especiales ni parametros recomendados de generacion; habra que revisar la configuracion del modelo base.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/mradermacher/llamalicious3.2-1B-GGUF
- Modelo base: https://huggingface.co/haveanidia/llamalicious3.2-1B
- Pagina de resumen y descargas de mradermacher: https://hf.tst.eu/model#llamalicious3.2-1B-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa de soporte del cuantizador: https://www.nethype.de/
