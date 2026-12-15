# mradermacher/Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF

## Resumen

Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF es la version cuantizada en formato GGUF del modelo Qwen3.8-27B-RP-Uncensored-Abliterated, un modelo denso de 27.000 millones de parametros derivado de la familia Qwen3.8 y adaptado por el usuario master-is-six para roleplay, escritura creativa y uso sin restricciones de rechazo. La cuantizacion la firma mradermacher, un conocido generador de quants GGUF para llama.cpp. El modelo base esta etiquetado como multimodal (VLM), denso y con licencia Apache 2.0.

El modelo ha sido sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) y post-entrenamiento orientado a roleplay y escritura creativa, con soporte declarado para frontends como SillyTavern. Su relevancia actual radica en que ofrece una alternativa sin censura de un modelo de 27B con licencia permisiva, ejecutable en hardware de consumo mediante cuantizacion GGUF.

La ficha se centra en el repositorio GGUF; muchos detalles del modelo base (contexto, datos de entrenamiento, benchmarks) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiquetado como multimodal/VLM en los tags) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) y chino (zh) segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en formato Hugging Face |
| Tamano del repo | 189,8 GB (incluye todos los quants) |
| Modelo base | master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated |
| Descargas | 3.436 |
| Likes | 0 |
| Creado | 2026-12-12 |
| Actualizado | 2026-12-12 |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer densa de aproximadamente 26,9B de parametros, etiquetada en los metadatos como multimodal (VLM), lo que sugiere capacidad de procesamiento de imagenes junto a texto. Los repositorios GGUF incluyen ficheros `mmproj` (proyector multimodal) en precision Q8_0 y f16, lo que confirma el soporte multimodal en el pipeline de llama.cpp.

El modelo ha sido post-entrenado y sometido a abliteration para reducir los mecanismos de rechazo, orientandose a tareas de roleplay y escritura creativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La cuantizacion GGUF se ha realizado con la herramienta de mradermacher, con quants estaticos y una variante i1 (imatrix) disponible en un repositorio separado.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en roleplay y escritura.
- Modo "uncensored" / "zero-refusal": el proceso de abliteration reduce el rechazo a peticiones, segun los tags del modelo.
- Capacidad multimodal declarada (VLM): procesamiento de imagenes mediante los ficheros `mmproj` incluidos.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con frontends de roleplay como SillyTavern (segun los tags).
- Modo dual "dual-mode-uncensored" segun los tags (no se detalla en la model card como funciona).
- No se confirma soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo esta explicitamente orientado a este escenario, con post-entrenamiento para personajes y narrativa interactiva, y sin los rechazos tipicos de modelos alineados.
- Escritura creativa sin restricciones: generacion de ficcion, dialogos y narrativa adulta o sensible donde los modelos censurados suelen negarse; la abliteration elimina gran parte de esos bloqueos.
- Asistentes de personaje en juegos de rol: integracion en motores de juego o chatbots con personalidad persistente, aprovechando la ventana de contexto (longitud no disponible) para mantener el hilo narrativo.
- Generacion de contenido para proyectos editoriales independientes: borradores de novelas, guiones o material de worldbuilding con un modelo de 27B ejecutable en local.
- Analisis de imagenes en contexto creativo: gracias a los ficheros `mmproj`, puede describir o comentar imagenes dentro de flujos de escritura asistida (capacidad VLM declarada).
- Despliegue local en estaciones de trabajo con GPU de consumo: los quants Q4_K_M (16,9 GB) o Q5_K_M (19,5 GB) permiten ejecutar el modelo en GPUs de 24 GB como la RTX 4090 mediante llama.cpp.
- Fine-tuning o experimentacion sobre el modelo base: el repositorio base en formato Hugging Face permite adaptaciones adicionales con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero GGUF):
  - Q2_K: 11,2 GB
  - Q3_K_S: 12,2 GB
  - Q3_K_M: 13,6 GB
  - Q3_K_L: 14,9 GB
  - IQ4_XS: 15,6 GB
  - Q4_K_S: 15,7 GB
  - Q4_K_M: 16,9 GB
  - Q5_K_S: 18,8 GB
  - Q5_K_M: 19,5 GB
  - Q6_K: 22,2 GB
  - Q8_0: 28,7 GB
  - mmproj (multimodal): 0,7 GB (Q8_0) o 1,0 GB (f16)
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M; A100/H100 para Q8_0 o f16; GPUs de 16 GB pueden ejecutar Q3_K_M o IQ4_XS con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 16 GB con quants Q3; en GPUs de 12 GB solo con Q2_K y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp y cualquier runtime compatible con GGUF; el modelo base en formato Hugging Face puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF (este) | ~26,9B denso | No disponible | Apache 2.0 | GGUF en HF | Roleplay, uncensored, multimodal |
| Qwen3.8-27B-RP-Uncensored-Abliterated (base) | ~26,9B denso | No disponible | Apache 2.0 | HF (formato transformers) | Modelo original sin cuantizar |
| Qwen3.8-27B-RP-Uncensored-Abliterated-i1-GGUF | ~26,9B denso | No disponible | Apache 2.0 | GGUF en HF | Quants con imatrix (mejor calidad por tamano) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- La abliteration reduce los rechazos, pero no elimina sesgos ni alucinaciones; el modelo puede generar contenido sensible o inapropiado sin filtros.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta verificado.
- No hay datos de benchmarks, por lo que no se puede evaluar su calidad frente a modelos alineados de tamano similar.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus derivados deben mantener las atribuciones correspondientes.
- El proceso de abliteration puede degradar capacidades de razonamiento o instruccion respecto al modelo original de Qwen3.8; no se han publicado evaluaciones al respecto.
- El tamano del repo (189,8 GB) implica descargas muy grandes si se quieren todos los quants; conviene descargar solo el quant deseado.
- La longitud de contexto no esta documentada; no se debe asumir una ventana concreta en produccion.
- El modelo esta etiquetado como multimodal, pero la calidad del procesamiento de imagenes no esta verificada en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated
- Quants con imatrix (i1): https://huggingface.co/mradermacher/Qwen3.8-27B-RP-Uncensored-Abliterated-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
