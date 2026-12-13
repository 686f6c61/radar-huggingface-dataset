# mradermacher/Web-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Web-Qwen3.5-9B-Uncensored-GGUF es la versión cuantizada en formato GGUF del modelo Web-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six y convertido a GGUF por mradermacher. Se trata de un modelo multimodal (VLM) de aproximadamente 8.950 millones de parámetros, construido sobre la arquitectura de la familia Qwen 3.5, y especializado según sus etiquetas en desarrollo web, frontend, WebGL y three.js. La versión que nos ocupa es una variante "abliterated" o "uncensored", es decir, con las capas de rechazo mitigadas mediante técnicas de abliteration, orientada a un comportamiento de "zero-refusal" o "dual-mode-uncensored".

El modelo resuelve el problema de generar código y contenido web sin las restricciones de rechazo típicas de los modelos alineados de forma convencional, lo que resulta útil en entornos de desarrollo donde las negativas del modelo interrumpen flujos de trabajo legítimos. El repositorio GGUF incluye tanto los pesos del modelo de lenguaje en múltiples cuantizaciones (desde Q2_K hasta f16) como los ficheros mmproj necesarios para el procesamiento multimodal (visión), lo que permite desplegarlo en llama.cpp y entornos compatibles.

La relevancia de esta ficha radica en que combina tres factores poco habituales en un mismo paquete: un tamaño de 9B apto para hardware de consumo, capacidades multimodales y una licencia Apache 2.0 permisiva. No obstante, conviene señalar que la información pública disponible es escasa y proviene mayoritariamente de las etiquetas y metadatos del repositorio, no de una model card técnica detallada del autor original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en la familia Qwen 3.5; detalles internos no disponibles |
| Parámetros totales | 8.953.803.264 (≈8,95B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | en, zh (según model card y metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de su pertenencia a la familia Qwen 3.5 y su naturaleza multimodal (etiquetas "multimodal" y "vlm", más la presencia de ficheros mmproj que confirman un codificador visual acoplado al modelo de lenguaje). El número de parámetros (8,95B) es coherente con un modelo denso de tamaño 9B, aunque no se confirma si emplea mezcla de expertos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de alineación (RLHF/DPO).

La innovación técnica destacable es el proceso de abliteration aplicado por el autor original, que elimina o atenúa la dirección de rechazo en el espacio de activaciones, dando lugar a un modelo "uncensored" con comportamiento de "zero-refusal". Las etiquetas "dual-mode-uncensored" y "post-trained" sugieren un post-entrenamiento específico para mantener capacidades tras la abliteration. No se dispone de más detalle técnico sobre dicho procedimiento.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Generación de código, con especial énfasis en desarrollo web, frontend, WebGL y three.js según las etiquetas del repositorio.
- Procesamiento multimodal de imágenes (visión) mediante los ficheros mmproj incluidos.
- Comportamiento "uncensored" / "zero-refusal": menor probabilidad de rechazar peticiones que los modelos alineados convencionalmente.
- Modo dual de respuesta según la etiqueta "dual-mode-uncensored" (los detalles concretos del modo no están documentados).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.

## Casos de uso

- Desarrollo de frontend y componentes web: el modelo puede generar HTML, CSS y JavaScript para interfaces, aprovechando su especialización declarada en frontend y su tamaño de 9B, que permite iterar rápido en local.
- Prototipado de escenas 3D con three.js y WebGL: dado el etiquetado específico del modelo, es adecuado para generar código de escenas, shaders y lógica de renderizado en el navegador.
- Asistencia de código sin interrupciones por rechazo: en pipelines de generación automática de código donde las negativas del modelo rompen el flujo, la variante uncensored reduce las interrupciones en tareas legítimas.
- Análisis de capturas de pantalla o maquetas: gracias al componente multimodal (mmproj), puede recibir imágenes de diseños y generar código de interfaz correspondiente.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (5,8 GB) y Q5_K_M (6,6 GB) permiten ejecutarlo en GPUs de consumo con 8-12 GB de VRAM mediante llama.cpp.
- Experimentación en investigación sobre alineación y abliteration: sirve como caso de estudio de cómo el post-entrenamiento y la eliminación de la dirección de rechazo afectan al comportamiento del modelo.
- Generación de documentación técnica bilingüe inglés-chino para proyectos web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~4,0 GB
  - Q3_K_M: ~4,8 GB
  - Q4_K_M: ~5,8 GB
  - Q5_K_M: ~6,6 GB
  - Q6_K: ~7,5 GB
  - Q8_0: ~9,6 GB
  - f16: ~18,0 GB
- Componente multimodal adicional: mmproj-Q8_0 (~0,7 GB) o mmproj-f16 (~1,0 GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 para cuantizaciones altas; A100/H100 para f16 o despliegues con mucho contexto.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M o Q5_K_M en tarjetas de 8-12 GB; Q8_0 requiere ~10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), servidores compatibles con la API de endpoints (etiqueta "endpoints_compatible"); vLLM y TGI no soportan GGUF de forma nativa generalizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored (este) | ~8,95B | no disponible | Sí (mmproj) | Apache 2.0 | Uncensored/abliterated, especializado en web |
| Qwen2.5-Coder-7B | ~7,6B | 32K (típico) | No | Apache 2.0 | Referencia en código, sin componente visual |
| Llama-3.1-8B-Instruct | ~8B | 128K | No | Llama 3.1 Community | Alineado, multilingüe amplio, sin visión |
| Qwen2-VL-7B | ~8,3B | no disponible | Sí | Apache 2.0 | VLM oficial de referencia, alineado |

La comparación se ofrece a título orientativo: los datos de contexto y benchmarks del modelo objeto de esta ficha no están disponibles, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- La información técnica publicada es escasa: no hay model card detallada del autor original ni datos de entrenamiento, contexto o benchmarks.
- El proceso de abliteration puede degradar capacidades generales y aumentar la probabilidad de contenido inapropiado; no se recomienda su uso en producción orientada al público sin filtros adicionales.
- Riesgo de alucinación inherente a modelos de 9B, especialmente en tareas de razonamiento complejo o datos factuales.
- Idiomas limitados a inglés y chino según los metadatos; el rendimiento en castellano no está garantizado.
- Aunque la licencia es Apache 2.0, el modelo base y sus datos de entrenamiento pueden arrastrar obligaciones adicionales no documentadas; conviene revisar la licencia del modelo original antes de un uso comercial.
- El comportamiento "uncensored" puede entrar en conflicto con políticas de uso aceptable en plataformas cloud y con requisitos regulatorios.
- Al ser una cuantización GGUF, existe pérdida de calidad respecto a f16, más acusada en Q2_K y Q3_K_S.
- No se dispone de información sobre tool calling ni soporte de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Web-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Web-Qwen3.5-9B-Uncensored-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Web-Qwen3.5-9B-Uncensored-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
