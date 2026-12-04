# mradermacher/augury-2-vl-GGUF

## Resumen

Augury-2-vl es un modelo vision-language de aproximadamente 1.006 millones de parametros (1B) desarrollado por RegeneratusLabs y orientado al dominio agronomico. Esta ficha cubre la version cuantizada en GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base combina un backbone de lenguaje con un adaptador de vision (mmproj) y fue afinado con LoRA/PEFT sobre el dataset propio RegeneratusLabs/augury-datasets.

La especializacion es concreta: agricultura, agronomia, analisis de suelos, identificacion de malas hierbas y bioindicacion. No es un modelo generalista, sino una herramienta de nicho pensada para interpretar imagenes de campo y responder consultas tecnicas en ingles. Su tamano compacto (1B) lo hace viable en GPUs de consumo y en despliegues edge, algo relevante para escenarios de agricultura de precision donde el compute es limitado.

La relevancia actual radica en la escasez de modelos vision-language pequenos y verticalizados: la mayoria de alternativas son generalistas y de mayor tamano, o carecen de adaptador de vision. Augury-2-vl ofrece licencia Apache 2.0, lo que facilita su integracion comercial en herramientas agricolas. No obstante, la informacion publica es escasa: no hay benchmarks, no se detalla la composicion del dataset ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language con adaptador de vision (mmproj); base no detallada en la informacion disponible |
| Parametros totales | 1.006.209.856 (aprox. 1B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un vision-language con adaptador multimodal (mmproj) y que fue afinado mediante LoRA/PEFT. El repositorio cuantizado incluye ficheros separados para el modelo de lenguaje y para el proyector multimodal, lo que confirma una arquitectura del tipo LLaVA o similar, donde un encoder de vision se conecta al modelo de lenguaje a traves de un proyector entrenado.

El entrenamiento se realizo sobre el dataset RegeneratusLabs/augury-datasets, especifico del dominio agronomico. No se especifica el numero de tokens, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La naturaleza del ajuste (LoRA sobre un modelo base de 1B) sugiere un entrenamiento de instrucciones orientado a tareas de dominio, no un preentrenamiento desde cero. No se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto e interpretacion de imagenes en el dominio agronomico (vision-language).
- Analisis de imagenes de suelos, cultivos y malas hierbas.
- Soporte de bioindicacion (interpretacion de indicadores biologicos del suelo o del ecosistema).
- Conversacion multi-turno (etiqueta conversational en el repositorio).
- Respuestas tecnicas en ingles sobre agronomia.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling ni de agentes multi-paso.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Identificacion de malas hierbas en campo: el usuario sube una fotografia y el modelo responde con la especie probable y recomendaciones de manejo, aprovechando el ajuste especifico sobre el dataset agronomico.
- Analisis de muestras de suelo: a partir de imagenes de perfil o superficie del suelo, el modelo puede describir textura, color y posibles indicadores de fertilidad, util como primera capa de triaje en asesoria agronomica.
- Bioindicacion vegetal: interpretacion de la presencia de determinadas especies como indicadoras de condiciones edaficas (pH, humedad, compactacion), integrable en apps de campo.
- Asistente tecnico para agricultores: chatbot en ingles que responde consultas sobre cultivos y suelos con contexto visual, desplegable en movil o edge mediante GGUF Q4.
- Documentacion de parcelas: generacion automatica de descripciones textuales a partir de fotografias para registros de explotacion o cumplimiento de trazabilidad.
- Formacion y divulgacion: herramienta educativa que explica conceptos agronomicos a partir de imagenes, con coste de inferencia bajo gracias al tamano de 1B.
- Preprocesado en pipelines de agricultura de precision: filtrado y etiquetado semiautomatico de imagenes capturadas por drones o sensores antes de un analisis mas profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,6 GB (Q2_K) y 2,1 GB (f16) para los pesos del modelo, mas el proyector multimodal (0,8-1,2 GB) y el contexto KV cache.
- En la practica, un despliegue Q4_K_M con mmproj Q8_0 requiere aproximadamente 2-3 GB de VRAM, holgado en GPUs de consumo.
- GPUs recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090); tambien CPU con llama.cpp.
- Cabe en GPU de consumo sin problema e incluso en dispositivos edge con suficiente memoria.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base puede servirse con transformers y presumiblemente vLLM/TGI si se convierte a safetensors (no confirmado).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano de 1B se espera una latencia baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| augury-2-vl (esta ficha) | ~1B | no disponible | si (mmproj) | Apache 2.0 | GGUF en HF |
| LLaVA-1.5-7B | ~7B | 4k (tipico) | si | LLaMA 2 (uso restringido) | HF |
| Qwen2-VL-2B | ~2B | 32k (aprox.) | si | Apache 2.0 | HF |
| SmolVLM-500M | ~0,5B | 8k (aprox.) | si | Apache 2.0 | HF |

La comparativa es orientativa: augury-2-vl es mucho mas pequeno y especializado que LLaVA-1.5-7B, y carece de datos publicos de contexto y benchmarks frente a Qwen2-VL-2B o SmolVLM. Su ventaja es la verticalizacion agronomica y la licencia permisiva; su desventaja es la falta de documentacion y de evaluacion publica.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades en castellano.
- No se publican benchmarks, por lo que el rendimiento real en tareas agronomicas no esta cuantificado.
- Riesgo de alucinacion en identificacion de especies o diagnosticos de suelo: no debe usarse como unica fuente en decisiones agronomicas criticas.
- Sesgos potenciales derivados del dataset de entrenamiento (RegeneratusLabs/augury-datasets), cuya composicion y cobertura geografica no se detallan.
- Longitud de contexto desconocida; no apto para documentos o conversaciones largas sin verificacion previa.
- Es una cuantizacion estatica de terceros (mradermacher); la calidad puede diferir del modelo base original.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del dataset subyacente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria.
- No se documenta soporte de tool calling ni de agentes; no asumir su disponibilidad en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/augury-2-vl-GGUF
- Modelo base: https://huggingface.co/RegeneratusLabs/augury-2-vl
- Dataset: https://huggingface.co/datasets/RegeneratusLabs/augury-datasets
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#augury-2-vl-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
