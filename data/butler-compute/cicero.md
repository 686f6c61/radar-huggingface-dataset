# butler-compute/Cicero

## Resumen

Cicero es un modelo de decisión desarrollado por Butler Compute, un fine-tune del modelo de mezcla de expertos Qwen3.5-35B-A3B (35.107 millones de parámetros totales, 3B activos). A diferencia de un modelo generativo convencional, Cicero no produce texto: recibe un estado (texto, una conversación o hasta 4 imágenes) junto con hasta 64 preguntas tipadas y devuelve, en un único forward pass, una probabilidad calibrada para cada opción de cada pregunta.

El modelo resuelve el problema de convertir un LLM generativo en un clasificador y evaluador probabilístico fiable, sin necesidad de generar respuestas ni de parsear texto de salida. Soporta tres tipos de pregunta: sí/no, elección entre hasta 255 opciones y puntuación en escala. Esto lo hace adecuado para enrutamiento de intenciones, evaluación de herramientas, moderación o sistemas de decisión automatizados donde se necesita una distribución de probabilidad, no una frase.

Es relevante porque combina una ventana de contexto de 131.072 tokens con capacidad multimodal de entrada (hasta 4 imágenes) y una latencia mediana declarada de 41 ms, con 71,33 puntos en el índice público JDI (Jev Decision Index). Se publica bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre Qwen3.5-35B-A3B, con torre de visión del modelo base |
| Parámetros totales | 35.107.181.936 |
| Parámetros activos | 3B |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cicero es un post-entrenamiento (fine-tune) de Qwen3.5-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. Conserva la torre de visión del modelo base, lo que le permite aceptar hasta 4 imágenes como parte del estado de entrada. El mecanismo de decisión no genera tokens: cada pregunta se serializa como texto plano (contexto, pregunta y opciones etiquetadas A, B, C), el modelo procesa el prompt en un solo forward pass y la respuesta se extrae de las puntuaciones asignadas a las letras de las opciones al final del prompt, que se convierten en probabilidades y se calibran por tipo de pregunta.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal es el propio paradigma de decisión en un único paso: sustituye la generación autoregresiva por una lectura de logits sobre etiquetas de opción, con calibración específica para preguntas de sí/no, elección y puntuación. Esto reduce la latencia y elimina la necesidad de parsear texto generado.

## Capacidades

- Clasificación y decisión probabilística: devuelve una probabilidad calibrada por opción, no texto generado.
- Preguntas de sí/no (`noul`): probabilidad de sí y de no.
- Preguntas de elección (`choice`): probabilidad por opción, hasta 255 opciones.
- Preguntas de puntuación (`score`): probabilidad por cada valor de una escala (por ejemplo, 1-5).
- Hasta 64 preguntas tipadas por petición en un único forward pass.
- Entrada multimodal: texto, conversación y hasta 4 imágenes.
- Contexto largo de hasta 131.072 tokens.
- Capacidad de evaluación de invocación de herramientas (demostrada en el ejemplo de BFCL).
- Clasificación de intenciones (demostrada en el ejemplo de BANKING77).

## Casos de uso

- Enrutamiento de intenciones en atención al cliente: dado un mensaje de usuario, Cicero devuelve la probabilidad de cada intención (por ejemplo, 77 clases de BANKING77) en un solo paso, lo que permite dirigir la conversación al flujo adecuado con una distribución de confianza utilizable para umbrales.
- Selección de herramientas en agentes: ante una consulta y un catálogo de funciones, el modelo asigna probabilidad a cada herramienta candidata y decide si se debe invocar alguna, integrándose en un orquestador de agentes con lógica de umbral.
- Moderación y clasificación de contenido: las preguntas de sí/no y de puntuación permiten evaluar si un texto o imagen cumple una política y con qué grado de confianza, con contexto largo para revisar hilos completos.
- Evaluación automática de calidad: usar preguntas de puntuación (por ejemplo, 1-5) para calificar respuestas generadas por otro modelo, con probabilidades calibradas que permiten agregar y comparar resultados.
- Análisis de documentos e imágenes combinados: con hasta 4 imágenes y 131.072 tokens de contexto, se puede clasificar o decidir sobre capturas, formularios o material visual junto a texto extenso.
- Sistemas de decisión de bajo coste y baja latencia: la latencia mediana declarada de 41 ms y los 3B parámetros activos lo hacen apto para decisiones en línea dentro de pipelines de producción.
- Encuestas y anotación asistida: convertir respuestas abiertas en distribuciones de probabilidad sobre opciones predefinidas, útil para codificar datos de investigación de forma reproducible.

## Benchmarks y rendimiento

Resultados del índice público JDI 0.4.1 (habilidad corregida por azar; 0 = azar, 100 = perfecto), según la model card:

| Área | Cicero | mammoth-1 | elephant-1 | Decider v1.2 | Drex Max |
|---|---:|---:|---:|---:|---:|
| Herramientas y automatización | 87,0 | **88,6** | 88,0 | 85,4 | 81,9 |
| Recuperación y clasificación | 76,1 | **77,4** | 76,2 | 68,1 | 68,8 |
| Comprensión del lenguaje | 74,6 | **76,1** | 73,8 | 71,9 | 72,2 |
| Artes y gusto humano | **64,4** | 64,1 | 61,6 | 56,2 | 53,4 |
| Conocimiento y razonamiento | 56,1 | **68,0** | 60,6 | 55,3 | 57,1 |
| **JDI público** | 71,33 | **75,34** | 72,24 | 67,74 | 67,52 |

Latencia mediana declarada: 41 ms. Los resultados proceden de la ejecución propia del autor con el kit oficial del suite público. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 35.107 millones de parámetros totales y pesos safetensors (repositorio de 70,2 GB), la inferencia en precisión completa requiere más de 70 GB de VRAM; con cuantización a 8 bits o 4 bits el requisito se reduce, pero no se han publicado cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, un modelo de este calibre requiere GPUs de centro de datos como A100 (80 GB), H100 u H200; no se confirma compatibilidad con GPUs de consumo.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del repositorio (70,2 GB) hace improbable su ejecución en GPUs de consumo sin cuantización agresiva.
- Opciones de despliegue: no disponible. La model card indica `inference: false`, por lo que no se documenta un pipeline estándar de Transformers; vLLM, llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: latencia mediana declarada de 41 ms por petición; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | JDI público | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cicero | 35B totales / 3B activos | 131.072 | 71,33 | Apache 2.0 | Hugging Face |
| mammoth-1 | no disponible | no disponible | 75,34 | no disponible | no disponible |
| elephant-1 | no disponible | no disponible | 72,24 | no disponible | no disponible |
| Decider v1.2 | no disponible | no disponible | 67,74 | no disponible | no disponible |
| Drex Max | no disponible | no disponible | 67,52 | no disponible | no disponible |

Los modelos de comparación aparecen en la tabla de la model card (JDI), pero no se dispone de sus parámetros, contexto ni licencia en la información proporcionada. Cicero destaca en Artes y gusto humano y supera a Decider v1.2 en todas las áreas; queda por detrás de mammoth-1 y elephant-1 en el índice global.

## Limitaciones y advertencias

- Solo admite inglés como idioma soportado, lo que limita su uso en entornos multilingües.
- No genera texto: no sirve para tareas generativas, de resumen o de conversación abierta.
- La calibración de probabilidades depende del tipo de pregunta y del prompt; los umbrales deben validarse en el dominio de producción.
- Riesgo de alucinación reducido por el formato de decisión, pero las probabilidades pueden ser excesivamente confiadas en dominios fuera de distribución.
- Sesgos conocidos: no documentados en la información disponible.
- La model card marca `inference: false`; no se documenta un pipeline estándar de inferencia, lo que puede complicar el despliegue.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.5-35B-A3B.
- Los resultados de benchmarks proceden de la ejecución del propio autor; no hay validación independiente publicada.
- El contexto máximo de 131.072 tokens y el límite de 4 imágenes y 64 preguntas por petición son restricciones duras a tener en cuenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/butler-compute/Cicero
- Sitio web: https://butlercompute.com
- Página de investigación: https://butlercompute.com/research/cicero
- Contacto: https://butlercompute.com/contact
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
