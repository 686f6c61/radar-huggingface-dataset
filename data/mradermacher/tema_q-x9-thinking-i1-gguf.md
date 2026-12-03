# mradermacher/Tema_Q-X9-Thinking-i1-GGUF

## Resumen

Tema_Q-X9-Thinking-i1-GGUF es una colección de cuantizaciones GGUF del modelo Tema_Q-X9-Thinking, publicada por el usuario mradermacher. El modelo original lo desarrolla la organización temaq-org y se distribuye con las etiquetas de instruction-tuned, agent, multilingual y uncensored. Con 35.505.251.456 parámetros (aproximadamente 35,5 mil millones), se sitúa en la gama de modelos densos de tamaño medio-grande, pensado para despliegue local mediante llama.cpp y derivados.

Esta ficha describe la variante cuantizada, no el modelo base. mradermacher genera cuantizaciones con imatrix (importance matrix) de tipo i1, que suelen ofrecer mejor calidad que las cuantizaciones estáticas equivalentes en tamaño. El repositorio incluye tres cuantizaciones publicadas (i1-Q2_K, i1-IQ3_M e i1-Q4_K_S) además del fichero imatrix para generar cuantizaciones propias. La model card indica que el modelo es de visión, con ficheros mmproj alojados en el repositorio estático complementario.

La relevancia de esta ficha es práctica: permite evaluar si un modelo de 35,5 mil millones de parámetros con capacidades multimodales y modo de razonamiento encaja en un despliegue local con hardware de consumo o de gama profesional, y con qué compromisos de calidad. La información pública disponible es escasa: no hay benchmarks, no hay licencia declarada y el número de descargas es cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según etiqueta del autor; detalles no disponibles) |
| Parametros totales | 35.505.251.456 (35,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K (13,3 GB), i1-IQ3_M (15,9 GB), i1-Q4_K_S (20,5 GB); fichero imatrix (0,5 GB) para generar cuantizaciones propias |
| Idiomas soportados | japones (ja), ingles (en), chino (zh) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye presumiblemente en safetensors vía transformers |
| Tamano del repo | 117,9 GB |
| Modelo base | temaq-org/Tema_Q-X9-Thinking |
| Cuantizador | mradermacher (cuantizaciones ponderadas con imatrix) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta "transformer" y la indicación de que el modelo es instruction-tuned. No se especifican el número de capas, la dimensión oculta, el tipo de atención ni si emplea alguna innovación como atención lineal o decodificación especulativa. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

El nombre del modelo incluye "Thinking", lo que sugiere un modo de razonamiento explícito, presumiblemente mediante etiquetas think, aunque la model card no lo confirma ni describe su funcionamiento. Las cuantizaciones de mradermacher se generan con imatrix, un método que estima la importancia de cada tensor a partir de datos de calibración y que, según el autor, mejora la calidad frente a cuantizaciones estáticas del mismo tamaño. La model card incluye referencias a comparativas de perplejidad entre tipos de cuantización, pero no aporta datos propios del modelo.

## Capacidades

- Generación de texto conversacional e instruction-following, según la etiqueta instruction-tuned.
- Modo de razonamiento (thinking), inferido del nombre del modelo; no documentado en la model card.
- Capacidades de agente y tool calling, según la etiqueta agent; sin detalle de formatos soportados.
- Multilingüe en japones, ingles y chino.
- Modelo sin censura declarada (uncensored, non-censored, unfiltered) según las etiquetas del autor.
- Capacidades de visión: la model card indica que es un modelo de visión y que los ficheros mmproj, si existen, están en el repositorio estático.
- Compatible con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Despliegue local de un asistente conversacional multilingüe (japones, ingles, chino) en hardware de gama profesional: la cuantización i1-Q4_K_S de 20,5 GB permite ejecutar el modelo en una GPU con 24 GB de VRAM, cubriendo conversaciones multi-turno sin depender de servicios en la nube.
- Procesamiento de documentos con imágenes en flujos de trabajo internos: si se confirma la disponibilidad de mmproj, el modelo puede describir o extraer información de capturas e imágenes junto a texto, útil para digitalización de archivos.
- Generación de código y tareas de razonamiento en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen de la infraestructura, lo que encaja en sectores regulados.
- Experimentación con agentes: la etiqueta agent sugiere soporte para flujos multi-paso y llamadas a herramientas, adecuado para prototipos de automatización de tareas internas.
- Investigación sobre alineación y censura: al declararse uncensored, es un candidato para estudiar el comportamiento del modelo en dominios sensibles y comparar con variantes filtradas.
- Fine-tuning o destilación sobre la variante GGUF: el fichero imatrix permite generar cuantizaciones propias ajustadas a un dominio concreto, útil para equipos que necesitan optimizar el equilibrio tamaño/calidad.
- Evaluación comparativa de cuantizaciones: los tres niveles publicados (Q2_K, IQ3_M, Q4_K_S) permiten medir la degradación de calidad en tareas concretas antes de comprometerse con un despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14-16 GB para i1-Q2_K, 17-18 GB para i1-IQ3_M y 21-23 GB para i1-Q4_K_S, considerando pesos más overhead de contexto y caché KV.
- GPU recomendadas: RTX 4090 (24 GB) para la cuantización Q4_K_S; RTX 3090 o RTX 4080 para IQ3_M; GPUs con 16 GB (RTX 4080 Super, A4000) para Q2_K.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 con Q4_K_S; en GPUs de 16 GB con Q2_K o IQ3_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; para visión se requiere el fichero mmproj del repositorio estático.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tema_Q-X9-Thinking-i1-GGUF | 35,5 B | no disponible | no disponible | GGUF | Multilingüe ja/en/zh, uncensored, visión |
| Modelos densos de ~30-35 B en GGUF (p. ej. variantes Qwen o Mistral de esa gama) | ~30-35 B | variable según modelo | variable | GGUF | Ecosistema maduro y benchmarks públicos; no se dispone de datos comparativos directos con este modelo |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se identifican en la información proporcionada modelos directamente comparables con datos verificables |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se puede confirmar el uso comercial permitido; es imprescindible contactar con el autor antes de un despliegue en producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K ni tareas multimodales.
- Documentación mínima: la model card no describe arquitectura, contexto, datos de entrenamiento ni el funcionamiento del modo thinking.
- Riesgo de alucinación: inherente a los modelos generativos; sin evaluaciones publicadas no se puede acotar su magnitud.
- Sesgos: no documentados; la naturaleza uncensored implica menor filtrado de contenido sensible, lo que exige controles adicionales en producción.
- Idiomas limitados a japones, ingles y chino; el castellano no figura entre los idiomas soportados, por lo que su rendimiento en español es incierto.
- Contexto desconocido: no se puede planificar el uso con documentos largos sin verificar el límite real.
- Cuantizaciones de baja precisión (Q2_K) pueden degradar notablemente la calidad; para producción se recomienda IQ3_M o superior.
- El repositorio ocupa 117,9 GB; el almacenamiento necesario para descargar todas las variantes es considerable.
- Cero descargas y cero likes en el momento de la consulta: no hay señal de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/mradermacher/Tema_Q-X9-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/temaq-org/Tema_Q-X9-Thinking
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Tema_Q-X9-Thinking-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tema_Q-X9-Thinking-i1-GGUF
- Preguntas frecuentes y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
