# Egzakta/Kvark-Sparkle-1.5-27B-GGUF

## Resumen

Kvark-Sparkle-1.5-27B-GGUF es la distribucion cuantizada en formato GGUF del modelo Kvark-Sparkle-1.5-27B, desarrollado por Egzakta. Se trata de un modelo multimodal (entrada de imagen y texto, salida de texto) orientado a razonamiento, agentes de codigo, RAG agentico y conversacion en lenguas balcanicas. La ficha que nos ocupa documenta exclusivamente las cuantizaciones para llama.cpp, Ollama y LM Studio, no los pesos originales.

El modelo cuenta con 27.320.697.856 parametros totales (27,3 mil millones) y una arquitectura hibrida que combina 16 capas de atencion completa con capas de atencion lineal; solo las capas de atencion completa asignan cache KV, mientras que el estado de atencion lineal se mantiene por debajo de 0,2 GB sea cual sea la longitud de contexto. Incorpora una cabeza MTP (multi-token prediction) nativa que se preserva en todas las cuantizaciones para habilitar decodificacion especulativa.

Su relevancia actual reside en tres factores: cobertura real de siete idiomas (ingles, serbio, croata, bosnio, bulgaro, esloveno y macedonio) con una reduccion declarada del 44,9 % en tokens de razonamiento frente a Qwen3.8-27B, soporte de vision mediante proyector multimodal separado y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales. El autor declara mejoras de +18,9 puntos porcentuales en RAG de documentos balcanicos con abstención del 100 % y +9,4 puntos en agentes de codigo SWE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con 16 capas de atencion completa y capas de atencion lineal, cabeza MTP para decodificacion especulativa |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (segun tabla de cache KV); configuracion recomendada en LM Studio de 65.536 |
| Tipos de cuantizacion | BF16 (16 bits), Q8_0 (8,5 bits/peso), Q6_K (6,56 bits/peso), Q5_K_M (5,5 bits/peso), Q4_K_M (4,5 bits/peso), IQ4_XS (4,25 bits/peso); Q6_K a IQ4_XS usan importance matrix |
| Idiomas soportados | en, sr, hr, bs, bg, sl, mk |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj en F16 e imatrix.gguf incluido |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido que mezcla atencion completa y atencion lineal. Segun la model card, solo 16 capas emplean atencion completa y son las unicas que reservan cache KV; el resto mantiene un estado de atencion lineal acotado por debajo de 0,2 GB independientemente del contexto. Esta eleccion explica la escalabilidad del contexto hasta 262.144 tokens con un coste de memoria manejable: 2,1 GB de cache KV en f16 a 32.768 tokens y 17,2 GB a 262.144 tokens. El modelo incluye una cabeza MTP nativa que se conserva en todas las cuantizaciones y permite decodificacion especulativa con `--spec-type draft-mtp`.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona evaluaciones en seis lenguas balcanicas, un modo de razonamiento con etiquetas think desactivable (`--reasoning off`) y una comparacion directa con Qwen3.8-27B. Las cuantizaciones Q6_K a IQ4_XS se generaron con una importance matrix incluida en el repositorio (imatrix.gguf, 23 MB).

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable o desactivable; el autor declara un 44,9 % menos de tokens de razonamiento que Qwen3.8-27B en seis lenguas balcanicas.
- Entrada multimodal de imagen y texto mediante el proyector `mmproj-Kvark-Sparkle-1.5-27B-F16.gguf` (pipeline image-text-to-text).
- Soporte de agentes de codigo y tareas SWE, con mejora declarada de +9,4 puntos porcentuales frente a Qwen3.8-27B.
- RAG agentico sobre documentos, con abstención del 100 % declarada en el benchmark de documentos balcanicos.
- Capacidades multilingues en siete idiomas: ingles, serbio, croata, bosnio, bulgaro, esloveno y macedonio.
- Decodificacion especulativa mediante cabeza MTP integrada en los GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional multi-turno.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- RAG sobre documentacion en lenguas balcanicas: el modelo declara abstención del 100 % en su benchmark de documentos balcanicos, lo que lo hace adecuado para sistemas de recuperacion aumentada donde la respuesta erronea es mas costosa que el silencio, con contexto de hasta 262.144 tokens para ingerir lotes documentales amplios.
- Agentes de codigo en pipelines de CI/CD: con la mejora declarada de +9,4 puntos en SWE coding agents, puede integrarse en flujos de revision automatica, generacion de parches y resolucion de issues sobre repositorios.
- Atencion al cliente multilingue en la region balcanica: cubre serbio, croata, bosnio, bulgaro, esloveno y macedonio en un unico modelo, lo que simplifica el despliegue frente a soluciones por idioma.
- Despliegue en estacion de trabajo con GPU de 24 GB: la cuantizacion Q4_K_M ocupa 17,0 GB y deja margen para cache KV en q8_0 (4,6 GB a 131.072 tokens), lo que permite contextos largos en una RTX 4090.
- Procesamiento de documentos escaneados con vision: el proyector mmproj en F16 (0,9 GB) habilita entrada de imagen, util para digitalizar facturas, formularios o documentos administrativos balcanicos.
- Asistentes de razonamiento con latencia reducida: la cabeza MTP permite decodificacion especulativa (`--spec-draft-n-max 3`) y el modo `--reasoning off` elimina la fase de thinking cuando la tarea no la requiere.
- Inferencia local en Apple Silicon: la cuantizacion Q8_0 (29,1 GB) es practicamente sin perdida y encaja en equipos con 32 GB o mas de memoria unificada.

## Benchmarks y rendimiento

La model card incluye una comparacion grafica con Qwen3.8-27B, pero los valores completos no se detallan en la informacion proporcionada. Los datos citados textualmente son los siguientes:

| Metrica | Kvark-Sparkle-1.5-27B | Qwen3.8-27B | Diferencia |
|---|---|---|---|
| RAG de documentos balcanicos (pp) | no disponible el valor absoluto | no disponible | +18,9 pp |
| Precision publica en 3.656 items emparejados | 83,5 % | 83,4 % | +0,1 pp |
| Agentes de codigo SWE (pp) | no disponible el valor absoluto | no disponible | +9,4 pp |
| Tokens de razonamiento en 6 lenguas balcanicas | no disponible el valor absoluto | no disponible | -44,9 % |
| Abstención en RAG balcanico | 100 % | no disponible | no disponible |

Advertencia: el autor indica que estas puntuaciones se midieron sobre los pesos FP8 en vLLM, no sobre los ficheros GGUF. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia segun cuantizacion: IQ4_XS 15,5 GB, Q4_K_M 17,0 GB, Q5_K_M 19,6 GB, Q6_K 22,4 GB, Q8_0 29,1 GB, BF16 54,6 GB (en tres shards).
- Cache KV adicional (solo capas de atencion completa): 2,1 GB en f16 a 32.768 tokens, 4,3 GB a 65.536, 8,6 GB a 131.072 y 17,2 GB a 262.144; en q8_0 se reduce aproximadamente a la mitad (1,1 / 2,3 / 4,6 / 9,1 GB).
- Proyector de vision: 0,9 GB adicionales en F16 si se usa entrada de imagen.
- GPU recomendadas: Q4_K_M esta pensado para GPUs de 24 GB (RTX 4090, A10G, L4 con margen limitado). Q8_0 requiere 32 GB o mas (A100 40 GB, H100, RTX 5090). BF16 encaja en A100 80 GB o H100.
- Cabe en GPU de consumo: si, con Q4_K_M o IQ4_XS en una RTX 4090 de 24 GB; Q5_K_M y Q6_K dejan poco margen para cache KV en 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/Egzakta/Kvark-Sparkle-1.5-27B-GGUF:Q4_K_M`), LM Studio (contexto recomendado 65.536, temperatura 1.0, top_p 0.95, top_k 20). Los benchmarks del autor se midieron en vLLM con pesos FP8, pero esa ruta no esta documentada en esta ficha.
- Latencia y throughput: no disponibles. La decodificacion especulativa con MTP (`--spec-draft-n-max 3`) esta pensada para reducir la latencia de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kvark-Sparkle-1.5-27B | 27,3 B | 262.144 | Apache 2.0 | GGUF, BF16 | Multimodal, 7 idiomas balcanicos, MTP |
| Qwen3.8-27B | 27 B (aproximado, no confirmado) | no disponible | no disponible | no disponible | Referencia usada por el autor en sus benchmarks; sin datos publicos en esta ficha |
| Modelos de ~27 B con atencion hibrida | no disponible | no disponible | no disponible | no disponible | No se dispone de comparaciones verificadas en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria. La unica referencia concreta es Qwen3.8-27B, utilizada por el autor como linea base, pero sus especificaciones no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Los benchmarks declarados por el autor se midieron sobre pesos FP8 en vLLM, no sobre los GGUF; el rendimiento real de las cuantizaciones puede diferir.
- Solo existe una comparacion contra un unico modelo (Qwen3.8-27B) y los valores absolutos de la mayoria de metricas no se publican, lo que impide validar las mejoras de forma independiente.
- El repositorio tiene 1 like y 2.168 descargas en el momento de la consulta: es un modelo poco contrastado por la comunidad.
- La cobertura linguistica se limita a siete idiomas (ingles y seis lenguas balcanicas); el rendimiento en castellano, frances, aleman u otros idiomas no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad ni de calibracion fuera del benchmark de RAG balcanico.
- Sesgos conocidos: no se documentan en la informacion disponible; la ausencia de una evaluacion de sesgos es en si misma un riesgo para produccion.
- El modo thinking consume tokens adicionales; el autor declara una reduccion del 44,9 % frente a Qwen3.8-27B, pero no el consumo absoluto.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base original (Egzakta/Kvark-Sparkle-1.5-27B) debe consultarse para confirmar terminos y procedencia de los datos de entrenamiento.
- El soporte de tool calling no se confirma explicitamente en la model card; conviene validarlo antes de disenar agentes que dependan de function calling.
- La cuantizacion Q6_K y superiores requieren 32 GB o mas de VRAM si se quiere mantener contexto largo, lo que excluye la mayoria de GPUs de consumo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B
- Repositorio de llama.cpp (mencionado como runtime): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- No se han encontrado en la informacion proporcionada papers, blogs ni demos adicionales.
