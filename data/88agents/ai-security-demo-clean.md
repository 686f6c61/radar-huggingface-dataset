# 88AgentS/ai-security-demo-clean

## Resumen

El modelo `88AgentS/ai-security-demo-clean` es un clasificador ligero publicado en Hugging Face por el usuario 88AgentS. Segun su model card, se trata de una pieza de demostracion creada para ilustrar el funcionamiento de Prisma AIRS Model Security, el sistema de escaneo de modelos de Palo Alto Networks. El modelo esta marcado como "aprobado" tras pasar un escaneo automatizado de seguridad ejecutado en un pipeline de GitHub Actions.

La relevancia de este modelo no reside en sus capacidades de aprendizaje automatico, sino en su funcion como ejemplo reproducible de un flujo de validacion de seguridad para artefactos de IA. La model card documenta explicitamente el estado de aprobacion, la fecha del escaneo, la politica aplicada y el pipeline utilizado, lo que lo convierte en una referencia para equipos que quieran integrar puertas de seguridad en sus procesos de publicacion de modelos.

Los metadatos del Hub indican una arquitectura de tipo clasificador (tag `classifier`), pesos en formato `safetensors`, licencia Apache 2.0 y un tamano de repositorio de 0.0 GB. No se especifican parametros totales reales, longitud de contexto, idiomas soportados ni detalles de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador (tag `classifier` en el Hub) |
| Parametros totales | no disponible (el metadato del Hub indica 74.442, sin aclarar unidad ni si corresponde al total real) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible solo identifica el modelo como un clasificador y confirma que los pesos se distribuyen en formato `safetensors`. No se detalla si se trata de un transformer, de una red basada en embeddings o de otra familia arquitectonica, ni se especifican el numero de capas, la dimension oculta o el vocabulario.

Tampoco se documentan los datos de entrenamiento: no hay referencia al numero de tokens, a la composicion del dataset, a tecnicas de ajuste como RLHF o DPO, ni a innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card se centra exclusivamente en el resultado del escaneo de seguridad y no incluye informacion sobre el proceso de entrenamiento.

## Capacidades

- Clasificacion de texto: el tag `classifier` del Hub indica que el modelo esta pensado para tareas de clasificacion, aunque no se especifican las etiquetas ni el dominio.
- Generacion de texto: no disponible; no hay evidencia de que sea un modelo generativo.
- Razonamiento, codigo y matematicas: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Demostracion de pipelines de seguridad para modelos: el modelo sirve como artefacto de referencia que pasa todas las reglas de Prisma AIRS Model Security, util para validar que una puerta de seguridad en GitHub Actions funciona correctamente antes de desplegar modelos reales.
- Pruebas de integracion continua (CI/CD): puede usarse como caso de exito en un pipeline que distingue entre modelos aprobados y rechazados, comprobando que el flujo de aprobacion se dispara y registra metadatos correctamente.
- Formacion de equipos de MLOps: sirve como ejemplo didactico de como documentar el estado de un escaneo de seguridad en una model card, con campos de estado, fecha, politica y pipeline.
- Validacion de plantillas de model card: util para comprobar que una plantilla interna de documentacion de modelos renderiza correctamente los campos de seguridad exigidos por una organizacion.
- Pruebas de registro y descubrimiento en el Hub: al ser un repositorio pequeno (0.0 GB) y con licencia permisiva, se puede usar para probar flujos de descarga, cache y verificacion de integridad en herramientas cliente de Hugging Face.
- Referencia en auditorias internas: permite ilustrar a auditores como se ve un artefacto con sello de aprobacion de seguridad y que metadatos acompanan a ese sello.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un clasificador y con un repo de 0.0 GB, es probable que quepa en CPU, pero no hay datos confirmados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano del repositorio es plausible que funcione en CPU o en GPUs de gama baja, pero no se especifica.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (clasificadores de demostracion para escaneo de seguridad) ni alternativas con las que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo es una demostracion de seguridad, no un modelo de produccion para tareas de clasificacion reales; su utilidad practica fuera del contexto de Prisma AIRS no esta documentada.
- No se especifican las etiquetas de clasificacion, el dominio ni el rendimiento esperado, por lo que no se puede evaluar su calidad como clasificador.
- Riesgo de alucinacion: no aplica de forma directa si es un clasificador, pero no hay informacion que lo confirme.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero el modelo se distribuye como demo y sin garantias implicitas de idoneidad.
- El sello "AIRS approved" se refiere a un escaneo de seguridad automatizado en una fecha concreta (2026-12-13) y no constituye una certificacion de calidad del modelo ni de su comportamiento.
- El metadato de parametros del Hub (74.442) no es fiable como cifra de parametros totales sin confirmacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/88AgentS/ai-security-demo-clean
- Prisma AIRS (Palo Alto Networks): https://www.paloaltonetworks.com/sase/ai-security
