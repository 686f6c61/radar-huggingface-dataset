# mradermacher/LiTiL-One-GGUF

## Resumen

LiTiL-One es un modelo de lenguaje de 27.320 millones de parámetros orientado al dominio legal, desarrollado por litillabs. Está especializado en tareas de contratos, redlining (revisión y marcado de cambios en documentos contractuales), razonamiento agéntico y tool calling, según las etiquetas de su model card. La arquitectura declarada en las etiquetas es qwen3_5, lo que sugiere una base derivada de la familia Qwen 3.5, aunque no se detalla en la información disponible.

El repositorio analizado es una cuantización estática en formato GGUF publicada por mradermacher, que facilita la ejecución del modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo original está publicado por litillabs bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

La relevancia de esta ficha radica en que combina un tamaño intermedio (27B) con capacidades declaradas de contexto largo, razonamiento multi-paso y llamada a herramientas, orientadas a flujos de trabajo legales automatizados. Sin embargo, la información pública disponible es escasa: no hay benchmarks publicados, no se detalla la composición del dataset de entrenamiento y la model card del cuantizador es genérica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3_5 en la model card; detalles no disponibles) |
| Parámetros totales | 27.320.697.856 (27,3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la etiqueta long-context sugiere contexto extendido, sin cifra concreta) |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS (estáticas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Modelo base | litillabs/LiTiL-One |
| Tamaño del repo | 71,4 GB |
| MMProj (multimodal) | disponible (mmproj-Q8_0 y mmproj-f16) |

## Arquitectura y entrenamiento

La model card del cuantizador no aporta detalles sobre la arquitectura interna más allá de la etiqueta qwen3_5, que apunta a una base de la familia Qwen 3.5. El recuento de parámetros (27,3B) es consistente con un transformer denso de tamaño intermedio. No se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones. La presencia de ficheros mmproj indica soporte multimodal (probablemente visión), aunque no se detalla qué modalidad cubre.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o fine-tuning supervisado. Las etiquetas sugieren un entrenamiento orientado a tareas legales (legal, contracts, redlining), razonamiento agéntico (agentic, tool-calling, reasoning) y contexto largo (long-context), pero se desconoce la metodología concreta. Tampoco se documenta el proceso de alineación ni las fases de post-entrenamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso (etiqueta reasoning).
- Razonamiento agéntico y ejecución de tareas en varios pasos (etiqueta agentic).
- Tool calling / function calling (etiqueta tool-calling).
- Procesamiento de documentos legales: contratos y redlining (etiquetas legal, contracts, redlining).
- Ventana de contexto extendida (etiqueta long-context; cifra no disponible).
- Capacidad multimodal mediante ficheros mmproj (modalidad exacta no especificada).
- Soporte de etiquetas think para modo de razonamiento (según la etiqueta reasoning; no confirmado en detalle).
- Idioma: inglés exclusivamente según la model card.

## Casos de uso

- Revisión de contratos y redlining automatizado: el modelo puede analizar cláusulas, proponer modificaciones y marcar cambios en documentos contractuales, aprovechando su especialización declarada en el dominio legal.
- Asistencia a equipos jurídicos internos: generación de borradores de cláusulas y resúmenes de contratos, con la ventaja de su contexto largo para procesar documentos extensos.
- Extracción de información estructurada de contratos: combinado con tool calling, puede invocar funciones para volcar datos extraídos (partes, fechas, obligaciones) a sistemas de gestión documental.
- Agentes de flujo legal multi-paso: encadenar pasos de búsqueda, comparación y redacción mediante razonamiento agéntico y llamadas a herramientas.
- Automatización de due diligence documental: procesar lotes de contratos y generar informes comparativos, apoyándose en la ventana de contexto extendida.
- Análisis de riesgos contractuales: identificar cláusulas problemáticas y clasificar riesgos, integrándose en pipelines internos de revisión.
- Prototipado en local con GGUF: desplegar el modelo en estaciones de trabajo con GPU de consumo para pruebas de concepto legales sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la cuantización Q4_K_S ocupa 15,9 GB, por lo que requiere aproximadamente 16 GB de VRAM más el espacio para el contexto (KV cache). Las cuantizaciones de mayor calidad (Q8_0, f16) superan los 27 GB y 54 GB respectivamente.
- GPU recomendadas: para Q4_K_S, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente. Para Q8_0 se recomienda A100 40 GB, H100 o RTX 6000 Ada. El modelo completo en f16 requiere A100 80 GB o H100 80 GB.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB, justo para Q4_K_S con contexto reducido) y GPUs con 16 GB o más para cuantizaciones Q4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput: no disponibles. La etiqueta endpoints_compatible sugiere compatibilidad con endpoints tipo API, sin datos de rendimiento.

## Comparativa con modelos similares

No se dispone de información sobre benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el modelo comparte tamaño (27B) con la familia Qwen 3.5, pero no se dispone de datos de rendimiento para establecer una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LiTiL-One | 27,3B | no disponible | Apache 2.0 | GGUF y safetensors |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se garantiza calidad en castellano ni en otros idiomas.
- No hay benchmarks publicados que permitan validar las capacidades declaradas (legal, reasoning, tool calling).
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en dominio legal donde los errores tienen consecuencias contractuales.
- No se documentan sesgos conocidos ni el proceso de alineación, lo que dificulta evaluar riesgos en producción.
- La model card del cuantizador es genérica y no aporta información sobre el entrenamiento del modelo original.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de documentación sobre el dataset de entrenamiento impide descartar problemas de procedencia de datos.
- El tamaño del repo (71,4 GB) y la cantidad de cuantizaciones pueden dificultar la selección; se recomienda Q4_K_S para pruebas iniciales.
- No se especifica la longitud exacta de contexto, lo que impide planificar cargas de documentos largos con precisión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LiTiL-One-GGUF
- Modelo base: https://huggingface.co/litillabs/LiTiL-One
- Página de descargas del cuantizador: https://hf.tst.eu/model#LiTiL-One-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
