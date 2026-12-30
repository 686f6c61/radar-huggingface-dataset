# getwavery/madlad-400

## Resumen

getwavery/madlad-400 es una redistribución en formato GGUF del modelo de traducción automática google/madlad400-3b-mt, desarrollado originalmente por Google. Se trata de un transformer encoder-decoder de 2.940.374.016 parámetros (aproximadamente 2,9B) orientado a traducción multilingüe mediante el esquema de prefijos de idioma característico de la familia MADLAD-400. El repositorio publicado por getwavery contiene un único archivo cuantizado a Q4_K_M, derivado a su vez de la conversión realizada por MisterAI.

La relevancia de esta ficha es práctica: permite ejecutar un modelo de traducción de casi 3B parámetros en hardware de consumo mediante llama.cpp y compatibles, con un repositorio de solo 1,9 GB. Es una alternativa de despliegue local frente a servicios de traducción en la nube, y su licencia Apache 2.0 facilita el uso comercial.

Conviene señalar que el autor no publica notas de versión, parámetros de generación recomendados ni evaluación propia; toda la información técnica disponible proviene del modelo base de Google y de los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (arquitectura del modelo base google/madlad400-3b-mt; detalles finos no disponibles en la información proporcionada) |
| Parametros totales | 2.940.374.016 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado en este repo); el repositorio de origen MisterAI ofrece la conversión Q4_K_M |
| Idiomas soportados | no disponible en los metadatos del repo; el modelo base MADLAD-400-3B-MT está diseñado para traducción multilingüe (el listado concreto no se detalla en la información proporcionada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una conversión a GGUF del checkpoint google/madlad400-3b-mt de Google, un transformer encoder-decoder de aproximadamente 2,9B de parámetros. La familia MADLAD-400 emplea el enfoque de "prefijo de idioma destino" para la traducción: se antepone al texto de entrada un token o etiqueta que indica el idioma de salida y el modelo genera la traducción. Esta familia combina un modelo de lenguaje multilingüe entrenado sobre datos web masivos con un objetivo de traducción supervisada.

No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO o innovaciones concretas del checkpoint 3B-MT. La model card del repo no incluye ninguna de estas cifras. Lo que sí se documenta es el proceso de conversión: MisterAI convirtió los pesos originales a GGUF y los cuantizó a 4 bits (Q4_K_M), y getwavery publica una copia sin modificar de ese archivo. La cuantización a 4 bits puede alterar el comportamiento respecto al original, como advierte la propia model card.

## Capacidades

- Traducción automática de texto entre múltiples idiomas mediante prefijos de idioma destino, según el diseño del modelo base.
- Generación de texto condicionada a un prefijo de idioma (no es un chatbot conversacional).
- Inferencia local en CPU y GPU mediante GGUF y llama.cpp.
- Compatibilidad con endpoints (tag endpoints_compatible en los metadatos del Hub).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modalidad de visión o audio.
- Capacidades multilingües: presentes en el modelo base, pero el listado de idiomas concretos no está disponible en la información proporcionada.
- No se documenta un modo de razonamiento ni etiquetas think.

## Casos de uso

- Traducción de documentación técnica en local: el modelo puede traducir README, guías y artículos con un flujo por lotes usando un prefijo de idioma destino, sin enviar el contenido a servicios externos; su tamaño de 1,9 GB en Q4_K_M facilita incluirlo en una imagen de contenedor.
- Localización de aplicaciones: integrar la traducción de cadenas de recursos en el pipeline de compilación mediante llama.cpp, de forma que cada release traduzca las cadenas nuevas a los idiomas de destino definidos por el equipo.
- Procesamiento de datos multilingües en investigación: normalizar y traducir corpus heterogéneos a un idioma común antes de análisis o entrenamiento, ejecutando el modelo en una única GPU de consumo.
- Soporte a la revisión de contenido en entornos aislados: traducir informes o tickets en instalaciones sin salida a internet, aprovechando la licencia Apache 2.0 y la ausencia de dependencia de APIs.
- Traducción de correos o mensajes en herramientas internas: incorporar un microservicio de traducción bajo demanda con llama.cpp o un servidor compatible con endpoints, para intranet corporativa.
- Generación de subtítulos y textos en aplicaciones de medios: traducir transcripciones en lote con un throughput controlado por el hardware local, sin coste por carácter.
- Prototipado de sistemas de traducción: servir como baseline reproducible frente al que comparar ajustes finos propios, dado su peso reducido y su formato abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Ni la model card del repo ni los metadatos del Hub incluyen MMLU, WMT, BLEU o cualquier otra métrica. Tampoco se publican comparativas propias del cuantizado Q4_K_M frente al modelo original.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,9 GB de pesos en Q4_K_M; en la práctica, unos 2,5-3 GB en total contando contexto y overhead de llama.cpp (estimación orientativa, no publicada por el autor).
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, RTX 3050, GTX 1660 Super, RTX 4060 y superiores).
- GPU recomendadas por rendimiento: RTX 3090, RTX 4090, A10G, L4 para servir varios flujos concurrentes; A100/H100 solo si se busca throughput alto con batching.
- CPU: ejecutable en CPU exclusivamente con llama.cpp, con latencia mayor y throughput menor; no se publican cifras concretas.
- Opciones de despliegue: llama.cpp (formato nativo), servidores compatibles con GGUF (por ejemplo, llama-server, Ollama con importación del GGUF), y cualquier runtime que admita GGUF con arquitectura T5/MADLAD-400 (la compatibilidad exacta de la arquitectura T5 en cada runtime no está detallada en la información disponible).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| getwavery/madlad-400 (Q4_K_M) | 2,94B | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face (350 descargas) |
| google/madlad400-3b-mt (original) | 2,94B | no disponible | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| MisterAI/madlad400-3b-mt-Q4_K_M-GGUF | 2,94B (Q4_K_M) | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face (repositorio de origen) |
| Alternativas de traducción neuronal de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación posible con los datos dados se reduce al mismo modelo en distintos repositorios: getwavery/madlad-400 es una réplica sin modificar del GGUF de MisterAI y no aporta diferencias de arquitectura, parámetros ni licencia frente al original de Google, salvo el propio formato cuantizado. Para modelos de traducción alternativos no hay datos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q4_K_M altera el comportamiento respecto al modelo original; la model card advierte explícitamente de que la traducción puede diferir de los resultados del modelo de Google.
- No se documenta la lista de idiomas soportados ni la calidad por idioma; el rendimiento en idiomas de bajos recursos o con formas de escritura no latina no está verificado en este repo.
- No se publican parámetros de inferencia recomendados (temperatura, longitudes máximas, prefijos de idioma válidos), lo que añade trabajo de validación al desarrollador.
- Riesgo de alucinación típico de modelos secuencia-a-secuencia entrenados sobre datos web masivos: posibles omisiones, repeticiones o inventos en textos largos y ruidosos.
- Es un modelo de traducción, no un asistente conversacional: no debe asumirse soporte de instrucciones, chat templates ni tool calling.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y respetar las condiciones de redistribución.
- Repositorio con 350 descargas, 0 likes y creado recientemente (20/12/2026): sin mantenimiento ni soporte declarado por el autor.
- Etiquetas idioma no disponibles en los metadatos del Hub, lo que complica el filtrado automatizado.

## Enlaces

- Repositorio: https://huggingface.co/getwavery/madlad-400
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- Repositorio de origen de la cuantización: https://huggingface.co/MisterAI/madlad400-3b-mt-Q4_K_M-GGUF/tree/9526a1349b777d9b817a1427a3ac15f9cf83f0a9
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
