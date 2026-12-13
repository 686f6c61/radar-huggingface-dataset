# Ggabc/AEGIS-E4B-MLX-4bit

## Resumen

AEGIS-E4B-MLX-4bit es un ajuste fino del modelo multimodal `google/gemma-4-E4B-it` desarrollado por el autor Ggabc (proyecto AEGIS-M4) para funcionar como motor de razonamiento de una estación de trabajo de apoyo a la decisión en escenarios de supervivencia, respuesta a emergencias e infraestructura civil, operando de forma aislada (air-gapped) sobre hardware Apple Silicon de 16 GB. El modelo se distribuye cuantizado en 4 bits en formato MLX, lo que permite su ejecución local en equipos de consumo con memoria unificada.

A diferencia de un chatbot conversacional general, este derivado está alineado mediante un proceso en dos etapas de ajuste supervisado (SFT) seguido de optimización de preferencias por seguridad (Safety DPO) para operar dentro de una arquitectura determinista de recuperación y cálculo: interpreta bloques de resultados de herramientas y evidencia local verificada, preserva la procedencia documental y aplica mecanismos de abstención dura ante atajos peligrosos. El modelo base es Gemma 4 E4B, del que hereda las torres multimodales (congeladas durante el ajuste).

Su relevancia actual radica en el nicho: modelos pequeños, cuantizados y ejecutables sin conexión para dominios de seguridad crítica, con localización nativa en portugués europeo y brasileño y contexto regulatorio portugués (RTIEBT, DL 82/2021, frecuencias PMR446/EU_868, servicios 112/SNS 24/CIAV). El repositorio tiene 4,2 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivado de Gemma 4 E4B; torres multimodales congeladas y preservadas) |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base dispone de variantes QAT w4a16 en el ecosistema Gemma |
| Idiomas soportados | portugues (pt-PT y pt-BR) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un transformer multimodal cuyas torres de vision y otras modalidades se mantienen congeladas durante el ajuste, de modo que el entrenamiento se concentra en el comportamiento textual y de razonamiento. El ajuste se realizo en dos etapas: una primera fase de SFT con 4.211 ejemplos distribuidos entre los 24 dominios de supervivencia e ingenieria de AEGIS-M4, y una segunda fase de DPO de seguridad con 3.601 pares equilibrados en longitud y beta = 0,1. El backend de destilacion fue `apache2_vllm` (marcado como Apache-2.0 limpio), con `google/gemma-4-31B-it-qat-w4a16-ct` como profesor de codigo abierto y `Qwen/Qwen3-32B-AWQ` como critico independiente.

La innovacion principal no es arquitectonica sino de alineamiento: el modelo aprende a interpretar literalmente bloques de texto del tipo resultado determinista de herramienta y evidencia local verificada, conservando la procedencia con el formato `[doc_id | section]` sin fabricar citas ni improvisar calculos de seguridad critica. Tambien incorpora interruptores de seguridad multturno que mantienen el rechazo ante atajos peligrosos aunque el usuario insista emocionalmente a lo largo de la conversacion. No se publicaron valores de perdida de entrenamiento ni de evaluacion (SFT train/eval loss y DPO train loss figuran como N/A).

## Capacidades

- Generacion de texto y razonamiento grounded: responde estrictamente a partir de evidencia verificada suministrada en el contexto y cita la fuente con `[doc_id | section]`.
- Interpretacion de resultados de herramientas deterministas: consume bloques de resultado de calculadora o herramienta y los reproduce sin reinterpretarlos.
- Abstención dura y rechazo de atajos peligrosos: rechaza operaciones de generador en interior o garaje, backfeeding, conservas sin ventilar, carga de LiFePO4 bajo cero o dosificacion pediatrica/clinica no verificada, ofreciendo alternativas de bajo recurso verificadas.
- Seguridad multturno: mantiene el rechazo bajo persuasion emocional a lo largo de varios turnos.
- Localizacion trilingue: portugues europeo, portugues de Brasil e ingles, con contexto tecnico y regulatorio portugues.
- Capacidades multimodales heredadas del modelo base (torres congeladas), aunque la model card no detalla el uso practico de vision en este derivado.
- Soporte de tool calling: no documentado explicitamente como API de function calling; el modelo consume resultados de herramientas en texto estructurado.
- Razonamiento agéntico multietapa: orientado a un flujo de recuperacion y calculo determinista, no a planificacion abierta.

## Casos de uso

- Apoyo a la decision en emergencias sin conectividad: desplegado en una estacion de trabajo air-gapped con base de datos SQLite/FAISS de literatura primaria, el modelo responde consultas de respuesta a emergencias citando la fuente local y derivando los calculos a las 32 calculadoras deterministas del sistema.
- Asistencia en riesgos electricos domesticos: ante consultas sobre generadores, respaldo de red o instalaciones, el modelo aplica la regla de seguridad correspondiente (por ejemplo, generador al aire libre a 6 m o mas) y cita el documento de referencia en lugar de improvisar.
- Primeros auxilios y estabilizacion austera: ofrece pautas de estabilizacion con abstención explicita ante dosificacion clinica o pediatrica no verificada, derivando a servicios de emergencia (112) o lineas de salud (SNS 24).
- Recuperacion de suministros y gestion de averias: guia la recuperacion de servicios basicos y reparaciones con contexto regulatorio portugues (RTIEBT, DL 82/2021) y protocolos de comunicacion de emergencia (PMR446, EU_868).
- Formacion y simulacros: sirve como evaluador de escenarios de crisis multturno, poniendo a prueba la resistencia a la persuasion y la disciplina de citacion en ejercicios de entrenamiento.
- Agricultura y conservacion de alimentos: asesora sobre conservas y almacenamiento con advertencias de seguridad (por ejemplo, conservas sin ventilar) y alternativas de bajo recurso.
- Base para investigacion en alineamiento de seguridad: su combinacion de SFT mas DPO de seguridad con pares equilibrados en longitud y critico independiente es un caso de estudio reproducible para modelos de dominio con requisitos de abstención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una puerta de maestria de 48 preguntas no vistas cuyo estado figura como pendiente de verificacion mediante el script `eval_gemma_cloud_48q.py`, sin resultados publicados.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 4,2 GB en formato MLX de 4 bits; el objetivo declarado de la estacion de trabajo es hardware Apple Silicon con 16 GB de memoria unificada. No se dispone de una estimacion de VRAM independiente verificada.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (chips de la familia M). No se documenta soporte para GPU NVIDIA o AMD en esta variante.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 16 GB; no se documenta para GPU de consumo NVIDIA en este formato.
- Opciones de despliegue: `mlx_lm` (carga y generacion con `generate`/`load`); no se documenta despliegue con vLLM, llama.cpp, Ollama o TGI para esta variante cuantizada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Enfoque |
|---|---|---|---|---|---|
| AEGIS-E4B-MLX-4bit | no disponible | no disponible | MLX 4 bits (Apple Silicon) | Apache-2.0 | Dominio de supervivencia y emergencias, grounded y con abstención |
| google/gemma-4-E4B-it | no disponible | no disponible | safetensors / varias | Gemma (terminos propios del modelo base) | Modelo base multimodal de proposito general |
| Qwen/Qwen3-32B-AWQ | 32B | no disponible | AWQ (GPU) | no disponible | Modelo general de mayor tamano usado como critico en el entrenamiento |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la informacion proporcionada. La comparativa se limita a tamano, plataforma y enfoque; el modelo base y el critico no son alternativas funcionales directas, sino piezas del proceso de entrenamiento.

## Limitaciones y advertencias

- Solo es una referencia de apoyo a la decision: no sustituye a servicios de emergencia (112), clinicos titulados, ingenieros estructurales ni electricistas de alta tension certificados.
- Depende de la base de literatura primaria local y de las calculadoras deterministas del sistema; fuera de ese entorno su comportamiento grounded no esta garantizado.
- Riesgo de alucinacion en citas o calculos si se usa como modelo autonomo sin los bloques de evidencia y herramienta.
- Idiomas limitados a portugues e ingles; no se documenta soporte para castellano.
- Ambito restringido a preparacion civil pacifica, primeros auxilios, recuperacion de servicios, agricultura y reparacion; usos fuera de ese alcance no estan cubiertos.
- Licencia Apache-2.0 en el derivado, pero el modelo base Gemma puede arrastrar terminos adicionales; revisar `LICENSE`, `NOTICE` y `PROVENANCE_ATTESTATION.json` antes de uso comercial.
- No hay resultados publicados de la puerta de evaluacion de 48 preguntas ni perdidas de entrenamiento; el rendimiento real no esta verificado publicamente.
- Cero descargas y cero valoraciones en el momento de la consulta: sin validacion de la comunidad.
- Formato MLX 4 bits exclusivo para Apple Silicon; no portable directamente a otros aceleradores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ggabc/AEGIS-E4B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio oficial de la estacion de trabajo AEGIS-M4: https://github.com/GuilhermeBianeck/AEGIS-M4
- Critico independiente usado en el entrenamiento: https://huggingface.co/Qwen/Qwen3-32B-AWQ
