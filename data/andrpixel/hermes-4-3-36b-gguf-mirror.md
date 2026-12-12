# AndrPixel/Hermes-4.3-36B-GGUF-mirror

## Resumen

Hermes-4.3-36B es un modelo de lenguaje conversacional de 36.151.104.512 parametros (aproximadamente 36,15 mil millones) desarrollado por Nous Research. Esta ficha documenta un espejo no oficial publicado por el usuario AndrPixel en Hugging Face, que contiene una copia byte a byte del archivo `hermes-4_3_36b-Q4_K_M.gguf` del repositorio original `NousResearch/Hermes-4.3-36B-GGUF`, en la revision `9ce6f623874b8e9cb7617c399b67cec820b7a594`.

El modelo pertenece a la familia Hermes, orientada a asistencia conversacional, seguimiento de instrucciones y uso como base para aplicaciones de chat. Se distribuye en formato GGUF cuantizado en Q4_K_M, lo que lo hace apto para inferencia local en equipos con recursos moderados mediante llama.cpp u Ollama. El espejo declara compatibilidad con endpoints y esta etiquetado como conversacional.

La relevancia de esta publicacion es limitada: no es una publicacion oficial del desarrollador, no aporta modificaciones tecnicas y su utilidad principal es servir como copia de verificacion para pruebas de aplicaciones (segun la model card, para la app "Moy server s II"). Para uso en produccion conviene acudir siempre al repositorio original de Nous Research.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Nous Research; no se detalla en la informacion proporcionada) |
| Parametros totales | 36.151.104.512 (aproximadamente 36,15 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido en el espejo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la documentacion proporcionada. El espejo no incluye detalles sobre si se trata de un transformer denso, un modelo MoE o una arquitectura hibrida, ni sobre el numero de capas, dimensiones ocultas o mecanismo de atencion. Tampoco se documentan los datos de entrenamiento, el volumen de tokens, la composicion del corpus ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

La unica informacion tecnica verificable es el proceso de cuantizacion: el archivo distribuido es una cuantizacion Q4_K_M (aproximadamente 4 bits por peso con escalas de grupo), que reduce el peso del modelo a unos 21,8 GB de repositorio. El espejo garantiza integridad mediante SHA-256 (`17823599694fa3503ef54bf748d5078c6ce881f4d01616cafa255dc05d215a08`), identico al del archivo original en la revision indicada.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, segun la etiqueta `conversational` del repositorio.
- Uso como base para aplicaciones de chat multi-turno (proposito declarado del espejo: pruebas de la app "Moy server s II").
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Capacidades de razonamiento, codigo, matematicas, vision, audio, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se especifican idiomas soportados.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Pruebas de integracion de aplicaciones de chat: el espejo esta pensado para validar el funcionamiento de un servidor de IA propio con un modelo de 36B cuantizado en Q4_K_M, verificando la integridad del archivo mediante SHA-256 antes de desplegarlo.
- Inferencia local en estaciones de trabajo: al distribuirse en GGUF Q4_K_M (unos 21,8 GB), puede ejecutarse con llama.cpp u Ollama en equipos con suficiente memoria unificada o VRAM, sin necesidad de infraestructura de servidor.
- Asistencia conversacional en entornos con requisitos de reproducibilidad: la copia byte a byte permite fijar una revision concreta y comparar resultados entre despliegues.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la degradacion de calidad de Q4_K_M frente a otras cuantizaciones del modelo original.
- Prototipado de asistentes de texto en castellano u otros idiomas: solo si se valida previamente el comportamiento multilingue del modelo base, ya que el espejo no documenta idiomas.
- Despliegue en pipelines de CI para pruebas de regresion de aplicaciones LLM: el checksum publicado permite automatizar la verificacion del artefacto antes de cada ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 21,8 GB, por lo que se necesitan al menos unos 22-24 GB de memoria (VRAM o memoria unificada) para cargarlo, mas margen para el contexto KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada; en consumer, RTX 3090/4090 (24 GB) queda al limite y puede requerir offload parcial de capas a CPU.
- Cabe en consumer GPU: si, en RTX 3090 o RTX 4090 con 24 GB, con posible offload parcial; en GPUs de 16 GB o menos requerira offload sustancial a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hermes-4.3-36B (este espejo) | ~36,15 mil millones | no disponible | GGUF Q4_K_M | apache-2.0 | Espejo no oficial; sin benchmarks publicados en la informacion disponible |
| NousResearch/Hermes-4.3-36B-GGUF (original) | ~36,15 mil millones | no disponible | GGUF (multiples cuantizaciones) | apache-2.0 | Repositorio oficial del desarrollador; fuente del espejo |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- No es una publicacion oficial: el autor del modelo y titular de derechos es Nous Research; este repositorio es un espejo de terceros sin cambios.
- Solo incluye una cuantizacion (Q4_K_M); no hay versiones en precision completa ni otras cuantizaciones en este repositorio.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma en la informacion proporcionada.
- La licencia declarada es apache-2.0, pero se remite al archivo LICENSE del repositorio original en la revision indicada; conviene verificarlo antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria de su contenido mas alla del checksum publicado.
- Para produccion se recomienda usar el repositorio oficial `NousResearch/Hermes-4.3-36B-GGUF` y fijar la revision `9ce6f623874b8e9cb7617c399b67cec820b7a594` si se necesita exactamente el mismo artefacto.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/AndrPixel/Hermes-4.3-36B-GGUF-mirror
- Repositorio original: https://huggingface.co/NousResearch/Hermes-4.3-36B-GGUF
- Revision del modelo original: `9ce6f623874b8e9cb7617c399b67cec820b7a594`
