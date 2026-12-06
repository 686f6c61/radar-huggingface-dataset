# heabsy/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una cuantización en formato GGUF del modelo heabsy/Qwen3.8-27B-Uncensored, un modelo de lenguaje de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) publicado por el usuario heabsy en Hugging Face. Se distribuye como un derivado "abliterated" y "uncensored" de la familia Qwen, orientado a usos conversacionales, razonamiento y tool calling, con soporte declarado de entrada image-text-to-text (multimodal) y contexto largo. El repositorio tiene un tamano de 202,3 GB, coherente con múltiples archivos GGUF de distintas cuantizaciones.

La relevancia de esta ficha es limitada y conviene advertirlo desde el principio: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, fue creado el 6 de diciembre de 2026 y actualizado un minuto después, y el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face. No se dispone de model card pública con detalles de entrenamiento, benchmarks ni composición del dataset.

Por tanto, esta ficha documenta lo que la metadata de Hugging Face permite afirmar con rigor y marca explícitamente como "no disponible" todo aquello que no se puede verificar. El modelo se presenta como una opción para despliegue local vía llama.cpp con cuantizaciones imatrix, pero su condición de derivado no oficial, sin tracción comunitaria y con licencia propia del autor, exige cautela antes de considerarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de la familia Qwen; no se detalla en la metadata) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el tag "long-context" sugiere ventana extendida, sin cifra publicada) |
| Tipos de cuantizacion | GGUF (varias cuantizaciones; se menciona el uso de imatrix; niveles concretos no disponibles) |
| Idiomas soportados | en, multilingual |
| Licencia | heabsy-model-license (license:other) |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye presumiblemente en safetensors, no confirmado |
| Pipeline | image-text-to-text |
| Acceso | Restringido (gated) |
| Tamano del repo | 202,3 GB |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna en la metadata disponible. El tag "qwen3.8" y el modelo base heabsy/Qwen3.8-27B-Uncensored apuntan a un transformer de la familia Qwen, y el pipeline image-text-to-text indica capacidades multimodales de entrada (imagen y texto), pero no se confirma si se trata de un transformer denso, un MoE o una arquitectura híbrida. Tampoco se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO o similar.

El aspecto técnico diferencial declarado es el carácter "abliterated" y "uncensored": se trata de una modificación de los pesos orientada a eliminar o reducir los mecanismos de rechazo del modelo original, práctica habitual en la comunidad pero sin metodología documentada en este repositorio. La cuantización GGUF se ha generado con imatrix (matriz de importancia), lo que suele mejorar la fidelidad de las cuantizaciones de baja precisión respecto a cuantizaciones estándar. No hay información sobre innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno (tag "conversational").
- Razonamiento explícito (tag "reasoning"), presumiblemente con etiquetas think, aunque no se documenta el formato exacto.
- Tool calling / function calling (tag "tool-calling").
- Procesamiento de imagen y texto como entrada (pipeline image-text-to-text).
- Capacidades multilingües declaradas (tag "multilingual", con inglés como idioma principal).
- Modo "uncensored"/"abliterated": menor tendencia a rechazar peticiones, sin garantías ni documentación de cómo se ha conseguido.
- Contexto largo (tag "long-context"), sin cifra concreta publicada.
- Despliegue local vía llama.cpp gracias al formato GGUF.

## Casos de uso

- Despliegue local en estación de trabajo: al distribuirse en GGUF, puede ejecutarse con llama.cpp u Ollama en hardware de consumo, lo que permite experimentar con un modelo de 27 B sin depender de APIs externas.
- Investigación sobre alineación y rechazo: el carácter abliterated lo hace útil para estudiar cómo varía la tasa de rechazo respecto al modelo base, siempre en entornos controlados y con revisión ética.
- Prototipado de asistentes conversacionales: sus tags de conversación y tool calling permiten montar demos de agentes que invocan funciones, aunque sin benchmarks que respalden su fiabilidad.
- Experimentos multimodales: el pipeline image-text-to-text permite probar tareas de descripción de imágenes o VQA en local, con la cautela de que no hay evaluación publicada de calidad.
- Generación de texto creativo sin filtros: el ajuste uncensored atrae a usuarios que buscan ficción o contenido que los modelos alineados rechazan; requiere revisión legal y de política de contenido antes de cualquier uso público.
- Evaluación comparativa de cuantizaciones: al ofrecer varias cuantizaciones GGUF con imatrix, sirve para medir la degradación de calidad entre niveles de compresión en un modelo de 27 B.
- Base para fine-tuning experimental: el modelo base en safetensors (heabsy/Qwen3.8-27B-Uncensored) podría servir de punto de partida para ajustes propios, sujeto a la licencia del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 27,3 B parámetros, una cuantización Q4_K_M ronda los 16-17 GB de pesos; Q5_K_M en torno a 19-20 GB; Q8_0 cerca de 29 GB; FP16 requeriría aproximadamente 55 GB solo para pesos. Estas cifras son estimaciones por tamano, no datos publicados por el autor.
- GPU recomendadas: para FP16, A100 80 GB o H100; para Q8_0, A100 40 GB o dos RTX 4090; para Q4/Q5, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para los pesos, con margen para contexto moderado.
- GPU de consumo: sí cabe en RTX 4090/3090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) solo con cuantizaciones Q3 o inferiores, con pérdida de calidad apreciable.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este caso sin conversión.
- Latencia y throughput: no disponibles; dependerán de la GPU, la cuantización y la longitud de contexto, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| heabsy/Qwen3.8-27B-Uncensored-GGUF | 27,3 B | no disponible | heabsy-model-license | Gated, 0 descargas | Derivado no oficial, sin benchmarks |
| Qwen2.5-32B-Instruct (referencia de la familia) | 32,5 B | 32.768 tokens (128K con RoPE) | Apache 2.0 (segun version) | Pública, amplia adopción | Modelo oficial con benchmarks publicados |
| Gemma 2 27B | 27 B | 8.192 tokens | Gemma license | Pública | Tamano comparable, licencia con restricciones de uso |
| Mistral Small 24B | 24 B | 32.768 tokens (128K) | Apache 2.0 | Pública | Alternativa densa de tamano similar |

La comparación es orientativa: los datos de los modelos de referencia provienen del conocimiento general de la familia y no de la metadata de este repositorio. Para el modelo de heabsy no hay benchmarks que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de model card detallada: no hay evidencia publicada de calidad, por lo que no debería usarse en producción sin evaluación propia.
- Modelo derivado no oficial: no procede de Alibaba/Qwen ni de un laboratorio reconocido; la metodología de abliteration no está documentada.
- El ajuste "uncensored" puede aumentar la probabilidad de contenido dañino, sesgado o ilegal; requiere filtros y revisión humana en cualquier despliegue público.
- Riesgo de alucinación no cuantificado; sin benchmarks no se puede estimar su fiabilidad en tareas factuales.
- Idiomas: aunque declara "multilingual", solo el inglés está confirmado como idioma de trabajo; el rendimiento en castellano es desconocido.
- Licencia "heabsy-model-license" (license:other): no es una licencia estándar; hay que leer los términos antes de cualquier uso comercial, y el acceso gated implica aceptar condiciones adicionales.
- Contexto largo declarado por tag pero sin cifra: no se debe asumir una ventana concreta sin probarla.
- Tracción nula (0 descargas, 0 likes) y fecha de creación muy reciente: sin comunidad que haya validado el modelo, los riesgos de calidad y de seguridad son mayores.
- Repositorio de 202,3 GB: requiere espacio en disco considerable y descarga lenta; conviene seleccionar solo la cuantización necesaria.

## Enlaces

- Modelo GGUF: https://huggingface.co/heabsy/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/heabsy/Qwen3.8-27B-Uncensored
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
