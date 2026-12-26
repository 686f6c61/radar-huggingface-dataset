# blgvpack/projet-karine

## Resumen

Projet Karine (también escrito como "Project Karine") es un asistente conversacional local desarrollado por el usuario de Hugging Face blgvpack. No es un modelo entrenado desde cero, sino un sistema de acompañamiento personal que envuelve un modelo de lenguaje local de 24.000 millones de parámetros (Dolphin Venice 24B, en cuantización IQ3_M) y le añade una capa de memoria persistente basada en archivos de texto editables por el usuario. El problema que aborda es la continuidad conversacional en local: el chatbot conoce el mundo, pero Karine le aporta memoria de hechos sobre el usuario y un registro auditable de cada cambio.

El proyecto se distribuye como repositorio con scripts de instalación para Windows, un motor de inferencia (KoboldCpp) y una interfaz que se abre en el navegador. Todo el sistema funciona sin nube, sin cuentas y sin suscripciones, con la memoria almacenada en el propio equipo. Está etiquetado como compatible con inglés y francés, aunque la documentación indica que el modelo de referencia es francés de forma nativa.

Su relevancia radica en el enfoque de diseño: privacidad por construcción, memoria transparente y corregible, y confirmación explícita antes de modificar hechos sensibles (salud, familia, dinero, dirección). Es un proyecto de autor independiente, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: Dolphin Venice 24B; el repositorio no detalla la arquitectura del base) |
| Parametros totales | 24 mil millones (modelo base Dolphin Venice 24B) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_M (por defecto, ~10 GB), Q4_K_M (opcional para GPUs con más VRAM) |
| Idiomas soportados | Inglés y francés (etiquetas del repositorio); nacido en francés según la documentación |
| Licencia | Otra (etiqueta "other") |
| Formato de pesos | GGUF (ejecutado con KoboldCpp) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el proceso de entrenamiento del modelo subyacente. Se sabe que el motor de inferencia es KoboldCpp, que carga pesos en formato GGUF, y que el modelo de referencia probado es Dolphin Venice 24B en cuantización IQ3_M. No hay información sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF, DPO u otra técnica de alineamiento.

La innovación técnica del proyecto no está en el modelo, sino en la capa de memoria. Esta se implementa con archivos de texto plano: `ame/system-prompt.txt` (identidad y reglas de la asistente), `ame/commis.txt` (instrucciones del "empleado de memoria"), `memoire/MEMORY.md` (hechos retenidos sobre el usuario), `memoire/JOURNAL.md` (registro de todas las altas, sustituciones y bajas con el texto anterior) y `memoire/EN-ATTENTE.md` (cambios sensibles pendientes de confirmación). El usuario puede leer, corregir o borrar cualquier entrada manualmente.

## Capacidades

- Generación de texto conversacional multi-turno en un hilo único por usuario.
- Memoria persistente de hechos: nombre, ciudad, trabajo, horario, cambios vitales, que puede recitar a petición.
- Escritura de memoria con diario de cambios auditable y reversible.
- Confirmación explícita antes de modificar hechos sensibles (salud, familia, dinero, dirección).
- Proceso de onboarding conversacional ("el primer café") que pregunta datos de uno en uno.
- Asistencia para ordenar ideas, redactar cartas, preparar correos y pensar en voz alta con contexto del usuario.
- Declinación honesta: dice "no lo sé" en lugar de inventar.
- Idiomas: francés nativo e inglés documentado.
- **Sin capacidades**: no tiene herramientas, ni acceso a Internet, ni correo, ni calendario, ni imágenes, ni voz (solo texto), ni ejecuta acciones en el equipo.

## Casos de uso

- Atención personal continuada en local: un asistente que recuerda el contexto del usuario entre sesiones sin depender de servicios en la nube, útil para uso doméstico con datos privados.
- Gestión de memoria personal auditable: el usuario puede revisar y corregir los hechos almacenados en `memoire/MEMORY.md`, lo que resulta adecuado para perfiles que exigen control total sobre sus datos.
- Redacción de cartas y correos: el modelo redacta borradores con el contexto del usuario (horario, trabajo, situación) y este revisa la salida antes de enviarla.
- Apoyo a la organización de ideas: sesiones de "pensar en voz alta" donde la asistente acumula hechos y ayuda a estructurar decisiones.
- Entorno de pruebas para investigación sobre memoria de agentes: el sistema de diario y confirmación es un mecanismo reproducible para estudiar cómo los modelos locales gestionan hechos del usuario.
- Despliegue de un asistente de escritorio en Windows: con una GPU de 12 GB de VRAM y 32 GB de RAM, el sistema se instala y ejecuta sin infraestructura adicional.
- Educación y prototipado de asistentes privados: sirve como base editable (prompt, reglas y memoria en texto plano) para experimentar con diferentes personalidades y flujos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 12 GB de VRAM (modelo IQ3_M de ~10 GB, más overhead del motor).
- GPU recomendadas: RTX 3060 de 12 GB o RTX 4070 (instalación mínima documentada); con tarjeta mayor puede usarse Q4_K_M para más fidelidad.
- Memoria del sistema: 32 GB de RAM o más.
- Almacenamiento: unos 11 GB de espacio en disco.
- Opciones de despliegue: KoboldCpp como motor; el repositorio no menciona vLLM, llama.cpp nativo, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: el proyecto no se posiciona frente a alternativas concretas y los datos publicados no incluyen comparaciones con otros asistentes locales con memoria.

## Limitaciones y advertencias

- El proyecto es de autor independiente y cuenta con cero descargas y cero likes en la fecha de consulta; no hay evidencia de validación por la comunidad.
- La memoria se limita a hechos retenidos, no al texto literal de conversaciones anteriores.
- Solo un hilo de conversación y un único usuario.
- La inteligencia depende del modelo local de 24 mil millones de parámetros, que la propia documentación describe como menos profundo que un modelo grande en la nube.
- No dispone de herramientas, Internet, calendario, correo, imagen ni voz.
- La documentación advierte de que los hechos pueden perderse si se presentan muchos en un mismo mensaje; recomienda enviar un hecho importante por mensaje.
- La licencia se etiqueta como "other" sin texto detallado en la información disponible; deberá revisarse antes de cualquier uso comercial.
- El script de instalación es un archivo PowerShell sin firmar, lo que activa avisos de SmartScreen; el usuario debe verificar la procedencia antes de continuar.
- El proyecto es francés de forma nativa; aunque el repositorio incluye inglés entre los idiomas, la información sobre la calidad en inglés no está detallada.
- La ventana de contexto del modelo base no está documentada en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/blgvpack/projet-karine
- Documentación en francés: LISEZ-MOI.md dentro del propio repositorio
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
