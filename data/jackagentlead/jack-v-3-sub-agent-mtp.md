# JackAgentLead/Jack-v.3-Sub-Agent-MTP

## Resumen

Jack-v.3-Sub-Agent-MTP es un ajuste fino publicado por JackAgentLead (JML) sobre el modelo cuantizado prism-ml/Ternary-Bonsai-2.5-27B-GGUF. Se distribuye como un unico archivo GGUF de 7,37 GiB para llama.cpp, con soporte declarado de tool calling, razonamiento agentico y entrada multimodal imagen-texto. Su objetivo no es mejorar las capacidades brutas del modelo base, sino estabilizar el comportamiento en bucles agenticos de multiples turnos y en el protocolo de llamadas a herramientas, un punto donde los modelos ternarios o de 2 bits suelen degradarse.

El autor reporta que el ajuste consiste en cambios in-place sobre la plantilla de chat (8.952 bytes, sin etiquetas think) y en la reescala de bloques de 14 filas de output.weight en FP16 (de 248.320 filas, un 0,0056%). Segun la model card, esta intervencion elimina bucles regresivos de autodaudo y fugas de texto en el protocolo de herramientas que aparecen en el modelo base cuantizado. No se aportan datos verificables de entrenamiento, parametros ni evaluaciones independientes.

El repositorio es muy reciente (creado y actualizado el 23 de diciembre de 2026) y no registra descargas ni reacciones. Su relevancia es tecnica: documenta una hipotesis concreta sobre tokens de bifurcacion de flujo de control en modelos de razonamiento cuantizados de forma agresiva y propone una mitigacion local, reproducible y de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa MTP (multi-token prediction) y codificador de vision multimodal; derivado de prism-ml/Ternary-Bonsai-2.5-27B-GGUF |
| Parametros totales | no disponible (el identificador del modelo base indica 27B, sin verificar) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 256.000 en las pruebas locales citadas por el autor; no se especifica en metadatos como valor oficial |
| Tipos de cuantizacion | GGUF cuantizado (el artefacto citado se describe como 2,25 bits por peso en la proyeccion de salida); soporte de KV cache Q4 segun el autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), 7,37 GiB, 866 tensores, 49 pares KV, 1 capa MTP |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal con una capa de multi-token prediction (MTP) adicional, propio de los modelos con cabeza de borrador para decodificacion especulativa en llama.cpp. Segun el autor, el modelo cuenta con 866 tensores, 49 pares de capas KV y 1 capa MTP, y comparte output.weight con blk.64.nextn.shared_head_norm.weight, lo que confirma la alineacion de la cabeza de borrador. Del modelo base se hereda la cuantizacion ternaria o de 2 bits. No se detalla la composicion del dataset, el numero de tokens de entrenamiento, ni si hubo RLHF o DPO.

El trabajo del autor, publicado como whitepaper under el titulo "Trace-Driven Anchor Calibration", no es un reentrenamiento sino una calibracion sobre el binario: una plantilla de chat sin etiquetas think (8.952 bytes) y reescala de bloques en FP16 sobre 14 de 248.320 filas de output.weight (0,0056%). La hipotesis tecnica es que, en modelos de razonamiento cuantizados de forma agresiva, menos del 1% del vocabulario (tokens de bifurcacion como Wait, Actually, Let, Hmm o delimitadores estructurales) concentra el control del flujo de razonamiento y que una perturbacion de cuantizacion puede convertir una autoverificacion sana en un estancamiento de miles de tokens. La metodologia reportada usa 5 brazos 2x2 con 3 semillas (6, 523 y 911), 15 ejecuciones por brazo, top_k = 20 y max_tokens = 32.768.

## Capacidades

- Generacion de texto conversacional multi-turno con ventanas de contexto muy largas (hasta 256.000 segun las pruebas del autor).
- Razonamiento con modo de pensar activable o desactivable (thinking on/off), aunque por defecto usa una plantilla sin etiquetas think.
- Llamada a herramientas (tool calling) y function calling, con el protocolo estabilizado segun el autor para evitar fugas de prosa y llamadas mal formadas.
- Ejecucion agentica secuencial y multi-paso, incluido el uso como subagente dentro de una orquestacion.
- Entrada multimodal imagen-texto mediante un proyector de vision que debe cargarse aparte.
- Decodificacion especulativa mediante la capa MTP (configuracion sugerida: MTP Max 2, MTP Min 0).
- Razonamiento con concurrencia alta: el autor reporta 20 peticiones concurrentes a 256.000 de contexto en 16 GB de VRAM con KV cache en Q4.

## Casos de uso

- Orquestacion de subagentes con tool calling en local: el ajuste busca eliminar reauditorias repetidas y llamadas en paralelo dependientes, por lo que encaja como subagente con protocolos de herramientas estrictos en un pipeline multi-turno.
- Analisis de capturas y documentos con texto: al aceptar entrada imagen-texto, permite extraer informacion de pantallas o paginas y encadenarla con llamadas a herramientas de consulta o escritura.
- Automatizacion de escritorio o agentes informaticos: la combinacion de vision y tool calling permite operar sobre interfaces graficas y ejecutar acciones mediante herramientas, con mitigacion de fugas de narracion previas a la llamada.
- Procesamiento de contextos largos en maquina de desarrollador: con 256.000 tokens y KV cache Q4 reportado, viable para analisis de repositorios, registros extensos o transcripciones largas en una sola GPU de 16 GB.
- Revisión de codigo y depuracion asistida: el razonamiento amplio con estabilidad de bucle evita los estancamientos de autodaudo que penalizan tareas donde el modelo ya ha encontrado la solucion.
- Servicios de atencion tecnica multi-turno con herramientas: el modelo mantiene el protocolo de llamadas tras recibir resultados, lo que reduce descuadres en flujos de confirmacion y recuperacion de datos.
- Generacion de borradores especulativos: la capa MTP permite una decodificacion mas rapida sin cambiar la interfaz, util en despliegues llama.cpp con requisitos de latencia.

## Benchmarks y rendimiento

Los unicos resultados presentes en la model card son del whitepaper, en un protocolo propio y con semillas fijas, no comparables con benchmarks publicos estandar. Se reproducen tal cual:

| Configuracion (5 brazos 2x2x3 semillas) | Tasa de exito | Tokens de razonamiento | Fugas en turnos de herramienta |
|---|---|---|---|
| Plantilla reducida + 14 filas ajustadas de output.weight | 15/15 (100,0%) | 49.972 | 0 |
| Modelo base con plantilla xhigh fija | 14/15 (93,3%) | 50.944 | 10 |
| Plantilla reducida sin filas ajustadas | 13/15 (86,7%) | 79.572 | 0 |

La model card incluye ademas la linea "Trust Me, Bro: 110%", que es una broma del autor y no un resultado. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- Tamano del repositorio: 8,8 GB; artefacto GGUF citado: 7,37 GiB (866 tensores, 49 pares KV, 1 capa MTP).
- VRAM: el autor reporta ejecucion exitosa con 20 concurrencias, 256.000 de contexto y KV cache Q4 en 16 GB de VRAM. Para uso de un solo usuario la huella deberia ser menor, aunque no se aporta medicion.
- GPU de consumo: por el dato anterior, compatible con tarjetas de 16 GB como RTX 4080, RTX 4090 o RTX 5080, siempre con KV cache cuantizada.
- GPU de servidor: no se detallan pruebas en A100, H100 o similares.
- Despliegue: llama.cpp, LM Studio y Jan.ai se citan explicitamente. El tag endpoints_compatible sugiere compatibilidad con la API de endpoints tipo OpenAI.
- Latencia y throughput: no disponible.
- Configuracion recomendada por el autor: repeat_penalty 1,1; top_k 20; MTP Max 2; MTP Min 0; cargar el proyector de vision si se usa el modo multimodal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jack-v.3-Sub-Agent-MTP | no disponible (base de 27B) | 256.000 reportado en pruebas | 15/15 en el protocolo propio del autor | apache-2.0 | GGUF en Hugging Face |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (modelo base) | 27B segun nombre | no disponible | 14/15 con plantilla xhigh en el mismo protocolo | no disponible en esta ficha | GGUF en Hugging Face |
| Modelos 27B cuantizados a 2-3 bits con soporte MTP (familia Qwen 3.x) | 27B en adelante | no disponible | no disponible | no disponible | GGUF en Hugging Face |

La comparativa se limita al modelo base y a la familia de referencia; no se dispone de evaluaciones independientes que permitan ordenar estas variantes frente a otros modelos de 27B.

## Limitaciones y advertencias

- Todos los datos de rendimiento provienen del propio autor, con protocolo propio, sin revision externa y con un numero reducido de semillas (3). La tasa del 100,0% corresponde a 15 ejecuciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso independiente.
- La model card mezcla especificacion tecnica con contenido promocional ("Jack Kernel — Version 1 Open Source Coming Soon"); conviene tratar las afirmaciones como no verificadas.
- El proyecto declara que el proyector de vision debe cargarse por separado; sin el, las capacidades de imagen-texto no estan disponibles.
- El artefacto citado (7,37 GiB) no coincide con el tamano del repositorio (8,8 GB), lo que sugiere que hay archivos adicionales; no se detalla su contenido.
- El ajuste llama a los tokens de control (Wait, Actually, Hmm y similares) como puntos criticos; modificaciones locales de este tipo pueden no transferirse a otras plantillas, contextos o motores.
- No hay informacion sobre sesgos, cobertura idiomatica ni riesgos de alucinacion especificos.
- Licencia apache-2.0 declarada en el modelo, pero no se confirma la licencia efectiva del modelo base ni sus condiciones de redistribucion.
- Riesgo de alucinacion propio de modelos de razonamiento cuantizados de forma agresiva: el propio autor documenta que las metricas teacher-forced no detectan las derivas en ejecucion libre.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JackAgentLead/Jack-v.3-Sub-Agent-MTP
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Repositorio GitHub del proyecto Jack Kernel: https://github.com/mlangford75-lgtm/Jack-Kernel
- Contacto del autor: mlangford75@protonmail.com
