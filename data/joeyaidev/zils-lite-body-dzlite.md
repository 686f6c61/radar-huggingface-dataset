# joeyAIDev/zils-lite-body-dzlite

## Resumen

Zils d3-lite body dzlite es un modelo de decisión de 853 millones de parámetros publicado por el usuario joeyAIDev en el ecosistema de la subnet Zils. No es un modelo conversacional al uso: se construye como un "body" (cuerpo) para esa subnet, partiendo de la media aritmética de los pesos de dos modelos previos de joamCriff123 (zils-lite-l1125a y zils-lite-l1123q) y destilando después las probabilidades de opción de un tercer modelo profesor (zils-z3-z1123a) mediante la herramienta de destilación propia de Zils. Su función es, por tanto, puntuar o clasificar opciones dentro de un pipeline de decisión, no generar texto libre.

El modelo se apoya en Qwen/Qwen3.5-0.8B como modelo base, lo que explica el recuento real de 852.985.920 parámetros y un repositorio de 1,7 GB en safetensors. La arquitectura declarada en los tags es qwen3_5, con código personalizado (custom_code), lo que implica que su carga requiere confiar en implementaciones remotas o revisar el código incluido antes de ejecutarlo.

Es relevante ahora por dos motivos: por un lado, ilustra una práctica creciente en subnets descentralizadas de reutilizar pesos abiertos y destilar profesores para tareas de decisión muy acotadas; por otro, su licencia Apache 2.0 y su tamaño contenido lo hacen desplegable en hardware modesto, aunque su especialización extrema limita seriamente su uso fuera del contexto Zils.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (tag qwen3_5), con código personalizado (custom_code) |
| Parámetros totales | 852.985.920 |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información proporcionada; al ser safetensors, admite conversión a GGUF/AWQ mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.5-0.8B, un transformer denso de aproximadamente 0,85 mil millones de parámetros, y se distribuye con la etiqueta custom_code, lo que sugiere que la model card o el repo incluyen definiciones de clase o utilidades propias necesarias para la inferencia. No se detalla en la información disponible ni el número de capas, ni las dimensiones ocultas, ni la ventana de contexto efectiva.

El entrenamiento no es un preentrenamiento ni un ajuste supervisado convencional: se describe como una "soup" (mezcla de pesos) seguida de destilación. Primero se promedian los pesos de zils-lite-l1125a (UID 155) y zils-lite-l1123q (UID 156); después se destila el modelo resultante a partir de las probabilidades de opción que emite el profesor zils-z3-z1123a, usando la herramienta de destilación del propio ecosistema Zils. No se especifican el volumen de tokens de destilación, la composición del dataset, ni si hubo RLHF o DPO. La innovación técnica destacable es precisamente ese pipeline de soup más destilación sobre probabilidades de opción, orientado a calibrar una cabeza de decisión más que a mejorar la generación.

## Capacidades

- Puntuación y clasificación de opciones: el modelo está diseñado para producir probabilidades sobre un conjunto cerrado de opciones, típico de tareas de decisión en la subnet Zils.
- Destilación de comportamiento: replica la distribución de probabilidad de un profesor (zils-z3-z1123a), no necesariamente su texto.
- Herencia del base Qwen3.5-0.8B: conserva la tokenización y, potencialmente, parte de las capacidades lingüísticas del modelo original, aunque no se documenta su preservación tras la soup y la destilación.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el diseño apunta a decisiones de un solo paso.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Selección de opciones en la subnet Zils: el modelo se integra como "body" que puntúa las alternativas propuestas por otros componentes y devuelve la probabilidad de cada una; es su propósito declarado y el único escenario para el que hay evidencia de diseño.
- Enrutamiento de consultas dentro de un pipeline: usar sus probabilidades de opción para decidir a qué submodelo o herramienta derivar una petición, siempre que las opciones estén predefinidas y sean pocas.
- Filtrado y ranking de candidatos: ordenar un conjunto cerrado de respuestas o ítems según la probabilidad asignada, útil en sistemas de recomendación acotados.
- Evaluación comparativa de profesores: al estar destilado de zils-z3-z1123a, sirve para estudiar hasta qué punto un alumno de 0,85B reproduce las decisiones de un profesor mayor en tareas concretas.
- Investigación sobre model soup y destilación: caso de estudio reproducible de mezcla de pesos y destilación de distribuciones en modelos pequeños, con licencia permisiva.
- Despliegue en entornos con recursos limitados: al caber en GPU de consumo y en CPU con cuantización, puede ejecutarse en el borde para decisiones de baja latencia dentro de una aplicación Zils.
- Prototipado de cabezas de decisión: base para experimentos de ajuste fino sobre tareas de clasificación con pocas clases, aprovechando el tamaño reducido del repo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 1,7 GB de pesos más overhead de activaciones y caché KV; en la práctica, entre 2 y 3 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,9-1,2 GB; en 4 bits, alrededor de 0,5-0,8 GB (estimaciones por tamaño, no verificadas).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas recientes con 4 GB o más; también en CPU con llama.cpp u Ollama tras conversión a GGUF.
- Opciones de despliegue: transformers con trust_remote_code habilitado (necesario por custom_code), vLLM y TGI si soportan la arquitectura Qwen3.5, llama.cpp/Ollama tras conversión a GGUF. Revisar el código personalizado antes de habilitar trust_remote_code en producción.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Zils d3-lite body dzlite | 852.985.920 | no disponible | Apache 2.0 | Decisión por probabilidades de opción, destilado |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | según modelo base | Generación de texto generalista |
| zils-z3-z1123a (profesor) | no disponible | no disponible | no disponible | Profesor de decisiones en Zils |
| zils-lite-l1125a / l1123q (padres) | no disponible | no disponible | no disponible | Bodies previos de la subnet Zils |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: es un modelo de decisión, no un asistente conversacional; usarlo para generación libre producirá resultados pobres o sin sentido.
- Trazabilidad limitada: la model card no documenta datos de entrenamiento, número de tokens de destilación ni evaluación, lo que impide auditar sesgos o calidad.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de calibración deficiente en las probabilidades de opción si el dominio de despliegue difiere del de destilación.
- Código personalizado: requiere trust_remote_code o revisión manual del código; es un vector de riesgo en producción.
- Idiomas y contexto: no declarados, por lo que no debe asumirse soporte multilingüe ni una ventana concreta.
- Licencia: Apache 2.0 permite uso comercial, pero la model card remite a LICENSE y NOTICE, que conviene leer por posibles atribuciones adicionales a los autores de los pesos de partida.
- Sin afiliación: el autor declara no tener relación con los autores de los modelos base ni de los padres, lo que limita el soporte oficial.
- Madurez: 21 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joeyAIDev/zils-lite-body-dzlite
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Padre 1: https://huggingface.co/joamCriff123/zils-lite-l1125a
- Padre 2: https://huggingface.co/joamCriff123/zils-lite-l1123q
- Profesor: https://huggingface.co/joamCriff123/zils-z3-z1123a
