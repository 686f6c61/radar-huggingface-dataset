# gsgun/medgemma-2-26B-A4B-it-abliterated-lowkl-NVFP4

## Resumen

MedGemma 2 26B MoE (A4B) es un modelo multimodal de Google especializado en comprensión de texto e imagen de ámbito médico, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales de la base. Se distribuye como checkpoint instruction-tuned con mezcla de expertos: 25,2B parámetros totales y aproximadamente 3,8B activos por token, lo que permite desplegarlo en servidores on-premise hospitalarios con un coste computacional por token comparable a un modelo denso de 4B. Soporta texto y visión (imágenes 2D, volúmenes 3D y vídeo), con salida únicamente textual y una ventana de contexto validada de hasta 128K tokens.

La ficha que nos ocupa, `gsgun/medgemma-2-26B-A4B-it-abliterated-lowkl-NVFP4`, es una derivación de terceros: un proceso de *abliteration* con regularización KL baja aplicado sobre el checkpoint oficial, cuantizado a NVFP4 (4 bits en formato de punto flotante de NVIDIA) mediante ModelOpt. El objetivo declarado de estas técnicas es reducir los rechazos del modelo ante peticiones que el checkpoint original declinaría, a costa de una posible degradación del alineamiento y de la precisión clínica. El resultado pesa 16,5 GB y requiere `transformers` con soporte de `gemma4`.

Es relevante ahora porque MedGemma 2 representa el salto de Google de un modelo de preguntas y respuestas multimodal pasivo a modelos con razonamiento orientado a flujos clínicos reales, y porque las variantes abliteradas y cuantizadas de este tipo circulan con rapidez en la comunidad, lo que exige criterios claros para evaluar su idoneidad en producción sanitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), mezcla de expertos en la variante 26B |
| Parametros totales | 25,2B segun model card oficial (13.564.218.672 segun safetensors del repo) |
| Parametros activos | ~3,8B por token (MoE) |
| Longitud de contexto | Validada hasta 128K tokens (la variante 4B soporta 256K) |
| Tipos de cuantizacion | NVFP4 (4 bits float, ModelOpt); el checkpoint base admite otras cuantizaciones no documentadas en esta ficha |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | safetensors (NVFP4), libreria transformers |

Otros datos tecnicos: 30 capas, ventana deslizante de 1.024 tokens, vocabulario de 262K tokens, 8 expertos activos de 128 totales mas 1 compartido, encoder de visión de ~550M parámetros, relación de atención local-global 5:1, p-RoPE con p=0,25 en capas de atención global y RoPE en locales, frecuencias de 1M y 10k respectivamente.

## Arquitectura y entrenamiento

La base es Gemma 4 en su diseño MoE de 26B, sin cambios arquitectónicos por parte de Google. El post-entrenamiento parte del checkpoint Gemma 4 y utiliza datos médicos desidentificados y con licencia: texto médico, pares pregunta-respuesta clínicos, datos de historia clínica electrónica en formato FHIR, imágenes de radiología 2D y 3D, histopatología, oftalmología, dermatología, documentos médicos y, en la variante 4B, audio médico. A diferencia de MedGemma 1 y 1.5, que empleaban un encoder de visión derivado de MedSigLIP, MedGemma 2 usa los encoders de visión nativos de Gemma 4 sin pre-entrenamiento médico adicional del encoder.

Sobre esta base, el autor de la ficha aplica *abliteration* con regularización KL baja: se modifican las direcciones de rechazo en el espacio de activaciones para reducir las negativas del modelo, penalizando la divergencia respecto al modelo original mediante una KL baja para limitar el daño al resto de capacidades. Posteriormente se cuantiza a NVFP4 con ModelOpt. No se documentan en la información disponible el volumen de tokens de post-entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO en la variante abliterada.

## Capacidades

- Generación de texto y razonamiento clínico multi-paso sobre casos médicos.
- Comprensión de imágenes médicas 2D, volúmenes 3D (TC, RM) y vídeo, con salida textual.
- Respuesta a preguntas sobre documentos clínicos e historia clínica electrónica en formato FHIR.
- Procesamiento de contexto largo (hasta 128K tokens) para historiales completos o informes extensos.
- Capacidad de razonamiento con etiquetas think, heredada del post-entrenamiento de MedGemma 2.
- Uso de herramientas y flujos agénticos según la evaluación del modelo base (la model card menciona tareas de *agentic tool use*).
- Multilingüismo: no disponible en la información proporcionada.
- La variante abliterada reduce los rechazos ante peticiones que el modelo original declinaría; esto no equivale a una capacidad nueva, sino a un cambio de comportamiento.

## Casos de uso

- Triaje radiológico asistido: el modelo puede recibir una imagen 2D o un volumen 3D y generar un informe descriptivo preliminar; su encoder de visión de ~550M parámetros y el contexto de 128K permiten adjuntar series completas junto con el historial del paciente.
- Revisión de historiales clínicos electrónicos: con 128K tokens de contexto puede ingerir múltiples encuentros FHIR y responder preguntas de seguimiento sobre evolución, medicación o alergias.
- Documentación clínica automática: generación de resúmenes de alta, notas de evolución o codificación asistida a partir de texto e imágenes adjuntas.
- Segunda opinión en dermatología u oftalmología: análisis de imágenes de lesiones o fondo de ojo con generación de texto descriptivo para revisión por especialista.
- Asistente de formación médica: resolución razonada de casos clínicos con explicación paso a paso, aprovechando el modo de razonamiento.
- Investigación retrospectiva: extracción estructurada de variables desde informes y estudios de imagen en cohortes, con la ventaja de poder ejecutarse on-premise en servidores hospitalarios gracias a sus ~3,8B parámetros activos.
- Despliegue en entornos con requisitos de privacidad: al caber en una GPU de 24-48 GB en NVFP4, permite inferencia local sin enviar datos de pacientes a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones en clasificación multimodal, uso agéntico de herramientas, *grounding*, contexto largo con EHR y tareas de texto, pero los valores numéricos no se incluyen en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada: el repo pesa 16,5 GB en NVFP4, por lo que la inferencia cabe en GPUs con 24 GB de VRAM (RTX 4090, L40S, A10G de 24 GB) dejando margen para caché KV; con contexto de 128K la caché KV crece y conviene 48 GB o más.
- GPU recomendadas: H100 o A100 80 GB para contexto largo y throughput alto; L40S o RTX 6000 Ada (48 GB) para despliegues equilibrados; RTX 4090 para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con contexto moderado; en GPUs de 16 GB probablemente no por el peso de los pesos más la caché.
- Opciones de despliegue: `transformers` con soporte de `gemma4` y ModelOpt para NVFP4; vLLM y TGI si incorporan soporte de NVFP4 y de la arquitectura Gemma 4 MoE; llama.cpp/Ollama requerirían una conversión a GGUF no disponible en este repo.
- Latencia y throughput: no disponibles en la información proporcionada; al ser MoE con ~3,8B activos, el coste por token es bajo en comparación con un denso de 25B, pero el rendimiento real depende del backend y del soporte de NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 26B MoE (A4B) original | 25,2B totales / ~3,8B activos | 128K | Texto, visión | HAI-DEF | Hugging Face, Model Garden |
| MedGemma 2 4B (E4B) | ~8B totales / 4,5B efectivos | 128K | Texto, visión, audio | HAI-DEF | Hugging Face, Model Garden |
| Esta ficha (abliterated NVFP4) | 25,2B totales / ~3,8B activos | 128K | Texto, visión | HAI-DEF | Hugging Face (repo de terceros) |

No se dispone de datos de benchmarks para comparar el rendimiento relativo entre estas variantes.

## Limitaciones y advertencias

- El proceso de *abliteration* altera el alineamiento del modelo: puede generar contenido que el checkpoint original rechazaría, incluido material clínico inapropiado o potencialmente dañino. No debe usarse como sustituto del juicio clínico.
- La cuantización NVFP4 puede degradar la precisión en tareas sensibles, especialmente en lectura de imágenes médicas y razonamiento numérico; no se han publicado evaluaciones de esta variante cuantizada.
- Riesgo de alucinación en contenido médico: el modelo puede inventar hallazgos, valores analíticos o referencias; requiere validación humana obligatoria.
- Licencia HAI-DEF: restringe el uso a aplicaciones sanitarias y exige el cumplimiento de los términos de Google; no es una licencia de código abierto permisiva. Verificar compatibilidad antes de uso comercial.
- El repo es de un tercero (`gsgun`), no oficial de Google; no hay garantías de integridad ni de correspondencia exacta con el checkpoint base.
- Idiomas soportados no documentados en esta ficha; el rendimiento en castellano no está verificado.
- Contexto validado en 128K tokens, pero la calidad en el extremo superior de la ventana no está cuantificada en la información disponible.
- Sin resultados de benchmarks publicados para esta variante, por lo que no se puede afirmar su equivalencia funcional con el modelo original.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/gsgun/medgemma-2-26B-A4B-it-abliterated-lowkl-NVFP4
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Paper de referencia: Sellergren, Andrew, et al. "An open vision-language model for diverse medical applications." Nature Medicine (2026): 1-10.
