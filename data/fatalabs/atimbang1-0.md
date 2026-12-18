# FataLabs/Atimbang1.0

## Resumen

Atimbang1.0 es un sistema ligero de decisión multi-modelo desarrollado por FataLabs, publicado como open weights bajo licencia Apache 2.0. Su función es enrutar una petición del usuario hacia una de diez herramientas o acciones (clima, calculadora, búsqueda web, recordatorios, calendario, correo, traducción, resumen, música o ninguna herramienta) en 35 idiomas: 30 lenguas naturales más Go, JavaScript, Python, SQL y TypeScript. No es un modelo generativo, sino un clasificador de intenciones con pipeline `text-classification` orientado al enrutamiento de tool calling en arquitecturas de agentes.

Técnicamente es un ensamble por votación suave de tres clasificadores clásicos de scikit-learn: TF-IDF de palabras con regresión logística, TF-IDF de caracteres con regresión logística y características estructuradas con Random Forest. Ocupa 12,45 MB y presenta una latencia mediana de 18,2 ms por predicción en CPU, sin necesidad de GPU. Su relevancia radica en ofrecer una alternativa determinista y de muy bajo coste para la primera capa de decisión en sistemas de agentes, reservando el LLM únicamente para peticiones de baja confianza.

La versión publicada se entrenó sobre 35.000 ejemplos balanceados (100 por par idioma-etiqueta), reducidos a 34.108 tras deduplicación exacta. El conjunto de datos de entrenamiento no se redistribuye en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamble por votación suave de tres modelos de scikit-learn: TF-IDF de palabras (1-2 gramos) + regresión logística (peso 0,30), TF-IDF de caracteres + regresión logística (peso 0,60), características de texto estructuradas + Random Forest (peso 0,10) |
| Parametros totales | No disponible (modelo clásico, no neuronal; tamano del artefacto 12,45 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un clasificador de intenciones) |
| Tipos de cuantizacion | No disponible (no aplica; el artefacto es un pickle de Python) |
| Idiomas soportados | 35: 30 lenguas naturales mas Go, JavaScript, Python, SQL y TypeScript |
| Licencia | Apache 2.0 |
| Formato de pesos | Pickle de Python (scikit-learn) |

## Arquitectura y entrenamiento

Atimbang1.0 es un ensamble de votación suave de tres clasificadores lineales y de árboles sobre representaciones TF-IDF. El componente dominante por peso es el TF-IDF de caracteres con regresión logística (0,60), lo que le aporta robustez frente a errores tipográficos y variaciones morfológicas; el TF-IDF de palabras con regresión logística (0,30) captura patrones de bigramas léxicos, y el Random Forest sobre características estructuradas (0,10) aporta señales complementarias. La salida es una de diez etiquetas: `weather`, `calculator`, `web_search`, `reminder`, `calendar`, `email`, `translation`, `summarization`, `music` y `no_tool`.

El entrenamiento se realizó sobre 35.000 ejemplos balanceados (100 por par idioma-etiqueta) que, tras deduplicación exacta, quedaron en 34.108. Se aplicó aumentación de robustez con erratas, letras intercambiadas, palabras eliminadas y puntuación eliminada, y se asignó peso extra a los segmentos difíciles (`web_search`, húngaro, tailandés, japonés y mandarín). Los pesos del ensamble y los hiperparámetros se seleccionaron sobre una partición de validación y se evaluaron una única vez sobre un conjunto de test intacto. Además, las peticiones con confianza inferior a 0,55 se derivan a un LLM mediante el mecanismo `needs_llm`.

## Capacidades

- Clasificación de intenciones en 35 idiomas con diez etiquetas de herramienta o acción.
- Enrutamiento de tool calling: selección de la herramienta adecuada a partir de una petición en lenguaje natural.
- Detección de peticiones fuera de alcance mediante la etiqueta `no_tool`.
- Fallback a LLM cuando la confianza de la predicción es inferior a 0,55 (`needs_llm`).
- Robustez ante erratas, letras intercambiadas, palabras omitidas y puntuación ausente gracias a la aumentación de entrenamiento y al TF-IDF de caracteres.
- Inferencia exclusivamente en CPU con latencia mediana de 18,2 ms.
- No dispone de generación de texto, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Enrutamiento previo en agentes conversacionales: el modelo recibe la petición del usuario y decide qué herramienta invocar (clima, calculadora, búsqueda web, calendario, correo, etc.) antes de pasar el control al LLM o a la API correspondiente. Su coste de 18,2 ms en CPU permite ejecutarlo en cada turno sin impacto apreciable en la latencia total.
- Filtro de peticiones fuera de alcance en asistentes: la etiqueta `no_tool` identifica solicitudes que no requieren herramienta, evitando invocaciones innecesarias a APIs externas o al propio LLM.
- Atención al cliente multilingüe: con soporte para 30 lenguas naturales, puede clasificar la intención de usuarios en distintos idiomas y dirigir la conversación al flujo o herramienta adecuada.
- Asistentes de programación: las etiquetas incluyen Go, JavaScript, Python, SQL y TypeScript como idiomas de entrenamiento, lo que permite enrutar peticiones técnicas hacia herramientas de ejecución de código o consulta de bases de datos.
- Despliegue en entornos con recursos limitados: al ocupar 12,45 MB y no requerir GPU, puede ejecutarse en dispositivos embebidos, funciones serverless o contenedores mínimos donde un LLM no es viable.
- Capa de enrutamiento en pipelines de CI/CD o sistemas de automatización: clasificación determinista de solicitudes entrantes antes de decidir qué servicio o script invocar, con comportamiento reproducible y sin dependencia de proveedores externos.
- Preprocesado en sistemas de agentes con fallback a LLM: las peticiones con confianza inferior a 0,55 se derivan al LLM, de modo que el clasificador actúa como primera capa barata y el modelo generativo solo se invoca cuando es necesario.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo entrenado sobre la partición del 70 % de entrenamiento; el paquete distribuido usa la misma receta sobre el 100 % de los datos.

| Metrica | Valor |
|---|---:|
| Precision en test reservado (5.117 ejemplos) | 96,03 % |
| Macro F1 en test reservado | 96,05 % |
| Conjunto nuevo de jerga y erratas en inglés (60 ejemplos) | 93,33 % |
| Tamano del modelo | 12,45 MB |
| Latencia mediana (CPU) | 18,2 ms |

Idiomas más débiles en la partición de test: japonés 91,3 %, árabe 91,3 %, hindi 92,0 %, bengalí 92,7 %, checo 92,7 %. Etiquetas más débiles: `no_tool` 90,7 %, `web_search` 92,8 %, `calendar` 94,5 %.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer: el artefacto ocupa 12,45 MB y las dependencias son `scikit-learn` y `numpy`.
- Opciones de despliegue: ejecución directa con Python mediante `predict.py`; al ser un pickle de scikit-learn, puede servirse desde cualquier framework Python (Flask, FastAPI, etc.) o integrarse en un pipeline de clasificación de scikit-learn.
- Latencia y throughput estimados: latencia mediana de 18,2 ms por predicción en CPU; el throughput no está publicado.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Como referencia de categoría, la alternativa habitual para enrutamiento de intenciones es un LLM generativo (por ejemplo, modelos de 7B o superiores), que ofrece mayor comprensión semántica pero requiere GPU o cuantización y presenta latencias de cientos de milisegundos, frente a los 18,2 ms en CPU de Atimbang1.0. No se dispone de datos de benchmarks de esos modelos en esta ficha para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo dispone de diez etiquetas de intención; las peticiones fuera de alcance pueden forzarse a una etiqueta incorrecta, mitigado pero no eliminado por el fallback `needs_llm`.
- Los modelos TF-IDF reconocen patrones de redacción, no significado profundo; las paráfrasis inusuales pueden fallar.
- El archivo del modelo es un pickle de Python: solo debe cargarse desde fuentes de confianza por el riesgo de ejecución de código arbitrario.
- El conjunto de entrenamiento no se redistribuye en el repositorio, lo que limita la reproducibilidad completa del entrenamiento.
- Los datos de idiomas no están disponibles en los metadatos de Hugging Face; el soporte de 35 idiomas proviene únicamente de la model card.
- No hay información sobre sesgos conocidos ni sobre restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- El rendimiento en japonés, árabe, hindi, bengalí y checo es inferior al 93 %, y las etiquetas `no_tool`, `web_search` y `calendar` son las más propensas a error.

## Enlaces

- Hugging Face: https://huggingface.co/FataLabs/Atimbang1.0
