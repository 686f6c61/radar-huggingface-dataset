# mradermacher/OAra-Instinct-2-0.8B-GGUF

## Resumen

OAra-Instinct-2-0.8B es un modelo de lenguaje conversacional de 752 millones de parámetros (aproximadamente 0,8B) desarrollado por OAraLabs y etiquetado por sus autores como un modelo de "system-1", orientado a tool calling y enrutado de agentes. Esta ficha corresponde a la redistribución en formato GGUF realizada por mradermacher, que publica cuantizaciones estáticas del modelo original para facilitar su ejecución en CPU y GPU de consumo mediante llama.cpp y derivados.

El interés de esta ficha reside en que el repositorio GGUF permite ejecutar un modelo conversacional de menos de 1B de parámetros con cuantizaciones de entre 0,5 y 0,9 GB, lo que lo hace viable en portátiles y en entornos con recursos limitados. La arquitectura de tipo "system-1" sugiere un enfoque de respuesta rápida y de baja latencia orientado a tareas de clasificación, selección y llamada a herramientas, más que a razonamiento largo.

La información disponible es limitada: la model card del repositorio GGUF no documenta la arquitectura interna, los datos de entrenamiento, la longitud de contexto ni benchmarks. Todos esos datos se marcan como "no disponible" en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como "system-1" en metadatos) |
| Parametros totales | 752.393.024 (aproximadamente 0,8B) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

Además, los metadatos del Hub indican un tamaño de repositorio de 7,5 GB, que incluye todas las variantes cuantizadas y el f16. La model card indica que no parece haber cuantizaciones ponderadas/imatrix disponibles por parte de este autor en el momento de la publicación.

## Arquitectura y entrenamiento

No se proporciona información detallada sobre la arquitectura interna del modelo en la documentación disponible. Los metadatos describen el modelo como "system-1", un término que en la literatura de IA se asocia a sistemas de razonamiento rápido e intuitivo, en contraste con los sistemas de razonamiento deliberativo ("system-2"). También figura una etiqueta de modelo base (`OAraLabs/OAra-Instinct-2-0.8B`), lo que indica que esta publicación es una cuantización derivada y no un entrenamiento propio.

Los datos de entrenamiento (volumen de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card del repositorio GGUF no detalla innovaciones técnicas como atención lineal o decodificación especulativa. Lo único relevante en el proceso de conversión es el uso de `quantize_version: 2` y `output_tensor_quantised: 1`, según los comentarios incluidos en la model card.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational`.
- Soporte de tool calling (llamada a herramientas), etiqueta explícita `tool-calling`.
- Enrutado de agentes (agent routing), etiqueta `agent-routing`.
- Perfil de respuesta rápida de tipo "system-1", orientado a decisiones de baja latencia.
- Uso en inglés como único idioma documentado.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutado de peticiones a agentes: el modelo puede emplearse como clasificador/selector que decide qué agente o herramienta debe atender una petición entrante, aprovechando la etiqueta `agent-routing` y su perfil de baja latencia.
- Selección de herramientas en pipelines de automatización: dado un conjunto de funciones disponibles, el modelo puede elegir la función adecuada y emitir la llamada en formato estructurado gracias a su soporte de tool calling.
- Copiloto de bajo consumo en local: con cuantizaciones Q4_K_M de 0,6 GB, puede ejecutarse en un portátil sin GPU dedicada mediante llama.cpp, ofreciendo asistencia conversacional básica sin conexión.
- Clasificación de intenciones en sistemas de soporte: sirve como primera etapa de un pipeline de atención al cliente, determinando la categoría de la consulta antes de derivarla a un modelo mayor.
- Prototipado rápido de flujos agénticos: su reducido tamaño permite iterar sobre diseños de orquestación de agentes sin los costes de inferencia de modelos de 7B o superiores.
- Evaluación y pruebas de integración de tool calling: puede integrarse en baterías de test de sistemas que requieren validar la emisión y el parseo de llamadas a funciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5–0,7 GB en cuantizaciones Q2_K a Q4_K_M; alrededor de 0,9 GB en Q8_0 y 1,6 GB en f16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve para las cuantizaciones más pequeñas; no requiere A100 ni H100 para operar, ya que el modelo cabe holgadamente en tarjetas de gama media como RTX 3060 o superiores.
- Cabe en GPU de consumo: sí, en todas las RTX actuales y en GPUs integradas con memoria compartida suficiente; las cuantizaciones Q4_K_S y Q4_K_M de 0,6 GB son las recomendadas por el autor.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los metadatos incluyen la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| OAra-Instinct-2-0.8B (GGUF, esta ficha) | 0,75B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| OAraLabs/OAra-Instinct-2-0.8B (original) | 0,75B | no disponible | Apache 2.0 | no disponible | Hugging Face |
| Alternativas de ~0,5–1B orientadas a tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible modelos comparables de forma rigurosa; la comparación con alternativas de la misma categoría queda pendiente de datos oficiales de benchmarks y contexto.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo entrenado principalmente en inglés, es probable que presente sesgos propios de los corpus en ese idioma.
- Riesgo de alucinación: no cuantificado; en modelos de menos de 1B el riesgo de emitir llamadas a funciones inexistentes o argumentos mal formados es relevante en producción.
- Limitaciones de contexto e idioma: solo se declara inglés (`en`); la longitud de contexto no está documentada, lo que impide garantizar conversaciones multi-turno largas.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial, modificación y redistribución con atribución y aviso de cambios; conviene conservar el aviso de licencia al redistribuir las cuantizaciones.
- Caveats para producción: el repositorio es una cuantización de terceros (mradermacher) y no la publicación oficial de OAraLabs; no hay cuantizaciones ponderadas/imatrix disponibles según el autor, y la calidad de las cuantizaciones bajas (Q2_K, Q3_K_M) es inferior a la de Q4_K_M o superiores.
- Los metadatos indican 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria documentada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OAra-Instinct-2-0.8B-GGUF
- Modelo base original: https://huggingface.co/OAraLabs/OAra-Instinct-2-0.8B
- Página de resumen de cuantizaciones del autor: https://hf.tst.eu/model#OAra-Instinct-2-0.8B-GGUF
- Guía de uso de GGUF (referencia citada en la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
