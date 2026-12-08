# cipherxsnier/ocean-code

## Resumen

Ocean Code es un agente de programación para terminal (CLI) distribuido a través de Hugging Face por el usuario cipherxsnier, que se presenta como un "super-agente" capaz de planificar, editar código, ejecutarlo para verificar resultados, autocorregirse y firmar cada paso con un registro criptográfico denominado AgentProof. El repositorio no contiene pesos de un modelo de lenguaje, sino el código Python de la aplicación de agente (punto de entrada `ocean_code.py`), que según la model card está impulsado por la familia de modelos Ocean Blue, atribuida a Thomas Lee Harvey.

La propuesta funcional se articula en torno a un bucle de cinco fases —planificar, actuar, probar, autoverificar y corregir—, con restricciones en servidor para garantizar llamadas de herramienta válidas, detección de bucles repetitivos y conexión a servidores MCP del usuario. El acceso al "modelo campeón" Ocean Blue y al bucle completo de super-agente está detrás de una suscripción de pago de 5 dólares mensuales gestionada mediante Stripe, con licencia propia EULA.

Es relevante ahora porque ejemplifica una categoría creciente de artefactos publicados en Hugging Face que no son modelos entrenados sino productos de agente empaquetados con marca de modelo, lo que exige al evaluador distinguir entre repositorio de pesos y aplicación comercial. No se dispone de información sobre arquitectura, parámetros, contexto ni datos de entrenamiento del modelo subyacente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene una aplicación de agente en Python, no pesos de modelo) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | ocean-code-eula (licencia propia, enlazada en LICENSE.txt) |
| Formato de pesos | No disponible (el artefacto distribuido es código fuente Python 3.9+) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo Ocean Blue que impulsa la herramienta: la model card no detalla si se trata de un transformer denso, un modelo de mezcla de expertos u otra variante, ni indica número de parámetros, tokens de entrenamiento, composición del dataset o si hubo ajuste por RLHF o DPO. La única referencia técnica es la atribución de la familia de modelos a Thomas Lee Harvey y la mención de un "modelo campeón" que se actualiza automáticamente para los suscriptores Premium.

Lo que sí se describe es la arquitectura del agente: un bucle determinista de planificación, ejecución de herramientas, prueba empírica del resultado, autoverificación independiente que rechaza cualquier afirmación no respaldada por evidencia y una ronda automática de corrección ante fallos. Las llamadas de herramienta se restringen en el lado del servidor, se detectan pasos repetidos para evitar bucles y cada paso se firma con AgentProof. El agente se conecta a servidores MCP del usuario, dispone de búsqueda web, edición multipunto y un panel lateral ("live deck") con visualización de código, música y retransmisión de Earth TV.

## Capacidades

- Planificación de tareas de programación con descomposición en pasos verificables.
- Edición de código en múltiples ubicaciones y ejecución del código resultante para comprobar el resultado.
- Autoverificación con criterio de evidencia: cualquier paso no respaldado por una ejecución o comprobación se marca como fallo.
- Corrección automática tras una verificación fallida.
- Llamadas de herramienta validadas en servidor, lo que impide enviar llamadas malformadas.
- Detección y evitación de bucles mediante señalización de pasos repetidos.
- Conexión a servidores MCP definidos por el usuario.
- Búsqueda web integrada.
- Registro firmado de cada paso consultable mediante el comando `/proof`.
- Personalización de tema visual (`/theme code|ocean|military`), reproducción de música y visualización de Earth TV.
- Localización geográfica del usuario mediante `/location`.
- Interfaz de comandos de barra: `/models`, `/key`, `/super on|off`, `/mcp`, `/help`.
- No se documentan capacidades multimodales, de audio ni modo de razonamiento extendido más allá del bucle de agente.

## Casos de uso

- Corrección de errores con prueba empírica: el agente lee el fichero afectado, aplica el parche, ejecuta el programa y solo marca la tarea como completada si la salida coincide con lo esperado, como muestra el ejemplo de la model card con `stats.py` y la impresión de `4.0`.
- Automatización de tareas de refactorización en terminal: para equipos que trabajan en entornos sin IDE gráfico, el agente edita varios puntos del árbol de código y verifica cada cambio con ejecuciones reales.
- Integración con herramientas internas vía MCP: las organizaciones pueden exponer sus propios servidores MCP (bases de datos, APIs internas, sistemas de tickets) y el agente los invoca dentro del bucle planificar-actuar-probar.
- Auditoría de cambios asistidos por IA: el registro firmado con AgentProof permite reconstruir qué pasos ejecutó el agente, qué comandos lanzó y qué evidencia respaldó cada conclusión, útil en entornos con requisitos de trazabilidad.
- Exploración y depuración interactiva: la ventana lateral con el código en escritura y el estado actual del agente facilita seguir el razonamiento operativo durante sesiones largas.
- Prototipado rápido en Python: al requerir solo Python 3.9 o superior y no necesitar dependencias adicionales, sirve para probar flujos de agente en máquinas de desarrollo sin infraestructura GPU propia.
- Formación y demos de agentes con verificación: el patrón de autochequeo basado en evidencia es reutilizable como referencia para quienes diseñan pipelines de agentes con validación de resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo Ocean Blue se ejecuta en servidores del proveedor y no se distribuye con el repositorio.
- GPU recomendadas: no disponible por la misma razón; el cliente local no requiere GPU.
- Cabe en GPU de consumo: el cliente sí (es una aplicación Python de terminal); el modelo subyacente no se puede ejecutar localmente con la información disponible.
- Requisitos del cliente: Python 3.9 o superior, sin dependencias adicionales declaradas; ejecución mediante `python ocean_code.py`, `ocean.cmd` en Windows o `./ocean` en macOS y Linux.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que el repositorio no contiene pesos.
- Latencia y throughput: no disponibles; la model card cita un ejemplo de tarea completada en 13,3 segundos, pero es un dato anecdótico sin condiciones de reproducción.

## Comparativa con modelos similares

| Aspecto | Ocean Code | Aider | OpenHands (OpenDevin) | Claude Code |
|---|---|---|---|---|
| Tipo de artefacto | Agente CLI propietario con modelo no distribuido | Agente CLI de código abierto | Plataforma de agente de código abierto | Agente CLI propietario |
| Pesos del modelo | No disponibles | No aplica (usa APIs externas) | No aplica (usa APIs externas) | No disponibles |
| Contexto | No disponible | Depende del modelo conectado | Depende del modelo conectado | No disponible |
| Licencia | EULA propia (ocean-code-eula) | Apache 2.0 | MIT | Propietaria |
| Coste | 5 USD/mes para el bucle completo | Gratuito | Gratuito | Suscripción |
| Verificación con ejecución | Sí, con autochequeo y firma | Sí, ejecuta tests | Sí, sandbox de ejecución | Sí |
| MCP | Sí | Parcial | Sí | Sí |

La comparación se limita a la categoría de producto, ya que no hay datos públicos de parámetros, contexto ni rendimiento del modelo Ocean Blue que permitan una comparación técnica de modelos.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: es código de una aplicación de agente, por lo que no puede evaluarse como modelo de lenguaje ni replicarse su comportamiento sin acceso al servicio propietario.
- El acceso al "modelo campeón" y al bucle completo de super-agente requiere una suscripción de pago de 5 USD/mes; sin clave `ocx_...` las capacidades quedan limitadas.
- La licencia es una EULA propia cuyo texto no se ha podido revisar; deben comprobarse las restricciones de uso comercial, redistribución y modificación antes de cualquier despliegue en producción.
- No se dispone de información sobre sesgos, idiomas soportados ni tasa de alucinación del modelo subyacente.
- El límite de 100 pasos de agente al día en la modalidad Premium puede ser insuficiente para flujos de trabajo intensivos.
- El agente ejecuta código en la máquina del usuario; no se documentan mecanismos de aislamiento (sandbox) ni política de permisos, lo que supone un riesgo de seguridad relevante en entornos compartidos.
- La autoverificación se basa en la ejecución de pruebas, no en validación formal: un programa puede ejecutarse sin error y aun así ser incorrecto.
- El registro AgentProof se describe como firma de cada paso, pero no se detalla el esquema criptográfico ni la verificación independiente del mismo.
- La fecha de creación del repositorio (2026-12-08) y la atribución del modelo a Thomas Lee Harvey no son verificables con fuentes independientes en la información disponible.
- Cero descargas y un único "like" en el momento de la consulta: no hay evidencia de adopción ni de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cipherxsnier/ocean-code
- Licencia: https://huggingface.co/cipherxsnier/ocean-code/blob/main/LICENSE.txt
- Suscripción Premium (Stripe): https://buy.stripe.com/7sY8wOdf14t7bVx2JOa7E3p
