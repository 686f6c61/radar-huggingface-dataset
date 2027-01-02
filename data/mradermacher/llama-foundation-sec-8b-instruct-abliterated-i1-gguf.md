# mradermacher/Llama-Foundation-Sec-8B-Instruct-abliterated-i1-GGUF

## Resumen

Llama-Foundation-Sec-8B-Instruct-abliterated-i1-GGUF es una colección de cuantizaciones GGUF (formato i1, generadas con matriz de importancia/imatrix) del modelo JohnnyBravo-007/Llama-Foundation-Sec-8B-Instruct-abliterated, publicada por mradermacher. El modelo base es un Llama de 8B parámetros orientado a seguridad y ajustado con instrucciones, del que se ha eliminado parcialmente el comportamiento de rechazo ("abliteration"), y que conserva el etiquetado de seguridad y "reproducible" en la model card. Esta publicación es una réplica de solo pesos cuantizados para inferencia local, no un modelo nuevo: no incluye entrenamiento propio ni cambios arquitectónicos respecto al modelo base. Es relevante para desarrolladores que necesiten ejecutar el modelo en hardware de consumo, en CPU o en entornos con GGUF (llama.cpp, Ollama, etc.), con opciones desde 3,3 GB hasta versiones de mayor calidad.

La información disponible no incluye arquitectura detallada, longitud de contexto, composición del dataset ni datos de benchmarks del modelo base, por lo que esos apartados se documentan como "no disponible". El único dato de tamaño confirmado es el número de parámetros de los pesos completos en metadatos del Hub: 8.031.309.888 (≈8B). El repositorio ocupa 93,8 GB, lo que refleja el conjunto de múltiples cuantizaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Llama (transformer denso), según las etiquetas del modelo; detalles de capas y atención no disponibles |
| Parametros totales | 8.031.309.888 (≈8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF i1 con imatrix: Q2_K, IQ3_XXS, IQ3_M, Q4_K_S, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S (según listado interno de quants de la model card) |
| Idiomas soportados | en (inglés) |
| Licencia | other (no se detallan los términos en la información disponible) |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en formato compatible con transformers |

## Arquitectura y entrenamiento

El modelo del que se deriva esta publicación es un Llama de 8B parámetros, arquitectura transformer densa, ajustado para instrucciones ("Instruct") y etiquetado con el sufijo "abliterated", lo que indica que se ha aplicado una técnica de abliteration para reducir la tasa de rechazos del modelo. El propietario del modelo base es JohnnyBravo-007 y la model card lo etiqueta como "security", "heretic", "uncensored", "decensored", "abliterated" y "reproducible".

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de alineamiento (RLHF, DPO, etc.) ni detalles sobre la metodología exacta de abliteration utilizada. Esta publicación de mradermacher no ha entrenado el modelo: únicamente ha cuantizado el modelo base a formato GGUF con técnicas i1 (imatrix) y weighted quants, según indica la model card. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés (pipeline "conversational" según etiquetas).
- Modelo ajustado con instrucciones ("Instruct"), pensado para interacción en diálogo.
- Comportamiento "abliterated": se reduce el rechazo por parte del modelo, orientado a usos de seguridad/red team y contenido no filtrado.
- Etiquetado como "security" y "reproducible" en la model card; no se detallan capacidades concretas adicionales.
- No hay información sobre tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código ni capacidades multimodales en la información disponible.

## Casos de uso

- Red teaming y evaluación de seguridad: el modelo está etiquetado como "security" y "abliterated", por lo que es adecuado para pruebas controladas de robustez y de respuesta ante prompts adversariales en entornos autorizados.
- Generación de texto en local: las cuantizaciones GGUF permiten ejecutar un modelo de 8B en equipos domésticos con llama.cpp, Ollama o similares, sin necesidad de GPU de datacenter.
- Investigación sobre abliteration: permite reproducir y comparar el comportamiento del modelo antes y después de aplicar esta técnica, usando las distintas cuantizaciones publicadas.
- Experimentación en entornos con recursos limitados: las versiones Q2_K (3,3 GB) e IQ3_XXS (3,4 GB) permiten ejecutar el modelo en equipos con poca VRAM o en CPU, a costa de una mayor pérdida de calidad.
- Despliegue en pipelines de CI/CD o servicios internos: las versiones Q4_K_S (4,8 GB) o superiores ofrecen un equilibrio entre tamaño y calidad para aplicaciones de generación de texto en inglés.
- Desarrollo de aplicaciones conversacionales en inglés: el modelo es "Instruct" y conversacional, adecuado para prototipos de chatbots o asistentes en inglés, siempre que se evalúen sus sesgos y la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización):
  - Q2_K (3,3 GB) e IQ3_XXS (3,4 GB): alrededor de 4 GB de VRAM o menos, aptas para GPUs de gama baja y ejecución en CPU con RAM suficiente.
  - IQ3_M (3,9 GB): en torno a 4-5 GB de VRAM.
  - Q4_K_S (4,8 GB): alrededor de 5-6 GB de VRAM; cabe en RTX 3060 12 GB, RTX 4060 8 GB (justo) y tarjetas similares.
  - Cuantizaciones de mayor tamaño listadas en la model card (Q6_K, IQ4_XS, Q5_K_M, etc.): requieren progresivamente más memoria, hasta valores no especificados para las versiones más grandes.
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible; por tamaño de las cuantizaciones, son viables GPUs consumer como RTX 3060/4060/4090 para las versiones de 3-6 GB, y GPUs de datacenter (A100, H100) para versiones mayores o mayor concurrencia.
- ¿Cabe en consumer GPU? Sí, las versiones Q2_K, IQ3_XXS, IQ3_M y Q4_K_S caben en GPUs consumer de 6-8 GB de VRAM o más.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; la model card menciona también compatibilidad con endpoints ("endpoints_compatible" en etiquetas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Foundation-Sec-8B-Instruct-abliterated-i1-GGUF (este) | ≈8B | No disponible | No disponible | other | Hugging Face, GGUF i1 |
| JohnnyBravo-007/Llama-Foundation-Sec-8B-Instruct-abliterated (base) | ≈8B | No disponible | No disponible | other | Hugging Face, formato transformers |
| mradermacher/Llama-Foundation-Sec-8B-Instruct-abliterated-GGUF (quants estáticas) | ≈8B | No disponible | No disponible | other | Hugging Face, GGUF estáticas |
| Otros modelos 8B de la familia Llama | ≈8B | No disponible | No disponible | No disponible | No disponible |

No hay datos de rendimiento ni de modelos comparables adicionales en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo en inglés y derivado de Llama, se esperan sesgos del corpus de entrenamiento (no verificados).
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto o idioma: idioma soportado únicamente en inglés; longitud de contexto no disponible.
- Licencia "other": no se especifican los términos, por lo que es necesario consultar la licencia del modelo base antes de cualquier uso comercial.
- Advertencia de contenido: el modelo está etiquetado como "uncensored", "decensored" y "abliterated"; el abliteration reduce los rechazos del modelo, lo que puede aumentar la probabilidad de generar contenido inapropiado o peligroso. No debe desplegarse sin filtros adicionales en producción orientada al público.
- Las cuantizaciones de baja precisión (Q2_K, IQ1_S, IQ2_XXS, etc.) degradan la calidad de forma significativa; para producción conviene usar Q4_K_S o superior.
- Esta publicación contiene solo pesos cuantizados y no incluye tokenizer, configuración ni documentación sobre el entrenamiento del modelo base.
- El repositorio tiene 93,8 GB, por lo que la descarga completa del conjunto de cuantizaciones puede ser innecesaria; conviene elegir una sola variante.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/mradermacher/Llama-Foundation-Sec-8B-Instruct-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/JohnnyBravo-007/Llama-Foundation-Sec-8B-Instruct-abliterated
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Llama-Foundation-Sec-8B-Instruct-abliterated-GGUF
- Resumen y lista de descargas (enlace de la model card): https://hf.tst.eu/model#Llama-Foundation-Sec-8B-Instruct-abliterated-i1-GGUF
- Guía de uso de GGUF (referencia de la model card, TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Info y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
- Términos de licencia del modelo base: no disponible
