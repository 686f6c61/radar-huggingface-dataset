# Mohsinkhanshaik/HAYAT

## Resumen

HAYAT es un asistente de IA de código abierto diseñado para ejecutarse de forma local en Windows 11, desarrollado por Mohsinkhanshaik. No se trata de un modelo de lenguaje aislado, sino de un sistema completo que combina un modelo de lenguaje local con un planificador, cientos de herramientas reales, memoria por capas, cálculo exacto y un verificador. El repositorio de Hugging Face que nos ocupa (Mohsinkhanshaik/HAYAT) contiene el código fuente espejado desde GitHub, no los pesos del modelo.

El sistema emplea como "cerebro" un modelo de mezcla de expertos (MoE) de 35B parámetros totales con aproximadamente 3B activos, derivado de la familia Qwen4 y sometido a un proceso de "abliteration" (eliminación de rechazos). El asistente se distribuye principalmente como aplicación de escritorio, con superficies adicionales de voz, terminal y cliente web autenticado que comparten un mismo runtime.

La relevancia del proyecto radica en su enfoque local-first: sin APIs de pago, sin cuentas en la nube y con la inferencia, memoria, archivos y cámara permaneciendo en la máquina del usuario. La model card reporta que en el "campeonato de diciembre" el sistema completo pasó de 11 a 17 de 18 tareas nunca vistas, mientras que los modelos por sí solos puntuaron igual (46 y 47 de 54), atribuyendo la mejora al andamiaje que rodea al modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen4, según la model card; detalles internos no disponibles |
| Parametros totales | 35B (modelo "cerebro": HAYAT-Qwen4-35B-A3B) |
| Parametros activos | ~3B (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (según nombres de los modelos publicados); niveles concretos no disponibles |
| Idiomas soportados | Inglés, hinglish, hindi, urdu, árabe y telugu (según la model card); el tag de idioma de Hugging Face solo declara "en" |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (modelos satélite); este repositorio contiene código fuente, no pesos |

## Arquitectura y entrenamiento

El modelo central es una mezcla de expertos de 35B parámetros totales con aproximadamente 3B activos, identificado en la model card como Qwen4-35B-A3B y en una variante "abliterated" (con los rechazos eliminados mediante edición de pesos). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El proceso de abliteration se aplica sobre el modelo base, pero no se documentan los detalles técnicos del procedimiento en la información proporcionada.

La innovación principal no reside en el modelo sino en el sistema que lo envuelve: un planificador que descompone tareas, cientos de herramientas registradas con contratos de certificación, memoria por capas, un módulo de cálculo exacto y un verificador que contrasta lo que el asistente afirma haber hecho con un registro de ejecución real ("execution truth"). La model card describe además aprendizaje a partir de tareas completadas (lecciones), registro de fallos con sus correcciones y comprobación de predicciones contra resultados reales. No se documentan innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Conversación natural con un modelo MoE local de 35B parámetros; velocidades de respuesta configurables (Auto/Fast/Medium/Deep) con conversación casual siempre rápida.
- Comprensión multilingüe de inglés, hinglish, hindi, urdu, árabe y telugu.
- Voz: push-to-talk, manos libres y palabras de activación "Hayat" y "Jarvis", con reconocimiento y síntesis de voz locales.
- Investigación web en segundo plano con fuentes citadas, comprobación de frescura y de conflictos; soporte opcional de Tor y dominios onion.
- Visión: comprensión de webcam y pantalla, lectura de texto (OCR), detección de personas y enrolamiento facial solo con consentimiento.
- Control del ordenador: apertura y manejo de aplicaciones de Windows por nombre de control, navegación web y rellenado de formularios con aprobación del usuario.
- Gestión de archivos por ruta: lectura, conteo, edición, compresión y descompresión, y comprobación de espacio libre en disco.
- Creación de imágenes (SDXL) y clips de vídeo cortos locales, además de documentos.
- Uso de herramientas reales con verificación contra un registro de ejecución; toda acción que toca el exterior requiere aprobación.
- Modo opcional de consulta a Claude, ChatGPT o Gemini con clave propia del usuario.
- Aprendizaje en segundo plano sobre temas que no pudo responder (desactivable con `/learn stop`).

## Casos de uso

- Asistencia personal privada en escritorio: el asistente mantiene conversaciones multi-turno con memoria persistente y ejecuta tareas del día a día (abrir aplicaciones, gestionar archivos) sin enviar datos a la nube, gracias a que el modelo y la memoria residen en la máquina.
- Investigación web con fuentes citadas: útil para analistas que necesitan recopilar información con verificación de frescura y detección de conflictos entre fuentes, con la opción de enrutar el tráfico por Tor cuando la privacidad es crítica.
- Automatización de tareas de oficina en Windows: rellenado de formularios web y manejo de aplicaciones por nombre de control, con aprobación explícita del usuario antes de cualquier acción que afecte al exterior.
- Accesibilidad por voz: personas con movilidad reducida pueden operar el ordenador mediante palabras de activación, dictado y síntesis de voz completamente locales.
- Procesamiento de documentos y archivos: lectura, edición, compresión y descompresión de archivos indicados por ruta, adecuado para flujos de trabajo que requieren manipulación local sin subir datos a servicios externos.
- Generación de material visual: creación de imágenes con SDXL y clips de vídeo cortos para prototipado rápido o contenido interno, sin coste de API.
- Aprendizaje y monitorización continua: seguimiento de mercados y ofertas de empleo, con investigación en segundo plano sobre temas pendientes y registro de lecciones aprendidas.

## Benchmarks y rendimiento

La model card menciona un "campeonato de diciembre" con resultados agregados del sistema completo, pero no proporciona puntuaciones por benchmark estándar (MMLU, HumanEval, GSM8K) ni comparativas numéricas con modelos similares.

| Evaluación | Resultado reportado |
|---|---|
| Tareas nunca vistas (sistema completo) | 17 de 18 (frente a 11 de 18 antes) |
| Tareas nunca vistas (modelos solos) | 46 y 47 de 54 |
| Certificación de herramientas (7 de diciembre) | 665 de 677 certificadas, 12 en revisión |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; un MoE de 35B con ~3B activos en GGUF puede requerir del orden de 20-24 GB en cuantizaciones de 4 bits, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; probablemente viable en GPUs con 24 GB o más si la cuantización lo permite, pero sin datos oficiales.
- Opciones de despliegue: Ollama (etiqueta declarada), llama.cpp mediante formato GGUF; vLLM y TGI no están mencionados.
- Latencia y throughput: no disponibles. La model card menciona modos de velocidad Auto/Fast/Medium/Deep sin cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros asistentes locales ni con modelos de tamaño similar.

## Limitaciones y advertencias

- El repositorio de Hugging Face contiene únicamente código fuente (0.0 GB); los pesos están en repositorios satélite separados.
- La variante "abliterated" ha sido modificada para eliminar rechazos, lo que puede aumentar el riesgo de generar contenido inapropiado o dañino sin las salvaguardas habituales del modelo base.
- La etiqueta "uncensored" indica ausencia de filtros de contenido; no es adecuado para despliegues sin supervisión en entornos sensibles.
- Licencia AGPL-3.0: el uso comercial requiere cumplir con las obligaciones de copyleft, incluida la publicación del código modificado si se ofrece como servicio en red.
- El tag de idioma de Hugging Face solo declara inglés, aunque la model card afirma soporte de hinglish, hindi, urdu, árabe y telugu; la cobertura real de estos idiomas no está verificada.
- Plataforma limitada a Windows 11; no se menciona soporte para Linux o macOS.
- Riesgo de alucinación inherente a los modelos de lenguaje; el sistema mitiga con verificación contra registro de ejecución, pero la eficacia no está cuantificada de forma independiente.
- Los datos de evaluación provienen del propio autor y no han sido replicados externamente.
- Cero descargas y cero likes en el momento de la consulta; proyecto muy reciente y sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mohsinkhanshaik/HAYAT
- Modelo cerebro (Qwen4-35B-A3B Abliterated GGUF): https://huggingface.co/Mohsinkhanshaik/HAYAT-Qwen4-35B-A3B-Abliterated-GGUF
- Modelo uncensored (35B-A3B GGUF): https://huggingface.co/Mohsinkhanshaik/HAYAT-35B-A3B-Uncensored-GGUF
- Modelo Open-4B: https://huggingface.co/Mohsinkhanshaik/HAYAT-Open-4B
- GitHub: https://github.com/mohsinkhanshaik/HAYAT
- Discusiones en GitHub: https://github.com/mohsinkhanshaik/HAYAT/discussions
- Última release: https://github.com/mohsinkhanshaik/HAYAT/releases/latest
