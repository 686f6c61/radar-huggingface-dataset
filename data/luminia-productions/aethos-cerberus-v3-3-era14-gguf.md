# Luminia-productions/AETHOS-Cerberus-v3.3-Era14-GGUF

## Resumen

AETHOS-Cerberus-v3.3-Era14-GGUF es un repositorio de modelos cuantizados en formato GGUF publicado por Luminia-productions (Luminia Privacy Labs). Se presenta como una "suite multi-modelo" que agrupa tres variantes: un MoE Strategist de 35B con contexto nativo de 1M, un Vision Judge de 9B con proyector multimodal y un Scribe-Oracle de 4B orientado a tareas auxiliares de triaje. El repositorio tiene un tamaño de 65,8 GB y los metadatos del Hub indican 4.205.751.296 parámetros en los pesos completos.

La propuesta del autor se centra en una política de "cero cuantización de 4 bits" (solo Q6_K, Q8_0 y F16) y en una supuesta línea de entrenamiento en BF16 puro, junto con etiquetas que apuntan a un modelo base de la familia Qwen4, capacidades de visión y un enfoque declarado de ciberseguridad y privacidad. El modelo declara soporte para inglés, neerlandés y francés, y se distribuye bajo licencia Apache 2.0.

Su relevancia práctica es limitada en el momento de redactar esta ficha: el repositorio registra 0 descargas y 0 likes, no incluye resultados de benchmarks y buena parte de las afirmaciones técnicas de la model card (contexto de 1M, arquitectura MoE de 256 expertos, entrenamiento en BF16 puro) no están verificadas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según model card: 256 expertos en la variante Shogun-35B); detalles de atención no disponibles |
| Parametros totales | 4.205.751.296 en los pesos completos según metadatos del Hub; la model card describe variantes de 35B, 9B y 4B (no disponible la correspondencia exacta con el dato del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens nativos declarados para Shogun-35B; 32K en Judge-9B; 16K en Scribe-4B (valores de la model card, no verificados) |
| Tipos de cuantizacion | Q6_K, Q8_0, F16 (política declarada de "0% Q4"); caché KV recomendada en Q8_0 |
| Idiomas soportados | en, nl, fr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / llama-server) |

## Arquitectura y entrenamiento

La model card describe una familia de tres modelos: un "Shogun-35B" con arquitectura MoE de 256 expertos y contexto nativo de 1M tokens, un "Judge-9B-Vision" multimodal con proyector de visión en F16 (mmproj) y un "Scribe-4B-Oracle" pensado como sidecar rápido. El autor afirma que toda la línea se entrenó en BF16 puro sin cuantización de 4 bits, y que las variantes GGUF se generaron con Q6_K y Q8_0. También menciona un "Neuro-Endocrine Sidecar" y una etiqueta `[PALAMEDES-META]` para triaje, sin detallar su funcionamiento.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Las referencias a "Qwen4" aparecen solo como etiqueta y en el nombre de un chat template (`qwen4_chat_template.jinja`), sin especificar la relación exacta con dicho modelo base. Tampoco se documenta el proceso de destilación o ajuste que daría lugar a las variantes de 35B, 9B y 4B.

## Capacidades

- Generación de texto conversacional en inglés, neerlandés y francés.
- Razonamiento y tareas de estrategia declaradas para la variante Shogun-35B (MoE de 256 expertos).
- Capacidad multimodal (visión) en la variante Judge-9B mediante proyector `mmproj` en F16.
- Verificación y auditoría de respuestas ("Ground-Truth Auditor") según la model card.
- Triaje rápido y tareas auxiliares de baja latencia con Scribe-4B (declarados 100+ tok/s en GPU consumer).
- Enfoque declarado en ciberseguridad y privacidad (etiquetas `cybersecurity`, `luminia-privacy-labs`).
- Soporte de plantilla de chat estilo Qwen4 (`--jinja` con `qwen4_chat_template.jinja`).
- Soporte de tool calling / function calling: no disponible (no se documenta explícitamente).
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Auditoría de respuestas en pipelines RAG: la variante Judge-9B-Vision puede actuar como verificador multimodal que contrasta la respuesta generada con la evidencia recuperada (texto e imágenes) antes de mostrarla al usuario, aprovechando su rol declarado de "Ground-Truth Auditor".
- Triaje de consultas en atención al cliente: Scribe-4B, con 4,2 GB en Q8_0 y 100+ tok/s declarados, puede clasificar y enrutar peticiones entrantes en inglés, neerlandés o francés antes de pasarlas a un modelo mayor.
- Asistente de ciberseguridad en local: el enfoque declarado de privacidad y las etiquetas de ciberseguridad permiten desplegar el modelo en infraestructura propia para analizar informes, alertas o logs sin enviar datos a terceros.
- Generación de código y documentación técnica en entornos multilingües europeos: el soporte de en/nl/fr y la ventana declarada de 1M tokens en Shogun-35B facilitan trabajar con repositorios y documentación extensos, aunque la capacidad de código no está verificada.
- Procesamiento de documentos largos con contexto masivo: la ventana declarada de 1M tokens de Shogun-35B permitiría resumir o consultar contratos, expedientes o manuales completos en una sola pasada, siempre que se disponga de 32-48 GB de VRAM.
- Análisis de imágenes en flujos de verificación: Judge-9B-Vision con proyector F16 puede revisar capturas, documentos escaneados o imágenes de producto para validar contenido antes de publicarlo.
- Despliegue en estaciones de trabajo con GPU consumer: Scribe-4B (6-8 GB) y Judge-9B (12-16 GB) caben en RTX 3060/4060 y RTX 4090 respectivamente, lo que permite prototipar la suite completa en local antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Shogun-35B (Q6_K, 48 GB de archivo): requiere GPU de 32-48 GB de VRAM más al menos 32 GB de RAM del sistema; el autor recomienda descargar a CPU la capa `per_layer_token_embd.weight` con `-ot '^per_layer_token_embd\.weight$=CPU'`.
- Judge-9B-Vision (Q8_0 + mmproj F16, 9,2 GB + 876 MB): GPU de 12-16 GB con `-ngl 99`; cabe en RTX 3060 12 GB, RTX 4070 o RTX 4090.
- Scribe-4B-Oracle (Q8_0, 4,2 GB): GPU de 6-8 GB; cabe en RTX 3060 y RTX 4060, con 100+ tok/s declarados por el autor.
- Despliegue: llama.cpp / llama-server (comandos de ejemplo incluidos en la model card); no se documentan recetas para vLLM, TGI u Ollama.
- Caché KV recomendada en Q8_0 (`-ctk q8_0 -ctv q8_0`) con Flash Attention activada (`-fa on`).
- Latencia y throughput: solo el dato declarado de 100+ tok/s para Scribe-4B en GPU consumer; no hay cifras para Shogun-35B ni Judge-9B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AETHOS-Cerberus-v3.3-Era14-GGUF | 4,2B en metadatos Hub; variantes 35B/9B/4B según model card | Hasta 1M declarado (Shogun-35B) | Apache 2.0 | GGUF en Hugging Face, 0 descargas | Sin benchmarks publicados |
| Qwen2.5-VL-7B-Instruct | 7B | 32K | Apache 2.0 | GGUF y safetensors, ampliamente usado | Multimodal con benchmarks públicos |
| Llama-3.1-8B-Instruct | 8B | 128K | Llama 3.1 Community | GGUF y safetensors, muy extendido | Sin visión; benchmarks públicos |
| Mixtral-8x7B-Instruct | 46,7B (12,9B activos) | 32K | Apache 2.0 | GGUF y safetensors | MoE de referencia; benchmarks públicos |

La comparación es aproximada: las variantes de AETHOS-Cerberus no publican resultados que permitan contrastar calidad frente a estos modelos, y la correspondencia entre los 4,2B de los metadatos del Hub y las variantes de 35B/9B/4B de la model card no está aclarada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos públicos de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, por lo que el rendimiento real es desconocido.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de revisión por la comunidad.
- Afirmaciones no verificadas: contexto de 1M tokens, MoE de 256 expertos y entrenamiento en BF16 puro provienen únicamente de la model card del autor.
- Inconsistencia de metadatos: los parámetros del Hub (4,2B) no coinciden con las variantes descritas (35B, 9B, 4B); conviene verificar los archivos antes de desplegar.
- Riesgo de alucinación: sin evaluaciones publicadas ni documentación de alineamiento (RLHF/DPO no disponible), el riesgo es indeterminado.
- Cobertura lingüística limitada a en, nl y fr; el español no está declarado como idioma soportado.
- Requisitos de hardware elevados para la variante Shogun-35B (32-48 GB de VRAM más 32 GB de RAM), lo que excluye su uso en GPU consumer.
- Dependencia de una plantilla de chat y de overrides de tokenizer específicos (`eos_token_id`, `eot_token_id`), lo que puede complicar la integración con servidores distintos de llama.cpp.
- Licencia Apache 2.0 permite uso comercial, pero al no haber evaluación de calidad ni soporte documentado, el riesgo de adoptarla en producción es alto.
- El nombre y las etiquetas ("Qwen4", "cybersecurity") no documentan la procedencia real de los pesos ni el proceso de ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-v3.3-Era14-GGUF
- Sitio del autor: https://luminiaproductions.com
- Repositorio relacionado mencionado en la model card: https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF
