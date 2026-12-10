# ata-systems/trashpanda-110m-apache

## Resumen

trashpanda-110m-apache es un modelo de lenguaje base de 109,5 millones de parámetros entrenado desde cero por ata-systems con su propia herramienta de entrenamiento, trashpanda. Se trata de un modelo de dominio estrecho: ha sido entrenado exclusivamente con código fuente de proyectos de la Apache Software Foundation, mayoritariamente Java, con el objetivo de completar código y puntuar fragmentos, no de mantener conversaciones.

El modelo se presenta como un ejercicio de trazabilidad total: 300 repositorios muestreados de la organización GitHub de Apache (270 para entrenamiento, una décima parte retenida por repositorio para evaluación), unos 201 millones de tokens de entrenamiento y aproximadamente 15 horas de cómputo en una única estación de trabajo con GPUs Titan X (Pascal). La licencia Apache 2.0 y el origen íntegro del corpus en proyectos ASF hacen que sea un caso poco habitual de modelo pequeño con procedencia de datos completamente auditable.

Es relevante para quienes necesitan un modelo de autocompletado de código ligero, desplegable en hardware modesto y con garantías de licencia, así como para investigadores que estudian el rendimiento de modelos minúsculos en dominios acotados. No es un modelo de instrucciones ni de chat: continúa texto y, según advierte el autor, inventa hechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tag `llama` de la model card) |
| Parametros totales | 109.529.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible declarado; entrenado principalmente con código Java y comentarios en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como `llama`, lo que apunta a una arquitectura transformer decoder-only con el esquema habitual de Llama (atención multi-cabeza, normalización RMSNorm, activación SwiGLU), aunque no se detallan el número de capas, dimensiones ocultas ni cabezas de atención. El tamaño del repositorio (0,4 GB) y los 109,5 millones de parámetros son coherentes con un modelo pequeño en precisión de 16 bits o similar.

El entrenamiento se realizó desde cero con la herramienta trashpanda sobre unos 201 millones de tokens extraídos de 270 repositorios de la organización apache en GitHub, todos bajo Apache License 2.0 y con sus ficheros NOTICE enlazados cuando existen. La composición es mayoritariamente Java. No se menciona uso de RLHF, DPO ni ajuste por instrucciones: es un modelo base puro. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Continuación de código: completa ficheros, métodos y cuerpos de método a partir de la firma y el comentario Javadoc.
- Generación de código a partir de contexto: dado el inicio de un fichero o un comentario de documentación, produce la implementación correspondiente.
- Puntuación de código: compara dos versiones de un fragmento y estima cuál es la correcta (útil para ranking o selección de candidatos).
- Detección implícita de errores de un token: en la prueba de pares del autor, distingue entre un fragmento correcto y el mismo con un bug de un solo token en 24 tipos de bug, en Java y Python.
- Dominio Java predominante, con presencia secundaria de Python y otros lenguajes presentes en los repositorios ASF.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma nativa.
- No soporta modo thinking, visión ni audio.
- Capacidad multilingüe limitada: el inglés solo aparece en comentarios de código, por lo que rinde mal en tareas en inglés general.

## Casos de uso

- Autocompletado de código en IDE: el modelo continúa el fichero abierto y sugiere cuerpos de método a partir de la firma y el Javadoc, aprovechando su entrenamiento específico en código Java de estilo Apache.
- Generación de esqueletos de implementación: dado un comentario Javadoc y una firma de método, produce una primera versión del cuerpo que el desarrollador revisa y completa.
- Ranking de candidatos en pipelines de generación: puntúa dos versiones de un fragmento para seleccionar la más plausible, lo que encaja en sistemas de reranking de sugerencias de código.
- Detección de bugs de un token en revisión automatizada: su capacidad de distinguir entre un fragmento correcto y uno con un error mínimo permite usarlo como señal auxiliar en herramientas de análisis estático o de revisión de parches.
- Evaluación de modelos pequeños en investigación: sirve como línea base trazable y de bajo coste para estudiar el efecto del dominio y del tamaño en modelos de 100M de parámetros.
- Despliegue en entornos con hardware limitado: al ser un modelo de 110M y 0,4 GB, puede ejecutarse en CPU o en GPUs de consumo para tareas de completado por lotes sin infraestructura dedicada.
- Filtrado y clasificación de código en repositorios ASF: su conocimiento del estilo y las convenciones de los proyectos Apache permite usarlo para detectar fragmentos anómalos o fuera de convención.

## Benchmarks y rendimiento

| Prueba | Resultado | Referencia |
|---|---|---|
| Bits por byte en repositorios Apache retenidos | 0,735 | 0,858 para el modelo de 40M entrenado igual |
| Prueba de pares de código (elegir entre fragmento correcto y con bug de un token, 24 tipos, Java y Python) | Supera a GPT-2 y Pythia-160M; no supera a SmolLM2-135M | Según el autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (0,4 GB de pesos); en cuantización de 8 bits o 4 bits cabría en menos de 0,5 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el propio autor entrenó en Titan X (Pascal), por lo que GPUs antiguas son suficientes.
- Cabe en GPU de consumo: sí, en cualquier RTX, GTX o incluso en CPU.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles; no se confirma soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| trashpanda-110m-apache | 109,5M | no disponible | Código ASF (Java) | Apache 2.0 | 0,735 bits/byte en repos retenidos; supera a GPT-2 y Pythia-160M en pares de código |
| GPT-2 | 124M-1,5B | 1024 | Texto general | MIT | Inferior en la prueba de pares de código según el autor |
| Pythia-160M | 160M | 2048 | Texto general | Apache 2.0 | Inferior en la prueba de pares de código según el autor |
| SmolLM2-135M | 135M | 8192 | Texto y código general | Apache 2.0 | Superior en la prueba de pares de código según el autor |

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni chat: no responde a preguntas ni peticiones en lenguaje natural; hay que darle el inicio de un fichero o un comentario.
- Alucinación: el autor advierte explícitamente de que inventa hechos.
- Rendimiento pobre en inglés general: solo ha visto inglés dentro de comentarios de código.
- Sesgos: no documentados, pero el corpus se limita a proyectos ASF, lo que puede reflejar convenciones y estilos muy concretos y no representativos de otro código.
- Contexto: no se especifica la longitud de ventana, lo que impide planificar usos con ficheros largos.
- Licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento provienen de proyectos ASF con sus propios NOTICE; conviene revisar la atribución si se redistribuye.
- Trazabilidad: el corpus es auditable, pero el modelo no incluye salvaguardas ni filtros de contenido.
- Producción: al ser un modelo de 110M entrenado con 201M de tokens, su calidad está acotada; no debe usarse como generador principal en entornos críticos sin validación humana.

## Enlaces

- Hugging Face: https://huggingface.co/ata-systems/trashpanda-110m-apache
- Repositorio de la herramienta de entrenamiento: https://github.com/AtA-Systems/trashpanda
- Organización Apache en GitHub: https://github.com/apache
