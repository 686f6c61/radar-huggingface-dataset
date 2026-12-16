# mradermacher/custos-1.1-GGUF

## Resumen

custos-1.1 es un modelo de lenguaje de aproximadamente 9.200 millones de parametros desarrollado por QianqianTech y especializado en ciberseguridad (etiquetas "cybersecurity" y "nsec" en el repositorio). Se trata de un fine-tuning sobre una arquitectura de la familia Qwen 3.5, orientado a tareas de seguridad ofensiva y defensiva, analisis de codigo y razonamiento tecnico en chino e ingles.

La ficha que nos ocupa corresponde a la version cuantizada en GGUF publicada por mradermacher, que ofrece el modelo en formatos desde Q2_K (4,1 GB) hasta f16 (18,5 GB), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo hasta servidores. El modelo base original esta disponible en QianqianTech/custos-1.1 bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines propios.

Su relevancia actual radica en la combinacion de un tamano moderado (9B), una especializacion vertical en ciberseguridad y una licencia permisiva, tres factores que lo hacen atractivo para equipos de SecOps que quieran desplegar asistencia automatizada de analisis sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun tags del repositorio) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Qwen 3.5, un transformer decoder-only con atencion por grupos (GQA) y las innovaciones habituales de esta generacion, aunque la model card no detalla la configuracion exacta de capas, cabezas o dimension de atencion. El numero de parametros (9,2B) sugiere un tamano intermedio dentro de la familia, adecuado para inferencia en una sola GPU.

El entrenamiento parte de un checkpoint base de Qwen 3.5 y se ha afinado especificamente para tareas de ciberseguridad, segun las etiquetas "cybersecurity", "nsec" y "fine-tuned" del repositorio. No se ha publicado informacion sobre el numero de tokens utilizados en el fine-tuning, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de las propias de la arquitectura Qwen 3.5.

## Capacidades

- Generacion de texto y razonamiento tecnico en chino e ingles.
- Analisis y generacion de codigo, con especial enfasis en codigo relacionado con seguridad (scripts, exploits, analisis de vulnerabilidades).
- Razonamiento de multiples pasos orientado a tareas de ciberseguridad (identificacion de vulnerabilidades, analisis de trafico, revision de configuraciones).
- Conversacion multi-turno (tag "conversational").
- Compatibilidad con endpoints y despliegue via vLLM (tag "endpoints_compatible", "vllm").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de vulnerabilidades en revisiones de codigo: el modelo puede revisar fragmentos de codigo y senalar patrones inseguros (inyeccion SQL, XSS, deserializacion insegura) en un flujo de revision de pull requests, aprovechando su fine-tuning en ciberseguridad.
- Asistencia en triaje de alertas SOC: integrado en un pipeline que recibe alertas de un SIEM, el modelo puede resumir el evento, proponer hipotesis de compromiso y sugerir pasos de contencion en conversaciones multi-turno con el analista.
- Generacion de reglas de deteccion (Sigma, YARA, Suricata): el modelo puede redactar reglas a partir de descripciones en lenguaje natural, acelerando la creacion de firmas personalizadas.
- Formacion y concienciacion en seguridad: como asistente conversacional que explica conceptos de ciberseguridad, tecnicas de ataque y defensa, con la ventaja de ejecutarse en local sin enviar datos sensibles a terceros.
- Analisis de logs y artefactos: con el formato GGUF y despliegue en llama.cpp o vLLM, puede procesar logs de servidor, trazas de red o salidas de herramientas como nmap o tcpdump para resumir hallazgos.
- Automatizacion de informes de pentesting: el modelo puede redactar secciones de un informe (descripcion de hallazgos, impacto, recomendaciones) a partir de notas estructuradas, reduciendo el tiempo de documentacion.
- Despliegue en entornos air-gapped: al ser un modelo de 9B con cuantizaciones desde 4,1 GB, puede ejecutarse en estaciones de trabajo aisladas, algo critico en equipos de seguridad que no pueden usar servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K (4,1 GB): ~5 GB de VRAM.
  - Q4_K_M (5,9 GB): ~7 GB de VRAM, recomendado para uso general.
  - Q8_0 (9,9 GB): ~11 GB de VRAM.
  - f16 (18,5 GB): ~20 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M; RTX 4090 24 GB para Q8_0 o f16 con contexto amplio; A100 40/80 GB o H100 para despliegues concurrentes con vLLM.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones Q4 o inferiores; con 12 GB se puede usar Q5/Q6 con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (el repositorio incluye tag "vllm" y "endpoints_compatible"), TGI mediante conversion a safetensors del modelo base.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| custos-1.1 | ~9,2B | no disponible | Ciberseguridad | Apache 2.0 | GGUF y base en HF |
| Qwen 3.5 (base) | ~9B (segun familia) | no disponible | Generalista | Apache 2.0 | HF |
| Llama 3.1 8B | 8B | 128K | Generalista | Llama Community License | HF |
| Mistral 7B | 7,2B | 32K | Generalista | Apache 2.0 | HF |

La comparativa se limita a modelos de tamano similar porque no se dispone de informacion sobre otros modelos especializados en ciberseguridad de este tamano en la documentacion proporcionada. Frente a los generalistas, custos-1.1 aporta el fine-tuning vertical en seguridad; frente a modelos mas grandes (70B), ofrece un coste de despliegue mucho menor a cambio de menor capacidad de razonamiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al estar entrenado principalmente en chino e ingles, el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: como todo LLM de 9B, puede inventar CVE, comandos o referencias tecnicas; en contextos de seguridad es critico validar sus salidas antes de ejecutar acciones.
- Limitaciones de contexto o idioma: solo se declaran chino e ingles; la longitud de contexto no esta documentada en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el uso del modelo para generar contenido ofensivo (exploits, malware) puede tener implicaciones legales independientemente de la licencia.
- Caveats para produccion: las cuantizaciones Q2/Q3 degradan notablemente la calidad; se recomienda Q4_K_M o superior. Las cuantizaciones con imatrix/weighted no estan disponibles segun el autor. El modelo no ha sido evaluado con benchmarks publicos, por lo que su rendimiento real en tareas de seguridad debe validarse internamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/custos-1.1-GGUF
- Modelo base: https://huggingface.co/QianqianTech/custos-1.1
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#custos-1.1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
