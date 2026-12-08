# ConwayResearch/woof-textfiller-0.8B-4bit-v2.1

## Resumen

woof-textfiller-0.8B-4bit-v2.1 es un modelo de lenguaje especializado desarrollado por ConwayResearch (con atribución a Underdog en la licencia) cuyo propósito concreto es generar el texto que debe introducirse en un campo de formulario de un navegador, a partir de un objetivo de usuario y del contexto de la página. No es un modelo de propósito general: está entrenado y empaquetado para una tarea de relleno de campos dentro de flujos de automatización de navegador.

El modelo tiene 752.393.024 parámetros totales (aproximadamente 0,75B) y se distribuye en dos formatos: pesos MLX para Apple Silicon y pesos GGUF para runtimes compatibles. La variante indicada en el nombre, "4bit", sugiere cuantización de 4 bits, aunque la model card no detalla el esquema exacto. El repositorio ocupa 1,0 GB.

Su relevancia es acotada pero clara: cubre un nicho de automatización web donde un modelo pequeño y local puede sustituir a un LLM grande para una subtarea muy delimitada (devolver el valor de un campo como objeto JSON), reduciendo coste y latencia. La licencia CC BY-NC 4.0 restringe el uso comercial sin licencia aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de lenguaje; no se detalla en la model card) |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (según el nombre del modelo); pesos MLX y GGUF |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC 4.0 (uso comercial requiere licencia aparte) |
| Formato de pesos | safetensors (MLX) y GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de tratarse de un modelo de lenguaje. Por el tamaño (0,75B parámetros) y el formato de distribución (MLX y GGUF), encaja en la categoría de modelos pequeños optimizados para inferencia local. No se especifica si emplea atención estándar, atención lineal u otra variante, ni el número de capas, dimensión oculta o cabezas de atención.

Tampoco se documentan los datos de entrenamiento: no hay información sobre el número de tokens, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La única pista sobre el dominio de entrenamiento es la descripción funcional: generación del valor de un campo de navegador a partir de un objetivo de usuario y contexto de página, con salida en formato JSON. No se detalla ninguna innovación técnica (decodificación especulativa, attention linear, etc.).

## Capacidades

- Generación de texto orientada a una tarea concreta: producir el valor a introducir en un campo de formulario web.
- Salida estructurada: devuelve el valor del campo como objeto JSON de texto.
- Condicionamiento por contexto: acepta el objetivo del usuario, el campo seleccionado y el contexto de la página como entradas.
- Integración en automatización de navegador (etiqueta browser-automation).
- Ejecución local en Apple Silicon mediante MLX y en runtimes GGUF compatibles.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidad conversacional (etiqueta conversational).
- No se documentan capacidades de razonamiento multi-paso, tool calling, visión, audio ni modo de pensamiento.

## Casos de uso

- Relleno automático de formularios web: dado un objetivo de usuario y el contexto de la página, el modelo genera el valor adecuado para el campo seleccionado y lo devuelve en JSON, listo para inyectarse en el DOM mediante un script de automatización.
- Testing end-to-end de formularios: en pipelines de QA, el modelo puede generar valores plausibles para campos de prueba sin mantener fixtures manuales, acelerando la creación de escenarios.
- Automatización de tareas repetitivas en el navegador: agentes de RPA que rellenan campos de alta, búsqueda o configuración pueden delegar en este modelo la generación del texto, manteniendo la lógica del agente separada de la generación del valor.
- Asistentes de accesibilidad: un asistente que ayude a un usuario con dificultades motoras a completar formularios puede usar el modelo para proponer el contenido del campo a partir de la intención expresada.
- Extracción y normalización de datos de contexto: el modelo puede transformar información dispersa de la página en un valor de campo coherente, útil en flujos de scraping con escritura.
- Prototipado local en Apple Silicon: desarrolladores que trabajan en Mac pueden probar el flujo completo de relleno con MLX sin depender de APIs externas, reduciendo coste y latencia durante el desarrollo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en formato GGUF, el contexto de la página no sale del dispositivo, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 752M parámetros en 4 bits, el peso ronda los 0,4 GB; el repositorio completo ocupa 1,0 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo con 4-8 GB de memoria.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) para la variante GGUF; en Apple Silicon, la variante MLX se ejecuta en el chip unificado.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con 4 GB o más, y en Macs con Apple Silicon mediante MLX.
- Opciones de despliegue: llama.cpp y runtimes GGUF compatibles para la carpeta `gguf/`; MLX para la carpeta `mlx/` en Apple Silicon. La model card indica mantener juntos los archivos del directorio seleccionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos directamente comparables en la información proporcionada. Se trata de un modelo de nicho (relleno de campos de navegador) de 0,75B parámetros, sin datos públicos de rendimiento que permitan una comparación rigurosa con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| woof-textfiller-0.8B-4bit-v2.1 | 752M | no disponible | CC BY-NC 4.0 | Especializado en relleno de campos de navegador |
| Alternativas comparables | no disponible | no disponible | no disponible | Sin datos en la información disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: el uso comercial está prohibido sin una licencia separada; hay que contactar con license@conway.tech. Los componentes upstream conservan sus licencias originales (LICENSE-APACHE).
- Modelo de nicho: no está pensado para generación de texto general, razonamiento, código o matemáticas; su uso fuera del relleno de campos de navegador no está respaldado por la documentación.
- Sin información sobre sesgos: la model card no documenta sesgos conocidos ni evaluación de equidad.
- Riesgo de alucinación: como todo modelo generativo, puede producir valores de campo incorrectos o inventados; en producción conviene validar la salida antes de inyectarla en el DOM.
- Idiomas no declarados: no se especifica qué lenguas soporta, lo que impide garantizar calidad multilingüe.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que limita la planificación de páginas con mucho contenido.
- Sin benchmarks: no hay métricas públicas que permitan estimar su precisión en la tarea objetivo.
- Madurez baja: 39 descargas y 1 like en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.
- Dependencia de formato: la variante MLX requiere Apple Silicon y la GGUF un runtime compatible; hay que mantener los archivos del directorio juntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConwayResearch/woof-textfiller-0.8B-4bit-v2.1
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Contacto para licencia comercial: license@conway.tech
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
