# ai-mitra/intelligent-data-routing-engine

## Resumen

El Intelligent Data Routing Engine (IDRE) source selector es un modelo experimental desarrollado por ai-mitra que puntúa qué bases de datos o almacenes vectoriales tienen más probabilidad de contener la respuesta a una consulta dada. Se enmarca en el ámbito del enrutamiento de consultas para sistemas RAG (generación aumentada por recuperación) y selección de fuentes, y su propósito es decidir a qué fuente consultar antes de ejecutar la recuperación.

No es un modelo de lenguaje generativo: es un clasificador ligero que combina embeddings de la consulta y de las descripciones de cada fuente con similitud textual, coincidencia de términos y el historial de conversación mediante una regresión logística. Los embeddings se obtienen con all-MiniLM-L6-v2, que permanece congelado durante el entrenamiento. Los pesos se almacenan en formato safetensors y el repositorio ocupa 0,0 GB, lo que refleja su tamaño reducido (1.189 parámetros de pesos según los metadatos del Hub).

Es relevante porque aborda un problema práctico en arquitecturas RAG con múltiples fuentes heterogéneas (SQL y vectores): elegir la fuente correcta antes de recuperar reduce llamadas innecesarias y mejora la precisión del pipeline. Sin embargo, el propio autor advierte de que es un modelo de partida que debe reentrenarse con las fuentes y preguntas propias antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de regresión logística sobre embeddings congelados (all-MiniLM-L6-v2) más características de similitud textual, coincidencia de términos e historial |
| Parametros totales | 1.189 (pesos del clasificador; el encoder de embeddings no se incluye ni se entrena) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La consulta y la descripción de cada tabla o fuente se convierten en vectores mediante all-MiniLM-L6-v2, un encoder de sentence-transformers que no se modifica durante el entrenamiento. Una regresión logística combina esos vectores con características adicionales (similitud textual, coincidencia de términos y el historial de conversación) para producir una puntuación por fuente. Los identificadores de fuente no son una entrada del modelo, de modo que los mismos pesos pueden puntuar un número arbitrario de fuentes.

El entrenamiento se realiza sobre pares pregunta-fuente etiquetados. Los datos incluidos en el repositorio son 400 preguntas de entrenamiento y 89 de test (reparto 82/18), con 383 y 83 respectivamente con al menos una fuente asignada. Las preguntas se agrupan por reformulaciones para que un mismo grupo no aparezca en train y test a la vez. El origen de las etiquetas se documenta con `label_origin`: 388 preguntas de la versión v1 revisadas por el equipo del proyecto contra un esquema anterior, y 101 preguntas de las versiones `v2.2-draft` y `policy-1.1-draft` redactadas por máquina y pendientes de revisión humana. El entrenamiento se ejecuta en CPU convencional y admite reentrenamiento desde cero o partiendo de los pesos publicados, con un parámetro `--strength` para controlar la proximidad a los pesos iniciales.

## Capacidades

- Puntuación de fuentes: asigna una puntuación a cada fuente permitida y devuelve las que superan el umbral de 0,5.
- Selección de estrategia de recuperación: la salida incluye un campo `retrieval_strategy` (por ejemplo, `SQL_ONLY`).
- Filtrado por permisos: acepta una lista `allowed_sources` obligatoria; cualquier fuente fuera de esa lista se elimina antes de puntuar y no puede ser seleccionada.
- Manejo de consultas ambiguas: si ninguna fuente alcanza 0,5, devuelve una lista vacía de fuentes (aunque, según el autor, no detecta de forma fiable preguntas poco claras).
- Uso de historial de conversación: incorpora el historial como característica en la puntuación.
- Reentrenamiento con fuentes propias: soporta un esquema JSON de descripción de fuentes (tipo `sql` o `vector`, entidades, campos y términos) y un formato JSONL de preguntas etiquetadas.
- Evaluación independiente: permite puntuar un modelo guardado sobre un fichero de test sin reentrenar.
- Solo inglés: no se ha probado en otros idiomas.

## Casos de uso

- Enrutamiento en pipelines RAG multi-fuente: antes de lanzar una consulta de recuperación, el modelo decide si la pregunta debe dirigirse a una base de datos SQL, a un almacén vectorial o a ambos, evitando recuperaciones innecesarias y reduciendo la latencia total del pipeline.
- Asistentes de atención al cliente con varias fuentes de conocimiento: con un historial de conversación y una lista de fuentes permitidas por el sistema de permisos del cliente, el modelo selecciona la fuente más probable (por ejemplo, base de clientes frente a base de facturación) para cada turno.
- Reentrenamiento por proyecto: el flujo incluido permite describir las fuentes propias en `my_sources.json` y etiquetar unas pocas cientos de preguntas en `my_questions.jsonl` (mínimo 20, recomendado varios cientos con al menos 10 por fuente) para adaptar el selector al dominio concreto.
- Filtrado previo de consultas ambiguas: si el modelo devuelve `sources` vacío, el sistema puede pedir aclaración al usuario en lugar de consultar una fuente equivocada, siempre que se combine con reglas adicionales dada su limitada detección de ambigüedad.
- Integración con sistemas de permisos: la lista `allowed_sources` obligatoria permite que el selector opere únicamente sobre las fuentes a las que el usuario tiene acceso, como capa de enrutamiento respetuosa con el control de acceso existente.
- Evaluación comparativa de estrategias de enrutamiento: el script de entrenamiento imprime las puntuaciones antes y después del ajuste, lo que permite comparar el selector aprendido frente a un enrutador basado en reglas (el propio autor reporta resultados de un enrutador de reglas IDRE sobre el mismo conjunto de test).
- Prototipado de agentes con planificación de consultas: aunque el modelo no decide el orden de los pasos ni escribe consultas, puede alimentar a un planificador basado en reglas (como el motor IDRE) que sí lo hace.

## Benchmarks y rendimiento

| | Conjunto exacto de fuentes | Macro-F1 | Recuperación de fuentes |
|---|---|---|---|
| Este modelo, 83 preguntas de test | 84,3 % | 0,943 | 90,4 % |
| Enrutador de reglas IDRE, mismas preguntas | 88,0 % | 0,916 | 85,6 % |
| Este modelo, validación cruzada de 5 pliegues sobre entrenamiento | 73,1 % | 0,911 | 90,4 % |

El autor advierte de que estos resultados son provisionales: las etiquetas no están totalmente revisadas y el conjunto de test es pequeño, por lo que la diferencia entre las dos primeras filas equivale a solo tres preguntas. La puntuación de validación cruzada es la referencia más prudente. Ninguna de las cifras predice la precisión sobre datos propios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es un clasificador de 1.189 parámetros sobre embeddings congelados de all-MiniLM-L6-v2, por lo que cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: no se especifican; el entrenamiento y la inferencia están diseñados para ejecutarse en CPU convencional.
- Cabe en GPU de consumo: sí, con cualquier GPU moderna o sin GPU.
- Opciones de despliegue: el paquete se distribuye como repositorio de Hugging Face con `requirements.txt` y un módulo Python `idre_model` (`SourceSelector.load`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IDRE source selector (este modelo) | Clasificador de enrutamiento sobre embeddings | 1.189 (clasificador) | No disponible | MIT | Hugging Face, experimental |
| Enrutador de reglas IDRE | Reglas deterministas, sin pesos | No aplica | No aplica | No disponible | Repositorio GitHub del proyecto |
| all-MiniLM-L6-v2 | Encoder de embeddings | No disponible en la información | No disponible | No disponible | Hugging Face (sentence-transformers) |

No se dispone de datos sobre otros modelos de enrutamiento de fuentes comparables en la información proporcionada.

## Limitaciones y advertencias

- Las fuentes nuevas requieren reentrenamiento: sin él, los resultados sobre un conjunto distinto de fuentes pueden ser muy pobres.
- No detecta de forma fiable preguntas poco claras: de 23 preguntas que necesitaban aclaración o no tenían fuente coincidente, eligió una fuente en 13 casos.
- No decide el orden de los pasos, no pagina resultados ni escribe consultas; esas tareas las cubre el motor IDRE basado en reglas, que además no usa este modelo todavía.
- No es un control de seguridad: los permisos deben comprobarse en el sistema propio.
- Solo se ha construido y probado en inglés.
- Los pesos publicados se entrenaron con etiquetas preliminares (101 de 489 preguntas redactadas por máquina y sin revisión humana), por lo que los resultados son provisionales.
- El conjunto de test es pequeño (83 preguntas con fuente), lo que limita la fiabilidad de las métricas reportadas.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye como experimental y sin garantías de rendimiento en dominios distintos al de demostración.

## Enlaces

- Hugging Face: https://huggingface.co/ai-mitra/intelligent-data-routing-engine
- Repositorio del motor IDRE: https://github.com/tg-mitra/intelligent-data-routing-engine
- Encoder de embeddings all-MiniLM-L6-v2: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
