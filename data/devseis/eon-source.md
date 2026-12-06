# Devseis/eon-source

## Resumen

Eon no es un modelo de inteligencia artificial, sino una aplicación de escritorio construida con Electron y publicada en Hugging Face bajo el identificador Devseis/eon-source. Se trata del material fuente del curso "PM with AI and n8n" de Devseis, cuyo objetivo es enseñar gestión de proyectos mediante la construcción paso a paso de un proyecto de ejemplo en n8n, apoyándose en modelos de IA a los que el alumno accede a través de su propia cuenta gratuita de Cloudflare.

El repositorio no contiene pesos de ningún modelo, ni arquitectura de red neuronal, ni datos de entrenamiento. El tamaño del repositorio es de 0.0 GB, no registra descargas ni likes, y la model card describe exclusivamente una aplicación educativa con licencia Apache 2.0. La IA que utiliza la aplicación se ejecuta en línea, en la infraestructura de Cloudflare del propio usuario, sujeta a los términos de ese proveedor, y no se distribuye con el paquete.

Por tanto, esta ficha documenta lo que el repositorio contiene realmente (una aplicación docente) y marca de forma explícita como "no disponible" todos los parámetros propios de un modelo de lenguaje. Cualquier lector que busque un modelo para inferencia debe considerar que este repositorio no lo proporciona.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una aplicación de escritorio Electron) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos; tamaño 0.0 GB) |

## Arquitectura y entrenamiento

El repositorio contiene el código fuente de una aplicación de escritorio basada en Electron (licencia MIT según el fichero NOTICE). La lógica de IA no reside en el repositorio: la aplicación invoca modelos en línea alojados en la cuenta de Cloudflare del propio estudiante, de modo que el modelo concreto, su arquitectura y su entrenamiento dependen del proveedor y de la configuración del usuario, no de este proyecto.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO, porque no se entrena ningún modelo. La innovación del proyecto es pedagógica: un flujo guiado que construye un proyecto de gestión en n8n con asistencia de IA, donde la IA solo sugiere y la decisión final recae en el gestor del proyecto.

## Capacidades

- Aplicación de escritorio multiplataforma empaquetada con Electron.
- Curso guiado de gestión de proyectos con IA y n8n, con un proyecto de ejemplo construido paso a paso.
- Integración con la cuenta gratuita de Cloudflare del alumno para el acceso a los modelos de IA.
- Flujo de trabajo con separación explícita entre sugerencias de la IA y decisiones del gestor.
- Documentación de progreso en PROGRESS.md y guía para desarrolladores en README-DEVELOPERS.md.
- No incluye capacidades propias de generación de texto, código, visión, audio, tool calling ni agentes: esas funciones dependen del modelo externo que configure el usuario en Cloudflare.

## Casos de uso

- Formación en gestión de proyectos: el alumnado sigue el curso y construye un proyecto real en n8n con asistencia de IA, usando la aplicación como entorno guiado.
- Docencia en automatización con n8n: el proyecto de ejemplo sirve como plantilla para explicar nodos, flujos y conexiones dentro de un aula o un bootcamp.
- Aprendizaje de integración de IA con proveedores cloud: el alumno configura su propia cuenta de Cloudflare y comprende el ciclo de vida de las credenciales y del consumo de API.
- Base para un curso interno de empresa: el código Apache 2.0 permite adaptar la aplicación y redistribuirla manteniendo LICENSE y NOTICE.
- Demostración de flujos de decisión asistidos por IA: útil para ilustrar patrones de "la IA sugiere, la persona decide" en formación sobre gobernanza de IA.
- Punto de partida para desarrolladores: README-DEVELOPERS.md permite extender la aplicación Electron con nuevos módulos didácticos o integraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no contiene un modelo evaluable, por lo que no procede comparar MMLU, HumanEval, GSM8K ni métricas similares.

## Requisitos de hardware

- No requiere VRAM para pesos locales, ya que no se distribuye ningún modelo.
- La inferencia se ejecuta en línea en la cuenta de Cloudflare del usuario; los requisitos de GPU dependen del modelo que ese proveedor sirva.
- Como aplicación Electron, requiere un equipo de escritorio convencional con sistema operativo compatible con Electron (Windows, macOS o Linux).
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI, al no haber pesos que servir.
- Latencia y throughput: no disponibles, dependen del proveedor externo y de la conexión del usuario.

## Comparativa con modelos similares

| Proyecto | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Devseis/eon-source | Aplicación educativa Electron | no aplica | no aplica | Apache 2.0 | Hugging Face, 0 descargas |
| Modelos de lenguaje open source | Modelo de IA | variable | variable | variable | no comparable con este repositorio |

No se conocen proyectos directamente comparables en la información proporcionada, ya que Eon no es un modelo de IA sino material docente empaquetado como aplicación.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede usarse para inferencia, generación de texto ni tareas propias de un LLM.
- El repositorio tiene 0.0 GB, por lo que no contiene pesos, datasets ni artefactos de entrenamiento.
- La funcionalidad de IA depende por completo de la cuenta de Cloudflare del usuario y de los términos de ese proveedor; si el servicio cambia o se interrumpe, la aplicación pierde esa capacidad.
- La licencia Apache 2.0 permite uso comercial y redistribución, pero obliga a conservar LICENSE y NOTICE y a marcar los ficheros modificados.
- Las marcas "Devseis" y "Eon" no están licenciadas para productos de terceros.
- El software se distribuye "as is", sin garantía.
- No se dispone de información sobre sesgos, alucinación o cobertura idiomática, al no existir un modelo propio que evaluar.
- El repositorio no registra descargas ni likes, lo que sugiere ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Devseis/eon-source
- PROGRESS.md: https://huggingface.co/Devseis/eon-source/blob/main/PROGRESS.md
- README-DEVELOPERS.md: https://huggingface.co/Devseis/eon-source/blob/main/README-DEVELOPERS.md
- LICENSE: https://huggingface.co/Devseis/eon-source/blob/main/LICENSE
- NOTICE: https://huggingface.co/Devseis/eon-source/blob/main/NOTICE
- n8n: https://n8n.io
- Cloudflare: https://www.cloudflare.com
- Electron: https://www.electronjs.org
