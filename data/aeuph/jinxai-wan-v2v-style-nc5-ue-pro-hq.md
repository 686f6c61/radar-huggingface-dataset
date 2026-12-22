# AEUPH/jinxai-wan-v2v-style-nc5-ue-pro-hq

## Resumen

JINXAI Wan V2V Styling Non-Turbo Full Quality (NC5-UE-Pro 4x Full-Video) es un adaptador de estilización video-a-video desarrollado por AEUPH sobre la familia Wan 2.2. Su funcion es aplicar un estilo visual coherente a secuencias de video completas manteniendo la coherencia temporal entre fotogramas, mediante un modulo ligero de tipo LoRA con rango 48 y 8 bloques espacio-temporales. El adaptador ocupa 3,38 MB, lo que lo hace extremadamente facil de distribuir e integrar sobre los pesos base de Wan 2.2.

El entrenamiento se realizo durante 4 epocas (480 pasos, denotado como 4x) sobre secuencias completas de 16 fotogramas, utilizando una combinacion de perdidas de Spatial Flow-Matching, Temporal Velocity Coherence y Semantic Alignment. La reduccion de perdida reportada es de 0,000577 a 0,000520 (-9,89%). El modelo se publica bajo licencia Apache 2.0 y esta pensado para pipelines de postproduccion de video, no para generacion desde cero.

Es relevante ahora porque los adaptadores de estilizacion video-a-video de bajo rango permiten reutilizar modelos base de difusion de video de gran tamano sin reentrenarlos, reduciendo costes de computo y facilitando el despliegue en entornos de produccion con GPU de gama media como la NVIDIA A16 empleada en su entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de estilizacion video-a-video sobre Wan 2.2 (modulo de bajo rango, Rank-48, 8 bloques temporales y espaciales) |
| Parametros totales | No disponible (el adaptador ocupa 3,38 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (opera sobre secuencias de 16 fotogramas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 0,0 GB en el momento de la consulta) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Wan 2.2, un modelo de difusion de video, y anade un modulo de bajo rango (Rank-48) distribuido en 8 bloques que operan conjuntamente en dimensiones temporal y espacial. El entrenamiento se llevo a cabo durante 4 epocas (480 pasos, etiquetado como 4x) sobre secuencias de 16 fotogramas completas, en una NVIDIA A16. La funcion de perdida combina tres terminos: Spatial Flow-Matching, que alinea el flujo espacial del video estilizado con el original; Temporal Velocity Coherence, que penaliza inconsistencias de movimiento entre fotogramas consecutivos; y Semantic Alignment, que preserva la correspondencia semantica entre contenido original y estilizado.

La reduccion de perdida registrada es de 0,000577 a 0,000520, un descenso del 9,89%. El adaptador se distribuye como un fichero de 3,38 MB, lo que confirma que se trata de un modulo de ajuste fino de bajo rango y no de un modelo completo. No se detalla la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO, algo poco habitual en adaptadores de estilizacion visual.

## Capacidades

- Estilizacion video-a-video: transforma el estilo visual de un video de entrada manteniendo la estructura de contenido.
- Coherencia temporal: el entrenamiento con Temporal Velocity Coherence busca reducir el parpadeo y las inconsistencias entre fotogramas.
- Procesamiento de secuencias de 16 fotogramas completas (full-video).
- Modo Non-Turbo de alta calidad (nonturbo_hq), diferenciado del modo turbo de un paso.
- Integracion via API: endpoint POST https://mcp.dubwarz.live/v1/videos/stylize con parametros turbo_1step y quality_mode.
- Demo interactiva en Hugging Face Spaces (JINXAI Wan NC5-UE-Pro Video Studio).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision por imagen estatica, tool calling ni agentes.

## Casos de uso

- Postproduccion de video con estilo uniforme: aplicar un look visual coherente a secuencias rodadas en condiciones de iluminacion variables, aprovechando la perdida de coherencia temporal para evitar parpadeos entre fotogramas.
- Prototipado rapido de estilos en publicidad: generar variantes estilizadas de un spot de 16 fotogramas para validar direccion de arte antes de un render completo.
- Restauracion estetica de material de archivo: homogeneizar el aspecto de clips antiguos hacia un estilo moderno manteniendo el movimiento original.
- Integracion en pipelines automatizados de edicion: usar el endpoint HTTP /v1/videos/stylize con quality_mode "nonturbo_hq" para estilizar lotes de clips dentro de un flujo de CI/CD de medios.
- Creacion de contenido para redes sociales: estilizar clips cortos de 16 fotogramas para reels o stories con un look consistente en toda la pieza.
- Investigacion en adaptadores de difusion de video: servir como referencia reproducible de un adaptador Rank-48 con perdidas espacio-temporales documentadas para comparar tecnicas de coherencia temporal.
- Demostraciones interactivas: desplegar el Space de Hugging Face para que usuarios finales prueben la estilizacion sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es la evolucion de la perdida de entrenamiento:

| Metrica | Valor inicial | Valor final | Variacion |
|---|---|---|---|
| Perdida de entrenamiento | 0,000577 | 0,000520 | -9,89% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al ser un adaptador de 3,38 MB sobre Wan 2.2, los requisitos reales vienen determinados por el modelo base Wan 2.2, cuyos pesos no se detallan en la informacion proporcionada.
- GPU de entrenamiento: NVIDIA A16, segun la model card.
- GPU recomendadas para inferencia: no disponible; depende del modelo base Wan 2.2.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: endpoint HTTP propio (https://mcp.dubwarz.live/v1/videos/stylize) y Hugging Face Spaces. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no son aplicables a un adaptador de difusion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador pertenece a la categoria de estilizacion video-a-video sobre Wan 2.2 y no se han facilitado referencias a alternativas de la misma familia o tarea con las que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio figura con 0,0 GB de tamano y 0 descargas en el momento de la consulta, por lo que la disponibilidad real de los pesos no esta confirmada.
- No se documenta la composicion del dataset de entrenamiento, lo que impide evaluar sesgos visuales o culturales.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede introducir artefactos o detalles inexistentes en el contenido estilizado.
- La longitud de secuencia esta limitada a 16 fotogramas segun la model card; no se especifica si admite extensiones.
- El adaptador requiere el modelo base Wan 2.2, cuyos requisitos de hardware y licencia no se detallan aqui.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Wan 2.2 antes de desplegar en produccion.
- No se han publicado benchmarks objetivos de calidad visual ni de coherencia temporal mas alla de la curva de perdida.
- El endpoint de API externo (mcp.dubwarz.live) es un servicio de terceros cuya disponibilidad y politicas de privacidad no estan garantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-wan-v2v-style-nc5-ue-pro-hq
- Space de demostracion: https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
- Endpoint de API: https://mcp.dubwarz.live/v1/videos/stylize
