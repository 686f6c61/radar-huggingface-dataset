# mradermacher/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF es la distribución en formato GGUF del modelo multimodal Jumping-Omni-Qwen3.5-9B-Uncensored, desarrollado originalmente por el usuario master-is-six y cuantizado por mradermacher. Se trata de un modelo de visión-lenguaje (VLM) de aproximadamente 9.200 millones de parámetros construido sobre la arquitectura Qwen3.5, sometido a un proceso de "abliteration" (eliminación de rechazos) que da lugar a un comportamiento de "cero rechazo" y a un modo dual de respuesta. El paquete GGUF incluye además el proyector multimodal (mmproj) necesario para procesar imágenes.

El modelo está pensado para desarrolladores que necesitan un VLM de tamaño medio, ejecutable en hardware de consumo, con capacidades de generación de código, tool calling y razonamiento, pero sin las capas de rechazo habituales de los modelos alineados. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales. El repositorio contiene únicamente cuantizaciones estáticas, sin versiones ponderadas ni imatrix en el momento de su publicación.

La relevancia de esta ficha radica en que combina tres elementos poco frecuentes en un mismo paquete: multimodalidad, tamaño contenido (9B) y desactivación de rechazos. No obstante, la información pública disponible es muy limitada, por lo que numerosos datos técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basada en Qwen3.5; detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base original presumiblemente safetensors |

## Arquitectura y entrenamiento

El modelo base es un VLM de la familia Qwen3.5, con 9,2 mil millones de parámetros. La model card del repositorio GGUF no detalla la arquitectura interna (número de capas, dimensión de atención, mecanismo de atención, etc.), por lo que estos datos deben considerarse no disponibles. La presencia de archivos mmproj confirma que incorpora un proyector multimodal para el procesamiento de imágenes.

El proceso de "abliteration" indicado en las etiquetas implica la modificación de las direcciones de activación asociadas al rechazo, lo que produce un modelo "uncensored" con modo dual de respuesta. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento de imágenes (multimodal) mediante el proyector mmproj incluido.
- Generación de código, según las etiquetas del modelo.
- Tool calling / function calling.
- Razonamiento multi-paso y uso en agentes (etiqueta "post-trained").
- Comportamiento "cero rechazo" (zero-refusal) y modo dual uncensored.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en entornos de desarrollo para autocompletar y explicar código, ejecutándose en una GPU de consumo gracias a las cuantizaciones Q4_K_S (5,6 GB).
- Procesamiento de documentos con imágenes: al ser multimodal, permite extraer información de capturas, diagramas o formularios escaneados combinando el modelo principal con el mmproj.
- Automatización de agentes con tool calling: su soporte de function calling lo hace adecuado para pipelines que requieran invocar APIs externas de forma autónoma.
- Investigación sobre alineación y rechazo: el modo uncensored permite estudiar el comportamiento del modelo sin capas de rechazo, útil en entornos de investigación controlados.
- Despliegue en hardware limitado: las cuantizaciones Q2_K (4,1 GB) y Q3_K_S (4,5 GB) permiten ejecución en GPUs con 6-8 GB de VRAM.
- Prototipado rápido de aplicaciones VLM: la disponibilidad de múltiples cuantizaciones facilita probar distintos equilibrios calidad/tamaño antes de comprometerse con un despliegue.
- Generación de contenido multilingüe inglés-chino: para aplicaciones que requieran ambos idiomas sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~4,1 GB de pesos, más overhead; viable en GPUs de 6 GB.
  - Q3_K_S: ~4,5 GB; viable en GPUs de 6-8 GB.
  - Q4_K_S: ~5,6 GB; recomendada para GPUs de 8 GB.
  - Q5_K_M: ~6,5 GB (estimado); requiere 8-10 GB.
  - Q8_0: ~9-10 GB; requiere 12 GB o más.
  - f16: ~18,5 GB; requiere 24 GB o más.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para cuantizaciones altas; A100/H100 para f16 y despliegues concurrentes.
- Cabe en GPU de consumo: sí, en la mayoría de cuantizaciones Q2 a Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio; para el modelo completo en safetensors, vLLM o TGI (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables verificables en la información proporcionada. Se indica "no disponible" para una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El proceso de abliteration elimina las capas de rechazo, lo que puede producir contenido inapropiado, ofensivo o inseguro; no es apto para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo elevado de alucinación, agravado por la falta de datos de entrenamiento documentados.
- Soporte limitado a inglés y chino; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada; no se debe asumir una ventana amplia.
- Solo se ofrecen cuantizaciones estáticas; no hay versiones ponderadas ni imatrix disponibles en el momento de la publicación.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo uncensored puede conllevar riesgos legales y reputacionales según la jurisdicción y el caso de uso.
- No se documentan sesgos específicos, pero al derivar de Qwen3.5 es probable que herede sesgos de los datos de entrenamiento originales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Página de descargas del cuantizador: https://hf.tst.eu/model#Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- README de referencia sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
