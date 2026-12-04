# linkf-64/Project-Sentinel

## Resumen

Project-Sentinel es un fine-tune de un modelo base Qwen3.5 9B, publicado por el usuario linkf-64 en Hugging Face, que sirve como motor de lenguaje de una aplicacion local de asistente de seguridad. El modelo no es un modelo generalista independiente: forma parte de un proyecto mayor en GitHub que integra reconocimiento de voz, ejecucion de herramientas de seguridad en un contenedor Kali Linux aislado, busqueda sobre notas propias y un registro de auditoria. El repositorio incluye dos variantes en formato GGUF: `sentinel-ft` (fine-tune estandar) y `sentinel-ft-heretic` (la misma variante "abliterated" mediante la tecnica Heretic).

El modelo cuenta con 8.953.803.264 parametros (aproximadamente 9B), coherente con el Qwen3.5 9B declarado en la model card, y el repositorio ocupa 11,4 GB en total (dos GGUF de 5,7 GB cada uno). Se distribuye exclusivamente en formato GGUF para su uso con Ollama, lo que lo orienta a despliegue local en maquina de usuario mas que a inferencia en servidor. La fecha de creacion del repositorio (diciembre de 2026) y la ausencia total de descargas y likes indican que se trata de una publicacion muy reciente y sin validacion externa por parte de la comunidad.

La relevancia de este modelo es acotada y de nicho: no compite en benchmarks generales ni aporta innovaciones de arquitectura, sino que ejemplifica un patron de despliegue de LLM local para tareas de seguridad ofensiva/defensiva asistida, con controles de alcance (`scope.yaml`) y trazabilidad (`logs/audit.jsonl`). Para desarrolladores e investigadores resulta interesante como caso de estudio de integracion de un LLM fine-tuneado en un pipeline de agentes con herramientas, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5 9B; no se detalla en la model card) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (pesos de 5,7 GB por variante; nivel de cuantizacion exacto no disponible) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el repo base segun metadatos, pero la distribucion es GGUF) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Por el nombre y el tamano (9B) se infiere que se trata de un fine-tune sobre Qwen3.5 9B, un transformer decoder-only, pero no se aportan detalles sobre numero de capas, dimension oculta, atencion (estandar o lineal), ni sobre la composicion del dataset de entrenamiento, el numero de tokens utilizados o si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se especifica el metodo de fine-tuning ni si se congelaron capas.

La innovacion tecnica documentada no esta en el modelo sino en el sistema que lo rodea: la aplicacion Project-Sentinel impone un control de alcance de red mediante `scope.yaml`, registra cada accion en `logs/audit.jsonl` y ejecuta las herramientas de seguridad dentro de un contenedor Docker de Kali Linux. La variante `sentinel-ft-heretic` aplica la tecnica Heretic de "abliteration", que elimina o atenua los rechazos del modelo base; la model card no detalla el procedimiento ni su impacto en calidad. El sistema de voz usa push-to-talk con transcripcion y sintesis locales, y la busqueda sobre notas propias devuelve citas.

## Capacidades

- Generacion de texto conversacional en el contexto de un asistente de seguridad local.
- Ejecucion de herramientas de seguridad dentro de un contenedor Kali Linux aislado (orquestacion via el sistema Sentinel, no capacidad nativa del modelo).
- Busqueda sobre notas propias del usuario con devolucion de citas (RAG local integrado en la aplicacion).
- Interaccion por voz: transcripcion de entrada (push-to-talk) y sintesis de respuesta.
- Registro de auditoria de cada accion en `logs/audit.jsonl`.
- Control de alcance de red mediante `scope.yaml` para toda accion de red.
- Soporte de tool calling / function calling: no confirmado explicitamente en la model card; el sistema ejecuta herramientas, pero no se detalla si el modelo emite llamadas estructuradas o si la orquestacion es externa.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio nativo, thinking mode): no disponibles; la voz se gestiona en la aplicacion, no en el modelo.

## Casos de uso

- Asistente de seguridad en puesto de trabajo local: el modelo responde consultas de seguridad y propone comandos que se ejecutan en un contenedor Kali aislado, con alcance de red restringido por `scope.yaml` y trazabilidad completa en el log de auditoria.
- Analisis de notas y documentacion propia: mediante el RAG local integrado, el modelo recupera fragmentos de las notas del usuario y responde con citas, util para equipos que mantienen bases de conocimiento de seguridad.
- Automatizacion de tareas de reconocimiento en laboratorio: el sistema puede lanzar herramientas de enumeracion dentro del contenedor, con confirmacion previa del usuario y registro de cada accion, adecuado para entornos de formacion o CTF.
- Operacion por voz en escenarios con las manos ocupadas: el modo push-to-talk con respuesta hablada permite consultar al asistente sin teclado, por ejemplo durante una revision en un rack o una auditoria fisica.
- Despliegue offline en maquinas sin conectividad: al ejecutarse con Ollama de forma local y sin dependencia de la nube, el modelo es adecuado para entornos air-gapped donde no se permite enviar datos a APIs externas.
- Base para experimentacion con fine-tunes especializados: al ser un fine-tune de Qwen3.5 9B en GGUF, sirve como punto de partida para quien quiera reproducir o adaptar el pipeline de Sentinel a otros dominios con los mismos controles de alcance y auditoria.
- Estudio de "abliteration": la variante `sentinel-ft-heretic` permite comparar el comportamiento con y sin rechazos del modelo base en un caso de uso concreto, util para investigacion sobre alineacion y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM minima indicada por el autor: 16 GB (en WSL2 se recomienda asignar al menos 12 GB).
- Espacio en disco: 35 GB libres (dos modelos 11,4 GB, imagen Kali 5,7 GB, imagenes de laboratorio 4 GB, voz 0,4 GB y margen para una descarga).
- GPU: el autor no fija un minimo; en Windows/WSL2, Ollama usa la GPU solo con NVIDIA (a traves del driver de Windows); con Intel y AMD Ollama corre en CPU y las respuestas son mas lentas.
- VRAM estimada para inferencia: no disponible de forma explicita; con pesos GGUF de 5,7 GB por variante, la VRAM necesaria sera del orden del tamano del fichero mas el contexto, pero no se confirma el nivel de cuantizacion.
- Cabe en GPU de consumo: probablemente si en tarjetas con 8 GB o mas de VRAM, aunque el autor no lo confirma; en CPU es funcional pero mas lento.
- Opciones de despliegue: Ollama (soporte oficial via Modelfile), con descarga mediante `hf download`; no se mencionan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Project-Sentinel (sentinel-ft) | ~9B | no disponible | no disponible | GGUF | Fine-tune de Qwen3.5 9B para asistente de seguridad local |
| Qwen3.5 9B (base) | ~9B | no disponible | no disponible | safetensors / GGUF | Modelo base del que deriva; capacidades generales |
| Alternativas de 9B para uso local | ~7-9B | variable | variable | GGUF | No se dispone de datos comparativos publicados para este fine-tune |

No se dispone de resultados de benchmarks ni de comparativas cuantitativas publicadas en la informacion proporcionada; la comparativa con alternativas de la misma categoria no esta disponible.

## Limitaciones y advertencias

- Ausencia total de validacion externa: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de calidad ni de reproducibilidad por terceros.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; ademas, la licencia del modelo base Qwen3.5 9B condiciona la del fine-tune y no se detalla.
- Idiomas no declarados: no se puede garantizar soporte de castellano ni de otros idiomas.
- Contexto no declarado: se desconoce la ventana maxima, lo que impide planificar tareas de contexto largo.
- Riesgo de alucinacion: inherente a cualquier LLM; en un asistente de seguridad que ejecuta comandos, una alucinacion puede traducirse en acciones destructivas, aunque el sistema mitiga con confirmaciones, `scope.yaml` y aislamiento en contenedor.
- La variante "abliterated" (Heretic) elimina rechazos del modelo base, lo que puede aumentar la probabilidad de generar contenido danino o comandos peligrosos; debe usarse solo en entornos controlados.
- Dependencia de plataforma: solo Linux (Arch/CachyOS, Ubuntu 22.04+, Debian 12+, Fedora 42+) o Windows via WSL2; macOS no soportado y Windows nativo tampoco.
- Requisito de auriculares en modo voz para evitar que el microfono capte la propia salida del asistente.
- La fecha de creacion del repositorio (diciembre de 2026) y la falta de documentacion sobre el entrenamiento impiden evaluar sesgos conocidos.
- El modelo no es un producto autonomo: su valor depende de la aplicacion Sentinel y de su configuracion; sin el resto del sistema, es un fine-tune conversacional sin capacidades diferenciales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/linkf-64/Project-Sentinel
- Fichero GGUF estandar: https://huggingface.co/linkf-64/Project-Sentinel/blob/main/gguf/sentinel-ft.gguf
- Fichero GGUF abliterated: https://huggingface.co/linkf-64/Project-Sentinel/blob/main/gguf/sentinel-ft-heretic.gguf
- Repositorio del proyecto (GitHub, segun la model card): https://github.com/linkf-64/Project-Sentinel
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
