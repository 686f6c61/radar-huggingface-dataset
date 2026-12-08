# glouriousgautam/LilM1-230M

## Resumen

LiLM1-230M es un modelo de lenguaje compacto de 233.897.728 parámetros desarrollado por Akshay Gautam (glouriousgautam), diseñado específicamente para el uso controlado de herramientas (tool use). A diferencia de los modelos generalistas de su tamaño, su objetivo principal no es la generación de texto libre ni el razonamiento complejo, sino ejecutar de forma fiable un ciclo acotado de llamada a herramienta: emitir una llamada, solicitar datos faltantes, respetar una acción denegada y consumir el resultado devuelto por la herramienta. Emplea una arquitectura transformer de código personalizado (requiere `trust_remote_code=True` para cargarse) con una ventana de contexto de 4.096 tokens y el tokenizador de SmolLM2 135M.

El modelo parte de un preentrenamiento de 40.000 millones de exposiciones de tokens y se afina con una mezcla de post-entrenamiento de 4 partes de datos generales por 8 partes de datos de herramientas, proporción que el autor identifica como la mejor para este modelo concreto. Su relevancia actual reside en la categoría de modelos sub-230M orientados a function calling: el autor reporta 92,5 % de precisión exacta en llamada única y 96,25 % en el uso de resultados de herramienta en su suite controlada de 472 pruebas deterministas, además de 93,75 % en 1.024 elecciones de llamada a herramienta con 100 % en enlace de argumentos, formato JSON y encadenamiento de resultados.

La ficha se basa únicamente en la model card y en los metadatos de Hugging Face; no se dispone de paper, blog técnico ni resultados oficiales de leaderboards. El modelo se distribuye bajo licencia Apache 2.0 y solo declara soporte de inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de código personalizado (custom_code; requiere `trust_remote_code=True`) |
| Parámetros totales | 233.897.728 |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | no disponible (la model card solo muestra carga en bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tokenizador | SmolLM2 135M tokenizer |
| Preentrenamiento | 40B exposiciones de tokens |
| Mezcla de post-entrenamiento | 4 partes general / 8 partes herramienta |
| Tamaño del repo | 0,5 GB |
| SHA-256 del checkpoint fuente | `fe6f8dc5e340eead39e1825abc32474cc48636895e253df93635d74791f4dc0e` |
| SHA-256 de safetensors | `ff0421a9ce25cafecd62861468b6a48a5f584e975e085f62d342a8cc7ac747f7` |

## Arquitectura y entrenamiento

La model card describe una arquitectura propietaria ("The architecture is custom"), por lo que no se detallan número de capas, dimensiones ocultas, tipo de atención ni mecanismos de normalización. Lo que sí se especifica es que el modelo reutiliza el tokenizador de SmolLM2 135M, que el preentrenamiento alcanzó 40.000 millones de exposiciones de tokens y que el post-entrenamiento combinó datos generales y datos de herramientas en proporción 4:8, ajuste que el autor declara óptimo tras experimentar con varias mezclas. No se mencionan detalles sobre RLHF, DPO, decodificación especulativa, atención lineal ni otras innovaciones de inferencia.

La evaluación del autor se apoya en tres artefactos metodológicos: una suite de 472 pruebas deterministas de generación que cubren siete comportamientos de uso de herramienta (incluidas ocho pruebas de acción denegada); una prueba de 1.024 elecciones de llamada donde cada caso ofrece cuatro continuaciones candidatas y el modelo elige por verosimilitud por byte; y una comparación con prompt compartido sobre 3.491 casos de Python y de un solo turno de BFCL V4, con precisión macro y llamadas decodificables válidas. El autor advierte explícitamente que estos resultados no son puntuaciones oficiales del leaderboard BFCL.

## Capacidades

- Llamada a herramienta controlada: emite llamadas de función con formato JSON y enlace de argumentos (100 % en la prueba de habilidades del autor).
- Solicitud de datos faltantes: reconoce cuándo falta información y la pide en lugar de inventarla.
- Respeto de acciones denegadas: no ejecuta ni simula acciones que el controlador ha rechazado (ocho pruebas específicas en la suite).
- Uso de resultados de herramienta: consume la salida devuelta y la encadena en pasos posteriores (96,25 % de precisión reportada).
- Encadenamiento de resultados: 100 % en la prueba de result chaining del autor.
- Generación de texto y conversación: pipeline `text-generation`, etiquetas `conversational` y `feature-extraction`.
- Razonamiento y matemáticas: capacidad muy limitada, con GSM8K de 1,8 y BBH de 21,9 (ver benchmarks).
- Capacidades multilingües: solo inglés declarado.
- Tool calling / function calling: sí, es la capacidad central del modelo.
- Agentes y razonamiento multi-paso: solo dentro del ciclo acotado de herramienta; no se reportan capacidades agénticas autónomas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Enrutador de llamadas a herramienta en asistentes: el modelo recibe la consulta del usuario y el esquema de herramientas disponibles y emite la llamada JSON correspondiente; es adecuado porque su entrenamiento se centra en seleccionar la continuación correcta entre candidatos de llamada.
- Extracción de parámetros para APIs internas: dado un esquema tipado, rellena los argumentos de la llamada con validación posterior del controlador, aprovechando el 100 % reportado en argument binding dentro de la suite del autor.
- Despacho de acciones con permisos: en flujos donde ciertas operaciones están vetadas, el modelo está entrenado para respetar la denegación y no continuar la acción, lo que encaja en sistemas con control de acceso por herramienta.
- Encadenamiento de resultados en pipelines de datos: tras ejecutar una consulta, el modelo incorpora el resultado y formula la siguiente llamada o la respuesta final; útil en automatizaciones de varios pasos acotados.
- Clasificación de intención con salida estructurada: el modelo puede elegir entre un conjunto de herramientas o respuestas predefinidas, lo que permite usarlo como clasificador de intención con formato JSON en asistentes de bajo coste.
- Prototipado y pruebas de integración de function calling: por su tamaño (0,5 GB de repo) y licencia Apache 2.0, sirve para validar esquemas y controladores en entornos de desarrollo antes de migrar a modelos mayores.
- Aplicaciones en el borde o con recursos limitados: al ser un modelo de 230M, puede desplegarse en CPU o en GPU de gama baja para tareas de enrutamiento de herramientas donde no se necesita generación libre extensa.

## Benchmarks y rendimiento

Resultados reportados por el autor. IFEval, GSM8K y TruthfulQA usan las suites completas; BBH y MMLU-Pro usan muestras fijas del 50 %.

| Suite | LiLM1-230M | SmolLM2 135M Instruct | LFM2.5 230M | SmolLM2 360M Instruct |
|---|---:|---:|---:|---:|
| IFEval | 15,5 | 21,8 | 65,8 | 32,2 |
| GSM8K | 1,8 | 1,4 | 29,0 | 9,3 |
| TruthfulQA MC2 | 41,3 | 40,9 | 41,4 | 40,4 |
| BBH | 21,9 | 22,2 | 21,8 | 27,0 |
| MMLU-Pro | 8,4 | 6,3 | 7,1 | 8,8 |

Resultados de uso de herramienta reportados por el autor:

| Prueba | Resultado |
|---|---|
| Precisión exacta en llamada única (suite de 472 pruebas) | 92,5 % |
| Precisión en uso de resultados de herramienta | 96,25 % |
| Elección de llamada a herramienta (1.024 elecciones) | 93,75 % |
| Enlace de argumentos | 100 % |
| Formato JSON | 100 % |
| Encadenamiento de resultados | 100 % |
| BFCL V4 macro accuracy con prompt compartido | Lidera la clase de 230M y menores según el autor (valor numérico no disponible) |

No se han publicado resultados de benchmarks oficiales en la información disponible; las cifras anteriores son evaluaciones locales del autor y no puntuaciones de leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,47 GB solo para pesos (233,9M × 2 bytes), más overhead de activaciones y caché KV para 4.096 tokens; en la práctica, menos de 2 GB en la mayoría de configuraciones.
- Cuantizaciones: no se documentan formatos GGUF ni cuantizaciones oficiales; la model card solo muestra carga en bfloat16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema. También es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU de consumo modernas e incluso en hardware integrado.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada. Al ser arquitectura personalizada, no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI; no disponible confirmación de soporte en estos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | IFEval | GSM8K | MMLU-Pro |
|---|---:|---:|---|---|---:|---:|---:|
| LiLM1-230M | 233,9M | 4.096 | Apache-2.0 | Tool use / function calling | 15,5 | 1,8 | 8,4 |
| SmolLM2 135M Instruct | 135M | no disponible en la información | no disponible en la información | Instrucción general | 21,8 | 1,4 | 6,3 |
| LFM2.5 230M | 230M | no disponible en la información | no disponible en la información | Instrucción general | 65,8 | 29,0 | 7,1 |
| SmolLM2 360M Instruct | 360M | no disponible en la información | no disponible en la información | Instrucción general | 32,2 | 9,3 | 8,8 |

LiLM1-230M se posiciona como un especialista en tool use dentro de la clase sub-230M: supera a los modelos comparados en las pruebas de llamada a herramienta del autor (BFCL V4 con prompt compartido y llamadas decodificables válidas), pero queda por debajo en capacidades generales, especialmente en IFEval y GSM8K, donde LFM2.5 230M es muy superior. La comparación de tool use no incluye cifras numéricas de los rivales en la información disponible.

## Limitaciones y advertencias

- Capacidad general muy baja: GSM8K de 1,8 e IFEval de 15,5 indican un rendimiento pobre en matemáticas e instrucciones generales; no es adecuado como modelo de propósito general.
- Riesgo de alucinación en llamadas: aunque el autor reporta alta precisión en su suite, cualquier llamada debe validarse contra el esquema por un controlador externo.
- Uso no supervisado desaconsejado: la model card exige un controlador de runtime que valide esquema, campos obligatorios, permisos, ejecución y resultado, y prohíbe expresamente el uso para acciones consecuentes sin supervisión.
- Límite de contexto estricto: no debe usarse con más de 4.096 tokens; superar esa ventana no está soportado.
- Solo inglés: no se declaran capacidades multilingües.
- Arquitectura personalizada: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio y reduce la portabilidad a motores de inferencia estándar.
- Benchmarks no oficiales: las cifras de tool use provienen de evaluaciones locales del autor con prompt compartido y no de leaderboards oficiales; la comparación con modelos base (no instruct) en algunas pruebas puede no ser directamente equivalente.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción.
- Sesgos: no se documentan sesgos conocidos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glouriousgautam/LilM1-230M
- Paper: no disponible
- Blog técnico: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
- Leaderboard BFCL: no disponible (las puntuaciones del autor no son oficiales)
