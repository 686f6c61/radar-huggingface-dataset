# mradermacher/Breshna-ABI-12B-GGUF

## Resumen

Breshna-ABI-12B-GGUF es la distribucion en formato GGUF de Breshna-ABI-12B, un modelo bilingue pastun-ingles de 12 000 millones de parametros etiquetado como familia Gemma 4 y afinado mediante LoRA y SFT sobre el modelo base nassimjp/Breshna-ABI-12B. La cuantizacion la realiza mradermacher, un editor habitual de pesos GGUF, y esta pensada para su uso con llama.cpp, Ollama y cualquier runtime compatible con GGUF, incluyendo endpoints compatibles con la API de OpenAI.

El modelo resuelve el hueco de modelos conversacionales de calidad en pastun (ps), un idioma con muy poca representacion en modelos abiertos. Es relevante para desarrolladores que necesitan desplegar asistencia en pastun en entornos con recursos limitados: las cuantizaciones Q4 van de 7,1 a 7,5 GB y caben en GPUs de consumo, mientras que las versiones Q8_0 alcanzan 12,8 GB. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

El repositorio incluye tambien ficheros mmproj (multi-modal supplement) en f16 y Q8_0, que apuntan a soporte de entrada multimodal en el modelo base, aunque la model card no detalla que modalidades cubre. El modelo registra 3050 descargas en dos dias desde su publicacion el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun etiquetas), afinado con LoRA y SFT |
| Parametros totales | 12B (segun el nombre del modelo; alcance no verificado por el recuento de parametros) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Static: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en f16 y Q8_0. Tambien disponibles quants imatrix en mradermacher/Breshna-ABI-12B-i1-GGUF |
| Idiomas soportados | Pastun (ps), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para multimodal), convertido desde el checkpoint HF en transformers |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no describe la arquitectura interna del modelo base. Las etiquetas indican "gemma4" como familia arquitectonica, "lora" y "sft" como metodos de afinado, y "unsloth" como framework empleado en el entrenamiento. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. El unico dato tecnico adicional es que la fuente es un checkpoint en formato transformers (convert_type: hf) del que se derivan las cuantizaciones static.

La cuantizacion aplicada es "v2" con tensor quantisation activada (output_tensor_quantised: 1), en la linea habitual de mradermacher. Ademas de las cuantizaciones static de este repositorio, el autor ofrece cuantizaciones ponderadas por imatrix en un repositorio hermano, que suelen ofrecer mejor perplejidad a igual tamano que las static en niveles bajos. La presencia de ficheros mmproj sugiere que el modelo base incorpora un proyector multimodal, pero no hay informacion detallada sobre su arquitectura ni sobre el entrenamiento de esa parte.

## Capacidades

- Generacion de texto conversacional en pastun e ingles, con interfaz de chat (tag conversational y endpoints_compatible).
- Traduccion y mezcla de idiomas pastun-ingles dentro de una misma conversacion, segun los idiomas declarados.
- Procesamiento potencial de entradas multimodales: el repo incluye ficheros mmproj-f16 y mmproj-Q8_0, aunque la model card no detalla las modalidades soportadas.
- Razonamiento y codigo: no se documentan capacidades especificas ni benchmarks que las respalden.
- Tool calling y function calling: no documentados en la model card.
- Modo "thinking" o etiquetas think: no documentado.

## Casos de uso

- Atencion al cliente en pastun: el modelo puede gestionar conversaciones de chat bilingues pastun-ingles en un runtime llama.cpp u Ollama, siendo una de las pocas opciones abiertas de 12B con entrenamiento especifico en este idioma.
- Traduccion pastun-ingles en aplicaciones web: integrado mediante la API compatible con OpenAI que anuncian los endpoints, sirve para traducir contenido de usuario en formularios y mensajes en tiempo real con cuantizaciones Q4 de 7,1 GB.
- Despliegue en hardware de consumo para ONGs y proyectos de educacion en Afghanistan: las cuantizaciones Q3_K_M (6,2 GB) y Q4_K_S (7,1 GB) caben en GPUs consumer de 8-12 GB, lo que permite entornos sin acceso a GPUs de datacenter.
- Asistentes conversacionales locales sin conexion: con IQ4_XS (6,8 GB) o Q4_K_M (7,5 GB) se ejecuta en portatiles con GPU dedicada, util en zonas con conectividad intermitente.
- Generacion aumentada por recuperacion (RAG) sobre documentos en pastun: combinando el modelo con una base vectorial y llama.cpp, se pueden construir asistentes de consulta documental bilingues, siempre que se valide el comportamiento con prompts largos (contexto no documentado).
- Fine-tuning posterior y evaluacion: la licencia Apache 2.0 y la disponibilidad de pesos en GGUF permiten experimentar con destilacion, LoRA adicional o evaluaciones comparativas bilingues sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano de fichero y overhead de KV cache): Q2_K ~5,5 GB; Q4_K_M ~8 GB; Q8_0 ~13-14 GB.
- GPU recomendadas para Q8_0: RTX 4090 (24 GB), A100 40 GB, H100; para Q4_K_M: RTX 4070/4080/4090, RTX 3060 12 GB con margen ajustado.
- Cabe en GPU consumer: si, con cuantizaciones Q4_K_S/Q4_K_M en GPUs de 8-12 GB; Q3 e inferiores en GPUs de 6-8 GB. No incluimos datos de ancho de banda ni throughput porque no estan publicados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime GGUF; la tag endpoints_compatible indica compatibilidad con APIs de estilo OpenAI. Las cuantizaciones imatrix estan en el repo hermano i1-GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breshna-ABI-12B-GGUF | 12B (no verificado) | ps, en | No disponible | Apache 2.0 | GGUF static + imatrix, HF libre |
| Breshna-ABI-12B (base) | 12B (no verificado) | ps, en | No disponible | Apache 2.0 | Checkpoint HF en transformers |
| Modelos Gemma 4 de 12B genericos | No disponible | Multiidioma, pastun limitado | No disponible | Licencia Gemma (no disponible en detalle) | HF libre |
| Otros modelos abiertos centrados en pastun | No disponible | ps | No disponible | No disponible | No disponible |

No hay datos publicados para comparar rendimiento con alternativas especificas. Los modelos de la familia Gemma son el referente arquitectonico mas directo, pero el pastun es un idioma de bajos recursos y las alternativas abiertas especificas no estan documentadas en esta informacion.

## Limitaciones y advertencias

- El tamaño de 12B y los parametros provienen del nombre y las etiquetas; el propio repo advierte de que el recuento de parametros no esta verificado.
- La model card no documenta datos de entrenamiento, contexto, ni evaluacion, por lo que la calidad en pastun y en razonamiento no puede acreditarse a priori.
- Al ser un modelo orientado a un idioma de bajos recursos, cabe esperar sesgos dependientes del corpus de entrenamiento y riesgo de alucinacion; conviene validar con pruebas propias por dominio.
- Riesgo de contaminacion de idiomas en respuestas si el prompt mixea pastun e ingles; la evaluacion debe hacerse idioma por idioma.
- No hay confirmacion de soporte multilingue mas alla de ps y en.
- La licencia Apache 2.0 no presenta restricciones conocidas para uso comercial, pero se hereda del modelo base: conviene verificar la licencia de nassimjp/Breshna-ABI-12B y del checkpoint Gemma subyacente.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la perplejidad frente a Q4/Q5, segun el grafico de referencia que incluye la propia model card.
- Compatibilidad de los ficheros mmproj: el repo los marca como "multi-modal supplement", pero sin documentacion de uso; no se garantiza su funcionamiento en todos los runtimes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Breshna-ABI-12B-GGUF
- Repositorio imatrix: https://huggingface.co/mradermacher/Breshna-ABI-12B-i1-GGUF
- Modelo base: https://huggingface.co/nassimjp/Breshna-ABI-12B
- Pagina de resumen de descargas por cuantizacion: https://hf.tst.eu/model#Breshna-ABI-12B-GGUF
- Guia de uso de GGUF (README de referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Patrocinio del autor: https://www.nethype.de/
