# alphaedge-ai/mt5-base-lit-32768

## Resumen

mt5-base-lit-32768 es una version recortada (trimmed) de google/mt5-base, desarrollada por alphaedge-ai y optimizada para el lituano mediante reduccion del vocabulario. El modelo conserva la arquitectura original mT5 (transformer encoder-decoder) pero reduce el vocabulario de 250.112 a 32.768 tokens, lo que se traduce en una disminucion del 86,90% en el tamano del vocabulario y del 57,32% en el numero total de parametros: de 582.401.280 a 248.560.896.

El recorte se realizo con el metodo de trimming documentado por Hugging Face, entrenando el vocabulario reducido sobre 200.000 textos del conjunto lbourdois/fineweb-2-trimming en lituano. El resultado es un modelo con una huella de memoria mucho menor (repositorio de 2,0 GB) que deberia comportarse de forma similar al original para lituano, aunque pierde cobertura para otros idiomas.

Es relevante porque demuestra una via practica de reducir costes de despliegue de modelos multilingues grandes cuando solo se necesita un idioma concreto, manteniendo la licencia Apache 2.0 y la compatibilidad con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Lituano (lt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de google/mt5-base: un transformer encoder-decoder con atencion completa y preentrenamiento text-to-text sobre datos multilingues masivos (segun el paper arXiv:2010.11934). La modificacion introducida por alphaedge-ai es exclusivamente en el vocabulario: se eliminaron los tokens poco frecuentes en lituano, manteniendo los 256 tokens de byte fallback y los 100 tokens sentinel `<extra_id_N>` del vocabulario original.

El proceso de seleccion de tokens se realizo minando 200.000 textos del dataset lbourdois/fineweb-2-trimming en lituano. No se dispone de informacion sobre un reentrenamiento posterior del modelo tras el recorte del vocabulario, ni sobre el numero de tokens de entrenamiento adicionales, ni sobre el uso de RLHF o DPO. La model card indica que el modelo recortado "deberia rendir de forma similar al original" para lituano, pero no aporta detalles del procedimiento de ajuste tras el trimming.

## Capacidades

- Generacion de texto en lituano mediante tareas text-to-text (traduccion, resumen, respuesta a preguntas, parafraseo).
- Relleno de mascaras (fill-mask), tarea declarada en el pipeline del modelo.
- Razonamiento y comprension de texto en lituano, heredados del preentrenamiento multilingue de mT5.
- Capacidad multilingue muy limitada: solo el lituano esta declarado como idioma soportado; el resto de idiomas del mT5 original pierden cobertura al haberse eliminado sus tokens.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio.

## Casos de uso

- Procesamiento de texto en lituano a bajo coste: el modelo ocupa 248,6 M de parametros frente a los 582,4 M del mT5-base original, lo que permite desplegarlo en infraestructura mas pequena para tareas de generacion y relleno de texto en lituano.
- Relleno de mascaras para correccion o autocompletado: al estar etiquetado con pipeline fill-mask, puede usarse para sugerir palabras en huecos de frases en lituano, por ejemplo en herramientas de escritura.
- Traduccion y parafraseo dentro del dominio lituano: el formato text-to-text de mT5 permite plantear tareas de reescritura o traduccion entre variantes del lituano, aunque no se documenta calidad especifica.
- Clasificacion y extraccion de informacion: el encoder puede usarse como base para fine-tuning en tareas downstream en lituano (clasificacion de textos, NER) con un coste de ajuste menor que el modelo original.
- Prototipado e investigacion: util para experimentos academicos o pruebas de concepto en procesamiento del lenguaje natural lituano donde el presupuesto de memoria es limitado.
- Despliegue en entornos con restricciones de memoria: el repositorio de 2,0 GB y los 248,6 M de parametros permiten ejecutar el modelo en GPU consumer o incluso en CPU para inferencia por lotes no critica en latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 248,6 M de parametros en precision completa (fp32) se situaria en torno a 1 GB de pesos, y en fp16 alrededor de 0,5 GB, sin contar activaciones ni cache.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 2-4 GB de VRAM deberia poder cargar el modelo en fp16.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no hay datos oficiales de consumo.
- Opciones de despliegue: transformers (unica libreria documentada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-lit-32768 | 248.560.896 | No disponible | Lituano | Apache 2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | No disponible | Multilingue | Apache 2.0 | Hugging Face |
| google/mt5-small | No disponible en la informacion | No disponible | Multilingue | Apache 2.0 | Hugging Face |

La comparativa principal es con google/mt5-base: el modelo recortado reduce parametros un 57,32% y vocabulario un 86,90%, a cambio de perder cobertura multilingue. Frente a google/mt5-small no hay datos suficientes en la informacion proporcionada para comparar rendimiento.

## Limitaciones y advertencias

- Cobertura idiomatica restringida: solo lituano; la model card advierte explicitamente de que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Riesgo de alucinacion: al ser un modelo de generacion text-to-text, puede producir contenido incorrecto o inventado; no se documentan evaluaciones de fidelidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento tras el trimming frente al mT5-base original.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de minado (lbourdois/fineweb-2-trimming) si se redistribuye el modelo.
- Uso en produccion: el modelo tiene 18 descargas y 0 likes en el Hub, sin senales de validacion comunitaria; se recomienda evaluar antes de adoptarlo.
- Contexto maximo no documentado: no se indica la longitud de contexto soportada, lo que dificulta planificar tareas con entradas largas.
- No se documenta soporte de cuantizacion ni de despliegue fuera de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-lit-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
