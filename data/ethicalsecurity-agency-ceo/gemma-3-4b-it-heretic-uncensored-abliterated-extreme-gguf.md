# EthicalSecurity-Agency-ceo/gemma-3-4b-it-heretic-uncensored-abliterated-Extreme-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF estáticas del modelo `DavidAU/gemma-3-4b-it-heretic-uncensored-abliterated-Extreme`, un fine-tune derivado de Gemma 3 4B Instruct (Google) al que se han aplicado técnicas de "abliteración" y "decensoring" para eliminar las capas de rechazo y alineación de seguridad del modelo original. El trabajo de cuantización lo realiza mradermacher, mientras que el repositorio lo publica el usuario EthicalSecurity-Agency-ceo.

El modelo base tiene 3.880.263.168 parámetros (aproximadamente 3,9 mil millones) y está orientado a conversación en inglés. El repositorio ofrece 13 variantes de cuantización GGUF (desde Q2_K hasta f16) más dos ficheros mmproj para el proyector multimodal, con un tamaño total del repo de 37,3 GB.

Su relevancia es acotada: se trata de un modelo experimental de la comunidad, sin licencia declarada, sin benchmarks publicados y con cero descargas en el momento de la consulta. Interesa principalmente a quienes investigan los efectos de la abliteración sobre la alineación de modelos y necesitan ejecutar variantes sin censura en hardware de consumo mediante llama.cpp u Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 3 4B Instruct; detalles internos no disponibles) |
| Parámetros totales | 3.880.263.168 (~3,9 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) |
| Tamaño del repositorio | 37,3 GB |
| Modelo base | DavidAU/gemma-3-4b-it-heretic-uncensored-abliterated-Extreme |
| Cuantizador | mradermacher |
| Librería declarada | transformers |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Gemma 3 4B Instruct de Google, un transformer denso de aproximadamente 3,9 mil millones de parámetros. Sobre ese checkpoint, el autor DavidAU aplicó un proceso de fine-tune y abliteración ("heretic-uncensored-abliterated-Extreme") cuyo objetivo es suprimir los mecanismos de rechazo aprendidos durante el ajuste de instrucciones original. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el fine-tune posterior.

La contribución específica de este repositorio es la cuantización estática a GGUF mediante la herramienta de mradermacher, que genera variantes de 2 a 8 bits por peso (más f16) y ficheros `mmproj` para el proyector multimodal. También existe una versión con cuantizaciones ponderadas/imatrix publicada en un repositorio hermano. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Gemma 3 4B Instruct.
- Capacidad multimodal potencial: el repositorio incluye ficheros `mmproj` (Q8_0 y f16), lo que indica soporte de entrada de imagen en el modelo base, aunque la model card no detalla el alcance.
- Razonamiento y respuesta a instrucciones, con el comportamiento de rechazo suprimido por la abliteración.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema GGUF (llama.cpp, Ollama, etc.).
- No se documenta soporte de tool calling, function calling, modo de razonamiento explícito ni capacidades de audio.
- Capacidades multilingües limitadas al inglés según los metadatos.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteración afecta a la tasa de rechazo, la utilidad y la tendencia a generar contenido sensible en comparación con Gemma 3 4B Instruct sin modificar.
- Evaluación de cuantizaciones: el repositorio ofrece 13 variantes GGUF, lo que permite medir el impacto de cada nivel de cuantización (Q2_K a Q8_0) en perplejidad y calidad de respuesta sobre un mismo checkpoint.
- Despliegue local en hardware de consumo: las variantes Q4_K_M (2,6 GB) y Q4_K_S (2,5 GB) caben en GPU de 4-8 GB de VRAM y permiten ejecutar un modelo conversacional de 3,9 B en portátiles o equipos de sobremesa con llama.cpp u Ollama.
- Generación de texto sin filtros en entornos controlados: útil para pruebas de red teaming o generación de contenido creativo donde las capas de rechazo del modelo original resultan restrictivas, siempre en un contexto legal y ético.
- Integración en pipelines de inferencia compatibles con GGUF: al ser `endpoints_compatible`, puede servirse mediante servidores de inferencia que acepten este formato para pruebas de latencia y throughput.
- Experimentos de destilación o fine-tune posterior: el checkpoint cuantizado sirve como base para estudiar el efecto de partir de un modelo sin alineación antes de aplicar un nuevo ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~1,8 GB; Q3_K_S ~2,0 GB; Q4_K_S ~2,5 GB; Q4_K_M ~2,6 GB; Q5_K_M ~2,9 GB; Q6_K ~3,3 GB; Q8_0 ~4,2 GB; f16 ~7,9 GB. Añadir 0,7-1,0 GB si se usa el proyector multimodal `mmproj`.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; 6-8 GB para Q6_K/Q8_0; 10-12 GB para f16 con contexto amplio.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090, así como en Apple Silicon con memoria unificada de 8 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; la librería declarada es transformers, aunque el formato GGUF está pensado para motores de inferencia GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Gemma 3 4B abliterado, GGUF) | ~3,9 B | No disponible | No disponible | Hugging Face, 0 descargas | Fine-tune sin alineación, cuantizaciones GGUF |
| Google Gemma 3 4B Instruct | ~3,9 B | No disponible en esta ficha | Términos de Gemma | Hugging Face, ampliamente usado | Modelo oficial con alineación de seguridad |
| DavidAU/gemma-3-4b-it-heretic-uncensored-abliterated-Extreme | ~3,9 B | No disponible | No disponible | Hugging Face | Checkpoint original en safetensors del que derivan estas cuantizaciones |
| mradermacher/...-i1-GGUF | ~3,9 B | No disponible | No disponible | Hugging Face | Variante con cuantizaciones imatrix/ponderadas del mismo modelo |

## Limitaciones y advertencias

- La abliteración suprime los mecanismos de rechazo, por lo que el modelo puede generar contenido sensible, dañino o ilegal sin las salvaguardas del Gemma original. No es apto para producción orientada al público sin filtros adicionales.
- Riesgo elevado de alucinación y de degradación de calidad tras el fine-tune "Extreme"; no hay benchmarks que cuantifiquen la pérdida respecto al modelo original.
- Licencia no declarada: no se especifican términos de uso comercial, lo que impide asumir permisos de explotación. Además, al derivar de Gemma 3, podrían aplicar los términos de licencia de Google.
- Idiomas limitados al inglés según los metadatos.
- Longitud de contexto no documentada; no se debe asumir la ventana de Gemma 3 sin verificación.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de validación ni de estabilidad del checkpoint.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- El repositorio agrupa 13 cuantizaciones en un único espacio de 37,3 GB; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma-3-4b-it-heretic-uncensored-abliterated-Extreme-GGUF
- Modelo base: https://huggingface.co/DavidAU/gemma-3-4b-it-heretic-uncensored-abliterated-Extreme
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/gemma-3-4b-it-heretic-uncensored-abliterated-Extreme-i1-GGUF
- Página de descargas de mradermacher: https://hf.tst.eu/model#gemma-3-4b-it-heretic-uncensored-abliterated-Extreme-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
