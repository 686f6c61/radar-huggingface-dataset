# acedatacloud/SeedanceAPI

## Resumen

SeedanceAPI es un repositorio de Hugging Face publicado por acedatacloud que no contiene pesos de modelo, sino ejemplos de llamada a una API alojada de generación de vídeo a partir de texto. La inferencia se ejecuta en la infraestructura de Ace Data Cloud (api.acedata.cloud), y el repositorio actúa únicamente como punto de entrada documental para desarrolladores que quieran integrar el servicio. El modelo subyacente referenciado en los ejemplos es `doubao-seedance-2-0-mini-260615`, un identificador que sugiere la familia Seedance de ByteDance/Doubao, aunque la model card no aporta detalles sobre arquitectura, tamaño o entrenamiento.

El servicio permite describir un plano en texto y decidir si el vídeo generado debe incluir audio, con control de relación de aspecto, duración y resolución. La integración es asíncrona: se envía una petición a `/seedance/videos`, se obtiene un `task_id` y se consulta el estado en `/seedance/tasks` hasta que la URL del vídeo final aparece en `response.data.video_url`. Es relevante ahora porque ofrece una vía gestionada para generación de vídeo sin necesidad de desplegar infraestructura propia, aunque con dependencia total del proveedor.

Al tratarse de un repositorio de integración y no de un modelo abierto, no hay información publicada sobre parámetros, contexto, cuantización ni licencia. Cualquier evaluación técnica debe hacerse contra la documentación del proveedor, no contra este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo subyacente. La model card solo describe la interfaz de la API: un campo `content` que acepta elementos tipados (`text` e `image_url`), parámetros `ratio`, `duration`, `resolution`, `generate_audio` y `async`, y un identificador de modelo (`doubao-seedance-2-0-mini-260615`) que controla los modos de referencia, resoluciones y audio disponibles. No hay datos sobre número de tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal.

La única información operativa relevante es que la generación es asíncrona y que el modelo admite entrada multimodal (texto e imagen de referencia) para producir vídeo. Todo lo demás debe consultarse en la guía de integración del proveedor.

## Capacidades

- Generación de vídeo a partir de descripciones textuales de planos, con control de relación de aspecto (por ejemplo 16:9), duración (el ejemplo usa 4 segundos) y resolución (el ejemplo usa 480p).
- Generación opcional de audio asociado al vídeo mediante el parámetro `generate_audio`.
- Entrada de imagen de referencia mediante un elemento tipado con `image_url`, lo que permite condicionar el vídeo a una imagen.
- Ejecución asíncrona con seguimiento de tareas mediante `task_id` y consulta de estado.
- Integración vía API HTTP con autenticación por bearer token.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe explícito.

## Casos de uso

- Prototipado rápido de vídeo publicitario: un equipo de marketing puede enviar una descripción de plano y obtener un clip de 4 segundos en 480p para validar conceptos antes de producir con herramientas tradicionales, gracias a la API asíncrona y al control de relación de aspecto.
- Generación de storyboards animados: guionistas y directores pueden convertir descripciones de planos en clips cortos con cámara fija, usando el parámetro de duración para ajustar cada plano a la narrativa.
- Creación de contenido para redes sociales: la posibilidad de generar audio junto al vídeo permite producir piezas verticales u horizontales sin pipeline de postproducción adicional, aunque la resolución del ejemplo (480p) limita la calidad final.
- Pruebas A/B de creatividades: al ser una API, se pueden lanzar múltiples variaciones de un mismo plano cambiando el texto y comparar resultados, integrando las llamadas en un script de experimentación.
- Enriquecimiento de aplicaciones educativas o divulgativas: generar visualizaciones de conceptos abstractos a partir de descripciones textuales para acompañar explicaciones, con la ventaja de no requerir infraestructura de GPU propia.
- Integración en flujos de previsualización dentro de herramientas de edición: un editor puede llamar a la API para generar clips de referencia a partir de un guion y luego sustituirlos por metraje real, usando la imagen de referencia para mantener coherencia visual.
- Automatización de demos de producto: equipos de ventas pueden generar vídeos cortos de escenarios de uso a partir de descripciones, reduciendo el tiempo de producción de material promocional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No aplica para inferencia local: el repositorio no contiene pesos y la inferencia se ejecuta en `api.acedata.cloud`.
- No se requiere VRAM ni GPU propia; el cliente solo necesita conectividad HTTP y un token de API.
- No cabe en GPU de consumo porque no hay modelo que desplegar localmente.
- Opciones de despliegue: llamadas HTTP directas con `curl` o cualquier cliente HTTP; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la API es asíncrona y el tiempo depende de la cola del proveedor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SeedanceAPI (acedatacloud) | no disponible | no disponible | no disponible | API gestionada |
| Alternativas de generación de vídeo texto-a-vídeo | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría. La model card no menciona competidores ni métricas comparativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni artefactos de entrenamiento; no es posible auditar el modelo subyacente.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al proveedor.
- Dependencia total del proveedor: si la API cambia, se degrada o retira el modelo `doubao-seedance-2-0-mini-260615`, la integración deja de funcionar.
- Los resultados son no deterministas: la propia model card advierte que la petición de ejemplo puede producir un resultado diferente.
- La resolución del ejemplo es 480p y la duración de 4 segundos, lo que limita la calidad para producción final.
- Riesgo de alucinación visual y de incoherencias temporales inherente a los modelos de generación de vídeo; no se documentan mitigaciones.
- No hay información sobre sesgos, idiomas soportados ni limitaciones de contexto.
- El uso de una clave de API restringida requiere permisos sobre `/seedance/videos` y `/seedance/tasks`; una configuración incorrecta provoca fallos de autorización.
- Es necesario consultar las tarifas vigentes antes de enviar peticiones, ya que el servicio es de pago.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/acedatacloud/SeedanceAPI
- Guía de integración de Seedance: https://platform.acedata.cloud/documents/seedance-videos-integration
- Consola de aplicaciones de Ace Data Cloud: https://platform.acedata.cloud/console/applications
- Tarifas de Seedance: https://platform.acedata.cloud/services/762c5fd0-a81e-4c59-b9fe-16bcffad7d4a?tab=pricing
- Flujos de trabajo adicionales (GitHub): https://github.com/AceDataCloud/Skills/blob/main/skills/seedance-video/SKILL.md
- Ejemplo de vídeo generado: https://cdn.acedata.cloud/assets/examples/seedance/036f24ed-a9b1-49b3-92c4-30049a3bc152-102bf9f98e35.mp4
