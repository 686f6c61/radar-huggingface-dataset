# mradermacher/Srida-v1-Qwen4-35B-TH-Uncensored-GGUF

## Resumen

Srida-v1-Qwen4-35B-TH-Uncensored-GGUF es una cuantizacion estatica en formato GGUF del modelo Srida-v1-Qwen4-35B-TH-Uncensored, publicado por el usuario botnick y convertido a GGUF por mradermacher. El nombre comercial sugiere una base Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos), aunque el dato real de safetensors del repositorio refleja 446.571.248 parametros, una discrepancia significativa que conviene verificar antes de cualquier uso en produccion. El modelo esta afinado con LoRA sobre la base Qwen y orientado a tailandes e ingles, con un enfoque explicito de "uncensored" (sin filtros de rechazo).

La relevancia de esta ficha es doble: por un lado, documenta una cuantizacion GGUF lista para llama.cpp con un conjunto amplio de tipos de cuantizacion (desde Q2_K hasta Q8_0, incluyendo IQ4_XS); por otro, advierte de las inconsistencias entre el nombre del modelo, las etiquetas y los datos reales de parametros, algo critico para quien planifique despliegues.

El repo ocupa 1,5 GB e incluye ficheros multimodales mmproj (Q8_0 y f16), lo que indica que la base soporta entrada de vision. La licencia declarada es Apache 2.0, heredada del modelo base Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun tags y nombre: Qwen4-35B-A3B); datos reales de safetensors: 446.571.248 parametros |
| Parametros totales | 446.571.248 (dato real); el nombre indica 35B, discrepancia no resuelta |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS; mmproj en Q8_0 y f16 |
| Idiomas soportados | th (tailandes), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo base en safetensors/transformers |

## Arquitectura y entrenamiento

La model card no aporta detalles sobre la arquitectura interna mas alla de las etiquetas: qwen4, moe, lora, thai, uncensored. El nombre del modelo base (Qwen4-35B-A3B) apunta a un transformer con mezcla de expertos (MoE) de la familia Qwen4, con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, pero esta informacion no esta confirmada en los datos del repositorio y contradice el recuento real de safetensors (446 millones). El ajuste se realizo mediante LoRA sobre la base, segun la etiqueta `lora` y el campo `base_model:adapter`.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El caracter "uncensored" sugiere un afinado orientado a eliminar rechazos, pero no se documenta la metodologia. Tampoco se detalla ninguna innovacion tecnica especifica (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto en tailandes e ingles, con enfasis en contenido sin filtros de rechazo.
- Razonamiento y conversacion multi-turno (segun la arquitectura base Qwen4, no verificado en esta cuantizacion).
- Soporte multimodal: el repo incluye ficheros mmproj (Q8_0 y f16), lo que indica capacidad de procesar imagenes junto a texto.
- Posible soporte de tool calling y function calling heredado de la base Qwen, no confirmado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente.
- Modo thinking: no disponible en la informacion.
- Capacidades multilingues limitadas a th y en segun las etiquetas.

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno en tailandes e ingles, adecuado para mercados del sudeste asiatico donde se requiere atencion bilingue.
- Procesamiento de documentos con imagenes: gracias a los ficheros mmproj, puede emplearse en pipelines de extraccion de informacion de capturas, formularios o documentos escaneados en tailandes.
- Generacion de contenido creativo sin restricciones: el enfoque "uncensored" lo hace util para escritura creativa, guiones o narrativa donde los filtros estandar resultan limitativos, con la debida supervision editorial.
- Despliegue local en llama.cpp: al estar en GGUF, puede ejecutarse en estaciones de trabajo sin GPU dedicada o con GPU consumer, integrandose en herramientas como Ollama o LM Studio.
- Traduccion th-en y en-th: el soporte bilingue permite usarlo como motor de traduccion en aplicaciones internas, aunque sin benchmarks que validen la calidad.
- Prototipado rapido de asistentes conversacionales: la cuantizacion Q4_K_M o Q5_K_M permite iterar en local con requisitos de memoria moderados antes de escalar a un modelo mayor.
- Investigacion sobre alineacion y censura: util para estudiar el comportamiento de modelos sin filtros y comparar respuestas frente a versiones alineadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del tipo de cuantizacion. Para Q4_K_M de un modelo de ~35B se estiman 20-22 GB; para Q8_0, 35-38 GB; para Q2_K, 12-14 GB. Estas cifras son estimaciones basadas en el nombre del modelo, no en el recuento real de parametros (446M), que requeriria mucha menos memoria.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M; A100 40/80 GB o H100 para Q8_0 y f16; RTX 3090/4080 para cuantizaciones Q3-Q4.
- Cabe en GPU consumer: si, en cuantizaciones Q2_K a Q4_K_M en GPUs de 16-24 GB; Q5-Q6 requieren 24-32 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; los ficheros mmproj permiten inferencia multimodal en llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Srida-v1-Qwen4-35B-TH-Uncensored-GGUF | 446M reales / 35B nominales | no disponible | th, en | apache-2.0 | GGUF |
| Qwen2.5-32B-Instruct | 32B | 128K | multilingue | apache-2.0 | safetensors, GGUF |
| Typhoon-2 (SCB10X) | 8B/70B | variable | th, en | apache-2.0 | safetensors, GGUF |
| Llama-3.1-70B-Instruct | 70B | 128K | multilingue | llama 3.1 | safetensors, GGUF |

La comparativa es orientativa: no hay benchmarks publicados de Srida-v1 que permitan una comparacion cuantitativa con Qwen2.5 o Typhoon en tareas en tailandes.

## Limitaciones y advertencias

- Discrepancia critica entre el nombre (35B) y el recuento real de safetensors (446M): verificar el modelo base antes de cualquier despliegue en produccion.
- Modelo "uncensored": puede generar contenido inapropiado, ofensivo o ilegal; requiere moderacion externa y supervision humana en cualquier aplicacion publica.
- Riesgo elevado de alucinacion: al ser un afinado LoRA sobre una base no documentada y sin benchmarks, la fiabilidad factual no esta validada.
- Soporte limitado a tailandes e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada; no apto para tareas que requieran ventanas largas sin verificacion previa.
- Licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" puede incumplir politicas de plataformas o normativas locales.
- Cuantizaciones estaticas sin imatrix: la calidad de las cuantizaciones bajas (Q2_K, Q3_K_S) puede degradarse notablemente frente a versiones ponderadas.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria; tratar como experimental.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Srida-v1-Qwen4-35B-TH-Uncensored-GGUF
- Modelo base (adaptador): https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Licencia Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Srida-v1-Qwen4-35B-TH-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
