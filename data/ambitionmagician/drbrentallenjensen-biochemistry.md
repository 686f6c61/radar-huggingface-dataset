# ambitionmagician/drbrentallenjensen-biochemistry

## Resumen

`ambitionmagician/drbrentallenjensen-biochemistry` es un modelo de lenguaje especializado en bioquímica, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se trata de un ajuste fino (finetune) del modelo base HuggingFaceTB/SmolLM3-3B, con un adaptador de especialidad fusionado y cuantizado a GGUF Q4_K_M. El objetivo declarado es ofrecer un asistente de estudio offline sobre moléculas de la vida y metabolismo, ejecutable en hardware convencional sin necesidad de nube ni cuenta de usuario.

El modelo se distribuye como demo gratuita de un kit comercial mayor ("Pro kit") que, según el autor, combina un especialista de mayor tamaño con una biblioteca de referencia consultable y ejemplos resueltos. La relevancia de esta ficha radica en que documenta un caso de especialización vertical sobre un modelo pequeño (3B parámetros), un patrón cada vez más común para despliegues locales en dominios concretos.

La información disponible es limitada: la model card no detalla la composición del dataset de entrenamiento, la longitud de contexto efectiva tras el ajuste ni resultados de benchmarks estándar. El único dato cuantitativo de rendimiento es una métrica propia del autor (delta de +0,7282 en F1 de conjuntos de tokens sobre un examen de bioquímica interno).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B; detalles específicos de la arquitectura base no disponibles en la información proporcionada) |
| Parametros totales | 3B (heredados del modelo base SmolLM3-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización distribuida según la model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B, un transformer de 3.000 millones de parámetros, sobre el que se ha fusionado un adaptador de especialidad en bioquímica. La model card indica que el resultado se cuantizó a GGUF Q4_K_M, con un tamaño de archivo de aproximadamente 1,9 GB.

No se especifican en la información disponible el número de tokens de entrenamiento del ajuste, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. El autor menciona un "examen sellado" (sealed exam receipt) con una mejora de +0,7282 en F1 medio de conjuntos de tokens respecto al modelo base, evaluado sobre un examen de bioquímica propio con ejercicios plantilla en distribución. El propio autor advierte que esta puntuación de ejercicio no constituye una garantía de rendimiento en campo.

## Capacidades

- Generación de texto en inglés con enfoque en bioquímica: vías metabólicas, enzimas, moléculas de la vida.
- Explicación de conceptos a distintos niveles de profundidad (explicación simple, comparación de opciones).
- Resolución de ejemplos trabajados paso a paso.
- Generación de preguntas de examen y cuestionarios de repaso.
- Ayuda para redactar preguntas dirigidas a un experto humano.
- Ejecución completamente offline en hardware convencional.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Estudio de vías metabólicas: el modelo permite recorrer paso a paso una ruta metabólica y explicar el papel de cada enzima intermedia, gracias a su ajuste específico sobre el dominio bioquímico.
- Repaso para exámenes de ciencias de la salud: genera cuestionarios y preguntas de práctica sobre contenidos de bioquímica, adecuado para sesiones de estudio autónomo sin conexión.
- Consulta en entornos sin internet: al ejecutarse offline vía Ollama o llama.cpp, es utilizable en campo, en vuelo o en zonas sin cobertura, escenario para el que el autor lo diseñó explícitamente.
- Explicación de conceptos a nivel introductorio: pide explicaciones simples de enzimas o metabolitos, útil como material de apoyo para estudiantes de primeros cursos.
- Comparación de opciones bioquímicas: el modelo puede contrastar dos vías, dos enzimas o dos enfoques metabólicos, según las capacidades declaradas en la model card.
- Preparación de preguntas para un experto: ayuda a formular preguntas bien estructuradas antes de consultar a un profesional licenciado, reduciendo el número de rondas de consulta.
- Borrador de material docente: generación de ejemplos trabajados y preguntas de práctica para cursos de bioquímica, siempre con verificación posterior por parte del docente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento es la métrica propia del autor:

| Metrica | Valor | Notas |
|---|---|---|
| Delta F1 medio de conjuntos de tokens vs. modelo base | +0,7282 | Sobre examen de bioquímica interno del autor; ejercicios con plantilla en distribución; no es garantía de rendimiento en campo |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB de archivo GGUF Q4_K_M; el consumo en memoria suele situarse en torno a 2-3 GB incluyendo overhead de contexto, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM debería poder ejecutarlo en cuantización Q4_K_M.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060 y superiores), aunque no hay confirmación oficial.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-biochemistry`) y cualquier runner compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo orientativo, el modelo se sitúa en la categoría de especialistas de dominio de ~3B parámetros cuantizados a GGUF para ejecución local, una categoría en la que existen otros finetunes de modelos base pequeños, pero no se han encontrado datos verificables en la búsqueda para establecer comparación.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo demo pequeño que "puede ser fluido y estar equivocado"; recomienda verificar todo dato crítico contra fuentes primarias.
- No es sustituto del juicio de un profesional licenciado, de normativa vigente ni de procedimientos de sitio.
- Riesgo de alucinación relevante en un dominio científico donde los errores factuales pueden tener consecuencias.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Longitud de contexto no especificada; no se garantiza el manejo de documentos largos.
- La métrica de rendimiento procede de un examen interno con ejercicios en distribución, no de benchmarks independientes; su validez externa es limitada.
- El modelo se distribuye únicamente en GGUF Q4_K_M; no se ofrecen pesos en safetensors ni otras cuantizaciones.
- Licencia Apache-2.0: permite uso comercial, pero el autor comercializa un "Pro kit" separado cuyas condiciones no se detallan.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso o validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-biochemistry
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-biochemistry
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
