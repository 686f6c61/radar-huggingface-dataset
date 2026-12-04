# Eye34/Citrus.ai

## Resumen

Citrus.ai es un modelo publicado en Hugging Face por el usuario Eye34 bajo licencia MIT. La model card disponible es prácticamente inexistente: se limita a metadatos de una aplicación Gradio (título, emoji, colores de interfaz, versión del SDK y fichero de entrada `app.py`), sin ninguna descripción técnica del modelo, su arquitectura, su proceso de entrenamiento ni sus capacidades. No se especifica el pipeline asociado en la plataforma, lo que impide clasificarlo con certeza como modelo de texto, visión u otra modalidad.

El repositorio no registra descargas ni interacciones en el momento de la consulta, y los campos de idioma no están informados. La única información sustantiva es la licencia MIT y la etiqueta de región `us`. Todo ello apunta a un artefacto experimental o a un Space de demostración más que a un modelo listo para producción.

Dado que no hay datos verificables sobre parámetros, contexto, tokenizador o dataset, esta ficha refleja de forma explícita las lagunas de información en lugar de estimar valores. Cualquier evaluación rigurosa requeriría inspeccionar los ficheros del repositorio (pesos, configuración, `app.py`) directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la documentación disponible. La model card únicamente declara metadatos de despliegue como aplicación Gradio (SDK 4.44.0, `app_file: app.py`), lo que sugiere una demo interactiva, pero no aporta detalles sobre si se trata de un transformer, un modelo MoE, una arquitectura híbrida o cualquier otra familia.

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composición del dataset, la existencia de fases de ajuste supervisado, RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Toda esta sección queda pendiente de verificación directa en el repositorio.

## Capacidades

- No se documentan capacidades específicas en la información disponible.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No se declaran capacidades multilingües.
- No se indica la existencia de modo de razonamiento, visión, audio ni otras modalidades.

## Casos de uso

- Evaluación exploratoria de un Space de demostración: al tratarse de una aplicación Gradio, el uso inmediato sería desplegar `app.py` en un entorno de Hugging Face Spaces para comprobar su comportamiento real antes de considerarlo para cualquier integración.
- Prototipado interno con licencia permisiva: la licencia MIT permite probar el artefacto en entornos corporativos sin restricciones de uso comercial, siempre que se valide previamente su funcionamiento.
- Docencia y experimentación: útil como ejemplo de estructura mínima de un Space con `app.py` y SDK Gradio 4.44.0 para quienes aprenden a publicar demos en Hugging Face.
- Auditoría de artefactos opacos: sirve como caso práctico para equipos que necesitan establecer un protocolo de revisión de repositorios sin model card técnica antes de adoptarlos.
- Base para fork y documentación: un equipo podría clonar el repositorio, inspeccionar los pesos y completar la model card con datos verificados, convirtiéndolo en un recurso reutilizable.
- Pruebas de integración con Gradio: permite validar pipelines de despliegue de interfaces Gradio en infraestructura propia sin depender de modelos propietarios.

En ningún caso se recomienda su uso en producción sin una evaluación previa, dado que se desconoce por completo su comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al desconocerse el tamaño del modelo.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no determinable sin conocer parámetros y cuantizaciones.
- Opciones de despliegue: la model card apunta a Gradio 4.44.0 mediante `app.py`; no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. Al no conocerse la arquitectura, el tamaño ni la tarea del modelo, no es posible establecer una comparación fundamentada con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de model card técnica: no hay información sobre arquitectura, datos de entrenamiento ni evaluación, lo que impide valorar sesgos, robustez o calidad.
- Riesgo elevado de alucinación no cuantificado: sin benchmarks ni evaluación, no puede estimarse la fiabilidad de las salidas.
- Idiomas no declarados: se desconoce si el modelo soporta castellano u otros idiomas distintos del inglés.
- Sin métricas de seguridad: no consta ninguna evaluación de sesgos, toxicidad o alineación.
- Licencia MIT: permite uso comercial y modificación, pero la permisividad no exime de validar el comportamiento del modelo ni de cumplir la normativa aplicable (por ejemplo, obligaciones de transparencia en la UE).
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de que exista comunidad, issues resueltos o soporte.
- Fecha de creación futura en los metadatos: el registro indica 2026-11-28, dato anómalo que conviene verificar antes de confiar en la cronología del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eye34/Citrus.ai
