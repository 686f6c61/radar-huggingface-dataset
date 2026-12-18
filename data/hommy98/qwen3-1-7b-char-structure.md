# hommy98/qwen3-1.7b-char-structure

## Resumen

`hommy98/qwen3-1.7b-char-structure` es un ajuste fino de Qwen3-1.7B-Base, publicado por el usuario hommy98, especializado en consultas sobre la estructura gráfica de caracteres chinos (descomposición en componentes, IDS y composición). El modelo no responde de memoria: emite llamadas a herramientas en un formato protocolizado, recibe el resultado del entorno y, tras un máximo de cuatro rondas, cierra con una respuesta etiquetada como answer.

Lo relevante es su enfoque metodológico: se entrenó con 5.315 trayectorias generadas íntegramente por programa, sin modelo maestro ni anotación humana, y el autor documenta tanto los aciertos como los fallos sistemáticos. Sobre 220 preguntas con respuesta determinista, el modelo acierta entre 151 y 156; modelos mucho mayores sin ajuste y con las mismas herramientas alcanzan entre 179 y 214. El caso ilustra bien que un modelo pequeño puede aprender un protocolo de uso de herramientas, pero no generalizar a tipos de pregunta no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo usa bfloat16) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B-Base`, un transformer decoder-only denso de 1,7B parámetros. El ajuste es de parámetros completos (no LoRA), con AdamW, tasa de aprendizaje 5e-5, 4 épocas, tamaño de lote efectivo 8 y semilla 0. El coste declarado es de unos 33 minutos en una única GPU A100.

El conjunto de entrenamiento consta de 5.315 trayectorias generadas por programa según reglas, sin intervención de un modelo profesor ni de anotadores humanos. La composición es: 2.600 de consulta, descomposición y composición; 1.619 con premisa incorrecta; 400 de aclaración ante ambigüedad; y 696 de fallo de herramienta. Se enseñan cinco comportamientos: consulta normal, fallo de herramienta (el modelo debe declarar que no puede responder en lugar de inventar), premisa falsa (debe refutarla con la descomposición real), pregunta ambigua (debe preguntar antes de responder) y herramienta que devuelve un dato erróneo (el modelo debe seguir a la herramienta). El protocolo de interacción usa etiquetas `tool_call` para las llamadas y una etiqueta `answer` para la respuesta final, con un máximo de cuatro rondas.

## Capacidades

- Generación de texto en chino orientada a consultas sobre estructura de caracteres.
- Llamada a herramientas en formato JSON dentro de etiquetas `tool_call`, con cinco herramientas previstas: `query_ids`, `decompose`, `contains`, `compose` y `validate_ids`.
- Razonamiento multi-paso limitado a un máximo de cuatro rondas de llamada y respuesta.
- Gestión de errores de herramienta: ante un fallo (por ejemplo, un 503), el modelo declara que no puede consultar en lugar de inventar.
- Refutación de premisas incorrectas usando la descomposición real del carácter.
- Aclaración ante preguntas ambiguas, aunque de forma poco fiable (ver limitaciones).
- No cubre pronunciación, significado ni correspondencia con caracteres tradicionales.

## Casos de uso

- Asistentes educativos de escritura china: el modelo descompone caracteres en componentes (por ejemplo, qué componente ocupa la segunda posición) usando `query_ids` y `decompose`, útil en aplicaciones de aprendizaje de hanzi donde se necesita justificar la respuesta con la estructura real.
- Validación de datos IDS en pipelines de diccionarios: el modelo puede comprobar cadenas de descomposición con `validate_ids` y detectar inconsistencias antes de publicar entradas de un diccionario.
- Búsqueda inversa de componentes: dada una pareja de partes, `compose` permite localizar el carácter resultante, aplicable a herramientas de búsqueda por radicales.
- Sistemas de preguntas y respuestas con trazabilidad: al forzar llamadas a herramienta en lugar de responder de memoria, el modelo deja un registro auditable de cada consulta, útil en entornos donde las respuestas deben ser verificables.
- Filtrado de preguntas mal planteadas: el modelo se entrenó para detectar premisas falsas (por ejemplo, afirmar que un carácter está compuesto por componentes que no le corresponden), lo que sirve como capa de saneamiento en formularios o chatbots.
- Demostración de agentes con herramientas en modelos pequeños: sirve como referencia para investigar protocolos de tool calling, gestión de fallos de herramienta y coste de ajuste (33 minutos en A100) en un modelo de 1,7B.
- Prototipado de asistentes de bajo coste en chino: al ser un modelo de 1,7B con licencia Apache 2.0, puede desplegarse en hardware modesto para tareas acotadas de estructura de caracteres.

## Benchmarks y rendimiento

Evaluación sobre 220 preguntas con respuesta determinista, repartidas en 11 tipos de 20 preguntas cada uno, con caracteres no vistos en entrenamiento. La corrección se realiza por programa según el contenido.

| Metodo | Aciertos (de 220) |
|---|---|
| Modelos grandes sin herramientas (6 modelos) | 85–108 |
| Este modelo (1,7B ajustado, 3 entrenamientos) | 151 / 154 / 156 |
| Qwen3 conversacional sin ajustar, con herramientas (1,7B a 32B) | 134 a 196 |
| Modelos grandes con herramientas (GLM-5.4, Kimi K3.1 Pro) | 212 / 214 |

Desglose por tipo de pregunta del modelo ajustado (3 entrenamientos):

| Tipo de pregunta | Presente en entrenamiento | Aciertos (de 20) |
|---|---|---|
| Consultar estructura, preguntar componente, quitar componente | Si | 20 / 20 / 20 |
| Premisa incorrecta | Si | 20 / 19 / 20 |
| Componer un carácter | Si | 18 / 19 / 18 |
| Composición en dos pasos | Solo composición en un paso | 4 / 2 / 3 |
| Misma estructura o no | No | 10 / 13 / 12 |
| Búsqueda inversa desde cadena de estructura | No | 0 / 2 / 2 |

## Requisitos de hardware

- VRAM estimada: alrededor de 3,5 GB en bfloat16 para los pesos (tamaño del repositorio: 3,5 GB); en cuantizaciones de 8 o 4 bits el requisito bajaría, aunque no se publican cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; el autor entrenó en una A100, pero la inferencia cabe en GPU de consumo.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4070 o superiores con 8 GB o más; con cuantización podría ejecutarse en equipos con menos memoria.
- Opciones de despliegue: transformers (ejemplo oficial con `sdpa` y `device_map="cuda"`), text-generation-inference y endpoints compatibles, según las etiquetas del repositorio. No se mencionan GGUF ni Ollama en la información disponible.
- Latencia y throughput: no disponible; el autor indica que no ha comparado coste ni velocidad de respuesta con modelos mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea (220 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hommy98/qwen3-1.7b-char-structure | 1,7B | No disponible | 151–156 | Apache 2.0 | Hugging Face |
| Qwen3 conversacional sin ajustar (1,7B a 32B) con herramientas | 1,7B–32B | No disponible | 134–196 | No disponible en la informacion | Hugging Face |
| Modelos grandes con herramientas (GLM-5.4, Kimi K3.1 Pro) | No disponible | No disponible | 212–214 | No disponible en la informacion | No disponible en la informacion |
| Modelos grandes sin herramientas (6 modelos) | No disponible | No disponible | 85–108 | No disponible en la informacion | No disponible en la informacion |

## Limitaciones y advertencias

- Solo resuelve tipos de pregunta presentes en los datos de entrenamiento; ante tipos nuevos falla de forma sistemática (por ejemplo, 0–2 aciertos de 20 en búsqueda inversa desde cadena de estructura).
- La aclaración ante ambigüedad es un disparador por palabras clave, no un juicio estructural: en preguntas que sí se pueden responder directamente (por ejemplo, quitar la mitad superior de un carácter de estructura arriba-abajo) el modelo pregunta de más en un 67% de los casos. Si el dominio usa habitualmente ese tipo de pregunta, el exceso de aclaraciones es un problema real.
- Solo cubre estructura gráfica: no trata pronunciación, significado ni correspondencia con caracteres tradicionales.
- Caracteres raros o de compatibilidad que el tokenizador fragmenta en bytes pueden producir salidas degradadas.
- Riesgo de alucinación mitigado solo en los patrones entrenados (fallo de herramienta y premisa falsa); fuera de ellos no hay garantía.
- La variabilidad entre los tres entrenamientos es de hasta 5 preguntas sobre 220.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribución correspondiente.
- No se han publicado datos de latencia, throughput ni comparación de coste frente a modelos mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hommy98/qwen3-1.7b-char-structure
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/hommy98/char-structure-demo
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Paper (referenciado en la model card como `paper/拆字游戏.md`, sin URL directa en la información disponible)
