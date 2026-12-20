# leok7v/gemma-4-26b-a4b-it-qat

## Resumen

`leok7v/gemma-4-26b-a4b-it-qat` es un empaquetado GGUF de un solo fichero del modelo Gemma 4 26B-A4B en su variante instruction-tuned y entrenada con cuantizacion consciente (QAT). El modelo original lo desarrolla Google y pertenece a la familia Gemma 4, siendo el miembro de mezcla de expertos (MoE): 26.000 millones de parametros totales con aproximadamente 4.000 millones activos por token, gracias a 128 expertos por capa de los que se activan 8. El reempaquetado lo firma el usuario leok7v y anade la torre de vision y la cabeza de borrador (draft head) de decodificacion especulativa en el mismo fichero.

El modelo acepta texto e imagen (pipeline `image-text-to-text`) y ofrece una ventana de contexto de 262.144 tokens, lo que lo situa en la gama alta de modelos abiertos para tareas de contexto largo. Su relevancia practica radica en que, al estar cuantizado en Q4_0/Q6_K y ocupar 15,83 GB, puede ejecutarse en equipos de consumo con suficiente memoria unificada o VRAM, manteniendo el coste por token de un modelo de aproximadamente 4B activos.

El fichero emplea una extension propietaria (`.ggxf`, GGUF con tensores y claves adicionales) pensada para el proyecto ChatOKF en macOS, por lo que no es portable a otros lectores GGUF estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida sliding-window y full attention; torre de vision ViT y cabeza de borrador |
| Parametros totales | 26B (denominacion del modelo) |
| Parametros activos | Aproximadamente 4B por token (8 de 128 expertos por capa) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | QAT con tensores Q4_0 y Q6_K; normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base, con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF v3 con alineacion de tensores de 16384 bytes, empaquetado como `.ggxf` (15,83 GB) |

Datos arquitectonicos adicionales del modelo card: 30 capas (25 sliding-window y 5 de atencion completa), hidden size 2816, feed-forward 2112 con GELU con puerta, expertos de 704 de ancho junto a un MLP denso por capa, 16 cabezas de query, 8 de key-value en sliding y 2 en full, ancho de cabeza 256 (sliding) y 512 (full), ventana deslizante de 1024. La torre de vision es un ViT de 27 capas y 1152 de ancho con parches de 16 pixeles. La cabeza de borrador es una cabeza asistente de 4 capas de Google.

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con atencion hibrida: 25 de sus 30 capas usan atencion de ventana deslizante de 1024 tokens y 5 capas emplean atencion completa, lo que permite sostener un contexto de 262.144 tokens sin un coste cuadratico en todas las capas. Cada capa combina un MLP denso con 128 expertos de 704 de ancho, de los que 8 se activan por token; el resultado es un modelo de 26B parametros con un coste de lectura de pesos equivalente a un modelo de aproximadamente 4B. Incluye una torre de vision ViT de 27 capas y 1152 de ancho con parches de 16 pixeles para entrada multimodal de texto e imagen (sin audio).

El entrenamiento fue realizado por Google con cuantizacion consciente (QAT) para los formatos Q4_0 y Q6_K, de modo que los pesos cuantizados no son una cuantizacion posterior sino los pesos originales entrenados para ese rango. El reempaquetado de leok7v no recuantiza: toma los tensores de `google/gemma-4-26B-A4B-it-qat-q4_0-gguf` y la cabeza de borrador de `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant`, y aplica cambios de formato: normas en BF16 donde el origen las guarda como F32, matrices de vision rellenadas con ceros a multiplos de 32, escalas de experto plegadas en los pasos de la proyeccion down y en el router, y la proyeccion gate/up fusionada de los expertos dividida en dos tensores. El tokenizador y la plantilla de chat van embebidos en el fichero.

## Capacidades

- Generacion de texto y razonamiento en modo instruction-tuned (`-it`).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`); no admite audio.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Decodificacion especulativa mediante la cabeza de borrador de 4 capas incluida en el fichero.
- Cuantizacion QAT Q4_0/Q6_K para despliegue en dispositivo con menor huella de memoria.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados en la ficha).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos: con 262.144 tokens de contexto, el modelo puede procesar informes, contratos o expedientes completos en una sola pasada sin troceado, manteniendo coherencia entre secciones separadas por decenas de miles de tokens.
- Asistente multimodal en escritorio: al aceptar imagen y texto y caber en 15,83 GB, puede integrarse en aplicaciones locales de macOS (ChatOKF) para describir capturas, extraer datos de imagenes o responder preguntas sobre contenido visual.
- Atencion al cliente multi-turno: la ventana de contexto permite mantener historiales extensos de conversacion con el cliente sin resumir, y el coste por token de un MoE de aproximadamente 4B activos reduce el gasto de inferencia frente a modelos densos de 26B.
- Generacion y revision de codigo asistida: el modelo instruction-tuned puede usarse en editores y pipelines de revision para explicar codigo, proponer cambios y responder preguntas sobre repositorios que quepan en contexto.
- Inferencia local en estaciones de trabajo: la cuantizacion QAT Q4_0/Q6_K y la cabeza de borrador permiten acelerar la generacion en equipos de consumo con memoria unificada, con decodificacion especulativa para reducir la latencia por token.
- Procesamiento por lotes de imagenes y texto: clasificacion, etiquetado y extraccion de informacion de capturas o documentos escaneados en pipelines internos, aprovechando la torre de vision integrada.
- Prototipado de agentes con contexto largo: el contexto de 262.144 tokens permite mantener el estado de tareas largas en la propia ventana, util en flujos de automatizacion que acumulan muchas observaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 15,83 GB en Q4_0/Q6_K, por lo que se necesitan al menos unos 16-18 GB de memoria disponible (VRAM o memoria unificada) para cargar los pesos, mas el espacio de la cache KV para el contexto elegido.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano de pesos, encajan GPU con 24 GB o mas (por ejemplo, RTX 4090 o A100 40GB) y equipos Apple con memoria unificada de 24 GB o superior.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas, siempre que el contexto no sea muy largo; con contextos de 262.144 tokens la cache KV puede superar la memoria disponible.
- Opciones de despliegue: el fichero `.ggxf` esta pensado para ChatOKF en macOS y no se espera que cargue en otros lectores GGUF; para otros motores (llama.cpp, Ollama, vLLM, TGI) el propio autor remite a la version GGUF oficial de Google.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; la decodificacion especulativa con la cabeza de borrador de 4 capas esta orientada a reducir la latencia de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leok7v/gemma-4-26b-a4b-it-qat (este) | 26B totales, ~4B activos | 262.144 | Texto e imagen | Apache 2.0 | GGUF `.ggxf` para ChatOKF |
| google/gemma-4-26B-A4B-it-qat-q4_0-gguf | 26B totales, ~4B activos | 262.144 (segun modelo base) | Texto e imagen | Apache 2.0 | GGUF estandar de Google |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant | Cabeza asistente de 4 capas | no disponible | Texto | Apache 2.0 | Pesos sin cuantizar de la cabeza de borrador |
| google/gemma-4-26B-A4B-it | 26B totales, ~4B activos | 262.144 (segun modelo base) | Texto e imagen | Apache 2.0 | Modelo base instruction-tuned |

La diferencia practica frente a la version GGUF oficial de Google es el empaquetado: este fichero integra en uno solo los pesos, la torre de vision, la cabeza de borrador, el tokenizador y la plantilla de chat, a cambio de no ser portable a lectores GGUF genericos. En parametros, contexto y licencia es equivalente al modelo base.

## Limitaciones y advertencias

- El fichero usa el formato `.ggxf`, una extension propietaria de GGUF con tensores y claves adicionales; solo esta previsto que cargue en ChatOKF y no en otros lectores GGUF. Para otros motores hay que usar el GGUF oficial de Google.
- Los sesgos y limitaciones del modelo base `google/gemma-4-26B-A4B-it` se heredan; el autor remite a la model card del base para consultarlos.
- Riesgo de alucinacion: el autor recomienda verificar las respuestas importantes contra una fuente fiable.
- Idiomas soportados no declarados en la ficha; no se puede confirmar cobertura multilingue concreta.
- Licencia Apache 2.0 heredada, pero con enlace a la licencia especifica de Gemma 4; conviene revisar sus terminos antes de uso comercial.
- El prompt debe comenzar obligatoriamente con el token BOS (id 2); omitirlo puede degradar la generacion.
- Parametros de muestreo recomendados por Google y registrados en el fichero: temperatura 1.0, top_p 0.95, top_k 64.
- No hay datos de benchmarks ni de idiomas en la informacion disponible, por lo que no se puede estimar su rendimiento relativo con cifras.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que refleja una adopcion muy baja y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/leok7v/gemma-4-26b-a4b-it-qat
- Modelo base (unquantized): https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- GGUF oficial de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Cabeza asistente: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant
- Model card del modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio ChatOKF: https://github.com/leok7v/ChatOKF
