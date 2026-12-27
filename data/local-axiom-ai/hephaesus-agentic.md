# Local-Axiom-AI/Hephaesus-Agentic

## Resumen

Hephaesus-Agentic es un adaptador LoRA publicado por Local-Axiom-AI, un usuario individual, orientado a orquestar el desarrollo de software con modelos de contexto corto mediante un "arnés" (harness) de tokens de control. En lugar de pedir a un único modelo que genere un proyecto completo de una vez, el flujo divide el trabajo en sesiones independientes: planificación, generación de ficheros, depuración, traducción a comandos de shell y mapeo de código existente. Cada fase se activa mediante un token textual —`<plan>`, `<generate>`, `<reason>`, `<command>` o `<build_file>`— que se entrenó como texto normal, sin ampliar el vocabulario del tokenizador.

El modelo está pensado para un contexto reducido (la model card indica que nació cuando los modelos pequeños y medianos tenían menos de 32 000 tokens de ventana), con el objetivo de reducir el consumo de contexto repartiendo el trabajo en llamadas paralelas que solo reciben la descripción del plan y las firmas de importación/exportación de cada fichero. El autor advierte de que desconoce la versión exacta del adaptador adjunto y que este no está fusionado con el modelo base.

El paquete ocupa 0,3 GB en el repositorio de Hugging Face y emplea formato safetensors. No se publican datos sobre arquitectura del modelo base, número de parámetros, licencia, idiomas ni resultados de benchmarks, por lo que su evaluación rigurosa requiere inspeccionar el repositorio y el `adapter_config.json` del LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo base no identificado en la informacion disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona que el proyecto se diseno cuando los modelos pequenos y medianos tenian menos de 32 000 tokens de contexto |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA sin fusionar) |
| Tamano del repositorio | 0,3 GB |
| Tokens de control entrenados | `<plan>`, `<generate>`, `<reason>`, `<command>`, `<build_file>` (tokens textuales, no anadidos al vocabulario) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base (familia, número de capas, tipo de atención ni parámetros). Lo que sí detalla es el mecanismo de entrenamiento: el adaptador LoRA se ajustó sobre un "harness" que antepone un token de control en texto plano al prompt, de modo que un único modelo cambia de comportamiento según el prefijo. Los tokens de control no son entradas especiales del tokenizador, sino secuencias de texto normales aprendidas durante el fine-tuning, lo que facilita su uso con cualquier motor de inferencia sin recompilar el vocabulario.

El pipeline de datos se construyó por rastreo de repositorios en GitHub y otras plataformas de alojamiento de proyectos. Los "project ideas" extraídos se usaron para generar versiones sintéticas de proyectos completos y funcionales; a partir de ellos se produjeron pares de planificación (`<plan>`), generación de ficheros (`<generate>`), mapeo inverso de ficheros existentes (`<build_file>`) y se tomaron problemas reales de GitHub para construir ejemplos de depuración (`<reason>`) y comandos (`<command>`). No se indican el volumen total de datos, la composición del dataset, ni si hubo RLHF o DPO. El autor señala además que la versión del adaptador adjunta no está documentada con precisión.

## Capacidades

- Planificación de proyectos de software: con `<plan>` el modelo hace preguntas guiadas por el contexto y emite un plan en JSON con descripción, estilo, tecnologías detectadas, árbol de ficheros y, por fichero, descripciones de responsabilidad, símbolos exportados y dependencias de importación.
- Generación de código fichero a fichero: con `<generate>` y un contexto limpio por fichero, usando solo la descripción y las imports/exports.
- Depuración y diagnóstico técnico: con `<reason>` analiza errores de ejecución y explica la causa.
- Traducción de lenguaje natural a comandos de terminal: con `<command>` convierte una instrucción en un comando Linux.
- Mapeo de código base existente: con `<build_file>` reconstruye el plan estructurado a partir de ficheros leídos uno a uno.
- Conversación general: modo por defecto cuando no se usa ningún token de control.
- Ejecución por lotes de la salida del plan: no es una capacidad del modelo en sí, pero el harness podía encadenar generación paralela, instalación de dependencias con `<command>` y depuración con `<reason>`.
- No se documentan capacidades de visión, audio, tool calling estructurado ni razonamiento en cadena con etiquetas think.

## Casos de uso

- Reingeniería de bases de código heredadas: leer cada fichero individualmente con `<build_file>` y construir un plan JSON con árbol, responsabilidades y exports/imports; útil para documentar o preparar una refactorización sin cargar todo el proyecto en contexto.
- Generación de proyectos pequeños en paralelo: emitir un `<plan>` y luego generar cada fichero con `<generate>` en contextos limpios y paralelos, lo que encaja en modelos base con ventanas de contexto cortas y reduce el coste total de tokens.
- Automatización local de despliegue: traducir instrucciones en lenguaje natural a comandos Linux con `<command>` y encadenarlos en el harness para instalar dependencias y ejecutar el proyecto generado.
- Bucles de autodiagnóstico en CI: cuando la ejecución falla, pasar la salida de error a `<reason>` para obtener una explicación y una propuesta de corrección antes de reintentar.
- Formación de asistentes de ingeniería internos: servir como backend de un CLI local que decida qué token de control usar según la fase del flujo (plan, código, error, comando).
- Experimentos de investigación sobre tokens de control textuales: el enfoque permite estudiar cómo un LoRA pequeño reprograma el comportamiento del modelo base sin modificar su tokenizador.
- Prototipado de aplicaciones web o APIs: el ejemplo publicado en la model card (servicio FastAPI con cola de trabajos hacia endpoints locales de LLM, SQLite y UI mínima) es un caso reproducible con el pipeline descrito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un gráfico de progreso del modelo hacia el enfoque de proyecto, pero los datos numéricos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un adaptador LoRA de 0,3 GB, la VRAM depende por completo del modelo base sobre el que se aplique, que no se indica.
- GPU recomendadas: no disponible por falta de identificación del modelo base. Como referencia general, adaptadores LoRA de este tamaño suelen cargarse sin problema en GPUs de consumo con 8-12 GB cuando el modelo base es de 7-8 mil millones de parámetros en cuantización de 4-8 bits, pero este dato no viene documentado.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: el adaptador en safetensors debe cargarse con cargadores compatibles con PEFT/LoRA sobre el modelo base correspondiente; la model card no cita vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Hardware del autor: no disponible.

## Comparativa con modelos similares

No se proporcionan en la información disponible modelos comparables ni datos de rendimiento de Hephaesus-Agentic que permitan una comparación cuantitativa. La categoría más cercana son adaptadores LoRA orientados a agentes de código con tokens de control textuales, pero no se dispone de cifras públicas para contrastar parámetros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- El autor no tiene certeza de la versión exacta del adaptador adjunto ni del modelo base sobre el que se entrenó, lo que impide reproducir el ajuste con garantías.
- El adaptador está sin fusionar (LoRA), por lo que su uso requiere identificar el modelo base y cargar ambos correctamente.
- No se publica licencia: el uso comercial queda sin autorización explícita hasta que el autor la declare.
- No hay resultados de benchmarks ni evaluaciones independientes; no se puede estimar la calidad de la planificación, la generación de código ni la depuración.
- Los tokens de control son texto normal, no tokens especiales: en la práctica, los motores de inferencia no los protegen frente a reescrituras del prompt ni frente a que el propio modelo los imite en la salida, lo que puede degradar el comportamiento.
- La generación de ficheros con contexto aislado reduce la coherencia entre módulos: cada fichero se genera sin ver el código de los demás, de modo que los contratos entre módulos dependen de la calidad del plan y de las firmas anotadas en él.
- El uso de datos rastreados de GitHub para construir el dataset puede introducir sesgos de estilo, de lenguaje de programación o de tipos de proyecto sobrerrepresentados.
- La divergencia entre el plan y el resultado es un riesgo conocido en pipelines de generación de software: no hay evaluación documentada de la tasa de planes ejecutables.
- No se documentan idiomas soportados ni evaluación multilingüe.
- Riesgo de alucinación en la propuesta de comandos y dependencias: los comandos generados con `<command>` deberían revisarse antes de ejecutarse fuera de un entorno aislado.

## Enlaces

- https://huggingface.co/Local-Axiom-AI/Hephaesus-Agentic
- Repositorio GitHub del proyecto o paper: no disponible en la información proporcionada.
- Demos o documentación adicional del arnés de tokens de control: no disponible en la información proporcionada.
