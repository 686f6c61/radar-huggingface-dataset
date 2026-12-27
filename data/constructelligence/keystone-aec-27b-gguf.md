# constructelligence/Keystone-AEC-27B-GGUF

## Resumen

Keystone-AEC-27B-GGUF es un modelo de lenguaje multimodal (image-text-to-text) orientado al sector AEC (arquitectura, ingeniería y construcción), publicado por constructelligence en Hugging Face. Se trata de un reempaquetado en GGUF del modelo base Qwen/Qwen3.8-27B, con una cuantización de 4 bits calibrada específicamente sobre texto de construcción (527 KB de corpus del dominio) mediante imatrix. El modelo pesa 27.320.697.856 parámetros y se distribuye como un repositorio de 16,5 GB en formato GGUF, pensado para ejecutarse en local con llama.cpp, Ollama u otros runtimes compatibles.

La propuesta de valor es cubrir tareas de estimación de cantidades, planificación, control de costes, contratos y cálculos de ingeniería (civil, estructural, mecánica y eléctrica) mediante generación de código Python que el runtime ejecuta, en lugar de responder con aritmética aproximada. Además, el modelo lee ficheros PDF, Excel, IFC y DXF, e interpreta planos y fotografías de obra. Se publica bajo licencia Apache 2.0, con un runtime abierto y un servidor MCP asociado (keystone-aec-mcp) para clientes como Claude Desktop o Cursor.

Es relevante ahora porque los modelos generalistas suelen fallar en flujos de trabajo AEC que exigen precisión numérica, manejo de formatos técnicos (IFC, DXF) y ejecución verificable de cálculos. Keystone-AEC-27B propone una cuantización especializada en el dominio, un runtime medido tarea a tarea y resultados reproducibles publicados (transcripciones, tareas y script de re-evaluación). La versión es v0.1 preview. Existe también una variante densa de mayor tamaño, Keystone-AEC-35B-GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B; multimodal image-text-to-text) |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF 4 bits con calibración imatrix sobre corpus de construcción (527 KB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Keystone-AEC-27B-GGUF no es un modelo entrenado desde cero, sino una cuantización de los pesos originales de Qwen3.8-27B (modelo denso multimodal con pipeline image-text-to-text). La innovación principal declarada por el autor es la **cuantización de 4 bits calibrada para construcción**: en lugar de aplicar una cuantización genérica, la asignación de precisión de 4 bits se guió con 527 KB de texto del dominio AEC mediante imatrix. El autor indica que el script de construcción y el checksum están publicados en la model card.

El modelo se acompaña de un runtime abierto y de un conjunto de herramientas de fichero («file tools») que permiten operar sobre PDF, Excel, IFC y DXF. El flujo previsto es que el modelo escriba código Python para que el runtime lo ejecute, de modo que los cálculos de estimación, planificación o ingeniería no dependan de aritmética interna aproximada. No se detallan en la información disponible el número de tokens de preentrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, más allá de que los pesos proceden de Qwen3.8-27B.

## Capacidades

- Generación de texto y razonamiento técnico en el dominio de arquitectura, ingeniería y construcción.
- Lectura e interpretación de ficheros PDF, Excel, IFC y DXF mediante herramientas de fichero.
- Procesamiento de imágenes (pipeline image-text-to-text): planos de planta, fotografías de obra y recuento de símbolos en planos.
- Escritura de código Python para cálculos verificables (estructurales, civiles, MEP, planificación de obra).
- Soporte de tool calling / function calling y compatibilidad declarada con MCP (Model Context Protocol) a través del servidor keystone-aec-mcp.
- Razonamiento multi-paso orientado a agentes (listado de comprobaciones, revisión de solicitudes de cambio, control de pagos a subcontratas).
- Capacidad conversacional multi-turno.
- Capacidades de visión: interpretación de planos y fotografías (el autor reporta 15/42 en tareas de imagen con el modelo estándar 27B frente a 7/42 del 35B).
- Aplicaciones típicas declaradas: QA de modelos BIM, mediciones («quantity takeoff»), auditoría de estimaciones, cubicaciones desde rejilla de cotas (cut and fill), ruta crítica y holguras de planificación, gestión de contratos y análisis de retrasos.

## Casos de uso

- **QA de modelos BIM sobre IFC**: el modelo lee ficheros IFC y responde preguntas como «¿qué puertas cortafuegos del nivel 2 no tienen clasificación de resistencia al fuego?», verificando propiedades del modelo en lugar de estimarlas.
- **Mediciones y takeoff desde DXF**: a partir de un plano DXF, el modelo escribe código que suma áreas por capa (por ejemplo, capa A-AREA) agrupadas por nombre de sala, una tarea repetitiva que se puede automatizar en un pipeline de presupuestación.
- **Auditoría de estimaciones en Excel**: el modelo abre hojas de cálculo de presupuesto, localiza partidas y comprueba precios y cantidades mediante scripts ejecutables, lo que resulta adecuado para revisiones de ofertas y validación de estimaciones.
- **Cálculos de ingeniería estructura y civil**: dimensionado de elementos (por ejemplo, viguetas de madera de apoyo simple con sus comprobaciones en Python) y cálculo de volúmenes de desmonte y terraplén desde una rejilla de cotas, ejecutando el código para obtener resultados exactos.
- **Planificación y control de obra**: construcción de un grafo de tareas para calcular la ruta crítica y las holguras totales mediante Python, integrable en herramientas de scheduling internas.
- **Gestión contractual y pagos a subcontratas**: revisión de solicitudes de cambio («change order») y comprobación de listas de verificación sobre certificaciones de pago con retención, como asistente previo a la aprobación del propietario.
- **Asistente conversacional de dominio**: chat multi-turno en escritorio (Claude Desktop, Cursor u otros clientes MCP) que lee ficheros de una carpeta local (IFC, DXF, Excel, PDF) mediante el servidor MCP keystone-aec-mcp.
- **Interpretación de planos y fotografías de obra**: análisis visual para recuento de símbolos o zonas de grúa, útil en control de avance y comprobaciones en campo.

## Benchmarks y rendimiento

| Benchmark | Configuración | Métrica | Resultado |
|---|---|---|---|
| ConstructBench expert (84 tareas nuevas) | Con runtime Keystone y este build, dos ejecuciones | Accuracy / tareas resueltas | 100 % (84/84) |
| ConstructBench files (48 tareas nuevas: 12 PDF, 12 Excel, 12 IFC, 12 DXF) | Con este build | Accuracy / tareas resueltas | 95,8 % (46/48) |
| Tareas de imagen (recuento de símbolos, zonas de grúa) | Medido sobre el fichero estándar Qwen3.8-27B, 42 tareas nuevas | Tareas resueltas | 15/42 frente a 7/42 del 35B (p = 0,021) |

Notas del autor: los 84 resultados expertos provienen de dos ejecuciones de la misma configuración (72 más 12 tareas de nivelación de ofertas que no se habían completado), y el propio autor señala que la diferencia con 80/84 del 35B y del 27B estándar no es estadísticamente significativa con ese número de tareas. Se menciona una ejecución de aec-bench (cálculos de ingeniería civil, estructural, geotécnica, mecánica y eléctrica), pero los valores concretos no están disponibles en la información proporcionada.

## Requisitos de hardware

- **Memoria**: el autor indica que el modelo funciona en una sola máquina con aproximadamente 20 GB de VRAM o memoria unificada (cuantización de 4 bits).
- **GPU recomendadas**: no disponibles de forma explícita. Por tamaño (aproximadamente 20 GB en 4 bits), encaja en GPU con 24 GB o más (RTX 4090, RTX 3090, A5000), en A100/H100 para despliegues multiusuario y en Apple Silicon con memoria unificada suficiente para 20 GB.
- **GPU de consumo**: sí cabe en tarjetas con 24 GB de VRAM con la cuantización 4 bits incluida en este repositorio; en tarjetas de 16 GB habría que disponer de cuantizaciones de menor precisión no incluidas en la información disponible.
- **Opciones de despliegue**: llama.cpp (formato GGUF, librería declarada), Ollama (etiquetado en el modelo), servidor MCP keystone-aec-mcp para clientes como Claude Desktop o Cursor. No se indican soportes de vLLM o TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Keystone-AEC-27B-GGUF | 27,3 B (denso) | No disponible | Apache 2.0 | Multimodal AEC, GGUF 4 bits calibrado, runtime y herramientas de fichero |
| Keystone-AEC-35B-GGUF | No disponible | No disponible | No disponible | Variante densa de mayor tamaño del mismo fabricante; 80/84 en ConstructBench expert y 7/42 en tareas de imagen |
| Qwen3.8-27B (base estándar) | 27,3 B | No disponible | No disponible | Modelo base generalista; 80/84 en ConstructBench expert en la misma configuración medido por el autor |

Los datos comparativos proceden exclusivamente de las afirmaciones del autor del modelo. No se dispone de otras alternativas de la categoría AEC en la información proporcionada.

## Limitaciones y advertencias

- Es una versión **v0.1 preview**, por lo que su comportamiento y estabilidad pueden cambiar.
- Las pruebas declaradas se centran en tareas de ficheros IFC/DXF y cálculos de ingeniería; la calidad de diseño arquitectónico y el cumplimiento de normativa de edificación **no** se han evaluado.
- La comparación de 84/84 frente a 80/84 en ConstructBench expert no es estadísticamente significativa con ese tamaño de muestra, según reconoce el propio autor.
- El soporte de idiomas declarado es únicamente inglés, lo que limita su uso en documentación o interacción en castellano.
- Las métricas declaradas no están verificadas (`verified: false` en los metadatos), aunque el autor publica transcripciones, tareas y scripts de re-evaluación.
- Depende de un runtime y de herramientas de fichero específicos (runtime Keystone y MCP): las puntuaciones obtenidas en esos entornos no garantizan el mismo rendimiento con otras configuraciones, como llama.cpp u Ollama en bruto.
- Riesgo de alucinación en cálculos si no se usa el modo de ejecución de código Python; el propio enfoque del autor presupone que el código se ejecuta en lugar de confiar en la aritmética generada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B, que no se detallan en la información disponible.
- Al ser una cuantización de 4 bits, puede existir una pérdida de precisión respecto al modelo original en tareas fuera del dominio o en idiomas distintos del inglés.

## Enlaces

- Hugging Face: https://huggingface.co/constructelligence/Keystone-AEC-27B-GGUF
- Resultados y transcripciones (ConstructBench): https://huggingface.co/constructelligence/Keystone-AEC-27B-GGUF/blob/main/results/README.md
- Dataset ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- Variante 35B: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF
- Servidor MCP de ficheros: https://github.com/constructelligence-lab/keystone-aec-mcp
- Sitio web del fabricante: https://constructelligence.co/keystone/
