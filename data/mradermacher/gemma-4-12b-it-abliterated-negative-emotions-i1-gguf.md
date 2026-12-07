# mradermacher/gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF

## Resumen

El modelo `gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF` es una cuantización en formato GGUF realizada por mradermacher sobre el modelo base `andreafanfani/gemma-4-12B-it-abliterated-negative-emotions`, a su vez una variante "abliterated" (con los mecanismos de rechazo suprimidos) del Gemma 4 12B instruct de Google, con un ajuste adicional de "steering" emocional orientado a modular las emociones negativas en las respuestas.

El modelo resuelve el problema de desplegar una variante sin censura de Gemma 4 12B en hardware de consumo o en entornos con recursos limitados, ofreciendo un abanico amplio de cuantizaciones (desde IQ1_S de 3,1 GB hasta Q6_K) generadas con técnica imatrix para preservar la calidad en niveles bajos de bits. Es relevante ahora porque permite ejecutar localmente una variante de 11,9 mil millones de parámetros con licencia Apache 2.0 y comportamiento conversacional alterado, algo útil para investigación sobre alineación, personalidad y emociones en modelos.

La ficha se centra en la versión cuantizada publicada por mradermacher; los datos de arquitectura y entrenamiento del modelo base no se detallan en la información proporcionada, por lo que se marcan como "no disponible" cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles específicos no disponibles |
| Parametros totales | 11.907.350.576 (~11,9 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (imatrix) |
| Idiomas soportados | Inglés (según model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también existe versión estática en el repo `-GGUF` del mismo autor) |

## Arquitectura y entrenamiento

El modelo base es una variante de Gemma 4 12B instruct, presumiblemente con arquitectura transformer decoder-only, sobre la que se aplicaron dos modificaciones: un proceso de "abliteration" para eliminar el comportamiento de rechazo, y un ajuste de "steering" de emociones negativas (etiquetas de la model card: `heretic`, `personality-steering`, `emotion-steering`, `reproducible`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el modelo base ni en la variante.

La contribución de mradermacher es la cuantización con técnica imatrix (importance matrix), que calcula una matriz de importancia a partir de activaciones para asignar más bits a los pesos más relevantes. El repositorio incluye el fichero `.imatrix.gguf` (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. Se trata, por tanto, de una conversión de pesos HF a GGUF y una cuantización reproducible, no de un reentrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento y respuesta a instrucciones heredados del modelo instruct base.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones que el modelo original.
- Modulación de emociones negativas mediante steering, orientada a investigación sobre personalidad y tono afectivo.
- Ejecución local en CPU/GPU mediante llama.cpp y derivados (Ollama, LM Studio, etc.).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar las respuestas de esta variante "abliterated" con las del Gemma 4 12B original para estudiar qué comportamientos de rechazo se han suprimido y cómo afecta el steering emocional.
- Experimentación con personalidad y tono: usar el ajuste de emociones negativas para generar respuestas con un registro afectivo concreto en estudios de psicología computacional o análisis de sesgo.
- Despliegue local en estación de trabajo: la cuantización Q4_K_M (7,5 GB) permite ejecutar el modelo en una GPU de consumo de 8-12 GB o en CPU con RAM suficiente, sin depender de la nube.
- Generación creativa y role-play: el modelo, al estar abliterated, responde con menos restricciones en narrativa de ficción, lo que resulta útil para escritura de guiones o personajes con matices emocionales negativos.
- Prototipado de asistentes conversacionales en inglés: gracias al formato GGUF y a la compatibilidad con llama.cpp/Ollama, se puede integrar rápidamente en un backend de chat para pruebas de concepto.
- Evaluación de cuantizaciones: el repositorio ofrece más de veinte variantes (de IQ1_S a Q6_K) y el fichero imatrix, lo que permite medir la degradación de calidad por nivel de bits en un modelo de ~12B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: IQ1_S ~3,1 GB; IQ2_M ~4,5 GB; IQ3_M ~5,8 GB; IQ4_XS ~6,7 GB; Q4_K_M ~7,5 GB; Q5_K_M y Q6_K no figuran en el fragmento de la model card, pero por escala estarían en torno a 8,5-10 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080, RTX 4090 para las cuantizaciones Q4-Q6; A100/H100 solo si se busca throughput alto o contexto largo.
- Cabe en GPU de consumo: sí, las cuantizaciones IQ2-IQ4 en GPUs de 8-12 GB; las Q5/Q6 en 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, servidores compatibles con la API de OpenAI (tag `endpoints_compatible`). vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF (este) | 11,9B | no disponible | Apache 2.0 | GGUF | Variante abliterated con steering emocional, cuantizada imatrix |
| gemma-4-12B-it-abliterated-negative-emotions (base) | 11,9B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar, mayor VRAM |
| gemma-4-12B-it (oficial) | ~12B | no disponible | Gemma license | safetensors | Modelo instruct original con rechazos intactos |
| Otras variantes abliterated de la familia Gemma | ~12B | no disponible | Apache 2.0 / Gemma | GGUF/safetensors | Alternativas de la comunidad con distinto grado de abliteration |

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos, lo que aumenta el riesgo de generar contenido dañino, sesgado o inexacto; no es apto para producción sin filtros adicionales.
- El steering de emociones negativas puede producir respuestas con tono hostil, pesimista o desagradable según la configuración.
- Riesgo elevado de alucinación, como en cualquier modelo de ~12B sin verificación factual.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0 en el repo de cuantización, pero el modelo base remite a la licencia de Gemma 4 de Google (`license_link`), por lo que conviene revisar las condiciones de uso comercial del modelo original.
- Las cuantizaciones por debajo de Q3 sufren degradación notable de calidad (la propia model card advierte "very low quality" en Q2_K_S).
- No hay información sobre contexto máximo, por lo que no se debe asumir ventanas largas sin verificación empírica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF
- Modelo base: https://huggingface.co/andreafanfani/gemma-4-12B-it-abliterated-negative-emotions
- Cuantizaciones estáticas del mismo autor: https://huggingface.co/mradermacher/gemma-4-12B-it-abliterated-negative-emotions-GGUF
- Página de overview de cuantizaciones: https://hf.tst.eu/model#gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
