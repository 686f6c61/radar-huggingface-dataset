# mradermacher/raiw-text-rewriter-4b-GGUF

## Resumen

raiw-text-rewriter-4b es un modelo de reescritura de texto y transferencia de estilo factual, desarrollado por wiltodelta y cuantizado a formato GGUF por mradermacher. Su propósito es reescribir textos preservando los hechos pero alterando el estilo, con un caso de uso declarado explícito: la eliminación de marcas de agua de IA ("ai-watermark-removal"). Está construido sobre una base Qwen3.5, según las etiquetas de la model card, y se ha afinado mediante DPO (Direct Preference Optimization).

Con 4.205.751.296 parámetros totales (aproximadamente 4,2 mil millones), se posiciona como un modelo compacto orientado a despliegue local y a tareas de post-procesado de texto. Soporta nueve idiomas (inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Este repositorio concreto contiene únicamente las cuantizaciones estáticas en GGUF del modelo base, con un conjunto de variantes que abarcan desde Q2_K (2,1 GB) hasta f16 (8,5 GB). Es relevante para quienes necesiten ejecutar el modelo en hardware de consumo mediante llama.cpp u Ollama, sin depender de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5, según etiquetas de la model card) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura transformer derivada de Qwen3.5, según las etiquetas declaradas en la model card. El proceso de ajuste incluye una fase de DPO (Direct Preference Optimization), lo que indica un entrenamiento con pares de preferencias para alinear la salida hacia el estilo de reescritura deseado. La tarea principal es la transferencia de estilo factual: reescribir un texto conservando su contenido semántico mientras se modifica su forma.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni detalles sobre posibles innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El repositorio aquí documentado es una cuantización estática del modelo base `wiltodelta/raiw-text-rewriter-4b`; el autor de las cuantizaciones (mradermacher) indica que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicación.

## Capacidades

- Reescritura de texto con preservación de hechos (factual style transfer).
- Eliminación de marcas de agua de IA en textos generados, según declara el autor.
- Generación de texto conversacional (etiqueta `conversational`).
- Capacidades multilingües en nueve idiomas: inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Humanización de textos generados por IA: el modelo reescribe borradores producidos por otros modelos para reducir patrones estilísticos detectables, útil en flujos editoriales que requieren un tono más natural.
- Normalización de estilo en pipelines de contenido: integrado como paso de post-procesado, transforma textos de distintas fuentes a un registro homogéneo antes de su publicación.
- Reescritura multilingüe de documentación: con soporte para nueve idiomas, permite adaptar el estilo de manuales y guías sin alterar los datos técnicos.
- Preprocesado para detección de plagio o atribución: al reescribir preservando hechos, sirve para generar variantes controladas que prueben la robustez de sistemas de detección.
- Despliegue local en estaciones de trabajo: con cuantizaciones desde 2,1 GB (Q2_K), cabe en equipos sin GPU dedicada mediante llama.cpp, adecuado para tareas por lotes de reescritura.
- Filtrado y anonimización estilística: reescribe comunicaciones internas para eliminar huellas de autoría antes de compartirlas fuera de la organización.
- Generación de variantes A/B de copy: produce versiones alternativas de un mismo mensaje con estilo distinto para pruebas de marketing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB (Q2_K) hasta 8,5 GB (f16), según la tabla de cuantizaciones del autor.
- Cuantizaciones recomendadas por el autor: Q4_K_S (2,7 GB) y Q4_K_M (2,8 GB), marcadas como "fast, recommended".
- Calidad máxima: Q8_0 (4,6 GB) marcada como "fast, best quality"; Q6_K (3,6 GB) marcada como "very good quality".
- GPU de consumo: cualquier GPU con 4-6 GB de VRAM puede ejecutar las cuantizaciones Q4-Q5; las variantes Q2-Q3 caben en 3 GB o menos.
- GPU de datacenter: A100, H100 y similares no son necesarias para este tamaño; el modelo está pensado para hardware modesto.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo base usa transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| raiw-text-rewriter-4b | 4,2 B | No disponible | Apache 2.0 | GGUF / safetensors | Especializado en reescritura y eliminación de marcas de agua |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (aprox., según versión) | Apache 2.0 | safetensors / GGUF | Modelo generalista; requiere prompting para reescritura |
| Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | Llama 3.2 Community License | safetensors / GGUF | Generalista; licencia con restricciones de uso |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | safetensors / GGUF | Generalista; buen rendimiento en razonamiento |

Los datos de contexto y rendimiento de los modelos comparables provienen de sus respectivas fichas públicas y pueden variar según la versión; no se dispone de benchmarks del modelo raiw que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- El caso de uso declarado de eliminación de marcas de agua de IA puede tener implicaciones éticas y legales según la jurisdicción y el contexto de uso; conviene evaluar su conformidad con las políticas de la plataforma donde se despliegue.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas de reescritura no está cuantificado.
- Riesgo de alucinación inherente a los modelos de 4 B de parámetros; la preservación de hechos no está garantizada sin verificación posterior.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar su uso con documentos largos.
- El modelo base es una derivación de Qwen3.5; las limitaciones idiomáticas y de sesgo de esa familia pueden heredarse, aunque no se detallan en la información disponible.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad de la reescritura; el autor recomienda Q4_K_S o superiores.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las obligaciones de atribución y las políticas de contenido aplicables.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/raiw-text-rewriter-4b-GGUF
- Modelo base: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Página de descargas del cuantizador: https://hf.tst.eu/model#raiw-text-rewriter-4b-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
