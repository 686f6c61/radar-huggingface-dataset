# emanueleferraro/orkflow-mini-v1

## Resumen

OrkFlow-mini-v1 es un micro-modelo de PyTorch publicado por el usuario emanueleferraro en Hugging Face, orientado a la orquestación de flujos de trabajo multi-agente. No es un modelo de lenguaje generativo al uso: su función es recibir una tarea y un catálogo de capacidades de modelos y producir un plan jerárquico en JSON que asigna un coordinador, reparte cláusulas de la tarea entre workers, elige verificadores y especifica cómo se fusionan los resultados de equipos paralelos. Emplea una técnica que el autor denomina "Weight-Space Programming", que codifica reglas de enrutamiento directamente en tensores de PyTorch sin entrenamiento supervisado.

El modelo destaca por su tamaño extremo: 9.603 parámetros tras poda estructural (9.811 según los safetensors publicados) y un fichero de pesos de 42.364 bytes. La arquitectura combina dos bloques residuales de cross-attention top-1 para el parseo y la planificación de la tarea, atención de puntero dinámica y un decodificador autorregresivo con gramática restringida. Su relevancia actual reside en la eficiencia: en un benchmark local de 12 escenarios y 300 generaciones en un solo hilo de CPU, todas las salidas pasaron `json.loads()` y la latencia media fue de 4,32 ms por árbol.

El modelo está pensado para inferencia en CPU y para integrarse como componente de enrutamiento dentro de sistemas de agentes más grandes. Su cobertura lingüística está sesgada al italiano, con un conjunto menor de señales en inglés, y las plantillas del flujo de trabajo se generan en italiano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Micro-transformer con dos bloques residuales de cross-attention top-1 (parseo y planificación), atención de puntero dinámica y decodificador autorregresivo con gramática restringida |
| Parametros totales | 9.811 (safetensors publicados); 9.603 tras poda estructural según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors de 42.364 bytes) |
| Idiomas soportados | Tarea en cualquier idioma Unicode; vocabulario de enrutamiento con mayor cobertura en italiano y un conjunto menor de señales en inglés; plantillas de workflow en italiano |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura, implementada como `OrkFlowMiniV1`, es un módulo PyTorch puro con un mixin de modelo de Hugging Face. Consta de dos bloques residuales de cross-attention top-1 para el parseo de la tarea y la planificación, seguidos de atención de puntero dinámica y un decodificador autorregresivo con gramática restringida. La dimensión oculta es de 24 y cada bloque usa 8 cabezas escalares tras la poda; las anchuras de las capas feed-forward ReLU son 16 para el parseo y 15 para la planificación. El decodificador toma tres decisiones globales más cuatro decisiones por worker, y en cada paso la gramática enmascara las familias de tokens inválidas antes de la selección greedy.

El entrenamiento es el aspecto más singular: según el autor, el modelo se construyó con cero datasets, cero bucles de entrenamiento y cero retropropagación. Las reglas de enrutamiento se codifican directamente en tensores mediante "Weight-Space Programming", un método de ingeniería determinista del proyecto. El enrutamiento de modelos usa un codificador dinámico que proyecta seis características numéricas a siete dimensiones; cuatro consultas de rol de worker y una consulta de planificador puntúan el catálogo, y los tokens de puntero resuelven a las filas originales de la entrada. El autor verificó el enrutamiento con catálogos de 2, 6 y 50 modelos usando los mismos pesos. La decodificación con gramática redujo de 5.555 a 168 pasos en 16 prompts idénticos frente al decodificador anterior que emitía JSON, una reducción del 96,98%.

## Capacidades

- Planificación jerárquica de flujos multi-agente: selecciona coordinador, asigna cláusulas completas a workers, elige verificadores y define la fusión de equipos paralelos.
- Enrutamiento dinámico sobre catálogos de modelos arbitrarios: acepta de 2 a 50 modelos descritos por nombre, cuatro puntuaciones de habilidad (coding, documents, graphics, reasoning), velocidad y coste.
- Salida JSON estructurada y siempre parseable: el decodificador con gramática restringida garantiza que la salida pase `json.loads()`.
- Replanificación ante fallos: acepta `failed_node` y `verifier_feedback` (FAIL/PASS) para asignar un verificador dedicado al worker fallido o preservar el plan base.
- Control de restricciones: `budget_cap` (low/medium/high) y `latency_target` (realtime/batch) ajustan las preferencias de coste y velocidad.
- Procesamiento de tareas en cualquier idioma Unicode, con vocabulario de enrutamiento más amplio en italiano y señales parciales en inglés.
- Inferencia en CPU en un solo hilo, con latencias de milisegundos.
- No soporta tool calling, function calling ni generación de texto libre: su única salida es el plan JSON.

## Casos de uso

- Enrutamiento de peticiones en plataformas multi-modelo: dado un catálogo de modelos locales y alojados con sus puntuaciones, el modelo elige qué modelo atiende cada parte de la tarea y devuelve los nombres en el plan; la aplicación mapea cada nombre a un endpoint y ejecuta el trabajo.
- Orquestación de pipelines de agentes en producción: con latencias medias de 4,32 ms por árbol en CPU de un solo hilo, puede intercalarse en cada petición de un servicio de agentes sin añadir coste perceptible.
- Replanificación automática ante fallos de un worker: usando `failed_node` y `verifier_feedback=FAIL`, el modelo asigna un verificador dedicado al worker caído y relaja restricciones si es necesario para darle la mejor puntuación de habilidad disponible.
- Ajuste de coste y latencia por petición: con `budget_cap=low` y `latency_target=realtime`, el plan favorece perfiles baratos y rápidos, útil en sistemas con SLA variables o presupuestos por tenant.
- Prototipado rápido de arquitecturas de agentes: al aceptar catálogos personalizados sin registro ni recompilación, permite experimentar con distintas combinaciones de modelos y roles sin reentrenar nada.
- Despliegue en entornos con recursos mínimos: con 42 KB de pesos y ejecución en CPU de un solo hilo, cabe en dispositivos edge, contenedores ligeros o funciones serverless donde un LLM orquestador sería inviable.
- Generación de estructuras de workflow para herramientas internas: el parser expande las decisiones en JSON con plantillas en italiano, aprovechable en equipos cuyo idioma de trabajo sea el italiano.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Escenarios del benchmark local | 12 |
| Generaciones en caliente | 300 (un hilo de CPU) |
| Salidas válidas con `json.loads()` | 300 de 300 |
| Escenarios que pasan comprobaciones estructurales y de enrutamiento | 12 de 12 |
| Latencia media por árbol | 4,32 ms |
| Latencia mediana | 4,20 ms |
| Latencia p95 | 6,62 ms |
| Latencia máxima (primera ejecución) | 11,25 ms |
| Latencia máxima (segunda ejecución) | 14,09 ms |
| Pasos de decodificación (16 prompts idénticos) | 168 frente a 5.555 del decodificador anterior (reducción del 96,98%) |
| Tamaño de pesos exportados | 42.364 bytes |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es coherente con la naturaleza no generativa del modelo.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para inferencia en CPU. Los pesos ocupan 42.364 bytes, por lo que la huella en memoria es de kilobytes.
- GPU recomendadas: ninguna necesaria. Cualquier CPU moderna es suficiente; el benchmark se ejecutó en un solo hilo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos; también en funciones serverless con límites de memoria muy bajos.
- Opciones de despliegue: PyTorch nativo con el mixin de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos de mayor tamaño.
- Latencia y throughput: media de 4,32 ms por árbol y p95 de 6,62 ms en un hilo de CPU; el throughput no se publica, pero a partir de la latencia media se puede estimar del orden de 230 árboles por segundo por hilo en condiciones del benchmark.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada modelos comparables de orquestación multi-agente basados en micro-transformers con pesos de decenas de kilobytes y entrenamiento cero. Los orquestadores habituales del ecosistema son LLM de gran tamaño (por ejemplo, enrutadores basados en modelos de 7B o superiores) o frameworks deterministas basados en reglas, ninguno de los cuales comparte las características de este modelo.

## Limitaciones y advertencias

- Cobertura lingüística sesgada: el vocabulario de enrutamiento tiene mayor cobertura en italiano y señales limitadas en inglés; las tareas en otros idiomas solo coinciden si comparten términos como "Python" o "PDF", y si no hay coincidencia de dominio el router cae por defecto en reasoning.
- Las plantillas del workflow se generan en italiano, lo que puede ser inadecuado para productos dirigidos a otros mercados.
- No es un modelo de lenguaje: no genera texto libre, no razona sobre el contenido y no puede sustituir a un LLM en tareas de comprensión o generación.
- El enrutamiento depende de puntuaciones de habilidad, velocidad y coste proporcionadas por el usuario; puntuaciones mal calibradas producen planes subóptimos.
- Las capacidades declaradas se validan con un benchmark propio de 12 escenarios; no hay evaluaciones independientes publicadas.
- El autor indica que no hubo entrenamiento ni retropropagación, por lo que el comportamiento depende por completo de las reglas codificadas en los tensores y de los datos de entrada; no hay garantía de generalización fuera de los casos cubiertos por la gramática.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; conviene conservar el aviso de copyright.
- El modelo tiene 18 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy temprana y poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emanueleferraro/orkflow-mini-v1
