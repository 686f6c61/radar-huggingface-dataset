# iapp/chindabot

## Resumen

ChindaBot es una aplicación de escritorio de IA local desarrollada por iApp Technology (Tailandia) que combina un cliente de chat, una biblioteca de modelos y un conjunto de herramientas de agente. El repositorio de Hugging Face `iapp/chindabot` (5,7 GB) aloja los artefactos distribuibles de la aplicación, no un modelo de pesos único: la propia model card indica que el instalador (21–50 MB, AppImage de 101 MB) no incluye ningún modelo y que la aplicación recomienda uno para descargar en el primer arranque. La inferencia se ejecuta íntegramente en el equipo del usuario mediante llama.cpp y pesos en formato GGUF.

El proyecto está orientado al idioma tailandés y al inglés (etiquetas `th`, `en`) y se posiciona como una alternativa de privacidad: las conversaciones no se envían a ningún servidor salvo las consultas de las herramientas web, los datos entregados a herramientas de iApp o, cuando el equipo no puede ejecutar un modelo, los mensajes que responde OpenThai en la nube de iApp (indicado bajo la respuesta). La versión documentada en la model card es la 1.9.12, con historial de cambios desde la 1.1.4.

La relevancia actual del proyecto reside en su enfoque de "IA local con agentes": galería de servidores MCP, modo desarrollador con acceso a carpetas de proyecto, control por voz, gestión de archivos locales y soporte de documentos PDF, Word y Excel como base de conocimiento. No se trata, por tanto, de un modelo fundacional nuevo, sino de una plataforma de inferencia y orquestación de agentes sobre modelos GGUF de terceros y propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la aplicación ejecuta modelos GGUF de terceros mediante llama.cpp; no se especifica la arquitectura de los pesos subyacentes) |
| Parametros totales | no disponible (el repositorio contiene la aplicación, no un modelo único; se menciona OpenThai 2.1 Bolt 74B-A9B como modelo descargable de 22,8 GB) |
| Parametros activos | no disponible (OpenThai 2.1 Bolt 74B-A9B sugiere una arquitectura MoE con ~9B activos, según la nomenclatura, pero no se confirma en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones compatibles con llama.cpp; niveles concretos no disponibles) |
| Idiomas soportados | tailandés (th) e inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (ejecución vía llama.cpp); el repositorio contiene instaladores de la aplicación (AppImage y otros) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura de un modelo fundacional propio: ChindaBot es una aplicación de escritorio que actúa como front-end y orquestador sobre modelos GGUF ejecutados localmente con llama.cpp. La model card no documenta tokens de entrenamiento, composición del dataset ni procesos de RLHF o DPO, porque el repositorio no contiene un modelo entrenado por iApp con esos detalles publicados.

Las innovaciones técnicas documentadas son de producto y de integración, no de arquitectura de red neuronal: galería de servidores MCP con servicios preconfigurados (iApp Ley Tailandesa, iApp Idioma Tailandés, Microsoft Learn, Hugging Face, DeepWiki, Context7 y Zapier para Gmail y Google Sheets), modo desarrollador con un agente que lee y modifica código de una carpeta de proyecto y ejecuta comandos previa autorización, gestión de archivos locales con confirmación antes de borrar y uso de la papelera del sistema, conversaciones incógnito mantenidas solo en memoria, base de conocimiento por bot a partir de PDF, Word y Excel, entrada y salida de voz con ONNX Runtime (paquete de Microsoft en PyPI), reconocimiento de texto tailandés en imágenes y normalización de años entre calendario budista (พ.ศ.) y gregoriano (ค.ศ.).

## Capacidades

- Chat multi-turno con modelos locales en tailandés e inglés, con conversación que no sale del equipo salvo las excepciones indicadas en la model card.
- Biblioteca de modelos que recomienda qué modelo se ajusta al hardware del usuario y permite descargarlo desde la propia aplicación.
- Tool calling y uso de agentes mediante servidores MCP: integración con Microsoft Learn, Hugging Face, DeepWiki, Context7, Zapier (Gmail y Google Sheets) y servicios propios de iApp.
- Modo desarrollador: un agente lee, modifica y ejecuta código de una carpeta de proyecto cuando el usuario lo autoriza.
- Gestión de archivos en local: creación de carpetas, escritura, copia y movimiento de archivos; borrado con listado previo y confirmación.
- Base de conocimiento por bot a partir de documentos PDF, Word y Excel.
- Generación y edición de imágenes a partir de fotos del usuario, con soporte de texto tailandés sobre la imagen.
- Voz: control del ordenador por comandos de voz y respuestas habladas si el sistema dispone de voz en tailandés.
- Exportación de conversaciones a Word y guardado de respuestas.
- Conversaciones incógnito (Ctrl+Shift+N / ⌘⇧N) que solo residen en memoria.
- Fallback a OpenThai en la nube de iApp cuando el equipo no puede ejecutar un modelo, con aviso explícito bajo la respuesta.
- Monitor de recursos de la máquina: memoria de los modelos, medidores y prueba de velocidad en una sola página.

## Casos de uso

- Asistencia jurídica y administrativa en tailandés: con la herramienta MCP de iApp Ley Tailandesa, el bot puede consultar normativa local desde el propio escritorio, sin enviar la conversación completa a la nube y consumiendo créditos IC de la cuenta de iApp.
- Atención al ciudadano o soporte interno en organismos tailandeses: el despliegue local con modelos GGUF permite cumplir requisitos de residencia del dato, ya que las conversaciones no se transmiten salvo las consultas explícitas a herramientas web.
- Desarrollo de software asistido: el modo desarrollador permite a un agente leer y modificar el código de una carpeta de proyecto y ejecutar comandos con autorización, útil para refactorizaciones guiadas o tareas repetitivas en el repositorio local.
- Automatización de correo y hojas de cálculo: mediante la integración MCP con Zapier para Gmail y Google Sheets, el bot puede redactar correos o actualizar hojas usando el token del propio usuario, guardado en el equipo.
- Gestión documental interna: la carga de PDF, Word y Excel como conocimiento del bot permite consultar manuales, contratos o catálogos locales sin subirlos a servicios externos.
- Accesibilidad y manos libres: el control por voz del ordenador y las respuestas habladas en tailandés permiten operar la aplicación en escenarios donde el usuario no puede usar teclado o ratón.
- Investigación y formación con documentación técnica: las integraciones con Microsoft Learn, Hugging Face, DeepWiki y Context7 permiten al bot consultar documentación actualizada invocando el servicio por su nombre en la pregunta.
- Equipos con hardware limitado: cuando el equipo no puede ejecutar un modelo local, la aplicación deriva la respuesta a OpenThai en la nube y lo indica bajo la respuesta, lo que mantiene la continuidad del servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card menciona una prueba de velocidad integrada en el monitor de recursos de la máquina, pero no publica cifras de latencia ni de throughput.

## Requisitos de hardware

- El instalador ocupa entre 21 y 50 MB (AppImage de 101 MB) y no incluye modelos; el espacio en disco necesario depende del modelo GGUF descargado. El repositorio completo ocupa 5,7 GB.
- El modelo OpenThai 2.1 Bolt 74B-A9B se distribuye en un archivo de 22,8 GB y se indica para RTX Spark, lo que sugiere requisitos de VRAM en el entorno de 24 GB para esa variante.
- Al ejecutarse sobre llama.cpp, la VRAM necesaria depende del modelo y de la cuantización elegidos; la aplicación ofrece una biblioteca que recomienda el modelo adecuado según el hardware detectado.
- No se especifican GPU recomendadas, modelos de consumer GPU compatibles, ni cifras de latencia o throughput en la información disponible.
- Opciones de despliegue: la aplicación de escritorio con llama.cpp es el mecanismo documentado; no se mencionan vLLM, TGI, Ollama ni otros servidores de inferencia.
- Requiere iniciar sesión con una cuenta de iapp.co.th para su uso.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de pesos que permitan una comparación rigurosa con otros modelos. Como referencia de categoría, ChindaBot compite con otros entornos de escritorio para IA local basados en llama.cpp (por ejemplo, LM Studio u Ollama con interfaz gráfica), pero no se dispone de datos verificables en esta ficha para establecer una comparación numérica.

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada; no puede confirmarse si el uso comercial está permitido. Es imprescindible verificarla antes de un despliegue en producción.
- El repositorio no contiene un modelo con pesos propios documentados; el rendimiento real dependerá del modelo GGUF que el usuario descargue, no de ChindaBot en sí.
- Los idiomas soportados declarados son tailandés e inglés; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje subyacentes; la model card no documenta evaluaciones de fiabilidad ni tasas de error.
- No se documentan sesgos conocidos, pero al estar orientado a Tailandia y entrenado sobre modelos de terceros, pueden aparecer sesgos culturales y lingüísticos no evaluados.
- Privacidad condicionada: aunque la conversación no se envía a la nube, las consultas de las herramientas web, los datos entregados a herramientas de iApp y las respuestas de OpenThai en la nube (cuando el equipo no puede ejecutar un modelo) sí salen del dispositivo. El modo "preguntar primero" desactiva estas salidas, pero debe configurarse explícitamente.
- El uso requiere una cuenta de iapp.co.th y, para las herramientas propias de iApp, créditos IC; esto introduce una dependencia de terceros y un coste operativo.
- El acceso a carpetas de proyecto y la ejecución de comandos en modo desarrollador implican riesgos de seguridad si se autorizan sin revisión; el borrado de archivos usa la papelera y pide confirmación, pero conviene auditar los permisos concedidos.
- La longitud de contexto no está documentada, por lo que no puede garantizarse el manejo de conversaciones o documentos extensos.
- No se han publicado benchmarks que permitan estimar la calidad del sistema frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iapp/chindabot
- Sitio de iApp Technology (cuenta y servicios): https://iapp.co.th
- No se han encontrado en la información proporcionada enlaces a papers, blogs técnicos, repositorios de código o demos adicionales.
