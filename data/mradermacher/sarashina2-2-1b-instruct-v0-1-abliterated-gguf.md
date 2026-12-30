# mradermacher/sarashina2.2-1b-instruct-v0.1-abliterated-GGUF

## Resumen

`mradermacher/sarashina2.2-1b-instruct-v0.1-abliterated-GGUF` es la coleccion de cuantizaciones en formato GGUF de `pimolabs/sarashina2.2-1b-instruct-v0.1-abliterated`, un modelo de 1.407.538.944 parametros (aproximadamente 1,4 mil millones) derivado de la familia Sarashina 2.2 y publicado en version instruct. La variante "abliterated" indica que se ha aplicado una tecnica de supresion de la direccion de rechazo (refusal direction) en los pesos, un procedimiento de investigacion para eliminar la tendencia del modelo a declinar determinadas peticiones. El autor de las cuantizaciones es mradermacher, que genera versiones estaticas en GGUF para facilitar la ejecucion local con llama.cpp y otros runners compatibles.

El modelo base pertenece a pimolabs y se distribuye bajo licencia MIT, lo que permite uso comercial y modificaciones siempre que se mantenga el aviso de copyright. La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo de tipo transformer (por su compatibilidad con `transformers` y la generacion de GGUF), ni la longitud de contexto, ni el conjunto de datos de entrenamiento. El repositorio ocupa 13,1 GB y contiene 12 archivos GGUF con cuantizaciones desde Q2_K (0,7 GB) hasta f16 (2,9 GB).

Es relevante ahora porque ofrece una opcion ligera, ejecutable en hardware de consumo, para estudios sobre alineacion, seguridad y comportamiento de rechazo en modelos pequenos, ademas de servir como punto de partida para experimentos de generacion de texto en ingles con un modelo de licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (deducida de la compatibilidad con `transformers` y la conversion a GGUF; no detallada en la informacion disponible) |
| Parametros totales | 1.407.538.944 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas por mradermacher) |

## Arquitectura y entrenamiento

La informacion disponible no especifica el detalle arquitectonico del modelo base (tipo de atencion, numero de capas, dimensiones de las capas, uso de RMSNorm o SwiGLU, etc.). Los metadatos indican que es compatible con la libreria `transformers` y que ha sido convertido a GGUF con `convert_type: hf`, lo que es consistente con un transformer autoregresivo estandar. El nombre "sarashina2.2-1b-instruct" sugiere un modelo de aproximadamente 1B parametros afinado para instrucciones, y la etiqueta "abliterated" indica la aplicacion de una tecnica de abliteration: se identifica la direccion de rechazo en el espacio de activaciones y se proyecta fuera de los pesos de capas seleccionadas para reducir la probabilidad de respuestas de negativa.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del corpus, la existencia de fases de RLHF, DPO u otro ajuste por preferencias, ni sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, atencion con ventana deslizante, etc.). La model card de la cuantizacion no aporta informacion adicional al respecto; solo documenta el origen de los archivos GGUF y las caracteristicas de las cuantizaciones. Los archivos estaticos se han generado con la version 2 del flujo de cuantizacion de mradermacher y no se ofrecen cuantizaciones ponderadas o con imatrix en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat (etiqueta `conversational` en los metadatos y sufijo `instruct` en el nombre).
- Razonamiento basico y respuesta a instrucciones, propio de un modelo afinado para instrucciones de ~1,4B parametros.
- Generacion de codigo y respuestas tecnicas en ingles, sin datos especificos de rendimiento disponibles.
- Capacidad de seguir conversaciones multi-turno, aunque la longitud de contexto no esta documentada.
- Comportamiento "uncensored" derivado de la abliteration: el modelo tiende a no rechazar peticiones que en el modelo base podrian bloquearse por politicas de seguridad aprendidas.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio ni modos de razonamiento explicito (etiquetas think) en la documentacion proporcionada.
- Multilingue limitado al ingles segun la model card.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la proyeccion de la direccion de rechazo afecta a la tasa de negativas en un modelo de ~1,4B parametros, comparando respuestas con y contra el modelo base no abliterado.
- Evaluacion de tecnicas de abliteration en modelos pequenos: util como objeto de prueba para medir la degradacion de calidad (perplejidad, coherencia, seguimiento de instrucciones) tras la modificacion de pesos.
- Generacion de texto local en CPU o GPU de gama baja: con cuantizaciones Q4_K_S o Q4_K_M de ~1,0 GB, se puede ejecutar en portatiles y equipos sin GPU dedicada para tareas ligeras de generacion y chat en ingles.
- Prototipado rapido de chatbots conversacionales: el formato instruct y la etiqueta conversacional permiten montar un asistente de chat sencillo en ingles para pruebas internas antes de pasar a modelos mayores.
- Educacion y demostraciones de modelos GGUF: sirve para ensenar como se cargan cuantizaciones en llama.cpp, Ollama o LM Studio y como varian tamano y calidad entre Q2_K y f16.
- Analisis de sesgos en modelos "uncensored": permite comparar sistematicamente la tasa de respuestas a solicitudes sensibles frente a modelos alineados, para documentar diferencias en un contexto academico.
- Experimentos de destilacion o ajuste fino ligero: al ser un modelo de ~1,4B con licencia MIT, se puede usar como modelo de partida para ajustes supervisados en dominios concretos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la cuantizacion no incluye puntuaciones de MMLU, HumanEval, GSM8K ni de ninguna otra prueba estandar, y los metadatos de Hugging Face no aportan datos de rendimiento. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar cache KV ni overhead):
  - Q2_K (~0,7 GB): ~1,0 GB en total, ejecutable en CPU.
  - Q3_K_S / Q3_K_M / Q3_K_L / IQ4_XS (~0,8-0,9 GB): ~1,2-1,4 GB en total.
  - Q4_K_S / Q4_K_M (~1,0 GB): ~1,5 GB en total; recomendado por el autor para inferencia rapida.
  - Q5_K_S / Q5_K_M (~1,1-1,2 GB): ~1,7-1,9 GB en total.
  - Q6_K (~1,3 GB): ~2,0 GB en total.
  - Q8_0 (~1,6 GB): ~2,3 GB en total.
  - f16 (~2,9 GB): ~3,5 GB en total; el autor lo califica como "overkill" para este tamano.
- GPU recomendadas: practicamente cualquier GPU consumer con 4 GB o mas de VRAM puede cargar las cuantizaciones de 4 bits en adelante; una RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB) o incluso GTX 1650 (4 GB) son suficientes. En gama profesional, A100 o H100 son redundantes para un modelo de este tamano, salvo pruebas de throughput a gran escala.
- Cabe en GPU consumer: si, en todas las cuantizaciones de Q4_K_M hacia arriba, en GPUs con 4 GB o mas; las versiones Q2_K y Q3_K pueden ejecutarse incluso en CPU o en GPUs integradas con 2 GB.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-webui, y otros runners compatibles con GGUF. Para el modelo base sin cuantizar se puede usar la libreria `transformers`.
- Latencia y throughput estimados: no disponible. La informacion proporcionada no incluye mediciones de tokens por segundo ni latencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks para este modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Cuantizaciones GGUF | Notas |
|---|---|---|---|---|---|
| mradermacher/sarashina2.2-1b-instruct-v0.1-abliterated-GGUF | ~1,4B | No disponible | MIT | Si (Q2_K a f16) | Version abliterated; solo ingles |
| pimolabs/sarashina2.2-1b-instruct-v0.1-abliterated | ~1,4B | No disponible | MIT | No (pesos originales) | Modelo base del que derivan estas cuantizaciones |
| Modelos instruct de ~1-2B en ingles (familia generica) | ~1-2B | Variable | Variable | Habitualmente si | No se dispone de datos concretos en la informacion proporcionada para comparar rendimiento |

La informacion disponible no permite hacer una comparativa cuantitativa con alternativas concretas como Llama 3.2 1B o Qwen2.5 1.5B, ya que no se han publicado benchmarks del modelo ni existen datos de rendimiento en la documentacion accesible.

## Limitaciones y advertencias

- La etiqueta `not-for-all-audiences` y la propia naturaleza "abliterated" implican que el modelo puede generar contenido sensible, ofensivo o inapropiado que el modelo original rechazaria; no es adecuado para aplicaciones de cara al publico sin una capa adicional de filtrado.
- Riesgo de alucinacion inherente a un modelo de ~1,4B parametros: puede inventar hechos, citas o referencias con alta probabilidad en tareas factuales.
- Idiomas soportados: solo ingles segun la model card; no hay garantia de calidad en castellano u otros idiomas.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas que requieran ventanas largas sin medirla empiricamente.
- Restricciones de licencia: MIT permite uso comercial, pero el autor original y el de las cuantizaciones no ofrecen garantias; es responsabilidad del usuario evaluar el cumplimiento en su jurisdiccion.
- El procedimiento de abliteration puede degradar la calidad general del modelo respecto al original, especialmente en seguimiento de instrucciones complejas y coherencia en respuestas largas; se recomienda comparar con el modelo base antes de usarlo en produccion.
- No se han publicado cuantizaciones ponderadas ni con imatrix en el momento de la publicacion; las cuantizaciones IQ disponibles son solo IQ4_XS.
- El modelo se ha publicado recientemente (30 de diciembre de 2026 segun los metadatos) y cuenta con 0 descargas y 0 likes, por lo que no existe validacion de la comunidad.
- La cuantizacion Q3_K_M esta marcada por el autor como "lower quality"; para uso en produccion se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/sarashina2.2-1b-instruct-v0.1-abliterated-GGUF
- Modelo base (pimolabs): https://huggingface.co/pimolabs/sarashina2.2-1b-instruct-v0.1-abliterated
- Pagina de descargas y vision general de cuantizaciones: https://hf.tst.eu/model#sarashina2.2-1b-instruct-v0.1-abliterated-GGUF
- Guia de uso de GGUF (TheBloke, referenciada en la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
