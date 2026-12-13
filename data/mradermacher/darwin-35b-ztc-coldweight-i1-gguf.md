# mradermacher/Darwin-35B-ZTC-ColdWeight-i1-GGUF

## Resumen

Darwin-35B-ZTC-ColdWeight es un modelo de lenguaje de tipo mixture-of-experts (MoE) disperso desarrollado por FINAL-Bench, distribuido en formato GGUF por mradermacher. El nombre condensa sus tres ejes de diseño: Darwin (familia evolutiva), 35B (presupuesto de parametros activos) y ZTC-ColdWeight (Zero-Token-Confidence con inicializacion ColdWeight). Segun los metadatos del repositorio, la arquitectura se etiqueta como Qwen4-MoE, con un total real de 56.376.690.560 parametros en safetensors y una ventana de contexto larga.

El modelo esta orientado a razonamiento con cadena de pensamiento, computo adaptativo en tiempo de inferencia y estimacion de confianza/incertidumbre. Incorpora capacidades declaradas de grounding sobre conocimiento (con mencion explicita a Wikipedia en coreano), recuperacion aumentada (RAG) y uso como agente conversacional. Los idiomas declarados en la model card son ingles y coreano.

La relevancia practica de esta ficha radica en que el repositorio principal es una coleccion de cuantizaciones GGUF con imatrix (etiquetadas i1), lo que permite ejecutar un MoE de gran tamano total en hardware de consumo mediante descompresion selectiva. El repo ocupa 696,9 GB por acumular todas las variantes de cuantizacion, desde IQ1_S hasta Q6_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (etiquetado Qwen4-MoE en los tags) |
| Parametros totales | 56.376.690.560 (dato real de safetensors) |
| Parametros activos | no disponible (la etiqueta "a3b" sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible (tag "long-context" sin cifra) |
| Tipos de cuantizacion | i1-IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles y coreano (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible describe un transformer con mezcla de expertos dispersa (sparse MoE) de la familia Qwen4, con 56.376 millones de parametros totales y un prefijo "35B" que probablemente alude al presupuesto de computo activo por token, aunque el numero exacto de parametros activos no se especifica. El tag "a3b" apunta a un regimen de aproximadamente 3B parametros activos, coherente con un diseno de activacion muy dispersa orientado a throughput alto.

El componente distintivo es ZTC (Zero-Token-Confidence) combinado con ColdWeight: un mecanismo de estimacion de confianza y calibracion que, segun los tags, habilita computo adaptativo y escalado en tiempo de test (self-consistency, majority voting). No se detallan en la informacion proporcionada el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco hay datos sobre innovaciones de atencion (lineal, decodificacion especulativa) mas alla de las etiquetas genericas.

## Capacidades

- Generacion de texto y razonamiento con modo thinking y cadena de pensamiento explicita (etiquetas think).
- Razonamiento cientifico y STEM, con enfasis declarado en GPQA y GPQA-Diamond.
- Matematicas y resolucion de problemas cuantitativos.
- Estimacion de confianza e incertidumbre por respuesta (ZTC), util para decidir cuando escalar computo o derivar a un humano.
- Computo adaptativo en tiempo de inferencia: self-consistency, majority voting y test-time scaling.
- Recuperacion aumentada (RAG) y grounding sobre conocimiento, con mencion a Wikipedia en coreano.
- Capacidades de agente y conversacion multi-turno (tags agent, chat, instruct).
- Multilingue limitado a ingles y coreano (bilingue declarado).
- Capacidades de vision: la model card indica que es un modelo de vision y que los ficheros mmproj, si existen, residen en el repositorio estatico.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Razonamiento cientifico asistido: el modelo puede resolver preguntas de nivel GPQA-Diamond y explicar el razonamiento paso a paso, adecuado para herramientas de apoyo a investigadores que necesitan trazabilidad en la cadena de pensamiento.
- Verificacion con umbral de confianza: gracias a ZTC, un pipeline puede descartar o reenviar a revision humana aquellas respuestas con baja confianza estimada, reduciendo el coste de errores en produccion.
- RAG sobre documentacion tecnica en coreano e ingles: su orientacion a grounding y su contexto largo permiten construir asistentes que citan fuentes de una base documental bilingue.
- Escalado selectivo de computo: en un servicio de atencion al cliente, el sistema puede responder con una sola pasada en casos faciles y activar self-consistency o majority voting solo cuando la confianza cae por debajo de un umbral, optimizando coste por consulta.
- Agente conversacional multi-turno: integrable en flujos de soporte o asistentes internos que mantienen estado a lo largo de conversaciones largas gracias a la ventana de contexto extendida.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q4_K_M (37,0 GB) o i1-IQ4_XS (32,0 GB) permiten ejecutar el modelo en estaciones con 32-48 GB de VRAM o en configuraciones con offload a RAM, habilitando prototipado local sin GPU de datacenter.
- Analisis de documentos con componente visual: si se dispone del mmproj del repositorio estatico, puede emplearse para tareas de comprension de imagen y texto combinados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los tags mencionan GPQA y GPQA-Diamond como areas objetivo, pero no se incluyen puntuaciones numericas.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ1_S ~20,8 GB; IQ2_M ~24,9 GB; IQ3_M ~28,2 GB; IQ4_XS ~32,0 GB; Q4_K_M ~37,0 GB; Q5_K_M ~41,1 GB (los tamanos son de fichero; la VRAM necesaria anade overhead de contexto KV).
- GPU de datacenter: los tags citan H200 y DGX Spark como entornos de referencia; tambien cabe en A100 80 GB y H100 con margen amplio.
- GPU de consumo: IQ2/IQ3 caben en RTX 4090 (24 GB) solo en las variantes mas agresivas y con contexto corto; Q4_K_M requiere 48 GB (RTX 6000 Ada, A6000) o reparto entre VRAM y RAM.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y text-generation-inference aparecen en los tags como soportados por el modelo base (requieren pesos sin cuantizar o AWQ/GPTQ, no GGUF).
- Latencia y throughput: no disponibles. Al ser MoE disperso con ~3B activos (segun tag a3b), se espera un throughput por token notablemente superior al de un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Darwin-35B-ZTC-ColdWeight | 56,4B | no disponible (~3B por tag) | no disponible (long-context) | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-32B | 32,5B | denso | 128K | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B | 46,7B | ~12,9B | 32K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | 15,7B | 2,4B | 32K | MIT | safetensors |

La comparativa con Qwen2.5-32B y Mixtral es orientativa por tamano y licencia; no hay datos de rendimiento del modelo Darwin que permitan una comparacion cuantitativa. No se dispone de informacion sobre modelos directamente equivalentes de la familia Qwen4-MoE en el momento de redactar esta ficha.

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion proporcionada; al entrenarse principalmente en ingles y coreano, el rendimiento en castellano no esta garantizado.
- Alucinacion: como todo modelo generativo, puede producir contenido factualmente incorrecto; el mecanismo ZTC mitiga pero no elimina el riesgo.
- Contexto e idioma: la longitud de contexto no se especifica numericamente y solo se declaran dos idiomas, lo que limita su uso en entornos multilingues amplios.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base FINAL-Bench/Darwin-35B-ZTC-ColdWeight y de los datos de entrenamiento subyacentes.
- Cuantizaciones agresivas: las variantes IQ1 e IQ2 degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Repositorio de 696,9 GB: descargar el repo completo es inviable en la mayoria de entornos; debe descargarse unicamente el fichero GGUF de la cuantizacion elegida.
- Modelo de vision: los ficheros mmproj no estan en este repositorio, sino en el estatico; sin ellos no hay capacidades visuales.
- Fecha de publicacion futura (diciembre de 2026): conviene contrastar la informacion con la version vigente del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Darwin-35B-ZTC-ColdWeight-i1-GGUF
- Repositorio GGUF estatico: https://huggingface.co/mradermacher/Darwin-35B-ZTC-ColdWeight-GGUF
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Darwin-35B-ZTC-ColdWeight-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
