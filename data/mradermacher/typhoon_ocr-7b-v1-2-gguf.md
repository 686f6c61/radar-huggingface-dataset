# mradermacher/typhoon_ocr-7b-v1.2-GGUF

## Resumen

typhoon_ocr-7b-v1.2 es un modelo de visión-lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) especializado en reconocimiento óptico de caracteres (OCR) y comprensión de documentos, desarrollado por Adun. El repositorio analizado es una colección de cuantizaciones GGUF generada por mradermacher a partir del modelo base original, pensada para facilitar la ejecución local del modelo en hardware de consumo y en entornos de inferencia basados en llama.cpp.

El modelo trabaja con los idiomas tailandés (th) e inglés (en), lo que lo convierte en una opción especialmente relevante para el procesamiento de documentos en tailandés, un idioma con menos cobertura en los modelos OCR de código abierto habituales. Incluye ficheros mmproj (proyector multimodal) que habilitan el procesamiento de imágenes junto con el modelo de lenguaje, y se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones significativas.

La relevancia de esta ficha radica en que ofrece cuantizaciones estáticas en un rango amplio de precisiones (desde Q2_K de 3,1 GB hasta f16 de 15,3 GB), permitiendo desplegar un modelo multimodal de 7,6B en GPUs de consumo con 6-8 GB de VRAM en configuraciones Q4, algo poco habitual en modelos de OCR de código abierto con soporte multilingüe tailandés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal visión-lenguaje; el repositorio incluye proyector multimodal mmproj) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal en mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en transformers |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Adun/typhoon_ocr-7b-v1.2 en la información proporcionada. Los metadatos indican que es un modelo multimodal (visión-lenguaje) con un proyector multimodal separado (mmproj), lo que sugiere un diseño típico de VLM compuesto por un codificador visual, un proyector y un modelo de lenguaje de 7,6B parámetros. El nombre "typhoon" apunta a la familia Typhoon de modelos tailandeses, aunque no se confirma la relación exacta en la documentación disponible.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras optimizaciones de alineación. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. Las cuantizaciones proporcionadas son estáticas (no se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicación), según indica el propio autor de las cuantizaciones.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) y extracción de texto a partir de imágenes, dado el nombre del modelo y la presencia de proyector multimodal.
- Comprensión de documentos con soporte para tailandés e inglés.
- Procesamiento multimodal: entrada de imágenes junto con texto mediante los ficheros mmproj.
- Generación de texto conversacional (etiqueta "conversational" en los metadatos).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a tailandés e inglés.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Digitalización de documentos en tailandés: el modelo puede extraer texto de imágenes de documentos administrativos, facturas o formularios en tailandés, un caso poco cubierto por los modelos OCR de código abierto habituales, gracias a su entrenamiento específico en ese idioma.
- Procesamiento de formularios y recibos en inglés y tailandés: integrado en pipelines de extracción de datos estructurados, el modelo puede convertir imágenes de documentos en texto utilizable para sistemas de contabilidad o ERP.
- Digitalización de archivos históricos o bibliotecas: con cuantizaciones Q4_K_M de 4,8 GB, puede desplegarse en servidores modestos para procesar grandes volúmenes de documentos escaneados en tailandés.
- Asistencia a la accesibilidad: conversión de imágenes con texto en tailandés o inglés a texto legible para lectores de pantalla, ejecutándose localmente en equipos de consumo.
- Extracción de texto en entornos con requisitos de privacidad: al poder ejecutarse localmente con llama.cpp y cuantizaciones Q4, permite procesar documentos confidenciales sin enviar imágenes a servicios en la nube.
- Prototipado de aplicaciones VLM en tailandés: investigadores que necesiten un modelo OCR open source para tailandés pueden usar las cuantizaciones GGUF para pruebas rápidas en GPUs de consumo antes de escalar al modelo base completo.
- Automatización de la digitalización de correo postal o documentos físicos: en combinación con un pipeline de captura de imágenes, el modelo puede transcribir documentos entrantes en tailandés e inglés para su clasificación posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, solo pesos del modelo de lenguaje): Q2_K aproximadamente 3,1 GB; Q3_K_S 3,6 GB; Q3_K_M 3,9 GB; Q3_K_L 4,2 GB; IQ4_XS 4,4 GB; Q4_K_S 4,6 GB; Q4_K_M 4,8 GB; Q5_K_S 5,4 GB; Q5_K_M 5,5 GB; Q6_K 6,4 GB; Q8_0 8,2 GB; f16 15,3 GB. A esto hay que sumar el proyector multimodal (mmproj-Q8_0 de 1,0 GB o mmproj-f16 de 1,5 GB) y la memoria del contexto KV.
- GPU recomendadas: para cuantizaciones Q4_K_M (4,8 GB) más mmproj-Q8_0 (1,0 GB) y contexto, una GPU con 8 GB de VRAM es suficiente; para Q5/Q6 se recomienda 10-12 GB; para Q8_0 se recomienda 12-16 GB; para f16 se necesitan al menos 24 GB (RTX 3090/4090, A5000) o GPUs de datacenter como A100/H100.
- Cabe en GPU de consumo: sí, en configuraciones Q2_K a Q4_K_M con GPUs de 6-8 GB (RTX 3060, RTX 4060, RTX 2070, etc.), siempre que se reserve memoria para el proyector multimodal y el contexto.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (a partir de GGUF), servidores compatibles con GGUF como llama-cpp-python; vLLM y TGI no soportan GGUF de forma nativa, por lo que para esos motores habría que usar el modelo base en transformers.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| typhoon_ocr-7b-v1.2 (este) | 7,6B | no disponible | th, en | MIT | GGUF | OCR multimodal con soporte tailandés |
| Adun/typhoon_ocr-7b-v1.2 (base) | 7,6B | no disponible | th, en | MIT | transformers | Modelo original sin cuantizar |
| Otros modelos OCR open source de ~7B | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría. La principal diferenciación de este modelo es su especialización en OCR para tailandés e inglés con licencia MIT y cuantizaciones GGUF listas para uso local.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al estar entrenado principalmente en tailandés e inglés, el rendimiento en otros idiomas será previsiblemente pobre.
- Riesgo de alucinación: como todo modelo generativo, puede producir texto inventado en tareas de OCR cuando la imagen es de baja calidad o contiene texto ambiguo; se recomienda validación en producción.
- Limitaciones de contexto o idioma: solo se declaran tailandés e inglés; la longitud de contexto no está documentada, lo que dificulta planificar documentos largos.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial; no obstante, conviene verificar la licencia del modelo base Adun/typhoon_ocr-7b-v1.2 y de los datos de entrenamiento subyacentes.
- Las cuantizaciones son estáticas (no imatrix/ponderadas), por lo que las versiones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad del OCR; se recomienda Q4_K_M o superior para producción.
- El repositorio ocupa 70,4 GB en total por incluir todas las cuantizaciones; hay que descargar solo los ficheros necesarios.
- No se han publicado benchmarks, por lo que no es posible verificar el rendimiento real frente a alternativas.
- El número de descargas (17) y likes (0) es muy bajo, lo que sugiere poca validación comunitaria del modelo hasta la fecha.

## Enlaces

- Repositorio Hugging Face de las cuantizaciones: https://huggingface.co/mradermacher/typhoon_ocr-7b-v1.2-GGUF
- Modelo base: https://huggingface.co/Adun/typhoon_ocr-7b-v1.2
- Página de descarga con vista general del modelo: https://hf.tst.eu/model#typhoon_ocr-7b-v1.2-GGUF
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafana de comparación de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de peticiones de cuantizaciones de mradermacher: https://huggingface.co/mradermacher/model_requests
