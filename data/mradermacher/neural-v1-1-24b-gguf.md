# mradermacher/Neural-v1.1-24B-GGUF

## Resumen

Neural-v1.1-24B-GGUF es la distribucion en formato GGUF del modelo Neural-v1.1-24B, desarrollado por NeuR0mancR y cuantizado por mradermacher. Se trata de un modelo de lenguaje de la familia Mistral orientado a generacion creativa y roleplay, afinado mediante DPO (Direct Preference Optimization) y adaptadores LoRA sobre el modelo base del mismo autor. La ficha y los tags lo describen como text-only y conversacional, con soporte para ingles y frances.

El modelo resuelve la necesidad de ejecutar un LLM de aproximadamente 24B de parametros en hardware de consumo mediante cuantizacion GGUF, con 11 variantes disponibles desde Q2_K (9,0 GB) hasta Q8_0 (25,2 GB). Es relevante ahora porque permite desplegar un modelo afinado para tareas creativas en entornos locales con llama.cpp u Ollama, sin depender de infraestructura en la nube.

El repo GGUF ocupa 161,4 GB y acumula 13.701 descargas, lo que indica uso activo pese a contar con un solo like. No se dispone de datos publicados sobre arquitectura detallada, longitud de contexto ni benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Mistral (no se detalla configuracion interna) |
| Parametros totales | 24B segun nombre del modelo (recuento no verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (disponibles tambien quants ponderados/imatrix en repo i1-GGUF) |
| Idiomas soportados | Ingles (en), frances (fr) |
| Licencia | mixed-lineage (licencia "other", enlace a LICENSE en el repo) |
| Formato de pesos | GGUF (transformers library declarada; repo con ficheros GGUF de un solo shard por variante) |

## Arquitectura y entrenamiento

El modelo base NeuR0mancR/Neural-v1.1-24B emplea una arquitectura de la familia Mistral, segun los tags de la model card. Los tags adicionales indican que el afinado incluyo DPO y LoRA, lo que sugiere un entrenamiento supervisado previo seguido de optimizacion por preferencias mediante adaptadores de bajo rango. La model card del repo GGUF no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o post-entrenamiento mas alla del DPO.

Esta version concreta es una cuantizacion estatica (quantize_version 2) realizada por mradermacher sobre el modelo base en formato Hugging Face (convert_type hf). No se documenta en la informacion disponible ningun mecanismo tecnico destacable adicional como decodificacion especulativa, atencion linear o arquitectura hibrida.

## Capacidades

- Generacion de texto en ingles y frances.
- Escritura creativa y narrativa, segun el tag "creative".
- Roleplay y conversacion (tag "roleplay", "conversational").
- Generacion de conversaciones multi-turno (orientacion conversacional declarada).
- Ajuste por preferencias orientado a respuestas preferidas (DPO).
- Capacidades de razonamiento, codigo, matematicas o vision: no disponibles o no documentadas. El tag "text-only" descarta vision.
- Tool calling / function calling: no documentado.
- Soporte de agentes y multi-step reasoning: no documentado.
- Capacidades multilingues limitadas a ingles y frances; no se declara soporte adicional.

## Casos de uso

- Roleplay interactivo en local: el modelo esta explicitamente etiquetado como "roleplay" y afinado con DPO, por lo que puede gestionar personajes y conversaciones multi-turno ejecutandose en una maquina personal con llama.cpp u Ollama usando cuants Q4_K_M o Q5_K_M.
- Escritura creativa asistida: dado su enfoque en narrativa, resulta adecuado para lluvia de ideas, continuacion de relatos y generacion de dialogos en ingles o frances mediante un frontend local tipo KoboldCpp o SillyTavern.
- Prototipado de chatbots de ficcion: el formato GGUF y la orientacion conversacional permiten integrarlo en prototipos de juguetes conversacionales sin coste de API, desplegando el cuant Q4_K_S (13,6 GB) en una estacion de trabajo con GPU de 16 GB o CPU con RAM suficiente.
- Generacion de contenido en frances: uno de los pocos modelos afinados de esta gama con soporte declarado de frances, util para redaccion de contenido o asistencia conversacional en dicho idioma en entornos con requisitos de soberania de datos.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de 11 variantes GGUF (desde Q2_K a Q8_0) y las curvas de perplejidad referenciadas permiten estudiar el trade-off calidad/tamano en pipelines de investigacion sobre cuantizacion.
- Despliegue offline en entornos sin internet: al ser un GGUF de un solo archivo por variante, puede distribuirse y ejecutarse en equipos aislados (flujos de escritura asistida o entretenimiento en red cerrada) sin conectividad externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repo GGUF no incluye metricas de MMLU, HumanEval, GSM8K ni comparativas numericas; solo referencia graficos externos de perplejidad para tipos de cuantizacion, sin valores concretos del modelo.

## Requisitos de hardware

- VRAM estimada segun tamano del cuant (referencia de pesos, sin contar KV cache ni overhead de contexto): Q2_K ~9,0 GB; Q3_K_S ~10,5 GB; Q3_K_L ~12,5 GB; IQ4_XS ~13,0 GB; Q4_K_S ~13,6 GB; Q4_K_M ~14,4 GB; Q5_K_S ~16,4 GB; Q5_K_M ~16,9 GB; Q6_K ~19,4 GB; Q8_0 ~25,2 GB.
- GPU recomendadas: no disponibles de forma especifica en la informacion. Por tamano de pesos, cuants Q4 requieren al menos 16 GB de VRAM (p. ej., clase RTX 4080/4090) y Q8_0 encaja en GPU de 24 GB (RTX 4090, A6000) con margen ajustado para el KV cache. Cuants Q4/Q5 tambien pueden ejecutarse parcialmente en GPU con offload a RAM.
- Cabe en GPU de consumo: si, en variedades Q4_K_S/Q4_K_M (13,6-14,4 GB) sobre GPU de 16 GB o superiores; Q2_K/Q3 caben en tarjetas de 12 GB aunque con calidad degradada.
- Opciones de despliegue: llama.cpp, Ollama, KoboldCpp y cualquier runtime compatible con GGUF; los repos incluyen variantes con quants ponderados/imatrix (i1-GGUF). No se documenta soporte en TGI ni vLLM para GGUF en la informacion disponible.
- Latencia y throughput: no disponibles. La model card etiqueta Q4_K_S, Q4_K_M y Q8_0 como "fast", sin cifras de tokens por segundo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni referencias a alternativas comparables de la misma gama (24B, roleplay/creativo). A falta de metricas publicadas, no es posible una comparativa numerica fiable con otros modelos.

## Limitaciones y advertencias

- Ambito idiomatico restringido: solo se declara soporte para ingles y frances; el rendimiento en castellano u otros idiomas no esta garantizado.
- Modelo text-only: no procesa imagenes, audio ni otro tipo de entradas.
- Riesgo de alucinacion no cuantificado: al estar orientado a roleplay y escritura creativa, puede priorizar coherencia narrativa sobre exactitud factual.
- Licencia "mixed-lineage" (other): no se especifican en la informacion disponible las condiciones exactas de uso comercial; debe revisarse el archivo LICENSE enlazado antes de usos productivos.
- Calidad de cuantizacion: los cuants Q2_K y Q3_K_M son marcados en la card como de baja calidad relativa ("lower quality"); se recomienda Q4_K_M o superior para uso real.
- Sin datos de contexto ni de tool calling: no apto para tareas que requieran ventanas largas o integracion con herramientas sin validacion previa.
- Sesgos conocidos: no documentados en la informacion disponible; al ser afinado para roleplay conviene auditar respuestas en aplicaciones sensibles.
- Recuento de parametros no verificado (24B segun nombre); el tamano real de pesos y los requisitos de VRAM deben confirmarse en el repo base antes de planificar despliegues ajustados.

## Enlaces

- Repo GGUF: https://huggingface.co/mradermacher/Neural-v1.1-24B-GGUF
- Modelo base: https://huggingface.co/NeuR0mancR/Neural-v1.1-24B
- Quants ponderados/imatrix (i1-GGUF): https://huggingface.co/mradermacher/Neural-v1.1-24B-i1-GGUF
- Pagina de resumen y descargas: https://hf.tst.eu/model#Neural-v1.1-24B-GGUF
- Grafico de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ / solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del cuantizador: https://www.nethype.de/
