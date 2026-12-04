# ammu0709/cxpilot-topic-tagger

## Resumen

CXPilot topic tagger es un encoder de frases derivado de `BAAI/bge-small-en-v1.5` mediante fine-tuning supervisado sobre 12.302 frases de reseñas etiquetadas con Claude, distribuidas en 20 temáticas de queja. El autor, identificado en Hugging Face como `ammu0709`, publica únicamente el encoder: la cabeza de clasificación y los umbrales de decisión residen en el repositorio CXPilot (`backend/intelligence/topic_model.json`), no en este repositorio. El modelo se enmarca por tanto en una arquitectura de dos piezas donde este artefacto aporta las representaciones vectoriales y el código de aplicación aporta la capa de clasificación.

La relevancia práctica es doble. Por un lado, se trata de un modelo pequeño (33,36 millones de parámetros, 0,1 GB de repositorio) que cabe en cualquier entorno de inferencia modesto y permite etiquetar grandes volúmenes de texto con un coste computacional bajo. Por otro, ejemplifica un patrón habitual en sistemas de análisis de opiniones: congelar el encoder en Hugging Face y mantener la lógica de negocio y los umbrales en el repositorio de la aplicación, lo que facilita actualizar la cabeza sin republicar el modelo base.

No obstante, la información pública es muy limitada: la model card ocupa tres líneas, no se declara licencia, idioma ni pipeline, y no hay resultados de evaluación publicados. Cualquier evaluación de idoneidad para producción debe hacerse, por tanto, contra datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder de tipo transformer), base `BAAI/bge-small-en-v1.5` con fine-tuning |
| Parametros totales | 33.360.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la base bge-small-en-v1.5 admite 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantizable a int8/fp16 con herramientas estándar) |
| Idiomas soportados | no disponible (la base bge-small-en-v1.5 es principalmente inglés; el fine-tuning se hizo sobre frases de reseñas, idioma no declarado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 33,36 millones de parámetros, inicializado desde `BAAI/bge-small-en-v1.5`, un modelo de embeddings de frases orientado a recuperación y similitud semántica. Sobre esa base se aplicó un fine-tuning supervisado con 12.302 frases de reseñas etiquetadas por Claude en 20 categorías de queja. La model card no especifica hiperparámetros, número de épocas, proporción de train/validación, función de pérdida ni si hubo una fase de contraste (por ejemplo, con pares positivos y negativos). Tampoco indica si el fine-tuning fue completo o con capas congeladas.

La innovación técnica reseñable no está en el modelo en sí, sino en su empaquetado: el repositorio contiene solo el encoder, mientras que la cabeza de clasificación y los umbrales por clase se guardan en un fichero JSON dentro del repositorio de la aplicación CXPilot. Este diseño permite recalibrar los umbrales de decisión o cambiar la cabeza sin tocar el artefacto de Hugging Face, y es coherente con un flujo de trabajo en el que el encoder actúa como extractor de características congelado o semiconjelado. No se documenta ninguna técnica de decodificación especulativa, atención lineal ni optimizaciones de inferencia.

## Capacidades

- Generación de embeddings de frases para similitud semántica y clasificación por similitud.
- Etiquetado de temáticas de queja en reseñas: el fine-tuning cubre 20 categorías, aunque la model card no enumera cuáles.
- Clasificación multietiqueta potencial: al residir los umbrales en la aplicación, el sistema puede asignar más de una temática por frase si la cabeza y los umbrales se configuran para ello (no confirmado en la documentación).
- Extracción de características para downstream: al ser un encoder puro, puede alimentar clasificadores lineales, clustering o búsqueda semántica.
- Soporte de tool calling / function calling: no disponible; no es una capacidad de este tipo de modelo.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no declaradas; la base es principalmente inglesa.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Análisis de opiniones a escala: el encoder convierte cada reseña en un vector y la cabeza de clasificación, alojada en la aplicación, asigna temáticas de queja. Con 33 millones de parámetros, se pueden procesar decenas de miles de frases por hora en una sola GPU consumer o incluso en CPU con lotes pequeños.
- Enrutamiento de tickets de soporte: las reseñas o mensajes se clasifican por temática de queja y se dirigen al equipo correspondiente, reduciendo el triaje manual. La separación entre encoder y umbrales permite ajustar la sensibilidad por categoría sin reentrenar.
- Monitorización de reputación de producto: se agrupan las quejas por temática a lo largo del tiempo para detectar tendencias (por ejemplo, un aumento de quejas sobre envío o facturación) y priorizar acciones correctivas.
- Búsqueda semántica sobre reseñas: los embeddings permiten recuperar reseñas similares a una consulta dada, útil para atención al cliente o para investigación de mercado, sin depender de coincidencia exacta de palabras.
- Etiquetado asistido para anotadores humanos: el modelo propone temáticas y un humano las valida, acelerando la construcción de datasets etiquetados propios con un coste de inferencia mínimo.
- Filtrado previo en pipelines de moderación: las reseñas que caen en temáticas críticas (por ejemplo, seguridad o fraude, si están entre las 20 clases) se marcan para revisión humana inmediata, mientras el resto sigue un flujo automatizado.
- Clasificación en entornos con recursos limitados: al ocupar 0,1 GB y ser cuantizable, puede desplegarse en contenedores pequeños, funciones serverless o dispositivos edge donde un modelo mayor no cabría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (33,36 M de parámetros × 4 bytes ≈ 134 MB de pesos, más activaciones y overhead del runtime); en fp16, aproximadamente 67 MB de pesos. Con lotes grandes, la memoria de activaciones domina y puede requerir 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una NVIDIA T4, RTX 3060 o superior es más que suficiente. Para alto throughput, una A10G o L4 permiten procesar lotes grandes con latencia baja.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con PyTorch, `sentence-transformers` (si se usa como encoder de frases), ONNX Runtime para inferencia optimizada, `optimum` para exportación, y servicios de inferencia como Hugging Face Inference Endpoints o Text Embeddings Inference (TEI) para servir embeddings a escala. `llama.cpp` y `Ollama` no son aplicables porque no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la documentación. Como referencia orientativa no verificada, un encoder BERT-small en una GPU moderna suele procesar cientos de frases por segundo con lotes de 32-64; en CPU, decenas por segundo. Estos valores deben medirse en el entorno objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CXPilot topic tagger | 33,36 M | no disponible | Encoder BERT fine-tuned para clasificación de quejas | no disponible | Hugging Face (repo público) |
| BAAI/bge-small-en-v1.5 | 33,36 M | 512 tokens | Encoder de embeddings de propósito general | MIT | Hugging Face |
| `all-MiniLM-L6-v2` (sentence-transformers) | 22,7 M | 256 tokens | Encoder de embeddings de propósito general | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased` | 66 M | 512 tokens | Encoder BERT destilado, base para fine-tuning | Apache 2.0 | Hugging Face |

La comparación con la base `bge-small-en-v1.5` es la más directa: comparten arquitectura y número de parámetros, pero el modelo de CXPilot añade un fine-tuning específico para temáticas de queja, a costa de perder generalidad y de no declarar licencia. Frente a `all-MiniLM-L6-v2`, el modelo de CXPilot es algo mayor y está especializado, mientras que MiniLM es más ligero y de propósito general con licencia permisiva. `distilbert-base-uncased` duplica los parámetros y sirve como base genérica, no como clasificador de temáticas. No se dispone de métricas comparativas de rendimiento para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al entrenarse con etiquetas generadas por Claude sobre reseñas, el modelo puede heredar sesgos del etiquetador y del dominio de las reseñas utilizadas, que no se describe.
- Riesgo de alucinación: bajo en sentido estricto (no genera texto), pero puede producir clasificaciones erróneas o asignar temáticas con alta confianza a frases ambiguas. Los umbrales de la aplicación son la principal salvaguarda y deben calibrarse con datos propios.
- Limitaciones de contexto o idioma: la model card no declara idiomas; la base `bge-small-en-v1.5` está orientada al inglés. El rendimiento en castellano u otros idiomas es desconocido y probablemente inferior.
- Restricciones de licencia para uso comercial: la licencia no está declarada, lo que impide asumir permisos de uso comercial. Es necesario contactar con el autor o verificar el repositorio CXPilot antes de un despliegue en producción.
- Dependencia de un artefacto externo: la cabeza de clasificación y los umbrales viven en `backend/intelligence/topic_model.json` del repositorio CXPilot; sin ese fichero, el encoder por sí solo no clasifica. La reproducibilidad depende de que ese repositorio sea accesible y estable.
- Falta de evaluación publicada: no hay métricas de precisión, recall, F1 ni matrices de confusión, ni información sobre el desbalance de las 20 clases. Cualquier afirmación de calidad debe validarse empíricamente.
- Mantenimiento incierto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y una única actualización; no hay garantía de soporte o evolución.
- Uso previsto acotado: está diseñado para temáticas de queja en reseñas; aplicarlo a otros dominios (por ejemplo, correos internos o documentación técnica) sin reentrenamiento puede degradar el rendimiento de forma significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ammu0709/cxpilot-topic-tagger
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Repositorio CXPilot (referenciado en la model card, ruta `backend/intelligence/topic_model.json`): no se proporciona URL en la información disponible.
- Paper de BGE (referencia de la base): no disponible en la información proporcionada.
- Demo o espacio de inferencia: no disponible.
