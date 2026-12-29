# MABA-Studios-AI/Affan-AI-Engine-4

## Resumen
Affan AI Engine 4 es un modelo de generación de texto publicado en Hugging Face por MABA Studios (Muhammad Affan Bin Adnan), distribuido en formato GGUF y orientado a inferencia local y offline en GPU de consumo de 12 GB. La model card declara una escala de 30 000 millones de parámetros comprimida en un archivo de 8,35 GB, con licencia Apache 2.0 y soporte declarado únicamente para inglés.

El modelo se presenta como una solución para desarrolladores que quieren ejecutar razonamiento y generación de código sin depender de servicios en la nube, con capacidad de despliegue en tarjetas como RTX 3060 12 GB o RX 6700 XT. La ficha destaca entrenamiento consciente de la cuantización, destilación de logits y bloqueo de las proyecciones de clave y valor de la atención en 8 bits para preservar el contexto largo.

Su relevancia actual reside en la combinación de tamaño de archivo reducido, licencia permisiva y compatibilidad con el ecosistema llama.cpp. No obstante, la información disponible procede únicamente de la model card del autor, sin paper ni evaluación independiente, y el repositorio muestra cero descargas y cero likes en el momento de la consulta.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no especifica si es transformer denso, MoE o híbrida; menciona proyecciones de atención K/V en 8 bits) |
| Parámetros totales | 30B (según la model card) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (se menciona "contexto activo" con 3,65 GB de VRAM libre y bloques de 512 tokens en la medición de correlación de logits) |
| Tipos de cuantización | GGUF con asignación de bits guiada por sensibilidad, atención K/V en 8 bits y entrenamiento consciente de cuantización; el detalle de niveles concretos (Q4, Q5, Q8, etc.) no está disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `Affan AI Engine 4.gguf`, 8,35 GB) |

## Arquitectura y entrenamiento
La model card describe cuatro capas de ingeniería: entrenamiento consciente de la cuantización combinado con destilación de logits, bloqueo en 8 bits de las proyecciones de clave y valor de la atención, calibración de dominios equilibrada entre código y razonamiento general, y asignación de bits guiada por sensibilidad dentro del presupuesto de 8,35 GB. El autor afirma que esta última técnica recupera 9,37 puntos de precisión en código al mismo tamaño. No se detalla el tipo de arquitectura base, el número de capas, la dimensión de los embeddings ni si existe mezcla de expertos.

Tampoco se publican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La evaluación declarada se realizó sobre 135 tareas no vistas (50 de MBPP, 25 de código del mundo real y 60 de MMLU) con semilla 42, temperatura 0,0 y cero reintentos. Se reportan métricas de fidelidad frente a una referencia de 8 bits: 76,8 % de coincidencia top-1 en WikiText-2, correlación de logits del 91,9 % en 30 fragmentos de 512 tokens y divergencia KL media de 0,388 ± 0,008.

## Capacidades
- Generación de texto conversacional en inglés, con modo offline y sin dependencias de red.
- Razonamiento de múltiples pasos y resolución de problemas de lógica, según la evaluación declarada en MMLU.
- Generación y resolución de código, con resultados declarados del 76,0 % en 75 tareas no vistas (MBPP y código del mundo real).
- Ejecución íntegra en VRAM de GPU de 12 GB con offload completo.
- Integridad verificable: huellas SHA-256 por tensor, firma Ed25519 y anclaje con Bitcoin OpenTimestamps.
- Compatibilidad con LM Studio, llama.cpp, Ollama, KoboldCpp y text-generation-webui.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso
- Asistente de código en local para equipos con presupuesto limitado: el modelo carga completo en una RTX 3060 de 12 GB y permite autocompletado, generación de funciones y explicación de código sin enviar propiedad intelectual a servicios externos.
- Entornos con requisitos de confidencialidad o air-gap: al funcionar 100 % offline, es adecuado para desarrollo en redes aisladas, laboratorios o administraciones públicas donde no se permite tráfico saliente.
- Integración en pipelines de CI/CD para revisión estática asistida: puede generar parches sugeridos o resúmenes de cambios en repositorios antes de la revisión humana, con coste marginal nulo por inferencia.
- Prototipado rápido de aplicaciones conversacionales: la compatibilidad con llama.cpp, Ollama y LM Studio permite levantar un servidor de chat en minutos en un portátil con GPU de 12 GB.
- Educación y formación en IA: sirve como banco de pruebas para experimentar con cuantización GGUF, evaluación determinista y verificación de integridad de pesos sin coste de API.
- Procesamiento por lotes de documentación técnica: generación de resúmenes, extracción de requisitos o normalización de texto en inglés sobre grandes volúmenes, aprovechando la ejecución local y el throughput declarado de 25–30 tok/s estimados en RTX 3060.
- Verificación de cadena de suministro de modelos: las huellas por tensor, la firma Ed25519 y el anclaje OpenTimestamps permiten auditar la procedencia del archivo GGUF en entornos regulados.

## Benchmarks y rendimiento
Los datos proceden exclusivamente de la model card del autor, que compara Engine 4 con Engine 3 sobre 135 tareas no vistas.

| Benchmark | Engine 3 (27B · 3,53 GB) | Engine 4 (30B · 8,35 GB) | Mejora |
|---|---|---|---|
| Código (75 tareas: 50 MBPP + 25 código real) | 21,3 % (16/75) | 76,0 % (57/75) | +54,7 puntos (3,56×) |
| MMLU (60 tareas) | 21,7 % (13/60) | 91,7 % (55/60) | +70,0 puntos (4,23×) |
| Puntuación combinada (135 tareas) | 21,5 % | 83,8 % | +62,3 puntos (3,90×) |
| Tasa de acierto solo con respuestas no vacías (código) | 61,5 % | 81,4 % | +19,9 puntos |
| Tasa de acierto solo con respuestas no vacías (MMLU) | 81,2 % | 91,7 % | +10,5 puntos |

| Métrica de fidelidad frente a referencia de 8 bits | Resultado |
|---|---|
| Coincidencia top-1 en WikiText-2 | 76,8 % |
| Correlación de logits (30 fragmentos × 512 tokens) | 91,9 % |
| Divergencia KL media | 0,388 ± 0,008 |
| Alineación de identidad nativa | 50/50 (100 %) |
| Comprobaciones adversarias de fuga de identidad | 0/50 (0,0 %) |

No hay benchmarks de terceros, ni comparación con modelos de referencia del sector, en la información disponible.

## Requisitos de hardware
- VRAM estimada: 8,35 GB para los pesos, con 3,65 GB de margen en una GPU de 12 GB para el contexto activo.
- GPU recomendadas por el autor: cualquier tarjeta de 12 GB, como RTX 3060 12 GB, RTX 4070 12 GB o RX 6700 XT 12 GB, con descarga completa de capas a VRAM.
- Cabe en GPU de consumo: sí, en modelos de 12 GB o superiores; en tarjetas de 8 GB no se garantiza según la información disponible.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, KoboldCpp y text-generation-webui; no se menciona soporte de vLLM ni TGI.
- Rendimiento declarado: 25–30 tok/s estimados en RTX 3060 12 GB con offload completo; 19,9 tok/s medidos en A100 bajo carga determinista.
- Latencia: no disponible.

## Comparativa con modelos similares
No se dispone de datos verificables de modelos comparables en la información proporcionada. La comparación más directa que ofrece el autor es con su generación anterior:

| Modelo | Parámetros | Tamaño en disco | Código (75 tareas) | MMLU (60 tareas) | Licencia |
|---|---|---|---|---|---|
| Affan AI Engine 3 | 27B | 3,53 GB | 21,3 % | 21,7 % | No disponible |
| Affan AI Engine 4 | 30B | 8,35 GB | 76,0 % | 91,7 % | Apache 2.0 |

## Limitaciones y advertencias
- Los resultados de benchmarks provienen únicamente del autor y no han sido reproducidos por terceros; deben interpretarse con cautela.
- Todas las evaluaciones reportadas suman 135 tareas, un conjunto pequeño que puede sobreestimar la robustez real en producción.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- No se especifica la arquitectura base ni los datos de entrenamiento, lo que dificulta auditar sesgos y procedencia del conocimiento.
- La longitud de contexto no está publicada; no es posible planificar usos con documentos largos sin pruebas propias.
- Riesgo de alucinación inherente a modelos de este tamaño y a la cuantización agresiva (30B en 8,35 GB implica aproximadamente 2,2 bits por parámetro de media), aunque el autor reporta 76,8 % de coincidencia top-1 frente a la referencia de 8 bits.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de repo reportado de 0,0 GB, dato inconsistente con el archivo de 8,35 GB mencionado en la model card; conviene verificar la disponibilidad real del peso antes de integrarlo.
- La licencia Apache 2.0 permite uso comercial, pero no hay declaración sobre responsabilidad ni garantías de idoneidad.
- Las afirmaciones de integridad criptográfica (Ed25519, OpenTimestamps) solo son útiles si el usuario verifica las huellas de forma independiente.

## Enlaces
- Hugging Face: https://huggingface.co/MABA-Studios-AI/Affan-AI-Engine-4
- Sitio del autor (MABA Studios): https://mabastudios.pages.dev
- Paper, blog técnico, repositorio adicional o demo: no disponibles en la información proporcionada.
