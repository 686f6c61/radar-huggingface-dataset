# blgvpack/projet-karine

## Resumen

Projet Karine, publicado por el usuario blgvpack, es un proyecto de asistente personal local en codigo abierto que combina un modelo de lenguaje cuantizado en formato GGUF con una capa de memoria persistente basada en ficheros de texto. No es un modelo entrenado desde cero, sino una aplicacion que orquesta un modelo local (Qwen3.5-9B Q4_K_M en su edicion v2a, o Dolphin Venice 24B en la version original v0.2) mediante el motor KoboldCpp. El objetivo declarado es ofrecer un companero conversacional que resida integramente en el ordenador del usuario, sin nube, sin suscripcion y con memoria legible y editable.

El repositorio de Hugging Face tiene un tamano de 0,0 GB, no declara pipeline y cuenta con 1 like y 0 descargas en el momento de la consulta. La model card es fundamentalmente un documento de proyecto: describe filosofia, instalacion y limitaciones, pero no incluye detalles de entrenamiento, hiperparametros ni resultados de benchmarks. El proyecto se distribuye para Windows con PowerShell y scripts por lotes, requiere Python 3 y esta orientado a GPU consumer de 8 GB de VRAM.

Su relevancia actual radica en la propuesta de privacidad por diseno: la memoria se almacena como texto plano que el usuario puede inspeccionar y corregir, y el modelo solicita confirmacion antes de modificar hechos sensibles como salud, familia, dinero o direccion. Es un ejemplo de arquitectura de agente local con memoria externa explicita, en lugar de un modelo con capacidades agentisticas nativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B en la edicion v2a; Dolphin Venice 24B en v0.2) |
| Parametros totales | 9 mil millones (edicion v2a); 24 mil millones (version original v0.2) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo por defecto de la edicion v2a) |
| Idiomas soportados | en, fr |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna del modelo subyacente ni sobre el proceso de entrenamiento. El proyecto no entrena un modelo propio: actua como capa de aplicacion sobre un modelo GGUF preexistente. En la edicion v2a el cerebro es Qwen3.5-9B cuantizado a Q4_K_M (aproximadamente 6,2 GB en disco); en la version original v0.2 se utiliza Dolphin Venice 24B.

La innovacion tecnica del proyecto no esta en el modelo, sino en la capa de memoria: los hechos se almacenan en ficheros de texto plano editables por el usuario, todas las modificaciones pasan por un diario (journal) para evitar perdidas silenciosas y el sistema pide confirmacion antes de cambiar hechos importantes. El motor de inferencia es KoboldCpp. La model card menciona que en la edicion de 9B el razonamiento es visible en texto durante unos segundos antes de responder, lo que sugiere el uso de etiquetas think, aunque no se detalla el mecanismo.

## Capacidades

- Generacion de texto conversacional multilingue limitada a ingles y frances.
- Memoria persistente de hechos del usuario (nombre, ciudad, trabajo, horario) almacenada en ficheros de texto.
- Recuperacion explicita de hechos memorizados cuando el usuario los solicita.
- Escritura autonoma de su propia memoria con registro en un diario.
- Solicitud de confirmacion antes de modificar hechos sensibles (salud, familia, dinero, direccion).
- Proceso de onboarding conversacional denominado "The First Coffee", con preguntas una a una.
- Asistencia en redaccion: cartas, correos, ordenacion de ideas.
- Razonamiento visible en texto antes de la respuesta en la edicion de 9B.
- Sin soporte de tool calling, function calling, agentes, vision, audio, internet ni acciones sobre el sistema.

## Casos de uso

- Companero conversacional personal en escritorio: el modelo mantiene continuidad entre sesiones gracias a la memoria en ficheros de texto, de modo que reconoce al usuario y su contexto sin enviar datos a terceros.
- Gestion de privacidad y auditoria de memoria: al estar la memoria en texto plano, el usuario puede revisar que sabe el sistema sobre el, corregir hechos erroneos o borrarlos, algo inviable en asistentes en la nube.
- Redaccion asistida de correos y cartas: el modelo conoce el contexto del usuario (nombre, trabajo, horario) y puede borrar documentos con ese contexto sin conexion a internet.
- Uso en entornos sin conectividad o con requisitos de confidencialidad: al ejecutarse integramente en local con KoboldCpp, es adecuado para equipos aislados o usuarios que no quieren exponer conversaciones.
- Prototipado de agentes con memoria externa: los desarrolladores pueden estudiar o modificar la capa de memoria (journal, confirmacion de cambios) como base para sus propios asistentes locales.
- Educacion y experimentacion con modelos cuantizados: la edicion v2a permite probar un modelo de 9B en Q4_K_M en una GPU de 8 GB, con medicion real de huella de VRAM (5,8 GiB).
- Traduccion y conversacion bilingue ingles-frances en contextos domesticos, aunque sin garantias de calidad documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medida concreta es la huella de VRAM de la edicion v2a: 5,8 GiB en ejecucion con Qwen3.5-9B Q4_K_M, sobre un modelo de 6,2 GB en disco.

## Requisitos de hardware

- VRAM estimada: 5,8 GiB medidos en ejecucion para la edicion v2a (Qwen3.5-9B Q4_K_M); la version original v0.2 con Dolphin Venice 24B requiere una GPU de 12 GB.
- GPU recomendadas para v2a: RTX 3070 o RTX 4060 (8 GB de VRAM). Para v0.2: GPU de 12 GB o superior.
- RAM del sistema: 16 GB o mas para la edicion v2a.
- Almacenamiento: aproximadamente 8 GB de disco.
- Si cabe en GPU consumer: si, en tarjetas de 8 GB para la edicion v2a.
- Motor de despliegue: KoboldCpp, descargado y verificado por el script telechargez.ps1.
- Entorno: Windows con PowerShell y Python 3 para ejecutar karine.py.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Projet Karine (v2a) | 9B (Qwen3.5-9B Q4_K_M) | no disponible | Asistente local con memoria en texto plano | other | Hugging Face, Windows |
| Projet Karine (v0.2) | 24B (Dolphin Venice 24B) | no disponible | Version original, requiere GPU de 12 GB | other | Mismo proyecto |
| Modelos base Qwen3.5-9B y Dolphin Venice 24B | 9B y 24B | no disponible | Modelos de proposito general sin capa de memoria | no disponible | Repositorios de origen |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas. La diferencia principal frente a los modelos base es la capa de memoria persistente y las reglas de confirmacion, no el modelo en si.

## Limitaciones y advertencias

- Sin herramientas: no hay internet, correo, calendario, imagenes, voz ni acciones sobre el ordenador; solo texto.
- Un unico usuario y un unico hilo de conversacion por instancia.
- La profundidad de respuesta depende del modelo local incluido (9B en v2a), menor que la de modelos en la nube de mayor tamano.
- La memoria almacena hechos, no el historial literal de conversaciones.
- En la edicion de 9B, la memoria puede conservar el hecho pero no el motivo, segun la propia model card.
- Idiomas soportados limitados a ingles y frances.
- Licencia "other": no se detallan los terminos exactos, por lo que el uso comercial requiere revisar el texto de licencia del repositorio.
- Instalacion en Windows con scripts de PowerShell sin firma, lo que provoca avisos de SmartScreen.
- El proyecto se declara en desarrollo y solicita contribuciones; no hay garantias de estabilidad en produccion.
- Riesgo de alucinacion no cuantificado; el proyecto afirma que el modelo responde "no lo se" en lugar de inventar, pero no aporta evaluaciones que lo respalden.
- No hay informacion sobre sesgos conocidos ni sobre el contexto maximo del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/blgvpack/projet-karine
- Modelo base de la edicion v2a (Qwen3.5-9B): no disponible en la informacion proporcionada
- Modelo base de la version original (Dolphin Venice 24B): no disponible en la informacion proporcionada
- Motor KoboldCpp: no disponible en la informacion proporcionada
- Papers, blogs y demos: no disponibles en la informacion proporcionada
