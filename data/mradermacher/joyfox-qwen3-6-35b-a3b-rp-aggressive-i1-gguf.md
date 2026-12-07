# mradermacher/JoyFox-Qwen3.6-35B-A3B-RP-Aggressive-i1-GGUF

## Resumen

JoyFox-Qwen3.6-35B-A3B-RP-Aggressive es un modelo de lenguaje de tipo mixture-of-experts (MoE) afinado para roleplay y conversacion, desarrollado por el usuario joyfox a partir de una base Qwen3.6. La variante aqui descrita es la cuantizacion GGUF i1 (imatrix) publicada por mradermacher, un conocido generador de cuantizaciones de la comunidad. El modelo combina 35.505.251.456 parametros totales con aproximadamente 3.000 millones de parametros activos por token (la nomenclatura A3B del nombre), lo que permite inferencia relativamente rapida pese al tamano total.

El modelo esta marcado como abliterated, es decir, se le han eliminado o atenuado los mecanismos de rechazo de la version base, y esta especializado en conversacion de rol con un sesgo "agresivo" segun el nombre. Ademas, las etiquetas indican capacidades multimodales (vision) y la presencia de MTP (multi-token prediction). Se distribuye bajo licencia Apache 2.0 y soporta principalmente ingles y chino, con cobertura multilingue adicional.

Su relevancia practica radica en que ofrece un MoE de 35B en formato GGUF cuantizado con imatrix, lo que permite desplegarlo en hardware de consumo con perdida de calidad controlada, algo poco habitual en modelos de este tamano orientados a roleplay. La informacion disponible sobre arquitectura interna, contexto y datos de entrenamiento es limitada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) basada en Qwen3.6; multimodal (vision); MTP |
| Parametros totales | 35.505.251.456 |
| Parametros activos | Aproximadamente 3.000 millones (indicado por el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; versiones estaticas en el repo hermano |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) heredado de la familia Qwen3.6, con aproximadamente 35.500 millones de parametros totales y unos 3.000 millones activos por token. El modelo incorpora capacidades multimodales (etiqueta multimodal y mencion explicita a modelo de vision con ficheros mmproj en el repositorio estatico) y soporte de MTP (multi-token prediction), una tecnica que permite predecir varios tokens por paso y acelerar la decodificacion. La etiqueta abliterated indica que se han eliminado las direcciones de rechazo del modelo base, un proceso habitual en la comunidad de roleplay.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el afinamiento. El autor original (joyfox) no detalla estos aspectos en la informacion proporcionada. La cuantizacion i1 de mradermacher utiliza pesos imatrix (importance matrix) calculados a partir de datos de calibracion, lo que mejora la calidad frente a cuantizaciones estaticas del mismo tamano, especialmente en los niveles bajos (IQ3, IQ4).

## Capacidades

- Generacion de texto conversacional y roleplay multi-turno, con un estilo marcado como "agresivo" segun el nombre del modelo.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.6 (no verificado con benchmarks en la informacion disponible).
- Capacidades multimodales: procesa imagenes mediante los ficheros mmproj del repositorio estatico.
- Multilingue, con soporte principal de ingles y chino y cobertura adicional multilingue.
- Prediccion multi-token (MTP) para acelerar la generacion.
- Modelo abliterated: menor tendencia a rechazar peticiones, lo que afecta al comportamiento conversacional.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking con etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Roleplay conversacional: el modelo esta afinado especificamente para mantener personajes y estilo agresivo en conversaciones largas, lo que lo hace adecuado para plataformas de rol interactivo y juegos de texto.
- Generacion de narrativa interactiva: puede producir respuestas de personaje coherentes en escenarios de ficcion, aprovechando la ventana de contexto del modelo base (no confirmada) para mantener el hilo argumental.
- Prototipado de chatbots de personaje: al ser un GGUF cuantizado, permite levantar un servidor local con llama.cpp u Ollama para probar rapidamente asistentes con personalidad definida.
- Investigacion sobre alineacion y abliteration: sirve como caso de estudio de como la eliminacion de rechazos afecta al comportamiento conversacional en un MoE de 35B.
- Experimentacion multimodal local: con los ficheros mmproj puede procesar imagenes en un entorno de escritorio, util para demos de vision integradas en conversaciones de rol.
- Evaluacion de cuantizaciones: la variedad de niveles i1 (desde Q2_K hasta Q6_K) permite estudiar el impacto de la cuantizacion en la calidad conversacional de un MoE.
- Despliegue en hardware de consumo: con cuantizaciones Q4_K_M (~21,8 GB) puede ejecutarse en GPUs de 24 GB, lo que facilita pruebas de roleplay sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~13,3 GB; IQ3_S ~15,7 GB; Q4_K_S ~20,5 GB; Q4_K_M ~21,8 GB; Q5_K_M ~25,4 GB; Q6_K ~29,3 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o IQ4_XS; RTX 3090 (24 GB) equivalente; A100 40 GB o H100 para Q5_K_M y Q6_K con contexto amplio.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con cuantizaciones IQ3 (con contexto reducido) y en tarjetas de 24 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser MoE con ~3B activos, se espera un throughput considerablemente mayor que un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| JoyFox-Qwen3.6-35B-A3B-RP-Aggressive (i1) | 35,5B | ~3B | no disponible | Apache 2.0 | GGUF |
| Qwen3.6-35B-A3B base | 35,5B | ~3B | no disponible | Apache 2.0 | safetensors |
| JoyFox-Qwen3.6-35B-A3B-RP-Aggressive (estatico) | 35,5B | ~3B | no disponible | Apache 2.0 | GGUF |

La comparacion con alternativas de la misma categoria (modelos de roleplay MoE de ~35B) no esta disponible en la informacion proporcionada; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos puede producir respuestas inapropiadas, ofensivas o inseguras; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- El sesgo "agresivo" del afinamiento puede generar respuestas hostiles o fuera de tono en contextos profesionales.
- Riesgo de alucinacion: no hay datos de evaluacion que cuantifiquen la fiabilidad factual; en roleplay el riesgo es alto por diseno.
- Cobertura limitada de idiomas: principalmente ingles y chino; el rendimiento en castellano no esta verificado.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones muy largas.
- Licencia Apache 2.0 permite uso comercial, pero el caracter abliterated puede incumplir politicas de plataformas o requisitos regulatorios.
- La cuantizacion introduce perdida de calidad, especialmente en Q2_K e IQ3_XXS; para produccion se recomienda Q4_K_M o superior.
- El repositorio ocupa 350,3 GB por incluir todos los niveles de cuantizacion; la descarga selectiva es imprescindible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/JoyFox-Qwen3.6-35B-A3B-RP-Aggressive-i1-GGUF
- Modelo base: https://huggingface.co/joyfox/JoyFox-Qwen3.6-35B-A3B-RP-Aggressive
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/JoyFox-Qwen3.6-35B-A3B-RP-Aggressive-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#JoyFox-Qwen3.6-35B-A3B-RP-Aggressive-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
