# mradermacher/CoMT-4B-GGUF

## Resumen

CoMT-4B-GGUF es la colección de cuantizaciones GGUF del modelo CoMT-4B, publicada por el usuario mradermacher a partir del modelo base Deiweiwei/CoMT-4B. Se trata de un modelo conversacional de aproximadamente 4.411 millones de parámetros (4,4 B) orientado a tareas de diálogo, distribuido bajo licencia Apache 2.0 y con soporte declarado únicamente para inglés. La relevancia de esta ficha radica en que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados, algo inviable con los pesos originales en precisión completa.

El repositorio incluye un conjunto amplio de cuantizaciones estáticas (desde Q2_K hasta f16) y dos ficheros mmproj, lo que sugiere capacidades multimodales en el modelo base, aunque la model card del cuantizador no detalla la arquitectura ni el entrenamiento. El tamaño total del repositorio es de 41,0 GB, repartido entre todas las variantes. No se han publicado resultados de benchmarks ni detalles técnicos del entrenamiento en la información disponible.

La ficha se centra en lo que se puede verificar: especificaciones de cuantización, formatos, requisitos de hardware y consideraciones de despliegue. Cualquier dato sobre arquitectura interna, dataset de entrenamiento o rendimiento se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer conversacional, segun tags de Hugging Face) |
| Parametros totales | 4.411.424.256 (4,4 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base usa safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Deiweiwei/CoMT-4B en la documentación proporcionada. Los tags de Hugging Face lo clasifican como `transformers` y `conversational`, con un total de 4.411.424.256 parámetros, lo que encaja con un transformer decoder-only de escala ~4B, pero no se confirma la familia arquitectónica, el número de capas, la dimensión oculta ni el mecanismo de atención.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. La presencia de ficheros `mmproj` (proyección multimodal) en el repositorio GGUF indica que el modelo base incorpora algún tipo de entrada multimodal (probablemente visión), pero el cuantizador no especifica qué modalidades ni cómo se entrenaron. No hay información sobre innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag `conversational` del modelo base.
- Entrada multimodal: la existencia de ficheros `mmproj-Q8_0` y `mmproj-f16` sugiere soporte de al menos una modalidad adicional (habitualmente visión), aunque no se detalla en la información disponible.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue local de un asistente conversacional en inglés: con la cuantización Q4_K_M (2,8 GB) el modelo cabe en GPUs de consumo de 6-8 GB de VRAM y permite conversaciones multi-turno sin conexión, útil para prototipos y demos privadas.
- Integración en aplicaciones de escritorio o edge: los ficheros Q2_K (1,9 GB) y Q3_K_S (2,2 GB) permiten ejecutar el modelo en portátiles con poca VRAM o incluso en CPU mediante llama.cpp, a costa de cierta pérdida de calidad.
- Experimentación con modelos multimodales pequeños: los ficheros mmproj permiten probar pipelines de visión-lenguaje en local con llama.cpp, siempre que se valide la calidad real del modelo base.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantización del mismo modelo, lo que facilita estudios de compromiso calidad/tamaño en entornos de investigación.
- Filtrado y clasificación de texto en inglés: para tareas de etiquetado o moderación sencilla donde no se requiera contexto largo ni razonamiento complejo, una cuantización Q5_K_M (3,3 GB) ofrece un buen equilibrio.
- Base para fine-tuning ligero o destilación: al ser Apache 2.0, se puede usar como punto de partida para ajustes con LoRA en inglés, aunque conviene verificar primero las capacidades reales del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~1,9 GB; Q3_K_M ~2,3 GB; Q4_K_M ~2,8 GB; Q5_K_M ~3,3 GB; Q6_K ~3,7 GB; Q8_0 ~4,8 GB; f16 ~8,9 GB. Añadir ~0,6-0,9 GB si se usa el mmproj multimodal.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las cuantizaciones mayores; A100/H100 solo si se necesita servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, desde GPUs de 4 GB (Q2_K/Q3_K_S) hasta 8-12 GB para Q8_0 y f16.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; los endpoints declarados como `endpoints_compatible` permiten su uso en infraestructuras tipo Inference Endpoints.
- Latencia y throughput: no disponibles; dependerán fuertemente de la GPU, la cuantización y el backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CoMT-4B-GGUF (este) | 4,4 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estáticas de un modelo base poco documentado |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K | Apache 2.0 | safetensors, GGUF | Ampliamente evaluado, multilingüe, con benchmarks públicos |
| Llama-3.2-3B-Instruct | 3,2 B | 128 K | Llama 3.2 Community | safetensors, GGUF | Buen rendimiento en inglés, licencia con restricciones |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | MIT | safetensors, GGUF | Fuerte en razonamiento y código, benchmarks publicados |

La comparación es orientativa: no hay datos de rendimiento de CoMT-4B que permitan situarlo frente a estas alternativas. La principal desventaja frente a ellas es la ausencia de benchmarks y de documentación técnica del modelo base.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones independientes del modelo base; el rendimiento real es desconocido.
- La model card del cuantizador no describe la arquitectura, el entrenamiento ni el contexto máximo, lo que dificulta planificar su uso en producción.
- Idioma limitado al inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos de esta escala, agravado por la falta de evaluación pública.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- Aunque la licencia es Apache 2.0, conviene verificar la procedencia de los datos de entrenamiento del modelo base antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Los ficheros mmproj indican multimodalidad, pero no se documenta qué modalidad ni con qué calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CoMT-4B-GGUF
- Modelo base: https://huggingface.co/Deiweiwei/CoMT-4B
- Página de descargas del cuantizador: https://hf.tst.eu/model#CoMT-4B-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica de perplejidad por cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
