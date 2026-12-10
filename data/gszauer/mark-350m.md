# gszauer/Mark-350M

## Resumen

Mark 350M es un modelo de lenguaje de 352 millones de parámetros desarrollado por gszauer, un fine-tune completo del modelo base IBM Granite 4.0 350M. Se trata de un asistente de un solo propósito diseñado para gestionar las notas personales de un usuario: guarda, busca y modifica entradas en archivos Markdown en texto plano a partir de instrucciones en lenguaje natural, del mismo modo en que se le hablaría a un amigo.

El modelo no emplea una plantilla de chat convencional ni llamadas a herramientas en formato JSON. En su lugar, utiliza un formato de conversación propio en texto plano con cinco etiquetas especiales (cada una un único token) que distinguen los turnos del programa anfitrión (harness), del usuario y del propio modelo, y que separan el razonamiento interno de la llamada a herramienta y de la respuesta final. Requiere un pequeño programa externo que gestione los archivos, ejecute las herramientas y devuelva los resultados.

Este ejemplar es la variante intermedia de la familia Mark, comparte formato de conversación y conjunto de herramientas con Mark 1.6B y, según su autor, comete más errores que aquel en tareas que requieren muchos pasos exactos, como ordenar una lista. Es relevante por su tamaño reducido (unos 700 MB de pesos), su licencia Apache 2.0 y su enfoque de agente ligero con soporte de tool calling sobre archivos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (granitemoehybrid, según tags de Hugging Face) |
| Parametros totales | 352.379.904 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo del checkpoint ibm-granite/granite-4.0-350m-base de IBM. Los tags de Hugging Face lo etiquetan como `granitemoehybrid`, lo que sugiere una arquitectura híbrida derivada de la familia Granite 4.0 de IBM, aunque la model card no detalla la composición interna ni el número de parámetros activos. El repositorio ocupa 0,7 GB y contiene pesos en formato safetensors.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica principal descrita es el formato de conversación propio: cinco etiquetas de un solo token (`harness`, `user`, `assistant`, `call`, `echo`) que estructuran cada turno del modelo como un pensamiento seguido exactamente de una llamada a herramienta o de una respuesta al usuario. El modelo opera con temperatura 0 y genera hasta 4.096 tokens nuevos por turno, permitiendo que un solo turno escriba un archivo completo.

## Capacidades

- Gestión de notas en Markdown: lectura, búsqueda, creación, anexado y modificación de archivos de texto plano.
- Tool calling mediante once herramientas pequeñas, entre ellas `read`, `search`, `append` y `make`, con sintaxis en texto plano (no JSON).
- Razonamiento de varios pasos: cada turno incluye un pensamiento breve antes de decidir entre llamar a una herramienta o responder.
- Búsqueda de texto en todos los archivos ignorando mayúsculas y minúsculas, con hasta 20 coincidencias y cinco líneas de contexto anterior y posterior.
- Lectura de archivos con numeración de líneas (hasta 200 líneas) y lectura de rangos concretos.
- Interpretación de fecha y hora a partir de la línea de marca temporal que precede a cada mensaje del usuario.
- Respuesta conversacional breve (una o dos frases) tras completar la tarea.
- Rechazo explícito de peticiones ajenas al dominio de notas.
- Capacidades multilingües: limitadas al inglés.
- No dispone de visión, audio, modo de pensamiento extendido ni plantilla de chat estándar.

## Casos de uso

- Asistente personal de notas: el usuario dicta entradas cotidianas ("recoger la tintorería", "dentista el día 14 a las 2:30") y el modelo las guarda en el archivo Markdown adecuado, creando uno nuevo si no existe.
- Gestión de listas de la compra: añade ítems con el formato de casilla (`- [ ]`) que detecta al leer el archivo, como muestra el ejemplo de la model card con `groceries.md`.
- Consulta de pendientes: responde a preguntas del tipo "¿qué queda en mi lista?" leyendo y filtrando el contenido de los archivos mediante `read` y `search`.
- Registro de actividad: mantiene archivos como `workout.md` con entradas fechadas, anexando nuevas líneas con `append` y respetando el formato existente.
- Automatización local con privacidad: al ejecutarse en hardware modesto y operar sobre archivos locales, encaja en flujos donde los datos no deben salir del dispositivo.
- Integración en aplicaciones de productividad: cualquier programa que complete texto puede servir el modelo con vLLM y orquestar el bucle de llamadas con un harness propio, integrándose en editores o gestores de tareas.
- Prototipado de agentes de bajo coste: su tamaño permite experimentar con bucles de tool calling y formatos de conversación personalizados sin grandes requisitos de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 0,7 GB para los pesos más el overhead de la caché KV; con contexto de 32.768 tokens la caché KV incrementa el consumo de forma apreciable.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4-8 GB de VRAM es suficiente; también A100, H100 o L4 para despliegues en servidor.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: vLLM (documentado en la model card con `vllm serve gszauer/Mark-350M --max-model-len 32768`), transformers con parada en las etiquetas `harness` y `user`, y cualquier servidor compatible con la API de completions de OpenAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mark 350M | 352 M | 32.768 tokens | Asistente de notas con tool calling en texto plano | Apache 2.0 | Hugging Face |
| Mark 1.6B | no disponible | no disponible | Mismo formato y herramientas que Mark 350M, con menos errores en tareas de muchos pasos | no disponible | Hugging Face (gszauer/Mark-1.6B) |
| IBM Granite 4.0 350M base | ~350 M | no disponible | Modelo base de propósito general | no disponible | Hugging Face (ibm-granite/granite-4.0-350m-base) |

## Limitaciones y advertencias

- Modelo de un solo propósito: fuera del dominio de notas responde que no puede ayudar; no es adecuado como asistente general.
- Mayor tasa de errores que Mark 1.6B en tareas que requieren muchos pasos exactos, como ordenar listas.
- Solo soporta inglés.
- No usa plantilla de chat ni llamadas JSON: requiere un harness externo que gestione archivos, ejecute herramientas y devuelva resultados; sin él el modelo no es funcional.
- Riesgo de alucinación en la selección de herramientas o en la interpretación de contenidos de archivos; el harness debe validar las llamadas.
- Las etiquetas especiales deben filtrarse del texto externo (mensajes, contenido de archivos) para evitar inyección de formato.
- Límite de 20 llamadas por mensaje; al alcanzarlo se fuerza una respuesta al usuario.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base IBM Granite 4.0.
- Sin datos publicados de benchmarks ni de cuantizaciones disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gszauer/Mark-350M
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-350m-base
- Variante mayor: https://huggingface.co/gszauer/Mark-1.6B
- Documentación de vLLM: https://docs.vllm.ai
