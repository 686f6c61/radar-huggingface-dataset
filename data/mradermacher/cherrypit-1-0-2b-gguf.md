# mradermacher/CherryPit-1.0-2B-GGUF

## Resumen

CherryPit-1.0-2B es un modelo de lenguaje pequeno (SLM) de aproximadamente 2.516 millones de parametros, desarrollado por DRUPEs y distribuido en formato GGUF por mradermacher. Esta orientado a tareas de generacion de codigo, matematicas, razonamiento y tool calling, con un enfasis explicito en despliegue on-device. La model card lo etiqueta con el tag `minicpm`, lo que sugiere que su arquitectura deriva de la familia MiniCPM, aunque no se detalla la arquitectura exacta en la informacion disponible.

El repositorio que nos ocupa es una coleccion de cuantizaciones estaticas GGUF del modelo base `DRUPEs/CherryPit-1.0-2B`, generadas por mradermacher. No se trata de un modelo nuevo, sino de una redistribucion optimizada para inferencia local con llama.cpp y herramientas compatibles. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

Su relevancia actual radica en la combinacion de un tamano muy reducido (apto para GPUs de consumo e incluso CPU) con capacidades declaradas de razonamiento y tool calling, lo que lo posiciona como candidato para agentes ligeros y asistentes embebidos donde el coste por inferencia y la latencia son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como `minicpm`, probablemente transformer derivado de MiniCPM) |
| Parametros totales | 2.516.756.480 (~2,52 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base probablemente en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. El tag `minicpm` en la model card sugiere que CherryPit-1.0-2B deriva de la familia MiniCPM, conocida por usar transformers densos con tecnicas de escalado eficiente y entrenamiento sobre datasets mixtos de codigo, matematicas y texto general. Sin embargo, no se confirma explicitamente ni se aportan detalles sobre numero de capas, dimensiones ocultas, mecanismo de atencion ni tipo de positional encoding.

Tampoco se especifican los datos de entrenamiento: no hay informacion sobre el numero de tokens, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o instruction tuning. El repositorio de mradermacher es unicamente una redistribucion cuantizada; los detalles de entrenamiento corresponderian al autor original (DRUPEs) en el repositorio base, que no forma parte de la informacion proporcionada. Las cuantizaciones son estaticas (no ponderadas/imatrix), segun indica el propio autor de las mismas.

## Capacidades

- Generacion de codigo: el modelo esta etiquetado con `code` y `coding`, lo que indica entrenamiento o ajuste orientado a tareas de programacion.
- Razonamiento matematico: tags `math` y `reasoning` sugieren capacidad para resolver problemas aritmeticos y de logica.
- Tool calling / function calling: tag explicito `tool-calling`, lo que implica soporte para invocar herramientas externas en flujos de agente.
- Razonamiento multi-paso: el tag `reasoning` apunta a capacidad de descomponer problemas, aunque no se detalla si emplea etiquetas think.
- Despliegue on-device: tag `on-device` y el reducido tamano (2,5B) lo hacen apto para dispositivos con recursos limitados.
- Conversacional: tag `conversational`, lo que indica formato de chat multi-turno.
- Multilingue: limitado a ingles segun el campo `language`.

## Casos de uso

- Asistente de codigo en IDE local: con 2,5B parametros y cuantizacion Q4_K_M (1,7 GB), puede ejecutarse en un portatil con GPU integrada para autocompletar funciones, explicar fragmentos y sugerir correcciones sin enviar codigo a la nube.
- Agente ligero con tool calling: su soporte declarado de function calling permite integrarlo en pipelines donde el modelo decide que API invocar (por ejemplo, consultas a bases de datos o servicios REST) en entornos con presupuesto de memoria minimo.
- Tutor de matematicas embebido: el tag `math` sugiere uso en aplicaciones educativas offline que resuelven problemas paso a paso en dispositivos sin conectividad.
- Automatizacion de tareas de razonamiento en edge: en dispositivos IoT o Raspberry Pi con llama.cpp, puede realizar clasificacion, extraccion de datos y razonamiento simple sobre texto en ingles.
- Prototipado rapido de pipelines de agentes: al ser Apache 2.0 y caber en una GPU de consumo, sirve para validar arquitecturas de agentes antes de migrar a modelos mayores.
- Generacion de scripts y snippets en CI/CD: puede integrarse en herramientas de linea de comandos para generar scripts de shell o Python a partir de descripciones en lenguaje natural, con latencia baja en CPU.
- Chat de soporte tecnico en ingles: su naturaleza conversacional y su tamano permiten desplegarlo en contenedores pequenos para respuestas de primer nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~1,1 GB
  - Q4_K_M: ~1,7 GB
  - Q5_K_M: ~1,9 GB
  - Q6_K: ~2,2 GB
  - Q8_0: ~2,8 GB
  - f16: ~5,1 GB
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre para cuantizaciones Q4/Q5 (GTX 1650, RTX 3050, RTX 4060, etc.). Para f16 se recomienda 6 GB o mas (RTX 2060 en adelante).
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna e incluso en iGPUs con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion de GGUF), LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con APIs tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano, se espera throughput alto en GPU de consumo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CherryPit-1.0-2B (este) | ~2,52B | No disponible | Apache 2.0 | GGUF | Enfocado en codigo, math, tool calling, on-device |
| Qwen2.5-Coder-1.5B | ~1,5B | 32K (segun model card publica) | Apache 2.0 | safetensors, GGUF | Especializado en codigo, muy popular |
| Gemma-2-2B | ~2,6B | 8K | Gemma license | safetensors, GGUF | Modelo general de Google, licencia restrictiva |
| MiniCPM-2B | ~2,4B | 4K (segun model card publica) | Apache 2.0 | safetensors, GGUF | Base probable de este modelo |

Nota: los datos de contexto y rendimiento de los modelos comparados provienen de sus model cards publicas y no de la informacion proporcionada en esta ficha; se incluyen como referencia orientativa. No se dispone de benchmarks comparativos directos.

## Limitaciones y advertencias

- Solo soporta ingles: el campo `language` indica unicamente `en`, por lo que su rendimiento en castellano u otros idiomas sera limitado.
- Riesgo de alucinacion: como todo SLM de 2,5B, la tasa de alucinacion en tareas de razonamiento complejo o codigo es mayor que en modelos de mayor tamano; requiere validacion en produccion.
- Contexto desconocido: no se especifica la longitud de contexto, lo que impide garantizar conversaciones largas o documentos extensos.
- Cuantizaciones estaticas: el autor indica que no hay cuantizaciones ponderadas/imatrix, lo que puede implicar una perdida de calidad algo mayor en cuantizaciones bajas (Q2_K, Q3_K_S) frente a alternativas imatrix.
- Sesgos: no se documentan sesgos conocidos; al entrenarse probablemente sobre datos web en ingles, heredara sesgos presentes en esos corpus.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia del modelo base original por si hubiera condiciones adicionales no reflejadas en el repositorio cuantizado.
- Sin garantias de soporte: el repositorio es una redistribucion de un tercero (mradermacher); el mantenimiento y las actualizaciones dependen del autor original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CherryPit-1.0-2B-GGUF
- Modelo base: https://huggingface.co/DRUPEs/CherryPit-1.0-2B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#CherryPit-1.0-2B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
