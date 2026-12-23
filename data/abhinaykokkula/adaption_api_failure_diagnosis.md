# abhinaykokkula/adaption_api_failure_diagnosis

## Resumen

API Sentinel es un adaptador LoRA publicado por el usuario abhinaykokkula sobre el modelo base Qwen/Qwen3.5-4B, entrenado mediante Supervised Fine-Tuning para diagnosticar fallos de API e incidentes de infraestructura. El modelo recibe descripciones de incidentes, logs, metricas, cambios de despliegue y sintomas de red, y devuelve diagnosticos tecnicos estructurados junto con recomendaciones de recuperacion.

El repositorio contiene unicamente los pesos del adaptador LoRA (rango 32, alpha 64, dropout 0.05), no un modelo fusionado ni autonomo, por lo que requiere cargar Qwen/Qwen3.5-4B como dependencia. El entrenamiento se realizo sobre un dataset aumentado de 23.500 ejemplos mediante la plataforma Adaption AutoScientist. El modelo esta orientado a investigacion, experimentacion y asistencia a desarrolladores en ingenieria de fiabilidad de APIs, y no se reclama ninguna mejora de rendimiento sobre el modelo base.

Su relevancia radica en ser un ejemplo de especializacion vertical con LoRA sobre un modelo de 4B, un enfoque de bajo coste para tareas de diagnostico operativo, aunque con evaluacion formal todavia pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); adaptador LoRA |
| Parametros totales | no disponible (adaptador LoRA sobre base de 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos del adaptador en safetensors) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 con alpha 64 y dropout 0.05, aplicado sobre Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros. El metodo de ajuste es Supervised Fine-Tuning (SFT) sobre un dataset denominado api_failure_diagnosis en version aumentada, con 23.500 ejemplos de entrenamiento, ejecutado en la plataforma Adaption AutoScientist. No se especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas adicionales como RLHF o DPO.

La innovacion principal no es arquitectonica sino de especializacion: el adaptador se centra en generar diagnosticos estructurados de fallos de API, hipotesis de causa raiz y planes de remediacion basados en evidencia. El autor indica que se creo un dataset de evaluacion independiente de 400 ejemplos, con comparaciones entre modelo base y adaptador en escenarios de cuellos de botella de base de datos, desajustes de timeout TCP y agotamiento de memoria en Kubernetes, pero no se han establecido puntuaciones agregadas formales.

## Capacidades

- Diagnostico de fallos de API a partir de descripciones de incidentes y telemetria.
- Generacion de hipotesis de causa raiz.
- Resolucion de problemas de red y conectividad (incluidos timeouts TCP).
- Analisis de rendimiento de bases de datos.
- Diagnostico de agotamiento de recursos de infraestructura (por ejemplo, memoria en Kubernetes).
- Clasificacion de severidad de incidentes.
- Recomendaciones de remediacion basadas en evidencia.
- Planificacion de verificacion de recuperacion.
- Salida en ingles, con formato tecnico estructurado.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de guardia en incidentes: el modelo recibe logs, metricas y cambios recientes de despliegue y propone hipotesis de causa raiz ordenadas por probabilidad, utiles como primer borrador para el ingeniero de guardia.
- Triaje de alertas de API: clasifica la severidad de un incidente segun el contexto disponible y las definiciones de SLA, permitiendo priorizar la cola de alertas antes de la intervencion humana.
- Diagnostico de timeouts de red: analiza sintomas de conexion y desajustes de timeout TCP para sugerir configuraciones de reintento, keepalive o limites de tiempo.
- Analisis de cuellos de botella en bases de datos: a partir de metricas de latencia y consultas, genera hipotesis sobre indices ausentes, bloqueos o saturacion de conexiones.
- Postmortems asistidos: produce borradores de analisis de incidentes con cronologia, evidencia citada y recomendaciones de remediacion que el equipo revisa antes de publicar.
- Planificacion de verificacion de recuperacion: propone comprobaciones concretas (health checks, metricas de error, latencias) para confirmar que un servicio se ha recuperado tras la remediacion.
- Formacion de ingenieros: se usa en entornos de laboratorio con incidentes simulados para practicar diagnostico sin riesgo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se han establecido puntuaciones agregadas formales y que no se reclama ninguna mejora de rendimiento sobre el modelo base. Existe un dataset de evaluacion independiente de 400 ejemplos con comparaciones cualitativas en escenarios de base de datos, TCP y Kubernetes, pero sin cifras publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 4B, el requisito viene determinado por Qwen/Qwen3.5-4B. En cuantizacion de 16 bits serian aproximadamente 8-9 GB de VRAM; en 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no disponible. Por tamano del modelo base, cabria en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4080, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU de consumo: si, segun el tamano del modelo base (4B) y la cuantizacion elegida.
- Opciones de despliegue: no disponibles en la informacion proporcionada. Al usar la libreria peft, seria compatible con frameworks que soporten adaptadores LoRA (por ejemplo, Transformers con PEFT); el autor menciona como trabajo futuro explorar fusion y despliegue cuantizado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| API Sentinel (adaptador LoRA sobre Qwen3.5-4B) | Adaptador sobre base de 4B | no disponible | Diagnostico de fallos de API e infraestructura | other | Hugging Face (adaptador) |
| Qwen/Qwen3.5-4B | 4B | no disponible | Modelo generalista | no disponible | Hugging Face |
| Modelos especializados en diagnostico de incidentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los diagnosticos generados pueden contener suposiciones no respaldadas por la evidencia.
- Las recomendaciones requieren validacion contra la telemetria real del sistema antes de aplicarse.
- Las clasificaciones de severidad dependen del contexto del incidente y de las definiciones de SLA, que pueden no estar disponibles.
- El modelo no sustituye a la monitorizacion de produccion ni a los mecanismos automatizados de respuesta a incidentes.
- Solo se distribuyen los pesos del adaptador LoRA; es necesario cargar Qwen/Qwen3.5-4B como dependencia.
- El modelo esta entrenado y orientado al ingles; no se declara soporte multilingue.
- La licencia es "other", por lo que deben revisarse los terminos concretos antes de cualquier uso comercial.
- No hay benchmarks publicados ni evidencia cuantitativa de mejora sobre el modelo base.
- No se especifican sesgos conocidos ni riesgos de alucinacion mas alla de la advertencia general sobre suposiciones no respaldadas.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/abhinaykokkula/adaption_api_failure_diagnosis
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
