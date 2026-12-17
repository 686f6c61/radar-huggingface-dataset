# mradermacher/Shakk-Dawn-9B-GGUF

## Resumen

Shakk-Dawn-9B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Fluqxo/Shakk-Dawn-9B, publicada por el usuario mradermacher. El modelo base es un transformer de aproximadamente 9.197 millones de parámetros (9,2 B) con capacidades de visión, tool calling y conversación multi-turno, según las etiquetas de la model card. Incluye soporte para seis idiomas (portugués, inglés, español, alemán, francés y chino) y se distribuye bajo licencia Apache 2.0.

La relevancia de esta publicación radica en que facilita el despliegue local del modelo mediante llama.cpp, Ollama y otros runtimes compatibles con GGUF, ofreciendo cuantizaciones estáticas que van desde Q2_K hasta Q8_0 y f16. El repositorio ocupa 56,0 GB e incluye ficheros mmproj (proyección multimodal) separados en Q8_0 y f16, necesarios para habilitar las capacidades de visión junto con el modelo de lenguaje.

No se dispone de información detallada sobre la arquitectura interna, el dataset de entrenamiento ni resultados de benchmarks en la documentación proporcionada, por lo que esta ficha se centra en lo que sí está documentado: parámetros, cuantizaciones disponibles, idiomas y licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (detalles internos no disponibles) |
| Parámetros totales | 9.197.093.888 (9,2 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS; mmproj en Q8_0 y f16 |
| Idiomas soportados | pt, en, es, de, fr, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base más allá de las etiquetas "multimodal", "vision", "tool-calling" y "dpo". La etiqueta DPO indica que se aplicó entrenamiento con optimización directa de preferencias, aunque no se especifican los datasets, el número de tokens de entrenamiento ni los detalles del proceso de alineación.

La publicación de mradermacher es una cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) generada directamente desde el modelo base Fluqxo/Shakk-Dawn-9B. No se han generado cuantizaciones con imatrix o ponderadas para esta versión, según indica el propio autor. La proyección multimodal (mmproj) se distribuye como ficheros separados, lo que permite cargar el modelo de visión junto con el modelo de lenguaje en runtimes compatibles con GGUF.

## Capacidades

- Generación de texto conversacional multi-turno.
- Capacidades de visión (multimodal), habilitadas mediante los ficheros mmproj.
- Tool calling / function calling, según las etiquetas del modelo.
- Soporte multilingüe en seis idiomas: portugués, inglés, español, alemán, francés y chino.
- Alineación mediante DPO (optimización directa de preferencias).
- Compatible con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades de razonamiento extendido, modo thinking, audio ni generación de código específica.

## Casos de uso

- Atención al cliente multilingüe: el modelo puede gestionar conversaciones en seis idiomas con soporte de tool calling, integrándose en sistemas de tickets o chat que requieran llamar a APIs de pedidos o consultas.
- Análisis de imágenes con descripción textual: gracias a la proyección multimodal (mmproj), puede procesar capturas, documentos escaneados o fotografías y generar descripciones o extraer información en español, inglés o portugués.
- Asistentes de escritorio locales: al distribuirse en GGUF, puede ejecutarse en estaciones de trabajo sin conexión mediante llama.cpp u Ollama, útil en entornos con requisitos de privacidad.
- Automatización de flujos con agentes: el soporte de tool calling permite encadenar llamadas a funciones en pipelines de automatización (por ejemplo, consultas a bases de datos o envío de correos).
- Traducción y resumen multilingüe: la cobertura de seis idiomas lo hace adecuado para tareas de traducción indirecta o resumen de documentos en contextos empresariales europeos y latinoamericanos.
- Prototipado de aplicaciones multimodales: los ficheros mmproj separados permiten cargar solo el componente de visión cuando se necesita, facilitando pruebas de concepto con presupuestos de VRAM reducidos.
- Clasificación y extracción de información de documentos: combinando visión y texto, puede etiquetar facturas, formularios o contratos en distintos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (9,2 B parámetros): aproximadamente 2,5-3 GB en Q2_K, 4-5 GB en Q4_K_M, 6-7 GB en Q6_K y 9-10 GB en Q8_0, más el coste adicional del mmproj (0,7-1,0 GB) si se usa visión.
- GPU recomendadas: RTX 3090/4090 (24 GB) para cuantizaciones altas con visión; A100/H100 para despliegues en producción con mayor concurrencia; GPUs de 8-12 GB (RTX 3060, RTX 4070) para Q4_K_M en modo texto.
- Cabe en GPU de consumo: sí, en cuantizaciones Q2_K a Q5_K_M según la VRAM disponible; Q8_0 requiere al menos 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF; también transformers si se usa el modelo base en safetensors.
- Latencia y throughput: no disponibles en la documentación proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shakk-Dawn-9B-GGUF | 9,2 B | No disponible | Sí (mmproj) | Apache 2.0 | GGUF en HF |
| Fluqxo/Shakk-Dawn-9B (base) | 9,2 B | No disponible | Sí | Apache 2.0 | Safetensors en HF |
| Alternativas de ~9 B con visión | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Riesgo de alucinación: no cuantificado; al ser un modelo conversacional de 9 B, es esperable un riesgo moderado en tareas factuales.
- La longitud de contexto no está documentada, lo que impide garantizar el rendimiento en conversaciones largas.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan la calidad; el autor recomienda IQ-quants sobre cuantizaciones no-IQ de tamaño similar.
- No hay cuantizaciones imatrix o ponderadas disponibles para esta versión, lo que puede afectar a la calidad en comparación con otras publicaciones.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes de visión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento.
- Los ficheros mmproj deben cargarse junto con el modelo para habilitar visión; sin ellos, el modelo solo procesa texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Shakk-Dawn-9B-GGUF
- Modelo base: https://huggingface.co/Fluqxo/Shakk-Dawn-9B
- Página de descargas del autor: https://hf.tst.eu/model#Shakk-Dawn-9B-GGUF
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
