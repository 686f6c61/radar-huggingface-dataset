# mradermacher/bitmap-M7-alpaca-70m-GGUF

## Resumen

`bitmap-M7-alpaca-70m-GGUF` es la publicación de cuantizaciones GGUF de mradermacher sobre el modelo base `liminerity/bitmap-M7-alpaca-70m`, un modelo de generación de texto de 77,47 millones de parámetros ajustado con el formato Alpaca (etiquetado con `unsloth`, `mistral` y `trl`). mradermacher se limita a convertir los pesos a formatos GGUF estáticos para su uso con llama.cpp, Ollama y servidores compatibles con text-generation-inference.

Se trata de un modelo muy pequeño (77 M de parámetros, por debajo de los 100 M), orientado a tareas de generación de texto en inglés y a experimentación y prototipado en hardware muy limitado: las cuantizaciones Q4 y Q5 ocupan del orden de 0,2 GB. Su relevancia actual es reducida frente a modelos de 0,5 a 1,5 B de parámetros, pero resulta útil como ejercicio de ajuste fino y cuantización reproducible, y como modelo de juguete para validar pipelines.

La información pública disponible es escasa: la model card solo documenta el proceso de cuantización; no se publican detalles de arquitectura más allá de las etiquetas (`mistral`, `unsloth`, `trl`), ni datos de entrenamiento, ni longitud de contexto, ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (etiquetado como `mistral` en los metadatos; detalles no disponibles) |
| Parametros totales | 77.473.536 (77,47 M) |
| Parametros activos | no disponible (no es MoE, según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 (16 bpw) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base está en formato transformers/safetensors |
| Tamaño del repo | 0,7 GB |
| Descargas | 159 |
| Likes | 0 |
| Creación | 2025-01-17 |
| Última actualización | 2027-01-01 |

## Arquitectura y entrenamiento

Los metadatos del Hub indican que el modelo base es `liminerity/bitmap-M7-alpaca-70m`, con etiquetas `mistral`, `unsloth` y `trl`, lo que sugiere un ajuste fino con TRL/Unsloth sobre una arquitectura de tipo Mistral. Con 77,47 M de parámetros no corresponde a ningún tamaño estándar publicado de Mistral, por lo que probablemente se trate de una arquitectura propia o recortada del autor del modelo base; no hay documentación pública que lo confirme.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas del modelo base. La única información técnica verificable es el proceso de cuantización: cuantizaciones estáticas con `quantize_version: 2`, `output_tensor_quantised: 1` y conversión de tipo `hf`, sin datos de vocabulario personalizado. mradermacher indica además que las cuantizaciones ponderadas con imatrix están en el repositorio `mradermacher/bitmap-M7-alpaca-70m-i1-GGUF`.

## Capacidades

- Generación de texto en inglés (único idioma declarado).
- Conversación de tipo instrucción, presumiblemente derivada del formato Alpaca indicado en el nombre del modelo base; no hay ejemplos de prompts publicados.
- No hay evidencia publicada de soporte de tool calling, function calling ni de agentes.
- No hay evidencia publicada de razonamiento multi-paso, modo de razonamiento, visión ni audio.
- No se documentan capacidades de código o matemáticas.
- Compatible con text-generation-inference y con el ecosistema llama.cpp/Ollama a través de los ficheros GGUF.

## Casos de uso

- Pruebas de extremo a extremo de un pipeline de cuantización GGUF: sirve para verificar carga, tokenización y generación en llama.cpp o Ollama con un modelo de menos de 0,3 GB antes de aplicar el mismo procedimiento a modelos mayores.
- Prototipado en CPU y dispositivos sin GPU: con las cuantizaciones Q4_K_M (0,2 GB) o Q2_K (0,1 GB) se puede ejecutar inferencia en portátiles básicos, Raspberry Pi y contenedores sin acelerador para validar infraestructura de servicio.
- Generación de texto corto en inglés en entornos embebidos con presupuesto de memoria muy estricto, como demos o juguetes de chat.
- Pruebas de integración de APIs compatibles con OpenAI (endpoints de text-generation-inference o llama.cpp server) empleando un modelo de arranque rápido como sustituto en tests de CI.
- Experimentación académica y docente: ejemplo reproducible de ajuste con TRL/Unsloth y posterior cuantización estática a GGUF.
- Validación de herramientas de cuantización: permite comparar la degradación entre Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0 y f16 sobre un mismo modelo base de tamaño reducido.
- Evaluación de tokenizadores y plantillas de chat: útil para comprobar el comportamiento de la plantilla de prompt antes de portarla a un modelo mayor de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (incluye pesos, KV cache despreciable por tamaño): 0,1 GB con Q2_K/Q3_K_S; 0,2 GB con Q4_K_S, Q4_K_M, Q5_K_M, Q6_K y Q8_0; 0,3 GB con f16.
- Cabe con holgura en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, GTX 1650, así como en CPU e incluso en Raspberry Pi. No requiere A100 ni H100; usarlas sería desproporcionado.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), text-generation-inference (declarado en los tags), vLLM para el modelo base en formato HF y servidores GGUF genéricos. Para concatenación de ficheros multiparte, la model card remite a las instrucciones de los README de TheBloke.
- Latencia y throughput: no disponibles. Por el tamaño del modelo, el límite práctico será el ancho de banda de memoria de la máquina, no el cómputo.
- Existe una variante con cuantizaciones imatrix en `mradermacher/bitmap-M7-alpaca-70m-i1-GGUF`, que la model card recomienda frente a cuantizaciones de tamaño similar sin imatrix.

## Comparativa con modelos similares

No se dispone de comparativas publicadas para este modelo concreto. Las alternativas razonables por tamaño y licencia permisiva son modelos de 0,1 B a 1,5 B, pero sus datos de rendimiento no figuran en la información proporcionada, por lo que la tabla queda incompleta.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Comentario |
|---|---|---|---|---|---|
| bitmap-M7-alpaca-70m-GGUF (este modelo) | 77,47 M | no disponible | Apache 2.0 | GGUF (0,1-0,3 GB) | Ajuste tipo Alpaca, solo inglés |
| liminerity/bitmap-M7-alpaca-70m | 77,47 M | no disponible | Apache 2.0 | HF transformers | Modelo base del autor |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | Sin datos en la información disponible |

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia de calidad en razonamiento, código, matemáticas ni seguimiento de instrucciones.
- 77 M de parámetros es un tamaño muy reducido; es previsible una calidad inferior y mayor tasa de alucinación que modelos de miles de millones, aunque no se dispone de mediciones objetivas.
- Solo se declara inglés; no hay soporte multilingüe documentado ni se recomienda su uso en castellano.
- Longitud de contexto desconocida: no conviene usarlo en tareas que requieran ventanas largas.
- No hay documentación de dataset de entrenamiento, por lo que no se puede evaluar sesgos ni contenido nocivo aprendido.
- Las cuantizaciones de 2 y 3 bits (Q2_K, Q3_K_S/M/L) degradan la calidad de forma notable; la propia model card marca Q3_K_M como «lower quality» y Q6_K/Q8_0 como la mejor relación calidad/tamaño.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantización no aporta garantías ni evaluaciones; la licencia del modelo base no se ha verificado independientemente en la información disponible.
- Etiquetado como `mistral` sin documentación oficial que lo confirme; no asumir compatibilidad con utilidades específicas de Mistral (por ejemplo, plantillas de chat o tokenizador).
- Modelo con 0 likes y 159 descargas: comunidad mínima, sin soporte ni mantenimiento garantizado del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/bitmap-M7-alpaca-70m-GGUF
- Modelo base: https://huggingface.co/liminerity/bitmap-M7-alpaca-70m
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/bitmap-M7-alpaca-70m-i1-GGUF
- Página de resumen y lista de descargas: https://hf.tst.eu/model#bitmap-M7-alpaca-70m-GGUF
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF de TheBloke (referenciada): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de comparación de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gracias a nethype GmbH: https://www.nethype.de/
