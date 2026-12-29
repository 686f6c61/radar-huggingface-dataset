# alinalabaz/microduck-tug-rating-v177

## Resumen

`microduck-tug-rating-v177` es una política neuronal para robótica publicada por el usuario alinalabaz en Hugging Face, con pipeline declarado `robotics` y la librería `microduck`. No es un modelo de lenguaje: es un controlador entrenado para la disciplina de "Tug of War" de la arena de simulación Microduck Arena, donde dos políticas compiten por arrastrar a un robot simulado más allá de una línea de referencia. La model card lo indica de forma explícita: "Simulation only", y advierte de que no debe utilizarse como controlador de un robot real.

Se trata de una entrada del día 2026-12-28 construida como remix. Los combates de evaluación ("rating bouts") de la semilla 4 parten del `tug-r1160 search remix` de jrubiosainz, y la red subyacente es la de su propia versión anterior, `tug-rating-v176`, definida byte a byte de forma idéntica a nivel de red, por lo que en un combate de copa se comporta exactamente igual que aquella. La puntuación obtenida es de 169,724180 cm, frente a 169,724084 cm de `tug-rating-v176` y 169,724172 cm que tenía la versión líder de jrubiosainz en el momento de construirla.

Su relevancia es acotada y de nicho: sirve como evidencia reproducible de un proceso de búsqueda y refinamiento incremental en una arena de robótica simulada, con ganancias del orden de 0,00000 a 0,0005 cm por cada búsqueda local, y como caso de estudio de trazabilidad de linaje, ya que la model card documenta decenas de modelos base de los que procede por fusión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de política para el entorno Microduck; no se especifica arquitectura de transformer ni SSM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el tag indica formato ONNX) |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (diagrama de la librería `microduck`) |

Otros metadatos relevantes: tamaño del repositorio 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-28, relación `base_model_relation: merge` y más de cien entradas en `base_model` truncadas al límite de 100 que impone el Hub.

## Arquitectura y entrenamiento

La model card no describe la topología interna de la red: no hay número de capas, dimensionalidad de las capas ocultas ni detalles del codificador de observaciones. Lo que sí documenta es el método. El modelo es un remix: cinco combates de rating proceden de combates publicados por jrubiosainz que, a su vez, se han ido refinando alternativamente por la búsqueda local del autor y por la de DenRakEiw, cada uno partiendo de las grabaciones publicadas por el otro. La tabla que la propia model card menciona recoge, para cada combate, su fuente y la mejora aportada por la búsqueda local, entre 0,00000 y 0,0005 cm.

Para los combates de copa, la card describe una red afinada por refuerzo contra el conjunto de participantes de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que es a su vez el `songkran-duck-tug14` de DenRakEiw con la última capa reajustada por rumezhak. El linaje de la red de las versiones `tug-rating-v7` a `tug-rating-v19` se describe como el primero de los siete ajustes. No se ofrecen detalles sobre el algoritmo de refuerzo, el tamaño del conjunto de episodios, la función de recompensa ni el número de pasos de entrenamiento; todos estos datos deben considerarse no disponibles.

## Capacidades

- Generación de acciones de control para el robot simulado Microduck en la tarea Tug of War del entorno Microduck Arena.
- Competición por comparación directa ("rating bouts") frente a otras políticas del mismo entorno, con puntuación medida en centímetros de arrastre (169,724180 cm en esta versión).
- Participación en combates de copa contra el campo de políticas de la copa, con un comportamiento idéntico al de `tug-rating-v176` en esa modalidad.
- Reproducibilidad de la cadena de entrenamiento: el modelo documenta la procedencia de cada combate de rating y la ganancia obtenida por la búsqueda local.
- No se describe soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no tratarse de un modelo de lenguaje.
- No se describen capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Investigación en optimización de políticas de control: el modelo sirve como punto de partida para experimentar con búsqueda local sobre grabaciones de combate publicadas, ya que la card documenta explícitamente la ganancia de cada iteración y el origen de cada combate.
- Reproducción de experimentos de la Microduck Arena: permite replicar la puntuación de 169,724180 cm en la semilla 4 y auditar la diferencia de 0,000096 cm respecto a `tug-rating-v176`, un ejercicio útil para validar la metodología de medida de la arena.
- Estudios de linaje de modelos: el caso agrupa más de cien modelos base fusionados, lo que lo convierte en un ejemplo práctico para analizar cómo se documenta (y cómo se trunca en el Hub) el linaje de un modelo obtenido por fusiones sucesivas.
- Banco de pruebas para infraestructura de inferencia ONNX: al publicarse en formato ONNX con la librería `microduck`, puede utilizarse para verificar rutas de carga y ejecución de modelos ONNX en el runtime de la arena.
- Análisis de metodologías de evaluación competitiva: comparar rankings incrementales de la arena y estudiar si las ganancias de búsqueda de 0,00000-0,0005 cm son estadísticamente distinguibles del ruido de simulación.
- Referencia negativa para despliegue en robótica física: la propia card lo etiqueta como "Not a controller for a real robot", por lo que es útil como ejemplo de política que no debe portarse a hardware sin validación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos de rendimiento que aparecen en la model card son las puntuaciones de la arena Tug of War:

| Versión | Puntuación (cm) |
|---|---|
| `microduck-tug-rating-v177` (esta) | 169,724180 |
| `microduck-tug-rating-v176` (versión anterior propia) | 169,724084 |
| `jrubiosainz/microduck-tug-r1160 search remix` (líder al construirla) | 169,724172 |

No hay datos de MMLU, HumanEval, GSM8K ni de ningún otro benchmark al uso, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB y no se indican parámetros ni tamaño de los tensores ONNX, por lo que no puede estimarse la memoria necesaria.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; al ser una política de control en simulación, el cuello de botella previsible estará en el simulador y no en la red, pero no se aportan medidas.
- Opciones de despliegue: ejecución mediante la librería `microduck` sobre pesos ONNX, y evaluación a través del espacio `pollen-robotics/microduck-arena` del Hub. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v177` | no disponible | no disponible | 169,724180 | no disponible | Hub, ONNX |
| `alinalabaz/microduck-tug-rating-v176` | no disponible | no disponible | 169,724084 | no disponible | Hub, ONNX |
| `jrubiosainz/microduck-tug-r1160` (search remix) | no disponible | no disponible | 169,724172 | no disponible | Hub |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no disponible | no disponible | no disponible | Hub |

Nota: la comparativa se limita a los modelos de la misma familia Microduck Tug of War citados en la información proporcionada; no hay datos de terceros ni de benchmarks estandarizados para modelos de esta categoría.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only" y "Not a controller for a real robot". No debe desplegarse en un robot físico.
- Dependencia del entorno Microduck Arena: el comportamiento descrito (combates de rating y de copa) solo tiene sentido dentro de esa arena y bajo sus reglas de simulación.
- Licencia no disponible: no se declara licencia, por lo que no puede asumirse uso comercial ni redistribución sin consultar al autor.
- Ganancias marginales y posible ruido de medida: la mejora sobre `tug-rating-v176` es de 0,000096 cm y el rango de ganancia declarado por búsqueda local abarca hasta 0,0005 cm, magnitudes que conviene tratar con cautela frente al ruido del simulador.
- Sin red nueva frente a `tug-rating-v176`: la card afirma que la red subyacente es idéntica "answer for answer", de modo que la única diferencia observada en copa es nula.
- Metadatos incompletos: no se documentan arquitectura, parámetros, contexto, cuantizaciones, idiomas ni licencia; la sección de benchmarks está ausente.
- Linaje truncado por el Hub: la lista de `base_model` se corta en 100 entradas, por lo que la trazabilidad completa de este modelo exige consultar las cards de sus versiones anteriores.
- Sin señales de adopción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia externa sobre su fiabilidad.
- Riesgo de sesgo y de alucinación: no aplica en sentido de modelo generativo, pero sí existe el riesgo de sobreajuste a las grabaciones concretas de los combates de la arena, no cuantificado en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v177
- Microduck Arena (espacio de evaluación): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado (search remix de jrubiosainz): https://huggingface.co/jrubiosainz/microduck-tug-r1160-baac04e3
- Modelo base de partida de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de DenRakEiw: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Versión anterior del mismo autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v176 (referida en la model card, no verificada en la información disponible)
