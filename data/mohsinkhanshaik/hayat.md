# Mohsinkhanshaik/HAYAT

## Resumen

HAYAT es un asistente de inteligencia artificial local-first para Windows 11, distribuido bajo licencia AGPL-3.0 y desarrollado por Mohsinkhanshaik. El repositorio de Hugging Face `Mohsinkhanshaik/HAYAT` actúa como espejo del código fuente del proyecto alojado en GitHub, e incluye el código del asistente y enlaces a los modelos que funcionan como "cerebro" del sistema. No es en sí un modelo de lenguajes entrenado desde cero, sino un proyecto de aplicación que orquesta modelos locales de terceros.

El sistema está diseñado para ejecutarse íntegramente en el ordenador del usuario: el modelo de lenguaje, las conversaciones, la memoria, los archivos y la cámara permanecen en la máquina, sin cuentas en la nube ni costes de API. En la versión v1.6.0 (25 de diciembre de 2026) declara 730 herramientas y 48 áreas funcionales, con Qwen4-35B-A3B como modelo principal y HAYAT-Open-4B como alternativa para equipos más pequeños.

Su relevancia actual radica en el enfoque de asistente agéntico sin nube, con soporte de herramientas reales (archivos, navegador, aplicaciones de Windows), investigación web opcional, visión mediante cámara y pantalla, memoria semántica y un modo "uncensored" en los modelos asociados. El repositorio de Hugging Face tiene tamaño 0.0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene el código del asistente, no los pesos de un modelo; el modelo principal enlazado es Qwen4-35B-A3B, presumiblemente MoE, dato no confirmado en la información disponible) |
| Parametros totales | no disponible para HAYAT; el modelo principal asociado declara 35B en su nombre |
| Parametros activos | no disponible (el modelo asociado declara A3B en su nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se enlazan variantes GGUF de los modelos asociados) |
| Idiomas soportados | en (inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible para este repositorio (los modelos asociados se distribuyen en GGUF) |

## Arquitectura y entrenamiento

No se dispone de información sobre arquitectura ni proceso de entrenamiento del repositorio `Mohsinkhanshaik/HAYAT`, ya que se trata de un espejo del código fuente de la aplicación. La model card describe un sistema de asistente con 730 herramientas y 48 áreas en la versión v1.6.0, con un registro que evoluciona desde Qwen3.6-35B-A3B en v1.1.0 hasta Qwen4-35B-A3B en v1.3.0 y posteriores. El proyecto declara 19.042 tests, Python 3.11 o superior y soporte para Windows 11.

El diseño técnico destacado por el autor incluye ejecución local del modelo mediante Ollama, memoria por significado, aprendizaje continuo configurable (desactivable con `/learn stop`), respuestas basadas en fuentes o cálculos en lugar de memoria paramétrica, y una política que bloquea proveedores de pago. Los modelos asociados se publican en variantes GGUF y una de ellas con el sufijo "Abliterated", orientada a eliminar rechazos del modelo.

## Capacidades

- Generación de texto y conversación multi-turno en inglés mediante modelo local.
- Ejecución de herramientas reales sobre archivos, navegador y aplicaciones de Windows (730 herramientas declaradas en v1.6.0).
- Investigación web con opción de enrutado por Tor.
- Visión mediante cámara y captura de pantalla.
- Generación de código y de imágenes y vídeo según la descripción del proyecto.
- Reconocimiento de texto y visión artificial: "Plate recognition" (reconocimiento de matrículas) mencionado en v1.5.2.
- Datos estructurados: consultas sobre hojas de cálculo propias (Excel y JSON en el banco de trabajo científico), facturas, contabilidad en lenguaje natural.
- Datos geográficos y científicos: cifras de 217 países, globo 3D, fechas, Luna y eclipses, calidad del aire, compuestos químicos, festivos de unos 200 países.
- Seguimiento de mercados y de empleo con fuentes adicionales de empleo.
- Memoria semántica que "encuentra lo que quieres decir".
- Aprendizaje continuo 24/7 con interruptor.
- Modo de razonamiento por pasos y creación de equipos de agentes a partir de un objetivo escrito.
- Multilingüe: la ficha declara inglés como único idioma; la v1.1.0 menciona "seis lenguas" sin detallarlas.

## Casos de uso

- Asistente personal privado en Windows: uso diario de conversación, gestión de archivos y apertura de aplicaciones sin enviar datos a la nube, aprovechando que el autor afirma que todo permanece en la máquina.
- Contabilidad y facturación para autónomos: preguntas en lenguaje natural del tipo "¿quién me debe dinero?" o creación de facturas a partir de horas y tarifas, con cálculo sobre cada fila de hojas de cálculo propias.
- Investigación web con fuentes verificables: consultas que devuelven un dato con sus fuentes en lugar de una respuesta memorizada, útil cuando la trazabilidad importa.
- Análisis científico y geográfico: consultas sobre datos de 217 países, calidad del aire, compuestos químicos y festivos, presentadas como mapa o en globo 3D.
- Búsqueda de empleo agregada: consulta en 18 fuentes de empleo adicionales usando claves propias del usuario.
- Seguridad doméstica básica: preguntas como "¿está seguro mi ordenador?" o "¿es esto una estafa?" mediante herramientas de comprobación.
- Automatización agéntica local: creación de equipos de agentes a partir de un objetivo y ejecución de flujos multi-paso con herramientas certificadas.
- Generación de medios: imágenes y vídeos a partir de instrucciones, con "clips que se abren en sus cortes" para vídeos sin habla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El proyecto sí publica métricas operativas propias: 19.042 tests, y una mejora declarada en la que el cerebro empieza a responder en 1,8 segundos en lugar de 6,3 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible. El proyecto menciona explícitamente "máquinas más pequeñas" con HAYAT Open 4B como alternativa al modelo de 35B.
- Cabe en GPU de consumo: no se especifica; la existencia de variantes GGUF y de un modelo 4B sugiere que sí es posible en GPU de consumo, pero no se detallan modelos concretos.
- Opciones de despliegue: Ollama (etiqueta y requisito del proyecto), modelos en formato GGUF, aplicación de escritorio para Windows 11 con Python 3.11 o superior.
- Latencia y throughput: el autor declara inicio de respuesta en 1,8 segundos con Qwen4-35B-A3B en v1.6.0; en v1.1.0 se mencionaban unos 4 segundos de conversación. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Proyecto | Rol | Modelo asociado | Licencia | Plataforma | Estado |
|---|---|---|---|---|---|
| HAYAT | Asistente agéntico local | Qwen4-35B-A3B / HAYAT Open 4B | AGPL-3.0 | Windows 11 | v1.6.0, 730 herramientas |
| Assistentes locales tipo Jan o LM Studio | Interfaz de chat local | Modelos GGUF genéricos | Variable | Multiplataforma | no disponible en la información |
| Open WebUI | Interfaz web para modelos locales | Cualquiera vía Ollama | Variable | Multiplataforma | no disponible en la información |

No se dispone de datos comparativos de rendimiento con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Idioma: la ficha declara únicamente inglés (`language: en`); el uso en castellano no está garantizado.
- Plataforma: Windows 11 exclusivamente según los badges del proyecto; no se menciona soporte para Linux ni macOS.
- Licencia AGPL-3.0: obliga a publicar el código fuente de las modificaciones si se distribuye o se ofrece como servicio en red; puede ser restrictiva para uso comercial cerrado.
- Los modelos asociados incluyen una variante "Abliterated" y otra "Uncensored", lo que implica que se han modificado para reducir rechazos; esto puede aumentar el riesgo de contenido inapropiado y de alucinación en temas sensibles.
- Riesgo de alucinación: el propio autor reconoce que las respuestas "de memoria" son poco fiables y ha introducido en v1.6.0 respuestas basadas en fuentes o cálculos; el riesgo persiste en consultas sin fuente.
- Repositorio vacío en Hugging Face: tamaño 0.0 GB, 0 descargas y 0 likes; el código real y los releases están en GitHub, por lo que la ficha de Hugging Face no es autosuficiente.
- Madurez: el proyecto tiene un único autor y una cadencia de versiones muy alta (v1.0.0 el 25 de octubre de 2026 a v1.6.0 el 25 de diciembre de 2026), lo que sugiere API en evolución y posible inestabilidad.
- Conexión a red: pese al enfoque "local-first", el sistema se conecta a internet para investigación web, fuentes en directo y aprendizaje en segundo plano, salvo que se desactive.
- Especificaciones ausentes: no se publican contexto, cuantizaciones soportadas, parámetros activos ni requisitos de VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mohsinkhanshaik/HAYAT
- GitHub del proyecto: https://github.com/mohsinkhanshaik/HAYAT
- Releases: https://github.com/mohsinkhanshaik/HAYAT/releases/latest
- Discusiones: https://github.com/mohsinkhanshaik/HAYAT/discussions
- Modelo cerebro (GGUF): https://huggingface.co/Mohsinkhanshaik/HAYAT-Qwen4-35B-A3B-Abliterated-GGUF
- Modelo uncensored (GGUF): https://huggingface.co/Mohsinkhanshaik/HAYAT-35B-A3B-Uncensored-GGUF
- Modelo ligero: https://huggingface.co/Mohsinkhanshaik/HAYAT-Open-4B
- Documentación interna: docs/hayat-explained.md, docs/how-to-use-hayat.md, ROADMAP.md, CONTRIBUTING.md, CHANGELOG.md (rutas dentro del repositorio de GitHub)
- Workflow de checks: https://github.com/mohsinkhanshaik/HAYAT/actions/workflows/checks.yml
