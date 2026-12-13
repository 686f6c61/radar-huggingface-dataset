# mradermacher/Mage-VL-GGUF

## Resumen

Mage-VL es un modelo de lenguaje y visión (vision-language model) desarrollado por Microsoft, publicado originalmente en el repositorio `microsoft/Mage-VL`. Está disenado para tareas multimodales que combinan comprension de imagenes y video con generacion de texto, e incluye capacidades de comprension de video en streaming segun las etiquetas de su model card. Con aproximadamente 4.400 millones de parametros, se situa en el rango de los modelos pequenos y medianos, lo que lo hace viable para despliegue en hardware de consumo.

La version aqui documentada es una cuantizacion GGUF realizada por mradermacher, que permite ejecutar el modelo con llama.cpp y herramientas compatibles en equipos con recursos limitados. El repositorio ofrece un amplio abanico de cuantizaciones estaticas (desde Q2_K hasta f16) junto con el proyector multimodal (mmproj) necesario para el procesamiento de imagenes y video.

Su relevancia actual radica en la combinacion de tres factores: tamano contenido (4,4B parametros), licencia Apache 2.0 permisiva para uso comercial y soporte de video en streaming, una capacidad poco comun en modelos de este tamano. La disponibilidad de cuantizaciones GGUF facilita su evaluacion rapida por parte de desarrolladores e investigadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language model (transformers), multimodal con proyector mmproj |
| Parametros totales | 4.411.424.256 (aproximadamente 4,4B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

Segun la informacion disponible, Mage-VL es un modelo multimodal de tipo vision-language construido sobre una arquitectura transformer. El repositorio GGUF incluye un proyector multimodal separado (mmproj) en formatos Q8_0 y f16, lo que confirma la separacion entre el codificador visual y el modelo de lenguaje, un patron habitual en los VLM actuales. Las etiquetas del modelo indican capacidades de comprension de video y de video en streaming, lo que sugiere un entrenamiento orientado a secuencias visuales temporales ademas de imagenes estaticas.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal en la informacion proporcionada. El modelo base es `microsoft/Mage-VL`, y esta version es una cuantizacion estatica realizada por mradermacher; existe ademas una variante con cuantizaciones ponderadas/imatrix en `mradermacher/Mage-VL-i1-GGUF`.

## Capacidades

- Generacion de texto y comprension de imagenes (vision-language).
- Comprension de video, incluyendo video en streaming segun las etiquetas del modelo.
- Conversacion multimodal multi-turno (etiqueta `conversational`).
- Procesamiento de entradas visuales mediante el proyector mmproj.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de imagenes en aplicaciones de accesibilidad: el modelo puede describir el contenido de una imagen y responder preguntas sobre ella, integrándose en herramientas que asisten a personas con discapacidad visual.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes o fotogramas de video para detectar contenido inapropiado en plataformas, aprovechando el soporte multimodal y el tamano reducido para despliegue en servidores modestos.
- Comprension de video en streaming: el modelo puede procesar flujos de video continuos para tareas de vigilancia, monitorizacion o resumen de eventos en tiempo real, una capacidad poco frecuente en modelos de 4,4B.
- Asistente de documentacion tecnica: generacion de descripciones de diagramas, capturas de pantalla y graficos en documentacion, con la ventaja de poder ejecutarse en local con cuantizaciones Q4_K_M (2,8 GB).
- Prototipado rapido de pipelines multimodales: gracias a las cuantizaciones GGUF y a llama.cpp, un investigador puede desplegar el modelo en una estacion de trabajo con GPU de consumo para validar hipotesis antes de escalar a modelos mayores.
- Extraccion de informacion de imagenes en entornos con requisitos de privacidad: al poder ejecutarse completamente en local, es adecuado para procesar documentos escaneados o imagenes medicas sin enviar datos a servicios externos.
- Chatbot de atencion al cliente con soporte visual: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta capturas de pantalla o fotos de productos, aunque limitado al ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_M (2,8 GB de pesos), alrededor de 4-5 GB con Q8_0 (4,8 GB) y unos 9-10 GB con f16 (8,9 GB). Hay que anadir el proyector mmproj (0,5-0,8 GB) para tareas multimodales.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas de VRAM usando cuantizaciones Q4_K_M o inferiores. Las cuantizaciones Q2_K (1,9 GB) permiten incluso ejecucion en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion del GGUF), y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con aceleracion CUDA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mage-VL (esta ficha) | 4,4B | no disponible | Apache 2.0 | GGUF, safetensors | Video en streaming, solo ingles |
| Qwen2-VL-2B | 2B | 32K (segun documentacion publica) | Apache 2.0 | safetensors, GGUF | Multilingue, vision |
| InternVL2-2B | 2B | no disponible | MIT | safetensors | Vision-language |
| SmolVLM | 2B | no disponible | Apache 2.0 | safetensors, GGUF | Vision-language ligero |

La comparativa se ofrece a titulo orientativo; los datos de los modelos alternativos provienen de documentacion publica y no de la informacion proporcionada en esta ficha. Mage-VL destaca por su soporte de video en streaming, mientras que alternativas como Qwen2-VL ofrecen mayor cobertura multilingue.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; como todo modelo entrenado con datos web, es probable que herede sesgos de esos datos.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; la generacion de descripciones visuales puede contener detalles inexactos no presentes en la imagen o el video.
- Limitaciones de idioma: el modelo solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que dificulta planificar cargas de trabajo con entradas largas o videos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `microsoft/Mage-VL` y de los componentes visuales.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior. El repositorio tiene pocas descargas (625) y ningun like, por lo que la validacion comunitaria es escasa.
- Las cuantizaciones son estaticas; para mayor calidad puede considerarse la variante imatrix en `mradermacher/Mage-VL-i1-GGUF`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mage-VL-GGUF
- Modelo base: https://huggingface.co/microsoft/Mage-VL
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Mage-VL-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Mage-VL-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
