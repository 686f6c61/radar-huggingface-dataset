# mradermacher/Qwen4-35B-A3B-RP-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-RP-Uncensored-GGUF es una cuantizacion estatica en formato GGUF del modelo master-is-six/Qwen4-35B-A3B-RP-Uncensored, un derivado de la familia Qwen4 con arquitectura Mixture of Experts (MoE) orientado a roleplay y escritura creativa sin rechazos. El trabajo de cuantizacion lo firma mradermacher, un mantenedor conocido en Hugging Face por publicar conversiones GGUF de modelos populares para su uso en llama.cpp, Ollama y entornos de escritorio. El modelo base incorpora técnicas de abliteration y un modo dual de censura, con etiquetas que declaran soporte para contexto de hasta 1 millon de tokens y capacidades multimodales (VLM).

El interés de esta ficha radica en que ofrece un modelo MoE de gran tamano (55.500 millones de parametros totales segun safetensors, aunque la nomenclatura comercial lo denomine 35B-A3B) en cuantizaciones que van desde Q2_K (25,3 GB) hasta Q8_0 (59,5 GB), lo que permite desplegarlo en hardware de consumo de gama alta. La licencia Apache 2.0 facilita su uso comercial, aunque el caracter "uncensored" y "abliterated" implica que las salvaguardas habituales de alineamiento han sido eliminadas o reducidas deliberadamente.

La ficha se basa exclusivamente en los metadatos y la model card publicados; no se han encontrado resultados de benchmarks ni documentacion tecnica adicional del modelo base en la busqueda web realizada, por lo que muchos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun tags `moe` y `qwen4_moe`; multimodal (VLM) con proyector mmproj |
| Parametros totales | 55.518.065.792 (55,5 mil millones, dato de safetensors) |
| Parametros activos | no disponible (la nomenclatura "A3B" sugiere ~3 mil millones activos, no confirmado en la informacion) |
| Longitud de contexto | 1.000.000 de tokens (tag `1m-context`, no verificado en documentacion tecnica) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, tal como indican las etiquetas `moe` y `qwen4_moe`. El nombre comercial "35B-A3B" sigue la convencion de Qwen para modelos MoE donde el primer numero indica parametros totales (aqui 35B en la denominacion, aunque safetensors reporta 55,5B reales) y el sufijo "A3B" los parametros activos por token (aproximadamente 3 mil millones). Esta discrepancia entre nombre y conteo real de parametros conviene tenerla en cuenta al planificar el hardware. El modelo incorpora un proyector multimodal (mmproj) que habilita entrada de imagenes, por lo que se trata de un VLM.

El modelo base ha sido sometido a un proceso de abliteration, una tecnica que identifica y neutraliza las direcciones de activacion asociadas a comportamientos de rechazo, y declara un "modo dual uncensored" y "zero-refusal". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La model card del cuantizador no aporta detalles sobre el proceso de post-entrenamiento del modelo original, mas alla de los tags `post-trained` y `abliterated`. Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y roleplay multi-turno, orientado a plataformas como SillyTavern.
- Escritura creativa: narrativa, ficcion y dialogos, segun los tags `creative-writing` y `roleplay`.
- Procesamiento multimodal de imagenes gracias al proyector mmproj incluido en el repo (variantes Q8_0 y f16).
- Contexto largo declarado de hasta 1 millon de tokens (tag `1m-context`), adecuado para conversaciones o documentos extensos.
- Modo "uncensored" con abliteration y "zero-refusal": el modelo evita los rechazos tipicos de los modelos alineados.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos de idioma.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion.

## Casos de uso

- Roleplay conversacional en local: el modelo esta disenado para sesiones multi-turno en SillyTavern u otros frontends, con contexto declarado de 1M tokens que permite mantener personajes y tramas coherentes durante conversaciones muy largas.
- Escritura creativa asistida: generacion de narrativa, dialogos y ficcion sin las restricciones de contenido de los modelos alineados, util para autores que trabajan generos adultos o temas sensibles.
- Analisis de imagenes en conversacion: gracias al proyector mmproj, puede describir o comentar imagenes dentro de un flujo de chat, por ejemplo para narrar escenas visuales en una partida de rol.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (36,1 GB) o IQ4_XS (31,3 GB) caben en configuraciones con 48 GB de VRAM o en sistemas con offloading parcial a RAM, lo que permite ejecutar un MoE grande en hardware asequible.
- Prototipado de asistentes sin filtros para investigacion: util para estudiar el comportamiento de modelos abliterated, comparar respuestas antes y despues de la abliteration o evaluar riesgos de seguridad en entornos controlados.
- Generacion de contenido en ingles y chino: al soportar ambos idiomas, puede emplearse en proyectos de escritura o traduccion creativa entre esas dos lenguas.
- Experimentacion con contexto largo: el supuesto contexto de 1M tokens permite probar tecnicas de recuperacion en documentos extensos o resumenes de conversaciones muy largas, aunque la ventana real efectiva debe validarse empiricamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar cache KV): Q2_K ~25,3 GB; Q3_K_M ~29,1 GB; IQ4_XS ~31,3 GB; Q4_K_S ~34,8 GB; Q4_K_M ~36,1 GB; Q5_K_M ~40,9 GB; Q6_K ~51,1 GB; Q8_0 ~59,5 GB. Añadir el proyector multimodal (0,7-1,0 GB) si se usa vision.
- El contexto de 1M tokens declarado incrementaria enormemente la cache KV; en la practica conviene limitar la ventana a valores manejables (por ejemplo 8K-32K) en hardware de consumo.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y contexto largo; RTX 4090 (24 GB) solo admite las cuantizaciones mas pequenas con offloading parcial o contexto reducido; configuraciones multi-GPU o con mucha RAM del sistema son necesarias para Q4_K_M en adelante.
- Cabe en GPU de consumo: parcialmente. Q2_K y Q3_K_S pueden caber en 24 GB con contexto corto; el resto requiere offloading a RAM o GPUs de 48 GB (RTX 6000 Ada, A6000) o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros frontends compatibles con GGUF; el repo incluye variantes mmproj para soporte multimodal en llama.cpp. vLLM y TGI no consumen GGUF de forma nativa en este formato.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con pocos parametros activos, el throughput por token deberia ser superior al de un modelo denso de 55B, pero no hay mediciones publicadas en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-GGUF (este) | 55,5B totales (MoE, ~3B activos por nombre) | 1M declarado | Apache 2.0 | GGUF | Roleplay, uncensored, multimodal |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B (MoE, ~3B activos) | no disponible | no disponible | GGUF | Alternativa abliterated de generacion anterior, misma familia Qwen |
| Modelos densos de ~30-35B en GGUF | 30-35B | 32K-128K tipico | variable | GGUF | Mayor coste por token al no ser MoE; sin abliteration por defecto |

La comparacion con modelos de la misma categoria se limita a la referencia encontrada en la busqueda web (Qwen3-30B-A3B-abliterated). No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Modelo abliterated y "uncensored": las salvaguardas de seguridad han sido eliminadas o debilitadas, por lo que puede generar contenido danino, ilegal o sexualmente explicito. No es apto para productos dirigidos al publico general sin moderacion adicional.
- Riesgo de alucinacion: como cualquier LLM, puede inventar hechos; la ausencia de benchmarks impide cuantificar su fiabilidad.
- Discrepancia entre nombre y parametros: la denominacion "35B" no coincide con los 55,5B reportados en safetensors, lo que puede llevar a errores de planificacion de hardware.
- Contexto de 1M tokens no verificado: el dato proviene solo de un tag; la ventana real efectiva y su calidad en contextos largos no estan documentadas.
- Idiomas limitados a ingles y chino: no hay soporte declarado para castellano, lo que reduce su utilidad en produccion en espanol.
- Licencia Apache 2.0 permite uso comercial, pero el caracter uncensored traslada al desplegador la responsabilidad legal y etica del contenido generado.
- El repo pesa 406,9 GB en total por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.
- Solo 5 likes y 42.141 descargas en el momento de la consulta: comunidad pequena, poca validacion externa.
- El modelo base (master-is-six/Qwen4-35B-A3B-RP-Uncensored) no cuenta con documentacion tecnica detallada en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-RP-Uncensored-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-RP-Uncensored-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub de mradermacher: https://github.com/mradermacher
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Alternativa abliterated de la generacion anterior: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
