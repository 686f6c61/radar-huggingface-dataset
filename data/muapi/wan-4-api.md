# Muapi/Wan-4-API

## Resumen

Muapi/Wan-4-API es un repositorio de Hugging Face que documenta el acceso mediante API a Wan 4, un modelo de generacion de video a partir de texto (pipeline `text-to-video`) asociado a Alibaba segun las etiquetas del propio repositorio. El autor del repositorio es Muapi, un servicio independiente que expone Wan 4 a traves de su propia API; no se trata de la API oficial de Alibaba, tal y como advierte explicitamente la model card.

El repositorio no contiene pesos del modelo: la model card indica que aloja "no model weights" y que la inferencia no esta habilitada en Hugging Face (`inference: false`). Su funcion es actuar como ficha de punto de entrada y documentacion de acceso: enlaza a la pagina del servicio (muapi.ai/wan-4), a la obtencion de claves de API y a un repositorio de GitHub con ejemplos.

Es relevante ahora como ejemplo de la tendencia de repositorios "API-only" en Hugging Face, donde el identificador del modelo sirve para descubrimiento y facturacion de terceros en lugar de distribucion de artefactos. Para desarrolladores e investigadores que evaluan modelos, implica que no es posible descargar pesos, inspeccionar la arquitectura ni ejecutar inferencia local: la evaluacion depende enteramente de la documentacion y del servicio de Muapi. La unica informacion tecnica disponible en la ficha de Hugging Face se limita a la licencia (MIT), el idioma declarado (ingles) y la etiqueta de tarea (text-to-video).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | No disponible: el repositorio no contiene pesos del modelo |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura del modelo: no se indica si es un transformer de difusion, un modelo de video con backbone multimodal, ni si emplea tecnicas como atencion lineal o decodificacion especulativa. Tampoco se detallan el numero de parametros, la longitud de contexto ni la resolucion, duracion o tasa de fotogramas de los videos generados.

Respecto al entrenamiento, no se publica el volumen de tokens o horas de video utilizados, la composicion del dataset ni si hubo etapas de ajuste fino con preferencias humanas. El unico dato de trazabilidad disponible es la atribucion a Alibaba en las etiquetas del repositorio, que no viene acompanada de documentacion tecnica en esta ficha. En consecuencia, cualquier evaluacion de calidad, sesgos o comportamiento del modelo debe obtenerse directamente del servicio de Muapi o de fuentes externas al repositorio.

## Capacidades

- Generacion de video a partir de texto (tarea declarada en el campo `pipeline_tag`: `text-to-video`).
- Acceso remoto mediante API: el servicio de Muapi expone Wan 4 a traves de una clave de acceso propia.
- Documentacion de endpoints, precios y ejemplos en la pagina del servicio y en el repositorio de GitHub enlazados.
- Compatibilidad de clave con Wan 3.0: segun la model card, la misma clave de MuAPI da acceso a Wan 3.0-API.
- No disponible: soporte de tool calling o function calling, capacidades de agentes, razonamiento multi-paso, vision, audio o modo de pensamiento.
- No disponible: capacidades multilingues mas alla del ingles declarado.

## Casos de uso

- Generacion de clips publicitarios: un equipo de marketing puede enviar prompts de texto a la API de Muapi para producir variaciones de video y evaluar creatividades sin mantener infraestructura de GPU propia. El servicio se encarga de la inferencia.
- Prototipado de productos audiovisuales: estudios pequenos pueden integrar la API en un flujo de preproduccion para generar storyboards animados o pruebas de concepto antes de rodar, asumiendo un coste por llamada en lugar de compra o alquiler de hardware.
- Enriquecimiento de contenido en aplicaciones web: una plataforma puede ofrecer generacion de video bajo demanda a usuarios finales delegando el computo en Muapi, con la clave gestionada en el backend.
- Automatizacion de redes sociales: pipelines programados que generan videos cortos a partir de textos almacenados en una base de datos y los publican, usando la API como paso de sintesis.
- Comparacion de proveedores: un equipo de investigacion puede usar el acceso a Wan 4 y Wan 3.0 con la misma clave para hacer pruebas comparativas con prompts identicos y decidir que endpoint usar en produccion.
- Evaluacion de terceros antes de adoptar el modelo: al no existir pesos descargables, el acceso API permite medir latencia, calidad subjetiva y coste de Wan 4 sin comprometerse con el proveedor oficial de Alibaba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de video (FVD, CLIP score, VBench u otras), ni comparativas numericas con modelos rivales, ni datos de latencia o throughput del servicio.

## Requisitos de hardware

- VRAM para inferencia local: no aplica. El repositorio no contiene pesos y la model card declara `inference: false`; la inferencia se realiza en el servicio remoto de Muapi.
- GPU recomendadas: no disponible. Al ser un servicio gestionado, el usuario no necesita GPU propia.
- Ejecucion en GPU de consumo: no aplica en local; basta un cliente con acceso a internet y una clave de API de Muapi.
- Opciones de despliegue: no disponibles vLLM, llama.cpp, Ollama o TGI, porque no hay pesos distribuidos. El unico despliegue soportado es el consumo mediante llamadas HTTP a la API de Muapi (vease la pagina del servicio para endpoints).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del servicio de Muapi y de la carga del endpoint.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muapi/Wan-4-API | API de terceros, sin pesos | no disponible | no disponible | MIT | Repositorio de documentacion en Hugging Face; inferencia via muapi.ai |
| Muapi/Wan-3.0-API | API de terceros, misma clave de Muapi | no disponible | no disponible | no disponible | Repositorio en Hugging Face citado en la model card |
| Otros modelos text-to-video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar parametros, contexto o rendimiento frente a alternativas de la misma categoria. La unica comparacion factible es operativa: Wan 4-API y Wan 3.0-API comparten clave de acceso en Muapi, lo que permite alternar entre ambos endpoints sin gestionar credenciales distintas.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: no es posible descargar, inspeccionar ni ejecutar Wan 4 localmente.
- Puente de terceros: la model card deja claro que Muapi es un servicio independiente y no la API oficial de Alibaba; la calidad, disponibilidad y trazabilidad del modelo generado dependen de ese intermediario.
- Licencia: el repositorio declara MIT, pero esa licencia cubre el material del repositorio (documentacion), no necesariamente los terminos de uso del modelo servido por Muapi, que no se detallan en la ficha.
- Idiomas: solo se declara ingles; el comportamiento con prompts en castellano u otros idiomas no esta documentado.
- Sin datos de arquitectura, tamano, contexto ni entrenamiento: no se puede evaluar riesgo de alucinacion, sesgos conocidos ni limites tecnicos del modelo a partir de esta informacion.
- Sin benchmarks publicados: no hay evidencia numerica de rendimiento que respalde afirmaciones de calidad frente a modelos alternativos.
- Dependencia de la disponibilidad del servicio: al no existir pesos, una caida o cambio de politicas de Muapi deja sin acceso al modelo.
- Sin datos de latencia o costes en esta ficha: hay que consultar la pagina del servicio y la de claves de API para conocer precios y limites de uso antes de integrarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Wan-4-API
- Wan 4 en Muapi (acceso y documentacion del servicio): https://muapi.ai/wan-4
- Solicitud de clave de API: https://muapi.ai/access-keys
- Repositorio en GitHub con endpoints, precios y ejemplos: https://github.com/Anil-matcha/Wan-4-API
- Ficha de Wan 3.0-API en Hugging Face (misma clave de Muapi): https://huggingface.co/Muapi/Wan-3.0-API
