# acedatacloud/ACEMusicAPI

## Resumen

ACE Music es un servicio de generación musical a partir de texto (text-to-audio) distribuido por Ace Data Cloud a través de una API alojada en `api.acedata.cloud`. No se trata de un modelo con pesos publicados: el repositorio de Hugging Face `acedatacloud/ACEMusicAPI` únicamente contiene ejemplos de llamada y documentación de integración, mientras que la inferencia se ejecuta en la infraestructura del proveedor. El modelo subyacente identificado en los ejemplos es `acemusic-v1.1`.

La propuesta del servicio es convertir una letra (con secciones marcadas como `[Verse]` y `[Chorus]`) o un prompt descriptivo en audio musical completo, permitiendo además operaciones derivadas como covers y mashups a partir de pistas ya generadas. Resulta relevante para desarrolladores que necesitan incorporar generación musical en productos sin gestionar infraestructura de GPU ni pesos de modelo.

La información pública disponible es escasa: no se detallan arquitectura, número de parámetros, longitud de contexto, licencia ni idiomas soportados. Todo el acceso es mediante API REST con autenticación por token y tareas asíncronas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los ejemplos incluyen letras en ingles y una cancion publicada en chino) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos ni artefactos de entrenamiento) |
| Identificador de modelo en API | `acemusic-v1.1` |
| Modalidad | text-to-audio (generacion musical) |
| Modo de inferencia | API REST alojada, asincrona (`async: true`) |
| Endpoints | `/acemusic/audios`, `/acemusic/tasks` |
| Autenticacion | token Bearer (`ACEDATACLOUD_API_TOKEN`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo (transformer, difusión, modelo híbrido u otra), el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card no incluye detalles técnicos del sistema generativo, y el repositorio declara explícitamente que no contiene pesos ni artefactos de entrenamiento.

La única información operativa es la interfaz: el servicio acepta letras estructuradas por secciones, un campo `style` para describir el estilo musical, y parámetros para generar variantes (dos arreglos de la misma canción), covers (a partir del ID de audio de una pista terminada) y mashups (combinando dos IDs de audio de la misma aplicación).

## Capacidades

- Generación de música completa a partir de una letra con secciones etiquetadas (`[Verse]`, `[Chorus]`).
- Generación a partir de un prompt descriptivo o idea instrumental mediante `custom: false` y el campo `prompt`.
- Control de estilo musical mediante el campo `style` (por ejemplo, "Warm acoustic folk, gentle vocals").
- Generación de dos arreglos distintos de la misma letra para comparar melodía y fraseo.
- Creación de covers a partir del ID de audio de una pista ya generada.
- Creación de mashups combinando dos IDs de audio distintos.
- Ejecución asíncrona con consulta de estado mediante `task_id`.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Prototipado rápido de canciones: un equipo de producto puede enviar una letra y un estilo y obtener dos arreglos en minutos para evaluar dirección creativa, sin entrenar ni desplegar modelos.
- Generación de bandas sonoras para contenido audiovisual: integración en pipelines de vídeo para producir música de fondo a partir de un prompt de estilo, usando el flujo asíncrono para no bloquear la renderización.
- Herramientas de creación musical para usuarios finales: una aplicación web puede exponer un formulario de letra y estilo y delegar la generación en la API, gestionando el `task_id` para mostrar progreso.
- Variaciones y versiones alternativas: a partir de una pista publicada, generar covers o mashups para explorar remezclas sin volver a componer desde cero.
- Marketing y jingles: generar piezas musicales cortas con letra fija y estilo de marca para campañas, comparando los dos arreglos devueltos.
- Investigación en generación musical: usar el servicio como línea base externa para comparar resultados con modelos locales, dado que la API abstrae la infraestructura.
- Educación musical: demostrar cómo distintas indicaciones de estilo afectan al resultado sobre una misma letra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere hardware local: la inferencia se ejecuta en `api.acedata.cloud`.
- No aplican requisitos de VRAM, GPU recomendadas ni opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI), ya que no hay pesos disponibles.
- El cliente solo necesita conectividad HTTP y un token de API con permisos sobre `/acemusic/audios` y `/acemusic/tasks`.
- Latencia y throughput: no disponibles; el flujo es asíncrono y requiere sondeo del estado de la tarea.
- Antes de enviar trabajos conviene consultar las tarifas vigentes del servicio, ya que el coste se factura por uso.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de arquitectura, parámetros ni rendimiento que permitan una comparación rigurosa con alternativas de generación musical.

## Limitaciones y advertencias

- No hay pesos ni código de inferencia publicados; el repositorio es solo documentación de integración.
- Licencia no disponible: no puede confirmarse el uso comercial del servicio ni de los audios generados sin consultar los términos de Ace Data Cloud.
- Idiomas soportados no documentados; los ejemplos mezclan inglés y chino, pero no hay garantía sobre otros idiomas.
- Dependencia total del proveedor: cambios de modelo, precios o disponibilidad afectan directamente a la aplicación.
- El flujo asíncrono exige gestionar `task_id` y sondeo; reenviar la generación para comprobar progreso puede duplicar costes.
- Riesgo de resultados inconsistentes: la propia model card advierte que la misma petición puede producir resultados distintos.
- Posibles sesgos estilísticos y de contenido no documentados.
- No se especifican límites de tasa, tamaño de letra ni duración máxima de audio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/acedatacloud/ACEMusicAPI
- Guía de integración de la API: https://platform.acedata.cloud/documents/acemusic-audios-integration
- Consola de aplicaciones y claves: https://platform.acedata.cloud/console/applications
- Tarifas del servicio: https://platform.acedata.cloud/services/024e09b4-52cf-5e98-a91a-efedf43104c4?tab=pricing
- Flujos adicionales (GitHub): https://github.com/AceDataCloud/Skills/blob/main/skills/ace-music/SKILL.md
- Ejemplo de canción publicada: https://cdn.acedata2.cloud/acemusic/ae17781e-b4cd-4ad9-869a-34b8cf96b057-3966103b-b0e3-4799-aa6d-b90dfc3e30ee.mp3
