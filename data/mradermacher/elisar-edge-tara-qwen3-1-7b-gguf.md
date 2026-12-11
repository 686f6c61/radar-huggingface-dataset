# mradermacher/ELISAR-Edge-TARA-Qwen3-1.7B-GGUF

## Resumen

ELISAR-Edge-TARA-Qwen3-1.7B-GGUF es una distribucion en formato GGUF del modelo ELISAR-Edge-TARA-Qwen3-1.7B, un ajuste fino especializado en ciberseguridad para entornos de borde (edge), automocion, IoT e ICS. El modelo original lo desarrolla el usuario sallani y esta construido sobre Qwen3-1.7B, al que se le aplica un adaptador LoRA orientado a tareas TARA (Threat Analysis and Risk Assessment) segun el estandar ISO 21434 para ciberseguridad automotriz. Esta version GGUF la publica mradermacher, un conocido cuantizador de la comunidad que genera versiones estaticas listas para llama.cpp y derivados.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo de muy pocos parametros (1.720.574.976, es decir, ~1,7B), una especializacion vertical muy concreta (analisis de amenazas y evaluacion de riesgos en sistemas embebidos y vehiculares) y un conjunto de cuantizaciones que lo hacen desplegable en hardware modesto. El modelo se presenta como "uncensored" y "abliterated", lo que implica que se ha eliminado parte de los mecanismos de rechazo del modelo base, algo relevante para contextos de auditoria de seguridad pero tambien con implicaciones eticas y de gobernanza.

Al estar en formato GGUF, el modelo esta pensado para inferencia local con llama.cpp, Ollama o LM Studio, no para despliegues de alto throughput con vLLM o TGI. El repo ocupa 16.0 GB e incluye 12 cuantizaciones estaticas que van desde Q2_K (0,9 GB) hasta f16 (3,5 GB). La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) con adaptador LoRA fusionado |
| Parametros totales | 1.720.574.976 (~1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base original en safetensors |
| Tamano del repo | 16.0 GB |
| Cuantizaciones i1 (imatrix) | disponibles en repo separado mradermacher/ELISAR-Edge-TARA-Qwen3-1.7B-i1-GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, sobre el que se aplica un ajuste fino mediante LoRA especializado en tareas de ciberseguridad TARA (Threat Analysis and Risk Assessment) conforme a ISO 21434. La model card del repo GGUF no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponderia al modelo base sallani/ELISAR-Edge-TARA-Qwen3-1.7B, que no se ha proporcionado en esta busqueda. Los tags indican "uncensored" y "abliterated", lo que sugiere que se ha aplicado una tecnica de abliteracion (eliminacion de direcciones de activacion asociadas a rechazos) para reducir las negativas del modelo en dominios de seguridad.

La innovacion tecnica destacable no esta en la arquitectura (que es la estandar de Qwen3) sino en la especializacion vertical y en la disponibilidad de cuantizaciones estaticas e imatrix. El cuantizador mradermacher indica que las versiones i1 (imatrix) suelen ser preferibles a las estaticas de tamano similar, y ofrece una grafica comparativa de perplejidad entre tipos de cuantizacion. No se documentan tecnicas como decodificacion especulativa, atencion lineal o modos de pensamiento explicitos en la informacion disponible.

## Capacidades

- Generacion de texto especializada en ciberseguridad: analisis de amenazas, evaluacion de riesgos y modelado de amenazas en contextos automotrices, IoT e ICS.
- Razonamiento sobre el estandar ISO 21434 y tareas TARA (Threat Analysis and Risk Assessment).
- Capacidades conversacionales multi-turno (tag "conversational").
- Soporte bilingue: ingles y frances.
- Modelo "abliterated"/"uncensored": reduce los rechazos en consultas de seguridad, util para auditoria y pruebas de penetracion.
- Compatible con endpoints (tag "endpoints_compatible").
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Analisis TARA automatizado en proyectos automotrices: el modelo puede ayudar a generar borradores de evaluacion de amenazas y riesgos conforme a ISO 21434 a partir de descripciones de componentes y superficies de ataque, reduciendo el trabajo manual inicial de los equipos de ciberseguridad funcional.
- Auditoria de seguridad en dispositivos IoT e ICS: al estar especializado en modelado de amenazas y ser "uncensored", puede asistir en la enumeracion de vectores de ataque y escenarios de riesgo sin las negativas tipicas de modelos alineados de forma agresiva.
- Formacion y concienciacion: generar escenarios de amenaza realistas y explicaciones de riesgo para equipos de ingenieria que necesitan entender ISO 21434 sin ser expertos en la norma.
- Asistente de documentacion de seguridad: redactar secciones de analisis de riesgo en informes tecnicos y expedientes de conformidad, en ingles o frances.
- Despliegue en entornos de borde con recursos limitados: con cuantizaciones Q4_K_M de 1,2 GB, cabe en dispositivos con poca VRAM o incluso en CPU, lo que permite llevar asistencia de ciberseguridad a entornos air-gapped o embebidos.
- Prototipado rapido de pipelines de threat modeling: integrar el modelo en scripts de llama.cpp u Ollama para generar borradores de analisis que luego revisa un humano, gracias a su bajo coste de inferencia.
- Investigacion en seguridad ofensiva/defensiva: el caracter abliterated permite explorar respuestas del modelo ante consultas que otros modelos rechazarian, util en laboratorios de investigacion con las salvaguardas adecuadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~0,9 GB, Q4_K_M ~1,2 GB, Q6_K ~1,5 GB, Q8_0 ~1,9 GB, f16 ~3,5 GB (mas overhead de contexto y runtime).
- Cabe en cualquier GPU consumer moderna: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, e incluso en GPUs de 4-6 GB con cuantizaciones bajas.
- Tambien ejecutable en CPU: con 1,7B de parametros y cuantizaciones Q4, es viable en portatiles y dispositivos de borde.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. No es adecuado para vLLM o TGI en su forma GGUF (requeriria el modelo en safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera alta velocidad en GPU consumer y velocidad moderada en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| ELISAR-Edge-TARA-Qwen3-1.7B-GGUF | ~1,7B | no disponible | Ciberseguridad TARA/ISO 21434 | Apache 2.0 | GGUF |
| Qwen3-1.7B (base) | ~1,7B | no disponible | Generico | Apache 2.0 | safetensors, GGUF |
| Modelos de ciberseguridad genericos de 7B+ | 7B+ | variable | Ciberseguridad general | variable | variable |

La comparativa con alternativas especializadas en ciberseguridad de tamano similar no esta disponible en la informacion proporcionada. Frente al Qwen3-1.7B base, la diferencia es la especializacion vertical y la abliteracion; frente a modelos de ciberseguridad mas grandes (7B-70B), la ventaja es el coste de despliegue y la posibilidad de ejecucion en borde, a costa de menor capacidad de razonamiento general.

## Limitaciones y advertencias

- Modelo de solo 1,7B parametros: capacidad de razonamiento limitada frente a modelos de 7B o superiores; adecuado para borradores y asistencia, no para decisiones de seguridad autonomas.
- Riesgo de alucinacion: como todo LLM, puede inventar referencias a clausulas de ISO 21434, vectores de ataque o riesgos inexistentes; requiere revision humana obligatoria en contextos de conformidad.
- Caracter "uncensored"/"abliterated": puede generar contenido que otros modelos rechazarian; no apto para despliegues publicos sin filtros adicionales ni para uso sin supervision.
- Idiomas limitados a ingles y frances; no se documenta soporte de castellano.
- Longitud de contexto no documentada en la informacion disponible; verificar antes de usarlo en conversaciones largas o documentos extensos.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso de un modelo abliterated en produccion recae en el integrador.
- No se documentan garantias de calidad ni evaluaciones formales; el modelo no debe usarse como unica fuente en auditorias de seguridad reguladas.

## Enlaces

- Repo GGUF: https://huggingface.co/mradermacher/ELISAR-Edge-TARA-Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/sallani/ELISAR-Edge-TARA-Qwen3-1.7B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/ELISAR-Edge-TARA-Qwen3-1.7B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ELISAR-Edge-TARA-Qwen3-1.7B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
