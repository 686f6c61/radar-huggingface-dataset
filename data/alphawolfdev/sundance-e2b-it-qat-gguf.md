# alphawolfdev/Sundance-E2B-it-qat-GGUF

## Resumen

Sundance-E2B-it-qat es un modelo derivado de la familia Gemma 4 (variante E2B) publicado por el usuario alphawolfdev, especializado en escritura creativa y roleplay con un sesgo marcado hacia ambientaciones fronterizas del siglo XIX. Se distribuye exclusivamente en formato GGUF cuantizado para inferencia local y deriva de un ajuste QAT (quantization-aware training) del modelo Gemma 4-E2B-it, posteriormente abliterado y afinado con tres colecciones literarias de 4.000 muestras cada una.

El modelo resuelve el problema de generar prosa de ficción con voz de época y diálogo natural en ingles y castellano, evitando los rechazos rígidos habituales en modelos alineados comercialmente. Su relevancia actual radica en que ocupa el nicho de modelos pequeños (4.628.569.635 parámetros en los pesos completos según los metadatos del Hub) pensados para ejecutarse en GPU de consumo, con huella de VRAM baja y contexto apto para roleplay multi-turno. El repositorio pesa 7,6 GB y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Gemma 4-E2B-it; probable transformer con las innovaciones de la familia Gemma) |
| Parametros totales | 4.628.569.635 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q4_0-Q8_0 (atención y FFN en Q8_0); BF16 mencionado en la model card |
| Idiomas soportados | Ingles, castellano |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors del modelo base no incluido en este repo) |

## Arquitectura y entrenamiento

Según los metadatos del Hub, el modelo desciende de `alphawolfdev/Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF`, es decir, una variante Gemma 4-E2B-it sometida a QAT, des-cuantizada y abliterada. El autor no detalla la arquitectura interna ni el número de cabezas de atención o tamaño de capa; todo lo relativo al diseño modelo queda en manos de la familia Gemma 4.

El ajuste posterior fusiona tres colecciones de 4.000 muestras cada una: Timberline (libros fronterizos del siglo XIX en ingles y castellano), Penny (prosa periodística del Irish Penny Journal del siglo XIX) y Nifty (literatura adulta en ingles y castellano). Este énfasis en literatura de época y contenidos maduros explica el tono del modelo y su política de rechazos reducida; se conserva el modo de razonamiento (etiquetas think) para planificar motivaciones de personaje y consistencia de escena antes de redactar la respuesta.

## Capacidades

- Generación de prosa creativa con voz de época y vocabulario del siglo XIX.
- Roleplay caracterizado y multi-turno, con continuidad de escena y motivaciones.
- Razonamiento paso a paso (modo think) para planificar respuestas literarias.
- Diálogo y narración bilingüe ingles-castellano.
- Redacción de cartas, diarios, descripciones de paisaje y diálogos periodistas.
- Temática adulta y conflicto sin censura editorial severa (NSFW, restringido a mayores de edad).
- Ninguna capacidad de visión, audio o tool calling documentada en la información disponible.

## Casos de uso

- Roleplay histórico en juegos de texto y simuladores narrativos: permite diálogos con registro decimonónico y personajes arraigados en un mundo del Oeste, aprovechando el modo think para mantener coherencia de personalidades.
- Generación de ficciones episódicas: utilizable en plataformas de novelas interactivas, generando capítulos con tono consistente y descripciones ambientales detalladas.
- Asistencia literaria para escritores: redactar borradores de escenas, diarios de personaje o cartas con voz de la época en inglés o castellano.
- Contenido para juegos de rol de mesa (VTT): generar descripciones de PNJ, salones, rutas de diligencia y ganado para partidas de mesa con temas del siglo XIX.
- Ficción para adultos en plataformas reguladas: su lamentada baja de rechazos permite publicar historias románticas y dramas con contenido maduro dentro de entornos de acceso restringido y con verificación de edad.
- Prototipado de aventuras conversacionales: con 4,6 miles de millones de parámetros puede embeberse en aplicaciones de chat o demos de juego que corran en tarjetas gráficas de consumo.
- Localización narrativa: traducir o adaptar escenas entre inglés y castellano manteniendo el estilo y el tono de época.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8 GB o más para Q4_0 y Q4_0-Q8_0; 12–16 GB para BF16 (según la model card).
- GPU recomendadas: cualquier GPU de consumo con al menos 8 GB de VRAM para las cuantizaciones Q4; para BF16 conviene GPU de 12–16 GB (RTX 4070/4080, RTX 3090/4090, A10/L4/A100 para despliegue local mayor).
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB con cuantización Q4_0 o Q4_0-Q8_0; con BF16 en tarjetas de 12–16 GB.
- Despliegue: llama.cpp y Ollama (por el formato GGUF); el autor no documenta soporte en vLLM ni TGI para este artefacto.
- Latencia y throughput: no disponibles; con 4,6 mm de parámetros y cuantización Q4_0 se espera un ritmo de decodificación alto en GPU de consumo, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Formato | Notas |
|---|---|---|---|---|---|---|
| Sundance-E2B-it-qat | 4,63 mm (metadatos) | no disponible | no disponible | en, es | GGUF | Ficción y roleplay, enfoque Oeste/siglo XIX, NSFW |
| Huihui-gemma-4-E2B-it-qat (modelo base) | 4,63 mm (mismo repositorio base, no disponible detalle) | no disponible | no disponible | en, es | GGUF | Base del modelo, sin el ajuste literario |
| Gemma 4-E2B-it (familia original) | no disponible en la información | no disponible | no disponible | en, es | no disponible | Referencia de arquitectura; la ficha no obtuvo especificaciones de la familia |
| Otros derivados pequeños tipo Gemma 2B/9B roleplay en GGUF | no disponible en la información | no disponible | no disponible | no disponible | GGUF | No se manejan datos comparables en la información proporcionada |

No se dispone de comparaciones cuantitativas publicadas (benchmarks, latency, alturas de licencia) para establecer diferencias de rendimiento frente a alternativas de la misma categoría. La única referencia estricta es la propia cadena de derivación: Gemma 4-E2B-it → Huihui (QAT, des-cuantizado y abliterado) → Sundance (ajuste literario).

## Limitaciones y advertencias

- Sesgos conocidos: puede reproducir estereotipos del siglo XIX sobre el Oeste y personajes arquetípicos de aquella literatura; también puede arrastrar sesgos del corpus de literatura adulta.
- Riesgo de alucinación: como modelo de 4,63 mm, la precisión factual es limitada, especialmente en consultas técnicas o de conocimiento del mundo real.
- Idioma: aunque declara en y es, no hay evaluación de calidad ni tasas de error para el castellano; el ajuste está sesgado hacia el inglés y el registro decimonónico.
- Contexto y coherencia a largo plazo: la longitud de contexto no está documentada; el roleplay multi-turno prolongado puede sufrir pérdida de continuidad si el contexto disponible es corto.
- Licencia: no disponible. Antes de uso comercial hay que verificar la licencia del modelo base y la del derivado; la ausencia de licencia declarada en el Hub es una advertencia explícita.
- Contenido adulto: la model card avisa de uso solo para mayores de 18 años y entornos regulados; la abliteración ha reducido filtros, por lo que no conviene su despliegue en productos no controlados.
- Estado del repositorio: cero descargas y cero likes en el momento de la consulta, lo que indica poca validación externa y ausencia de comprobaciones de terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat-GGUF
- Modelo completo: https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat
- Modelo base declarado: https://huggingface.co/alphawolfdev/Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF
- Paper, blog, demo o repositorios adicionales: no disponibles en la información proporcionada.
