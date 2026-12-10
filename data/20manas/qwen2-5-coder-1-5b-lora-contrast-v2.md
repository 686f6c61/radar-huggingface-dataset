# 20Manas/qwen2.5-coder-1.5b-lora-contrast-v2

## Resumen

`qwen2.5-coder-1.5b-lora-contrast-v2` es un adaptador LoRA desarrollado por el usuario 20Manas sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct, orientado especificamente a la generacion de consultas SQL a partir de lenguaje natural (text-to-SQL) en el dominio del monitorizacion de infraestructura. No se trata de un modelo completo, sino de un adaptador PEFT que debe cargarse junto al modelo base para funcionar.

El modelo resuelve un problema acotado: permitir que equipos de operaciones y SRE consulten bases de datos de monitorizacion (tablas `Servers`, `Health_Checks`, `Incidents` y `Resource_Metrics`) mediante preguntas en lenguaje natural, sin escribir SQL manualmente. El autor es explicito al senalar que no es un modelo generalista de SQL para esquemas arbitrarios, sino un especialista de dominio disenado para integrarse en un pipeline mas amplio que incluye recuperacion hibrida de esquema, reglas deterministas post-generacion, few-shot (k=3) y validacion de intencion.

El adaptador tiene un interes limitado fuera de su dominio: apenas 39 descargas y 1 like en el momento de la consulta, y el propio autor advierte que las metricas de ejecucion cercanas a 1.0 solo se alcanzan combinando el adaptador con el sistema de reglas del repositorio companero. Es relevante como ejemplo metodologico de evaluacion honesta y de diseno de sistemas text-to-SQL medibles en dominios concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.5B (modelo base); adaptador LoRA con r=8 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango `r=8`, `alpha=16` y modulos objetivo `q_proj`, `k_proj`, `v_proj` y `o_proj` sobre el modelo Qwen2.5-Coder-1.5B-Instruct. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. El nombre "contrast" sugiere un entrenamiento con ejemplos contrastivos o pares de consultas correctas e incorrectas, pero el autor no lo explicita.

La innovacion principal no reside en la arquitectura del adaptador, sino en el diseno del sistema que lo rodea: un pipeline de recuperacion hibrida de esquema, inyeccion de valores de muestra, few-shot con k=3, comprobaciones de intencion y reglas deterministas post-generacion que corrigen patrones de fallo conocidos (fechas, proyecciones sobre `Resolved`, consultas de listado/conteo, anti-joins con cero incidentes abiertos y seleccion del host con mayor CPU o disco). El autor insiste en que el adaptador por si solo no alcanza las metricas de ejecucion reportadas.

## Capacidades

- Generacion de SQL a partir de lenguaje natural sobre un esquema de monitorizacion concreto (cuatro tablas).
- Traduccion de preguntas operativas tipo "que servidores de produccion fallaron los health checks este mes" a consultas ejecutables.
- Integracion con un pipeline de validacion que rechaza operaciones de escritura y garantiza ejecucion de solo lectura.
- Generacion de explicaciones breves fundamentadas en las filas devueltas.
- Soporte de few-shot prompting (k=3) dentro del pipeline companero.
- Capacidad de transferencia limitada a esquemas fuera de dominio (Spider), con rendimiento bajo.
- No dispone de capacidades de vision, audio ni tool calling documentadas.

## Casos de uso

- Monitorizacion de salud de servidores: un SRE pregunta "que hosts de produccion fallaron health checks esta semana" y el sistema genera una consulta SQL de solo lectura sobre `Health_Checks` filtrando por entorno y fecha, devolviendo filas y una explicacion breve.
- Gestion de incidentes: un ingeniero de guardia consulta "que hosts tienen incidentes abiertos" y el pipeline produce una anti-join contra `Incidents` donde el estado sea abierto, evitando escribir SQL manualmente durante una alerta.
- Analisis de metricas de recursos: preguntas como "cual es el host con mayor uso de CPU" se traducen en una consulta de agregacion sobre `Resource_Metrics` con ordenacion descendente y limite, adecuada porque el adaptador fue ajustado especificamente para este patron.
- Paneles operativos conversacionales: integracion del adaptador en una UI de demo que muestra filas y, en ocasiones, graficos, pensada para equipos que ya disponen de datos de salud en una base de datos pero no quieren escribir consultas recurrentes.
- Investigacion y docencia sobre text-to-SQL medible: el repositorio companero incluye evaluacion, validacion y un conjunto de pruebas bloqueado, lo que lo convierte en un ejemplo reproducible para estudiar el efecto de reglas deterministas frente al ajuste fino.
- Entornos con recursos limitados: al ser un adaptador sobre un modelo de 1.5B, puede ejecutarse en configuraciones CPU-friendly segun el autor, lo que permite desplegar prototipos de analitica conversacional sin GPU dedicada.
- Pruebas de seguridad en ejecucion de consultas: el pipeline valida y rechaza escrituras, por lo que sirve para demostrar patrones de ejecucion de solo lectura en asistentes de datos.

## Benchmarks y rendimiento

| Conjunto | Exact match | Execution | Notas |
|---|---|---|---|
| Test original (4 preguntas) | 0.75 | 1.0 | desarrollo |
| 18 retenidas (dev) | 0.56 | 1.0 | las reglas contribuyen; ajustado contra ellas |
| Multi-DB bloqueado + few-shot + reglas v2 | 0.625 | 1.0 | afirmacion honesta de dominio |
| Mismo bloqueado, few-shot, pre-reglas v2 | 0.54 | 0.917 | atribucion del efecto de las reglas |
| Ops bloqueado (`infrastructure_ops_v2`) + regla top-disk | 0.5 | 1.0 | sonda pequena en dominio (n=8) |
| Subconjunto Spider de 120 preguntas | ~0.05–0.14 | ~0.58–0.60 | prueba de transferencia |

El autor advierte explicitamente de que no debe citarse el 1.0 en ejecucion como logro del adaptador aislado: las reglas deterministas cierran patrones de fallo conocidos y son responsables de parte de la mejora (0.917 frente a 1.0 en el conjunto bloqueado).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 1.5B, la huella es la del modelo base mas el adaptador (muy reducido, r=8).
- GPU recomendadas: no especificadas por el autor; el modelo base de 1.5B es compatible con GPUs de consumo, aunque no se aportan mediciones.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base, aunque no hay confirmacion ni cifras en la informacion disponible.
- Opciones de despliegue: carga mediante `peft` + `transformers` (ejemplo incluido en la model card); el repositorio companero permite configurar `ADAPTER_PATH` y `LOAD_MODEL=true`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-coder-1.5b-lora-contrast-v2 (este) | 1.5B (base) + LoRA r=8 | no disponible | Text-to-SQL de dominio (monitorizacion) | Apache 2.0 | Hugging Face, 39 descargas |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | no disponible en esta ficha | Generacion de codigo general | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas genericas text-to-SQL | no disponible | no disponible | SQL sobre esquemas arbitrarios | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores text-to-SQL en la informacion proporcionada. La comparacion mas directa es con su propio modelo base, sobre el que anade especializacion de dominio a costa de perder generalidad.

## Limitaciones y advertencias

- No es un modelo generalista: el autor lo declara explicitamente inadecuado para almacenes de datos arbitrarios o esquemas desconocidos.
- Las metricas de ejecucion de 1.0 solo son validas combinando el adaptador con las reglas deterministas del pipeline; citar el adaptador aislado con esas cifras es enganoso.
- Rendimiento bajo en transferencia fuera de dominio: exact match de ~0.05–0.14 en el subconjunto Spider, lo que evidencia escasa generalizacion.
- Riesgo de alucinacion en la generacion de SQL y en las explicaciones; el autor mitiga esto limitando las explicaciones a las filas devueltas, pero no elimina el riesgo.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; la model card esta redactada en ingles y el dominio de entrenamiento parece anglofono.
- Restricciones de licencia: Apache 2.0, pero al ser un derivado debe mantenerse la atribucion a Alibaba Cloud / Qwen al redistribuirlo.
- El pipeline de ejecucion es de solo lectura y rechaza escrituras, lo que limita su uso a consultas y no a operaciones de modificacion.
- El conjunto de evaluacion en dominio es pequeno (n=8 en la sonda de ops), por lo que las cifras tienen alta varianza.
- El repositorio tiene un tamano de 0.0 GB reportado y muy poca traccion (39 descargas, 1 like), lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/20Manas/qwen2.5-coder-1.5b-lora-contrast-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio del pipeline: https://github.com/manas-08/domain-analytics-copilot
