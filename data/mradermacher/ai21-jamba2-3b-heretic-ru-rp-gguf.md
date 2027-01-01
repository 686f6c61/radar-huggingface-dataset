# mradermacher/AI21-Jamba2-3B-heretic-ru-rp-GGUF

## Resumen
AI21-Jamba2-3B-heretic-ru-rp-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del punto de control bypassing-everything/AI21-Jamba2-3B-heretic-ru-rp, una variante del modelo Jamba 2 de AI21 Labs. El modelo conserva la nomenclatura del Jamba 2 de 3.000 millones de parametros y se distribuye en formato GGUF pensado para ejecucion local y compatible con endpoints. El repositorio include doce variantes de cuantizacion entre 1,3 GB y 6,2 GB, lo que hace posible desplegarlo en GPUs de consumo.

El principal atractivo del modelo es el tamano: aproximadamente 3.000 millones de parametros con licencia no disponible en los metadatos y la promesa de una arquitectura hibrila heredada de Jamba (transformer con memoria de estado). Los sufijos "heretic" y "ru-rp" apuntan a un ajuste orientado a reducir censura y a generar contenido en ruso y role-playing, aunque la model card solo declara el idioma ingles.

El repositorio se ha creado y actualizado el mismo dia (2027-01-01) y no registra descargas ni likes, lo que indica una publicacion reciente. Es una base cuantizada, no un modelo nuevo: la evaluacion tecnica debe remitirse al punto de control original de bypassing-everything, cuyos datos de entrenamiento no se detallan aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (nombre de modelo sugiere familia Jamba 2 hibrila) |
| Parametros totales | 3.029.337.472 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (declarado en la tarjeta) |
| Licencia | no disponible |
| Formato de pesos | GGUF (generado desde safetensors/transformers) |

Tamano de cada cuantizacion (segun la model card):

| Tipo | Tamano (GB) | Nota |
|---|---:|---|
| Q2_K | 1,3 | |
| Q3_K_S | 1,5 | |
| Q3_K_M | 1,6 | calidad inferior segun el autor |
| Q3_K_L | 1,6 | |
| IQ4_XS | 1,8 | |
| Q4_K_S | 1,9 | rapido, recomendado |
| Q4_K_M | 1,9 | rapido, recomendado |
| Q5_K_S | 2,2 | |
| Q5_K_M | 2,3 | |
| Q6_K | 2,6 | muy buena calidad |
| Q8_0 | 3,3 | rapido, mejor calidad |
| f16 | 6,2 | 16 bpw |

Tamano total del repositorio: 26,9 GB.

## Arquitectura y entrenamiento
No hay informacion tecnica especifica en la model card sobre la arquitectura. El nombre del modelo indica que se deriva de Jamba 2 de AI21 Labs (familia con arquitectura hibrila de transformer y capas de espacio de estado en el Jamba original), pero la tarjeta no detalla el numero de capas, la cabeza de atencion, la dimension de estado ni el contexto nativo.

Tampoco se especifican los datos de entrenamiento: no se reportan tokens, composicion del corpus, procedimiento de ajuste (SFT, DPO, RLHF) ni metodos de alineacion. Los sufijos del nombre ("heretic" y "ru-rp") sugieren un ajuste orientado a atenuar restricciones de rechazo y a potenciar la generacion en ruso y el role-playing, pero no existen detalles publicados sobre ese proceso, su intensidad ni su evaluacion. Esta ficha no puede verificar tales afirmaciones.

## Capacidades
- Generacion de texto en ingles (unico idioma declarado), con perfil conversacional segun los tags del Hub ("conversational").
- Inferencia local via GGUF y compatibilidad con endpoints (tag "endpoints_compatible").
- Formato de chat conversacional, coherente con el sufijo "rp" y la lista de cuantizaciones estaticas.
- Posible capacidad multilingue (el sufijo "ru" apunta a ruso), no confirmada en metadatos.
- No se documentan capacidades de razonamiento extendido, uso de herramientas, agentes, vision ni audio.
- Etiquetas think: no mencionadas en la tarjeta.

## Casos de uso
- Ejecucion local en portatil: con Q4_K_S o Q4_K_M (1,9 GB) el modelo cabe en cualquier GPU de 4 GB o en CPU, lo que permite iniciar un asistente conversacional sin infraestructura.
- Prototipado rapido de chatbots en ingles: los tags "conversational" y "endpoints_compatible" facilitan montar una API local con llama.cpp o Ollama para pruebas de flujo.
- Personajes y role-playing: el sufijo "heretic-ru-rp" sugiere un ajuste para conversacion de personajes, probablemente con menor tasa de rechazo que el modelo base.
- Procesamiento de texto en entornos con privacidad estricta: al correr en una maquina local con GGUF (hasta Q2_K de 1,3 GB), los datos no salen del host.
- Base para cuantizacion o fine-tuning posterior: al tratarse de un checkpoint de approximately 3.000 millones de parametros, se puede reentrenar con LoRA sobre el punto original de bypassing-everything.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio ofrece doce variantes que permiten medir la degradacion de calidad entre Q2_K y f16 sobre una misma base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

No se reportan datos de MMLU, HumanEval, GSM8K, perplexity comparativa ni evaluaciones de calidad entre cuantizaciones para este modelo.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 1,5 GB (Q2_K) y 3,6 GB (Q8_0); f16 requiere大约 6,5 GB.
- GPU recomendadas: cualquier GPU con >= 4 GB para cuantizaciones Q4/Q5; RTX 3060, RTX 4060 o superiores permiten cargar Q6_K o Q8_0 completos en VRAM.
- Cabe en GPUs de consumo: si, incluso en GTX 1650 de 4 GB con Q4_K_S; con Q2_K funciona en GPUs de 2 GB o en modo CPU.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python; el tag "endpoints_compatible" indica compatibilidad con servidores tipo OpenAI.
- Latencia y throughput estimados: no disponibles; dependen de hardware y cuantizacion.
- En CPU: tamaños de 1,3 a 3,3 GB permiten inferencia en portatil; el modelo f16 (6,2 GB) requiere al menos 8 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/AI21-Jamba2-3B-heretic-ru-rp-GGUF | 3,03 B | no disponible | GGUF | no disponible | Hugging Face (0 descargas) |
| bypassing-everything/AI21-Jamba2-3B-heretic-ru-rp | 3,03 B | no disponible | safetensors | no disponible | Hugging Face (modelo base) |
| Jamba 2 de AI21 Labs (version 3B) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos consolidados de otros modelos separados de la misma categoria en la informacion proporcionada. La unica comparativa directa posible es con el checkpoint original sin cuantizar, que sirve como referencia de calidad maxima con 6,2 GB en f16.

## Limitaciones y advertencias
- Licencia no disponible: es imprescindible localizar la licencia del modelo base antes de cualquier uso comercial; no se puede asumir permiso de uso comercial.
- El sufijo "heretic" indica un ajuste orientado a reducir el rechazo, lo que aumenta el riesgo de contenido no deseado o inapropiado en produccion.
- El sufijo "ru-rp" sugiere capacidad en ruso, pero los metadatos solo declaran en: el rendimiento real en ruso no esta verificado.
- No hay benchmarks publicados: no se puede comparar calidad frente al modelo base ni entre cuantizaciones con datos objetivos.
- Las cuantizaciones Q2_K y Q3_K degradan notablemente la calidad (segun las notas de la propia tarjeta); para produccion se recomienda Q4_K_M o superior.
- Riesgo de alucinacion no cuantificado; el entorno de role-playing puede amplificar respuestas plausibles pero incorrectas.
- Cero descargas y likes en el Hub: no existe validacion comunitaria que respalde el checkpoint.
- El repositorio no detalla el dataset de entrenamiento, el procedimiento de ajuste ni si aplica seguridad o filtrado de contenido.

## Enlaces
- Hugging Face: https://huggingface.co/mradermacher/AI21-Jamba2-3B-heretic-ru-rp-GGUF
- Modelo base: https://huggingface.co/bypassing-everything/AI21-Jamba2-3B-heretic-ru-rp
- Pagina de cuantizaciones del autor: https://hf.tst.eu/model#AI21-Jamba2-3B-heretic-ru-rp-GGUF
- Guia general de uso de GGUF (referencia del autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa proveedora de la infraestructura: https://www.nethype.de/
