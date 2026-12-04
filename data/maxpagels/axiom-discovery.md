# maxpagels/axiom-discovery

## Resumen

Axiom Discovery es un modelo de descubrimiento causal para datos tabulares desarrollado por maxpagels (proyecto Liminal Planes). A diferencia de los modelos de lenguaje, su tarea es inferir la estructura causal entre variables de una tabla: dado un conjunto de columnas de datos observacionales (y opcionalmente intervencionales), etiqueta cada par de variables como `causes`, `caused_by`, `undirected`, `confounded` o `none`, con probabilidades asociadas, y ensambla el resultado en un grafo acíclico dirigido.

El modelo tiene 11,9 millones de parámetros y se distribuye en safetensors fp32 (48 MB, repo de 0,2 GB). Está entrenado para tablas de entre 2 y 50 variables (hasta 100 en datos simulados) y a partir de unas 256 filas, con soporte para valores ausentes y filas procedentes de experimentos conocidos (intervenciones). Su relevancia actual radica en que automatiza una tarea habitualmente manual y costosa en epidemiología, biología de sistemas o análisis de negocio: proponer hipótesis causales verificables a partir de datos observacionales en un único forward pass.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas. El modelo se instala como paquete Python (`axiom`) y se integra con pandas, devolviendo objetos consultables con relaciones, probabilidades y frames.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo específico de descubrimiento causal tabular, librería `axiom`) |
| Parámetros totales | 11.933.003 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada tabular de 2-50 variables y 256-2048 filas recomendadas |
| Tipos de cuantización | no disponible; pesos publicados en fp32 |
| Idiomas soportados | no aplica (datos tabulares, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 48 MB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (tipo de red, capas, mecanismo de atención o composición del dataset de entrenamiento). El modelo opera sobre tablas estandarizadas por columna y produce, para cada par de variables, una distribución de probabilidad sobre cinco tipos de relación causal. El resultado se decodifica en dos pasos: primero se decide si existe arista (mediante umbral Bayes-óptimo de F1 sobre `P(causes) + P(caused_by) + P(undirected)`, con guarda de grafo vacío, o MAP grueso de tres clases sobre `none`/`linked`/`confounded`), y después se orienta la arista si la dirección supera 0,5 de la probabilidad ligada y mantiene la aciclicidad del grafo.

El entrenamiento admite filas observacionales y filas de intervención etiquetadas, lo que permite aprovechar datos experimentales. Para tablas de más de 2048 filas, `discover` promedia las predicciones de 8 subconjuntos aleatorios de 2048 filas (configurable con `n_subsets`). No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO, por lo que no es posible detallarlos.

## Capacidades

- Descubrimiento causal sobre datos tabulares en un único forward pass.
- Clasificación de cada par de variables en cinco categorías: `causes`, `caused_by`, `undirected`, `confounded`, `none`, con probabilidades.
- Ensamblaje de un grafo acíclico dirigido a partir de las relaciones detectadas.
- Manejo de valores ausentes (NaN) en las tablas de entrada.
- Soporte de intervenciones: filas de experimentos conocidos etiquetadas por columna objetivo o mediante máscara booleana.
- Salida estructurada consultable: `relations`, `edges`, `relation(a, b)`, `to_frame()` y `to_frame(all_pairs=True)`.
- Procesamiento por subconjuntos para tablas grandes (más de 2048 filas), con predicciones por subconjunto para evaluar estabilidad.
- No es un modelo generativo de texto ni soporta tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Descubrimiento de hipótesis en biología de sistemas: dada una tabla de expresiones o concentraciones de proteínas (por ejemplo PKA, PKC, PIP3), el modelo propone qué variables se causan entre sí y cuáles comparten una causa oculta, generando hipótesis para validar en laboratorio.
- Epidemiología observacional: con datos de exposición, hábitos y resultados de salud, identificar pares confundidos (como helados y ahogamientos por una causa común) y separarlos de relaciones directas antes de estimar efectos causales.
- Análisis de negocio y marketing: sobre tablas de métricas de campañas, precios y ventas, priorizar qué variables parecen influir directamente en la conversión y cuáles son meras correlaciones.
- Diseño de experimentos: usar los pares `undirected` o de baja confianza como candidatos a intervención experimental, optimizando el coste de los ensayos.
- Identificación y estimación de efectos causales: alimentar pipelines de inferencia causal con un grafo candidato que sirva de base para ajustes y estimadores.
- Datos de sensores industriales o IoT: inferir dependencias causales entre variables de proceso (temperatura, presión, caudal) para diagnóstico de fallos y control.
- Integración en notebooks y pipelines de ciencia de datos: al funcionar con pandas y devolver DataFrames, encaja en flujos exploratorios de análisis sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU viable: el modelo tiene 11,9 M de parámetros y 48 MB de pesos fp32; el consumo de memoria crece con el número de variables (aproximadamente 1 GB en CPU con 100 variables y unos 3 GB con 200, según la model card).
- GPU no imprescindible; no se especifican GPU recomendadas en la información disponible.
- Cabe holgadamente en cualquier GPU de consumo, aunque no se detallan requisitos mínimos de VRAM.
- Despliegue mediante el paquete Python `axiom` (instalación desde el repositorio de Hugging Face); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput no disponibles; el coste principal es el procesamiento por subconjuntos en tablas grandes y el crecimiento de memoria con el número de variables.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Alternativas clásicas de descubrimiento causal (algoritmos como PC, GES o LiNGAM) no aparecen evaluadas ni mencionadas en la model card, por lo que no se ofrece comparación numérica.

## Limitaciones y advertencias

- Las aristas y, sobre todo, sus direcciones deben tratarse como hipótesis ordenadas que verificar con conocimiento de dominio, no como un veredicto.
- Por debajo de unas 100 filas los resultados dejan de ser fiables; se recomiendan 256 filas o más.
- Entrenado para 2-50 variables; más de 50 variables en datos reales no está probado, y la memoria crece rápidamente (unos 3 GB en CPU con 200 variables).
- Las filas de experimentos no etiquetadas actúan como causas ocultas y pueden producir aristas erróneas o invertidas; es obligatorio etiquetar todas las filas intervencionales.
- Solo detecta enlaces directos: en una cadena a -> b -> c, el par a, c se marca como `none`, y el grafo cambia según qué variables se incluyan en la tabla.
- En datos lineal-gaussianos la dirección puede no ser identificable y el par se etiqueta como `undirected`.
- Riesgo de alucinación de relaciones: el modelo puede proponer aristas con alta probabilidad que no se correspondan con la realidad; no se documentan sesgos específicos ni evaluación de calibración.
- No aplica a texto ni a datos no tabulares; no dispone de capacidades multilingües ni generativas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del proyecto y citar adecuadamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxpagels/axiom-discovery
- Página del proyecto: https://liminalplanes.com/axiom
- Repositorio del paquete (instalación): https://huggingface.co/liminalplanes/axiom-discovery
- Referencia arXiv citada en los tags: arxiv:2609.11897
