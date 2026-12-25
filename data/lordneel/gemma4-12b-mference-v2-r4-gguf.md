# LordNeel/gemma4-12b-mference-v2-r4-GGUF

## Resumen

Gemma 4 12B Mference R4 es un ajuste fino (finetune) del modelo google/gemma-4-12B-it publicado por el usuario LordNeel y pensado como modelo por defecto de Mference, un asistente privado para macOS que ejecuta la inferencia localmente en Macs con Apple silicon. La versión publicada en el Hub se distribuye en formato GGUF, con un archivo principal cuantizado en Q4_K_M (7,38 GB) y un proyector de imágenes en F16 (122 MB), lo que facilita su despliegue con llama.cpp o herramientas compatibles.

El ajuste se realizó mediante aprendizaje por refuerzo (RL) y repetición supervisada (supervised replay) sobre los pesos del modelo base, con el objetivo de mejorar el uso de herramientas como correo, calendario, archivos y búsqueda web en un contexto de asistente personal. El modelo conserva el pipeline image-text-to-text del base y declara soporte de tool use, lo que lo hace relevante para desarrolladores que quieren un asistente multimodal local sin depender de la nube.

Con 11.907.350.576 parámetros (unos 11,9 mil millones), licencia Apache 2.0 y un tamaño de repositorio de 7,5 GB, la ficha resulta útil para evaluar rápidamente si el modelo encaja en un flujo de trabajo de asistente local en hardware de consumo. La información pública disponible sobre arquitectura interna, idiomas y benchmarks es limitada, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-12B-it); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (aprox. 11,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (archivo principal), F16 (proyector de imágenes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlaces a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | google/gemma-4-12B-it |
| Pipeline | image-text-to-text |
| Libreria | gguf |
| Tamano del repositorio | 7,5 GB |
| Requisitos declarados | Apple silicon, macOS 26 o posterior, 16 GB de memoria |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer multimodal (texto e imagen) de aproximadamente 11,9 mil millones de parámetros. Sobre ese checkpoint, los contribuidores de Mference aplicaron aprendizaje por refuerzo y repetición supervisada para especializar el comportamiento en un asistente capaz de operar con herramientas como correo, calendario, archivos y búsqueda web. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los algoritmos concretos de RL empleados.

Una peculiaridad importante es que la plantilla de chat incluida en el archivo GGUF no es la original de Gemma: está reducida a texto y uso de herramientas. Esto implica que la conversación multimodal completa puede no reproducirse igual que en el modelo base, y que el proyector de imágenes (mmproj) debe cargarse por separado si se quieren capacidades de visión. El ajuste no modifica la arquitectura subyacente, sino los pesos.

## Capacidades

- Generación de texto conversacional en formato de asistente.
- Uso de herramientas (tool calling / function calling), con etiquetas y plantilla adaptadas para mail, calendario, archivos y búsqueda web.
- Razonamiento multi-turno y encadenamiento de pasos para tareas de asistente.
- Capacidad multimodal image-text-to-text heredada del modelo base, mediante el proyector mmproj en F16.
- Ejecución local y privada en Apple silicon con macOS 26 o posterior.
- Compatibilidad con endpoints (tag endpoints_compatible) y flujos conversacionales.
- Soporte multilingüe: no disponible en la información proporcionada.
- Modo de razonamiento extendido ("thinking mode"): no disponible.

## Casos de uso

- Asistente de correo local: el modelo puede redactar, resumir y clasificar correos usando tool calling para leer y crear mensajes, manteniendo los datos en el Mac del usuario.
- Gestión de calendario: interpretar peticiones en lenguaje natural y crear, mover o consultar eventos mediante herramientas de calendario, con verificación humana de fechas.
- Organización de archivos: localizar, renombrar y resumir documentos del sistema de archivos mediante llamadas a herramientas, útil en flujos de productividad personal.
- Búsqueda web asistida: combinar el modelo con una herramienta de búsqueda para responder preguntas actuales y resumir resultados, con la ventaja de ejecutarse en local.
- Análisis de capturas y documentos con imagen: gracias al pipeline image-text-to-text y al proyector F16, permite extraer información de capturas de pantalla o fotos en un asistente de escritorio.
- Automatización de borradores y respuestas: generar borradores de correo o mensajes a partir de contexto previo, dejando la revisión final al usuario.
- Prototipado de agentes locales: servir como base para desarrolladores que quieran construir agentes de escritorio con herramientas personalizadas sobre llama.cpp.
- Privacidad y cumplimiento: escenarios donde no se permite enviar datos a la nube (sanidad, legal, finanzas personales) y se requiere inferencia completamente local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo Q4_K_M ocupa 7,38 GB y el proyector F16 122 MB; en la práctica se recomienda al menos 16 GB de memoria unificada, requisito declarado por el autor para Mference.
- Hardware objetivo: Apple silicon (M1/M2/M3/M4) con macOS 26 o posterior y 16 GB o más de memoria unificada.
- GPU de consumo: el tamaño cuantizado en Q4_K_M permite ejecución en GPUs consumer con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080) usando llama.cpp, aunque no hay datos oficiales de rendimiento.
- GPUs de datacenter: A100, H100 y similares son compatibles pero sobredimensionadas para este tamaño.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), servidores compatibles con GGUF y la aplicación Mference en macOS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 12B Mference R4 (este) | 11,9 B | no disponible | Apache 2.0 | GGUF | Finetune para asistente con herramientas, multimodal |
| google/gemma-4-12B-it | 11,9 B | no disponible | Apache 2.0 (Gemma) | safetensors y otros | Modelo base oficial, sin especialización en herramientas |
| Alternativas de tamaño similar (p. ej. Llama 3.x 8B/12B, Qwen 2.5 14B) | 8-14 B | variable (hasta 128K en algunos) | varía según modelo | GGUF, safetensors | No disponibles datos concretos en la información suministrada |

La comparación detallada con benchmarks no está disponible; la principal diferencia frente al base es la especialización en tool use y la distribución en GGUF para ejecución local en Mac.

## Limitaciones y advertencias

- Alucinaciones: el propio autor advierte de que el modelo puede equivocarse y recomienda verificar fechas, importes, nombres y borradores antes de confiar en ellos.
- Plantilla de chat modificada: la plantilla incluida no es la original de Gemma y está reducida a texto y uso de herramientas, lo que puede afectar a la calidad en conversaciones multimodales o en modos no previstos.
- Capacidades multimodales limitadas por la plantilla: aunque el pipeline es image-text-to-text, la reducción de la plantilla puede degradar el uso de imágenes.
- Idiomas y contexto: no disponibles, por lo que no se puede garantizar cobertura multilingüe ni ventanas largas.
- Licencia: el autor indica Apache 2.0 para los pesos modificados, pero enlaza a la licencia de Gemma 4 de Google; conviene revisar los términos de uso de Gemma antes de un despliegue comercial. Gemma es marca de Google LLC y Google no respalda Mference.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni reportes de uso en producción.
- Requisitos de plataforma: la aplicación Mference requiere Apple silicon y macOS 26 o posterior; fuera de ese entorno, el uso depende de herramientas GGUF genéricas.
- No hay benchmarks publicados, por lo que el rendimiento real frente al modelo base es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/LordNeel/gemma4-12b-mference-v2-r4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio de Mference: https://github.com/NeelM0906/Mference
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
