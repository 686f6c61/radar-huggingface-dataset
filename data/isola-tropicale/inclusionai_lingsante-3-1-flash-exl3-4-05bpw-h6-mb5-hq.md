# isola-tropicale/inclusionAI_LingSante-3.1-flash-exl3-4.05bpw-h6-mb5-hq

## Resumen

LingSante-3.1-flash es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) híbrido orientado a razonamiento médico complejo, comunicación sanitaria profesional, investigación basada en evidencia y tareas médicas de horizonte largo. Lo desarrolla inclusionAI (equipo vinculado a Ant Group, autor del linaje Ling) y se construye sobre Ling-3.1-flash, del que hereda la arquitectura. El modelo declara 560 mil millones de parámetros totales con 25 mil millones activados por token y una ventana de contexto de un millón de tokens, lo que lo sitúa en la categoría de modelos frontera de pesos abiertos.

La ficha que nos ocupa, sin embargo, no es el checkpoint original: es una cuantización EXL3 de 4,05 bits por peso publicada por el usuario isola-tropicale bajo el identificador `inclusionAI_LingSante-3.1-flash-exl3-4.05bpw-h6-mb5-hq`. El repositorio ocupa 294,6 GB y contiene pesos en formato safetensors con código personalizado (`custom_code`), lo que implica que la carga requiere confiar en implementaciones remotas o replicar la arquitectura `bailing_hybrid`. Los parámetros registrados en los safetensors de esta ficha son 147.206.282.048, una cifra notablemente inferior a los 560B declarados en la model card del modelo base, discrepancia que conviene tener presente al planificar el despliegue.

El interés de esta publicación es doble: por un lado, permite evaluar un modelo médico de contexto millonario sin disponer del clúster necesario para los pesos originales; por otro, ilustra los riesgos de las cuantizaciones de terceros, donde la metadata puede no coincidir con las especificaciones del autor original. La licencia declarada es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (bailing_hybrid); 63 capas KDA + 9 Gated MLA en ratio 7:1, 4 capas densas |
| Parámetros totales | 560B según model card del modelo base; 147.206.282.048 según safetensors de esta ficha (discrepancia no resuelta) |
| Parámetros activos | 25B por token |
| Longitud de contexto | 1.000.000 tokens (modelo base) |
| Tipos de cuantización | EXL3 a 4,05 bits por peso (esta ficha); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors con `custom_code` (EXL3) |

Otros datos de arquitectura declarados por el autor del modelo base: 512 expertos enrutados, 1 experto compartido, 8 expertos enrutados activados por token, 64 cabezas de atención, tamaño oculto 4096, tamaño intermedio de experto 1280, tamaño intermedio denso 10240 y vocabulario de 157.184 tokens.

## Arquitectura y entrenamiento

LingSante-3.1-flash emplea una arquitectura MoE híbrida que combina atención lineal del tipo KDA (Kimi Delta Attention, según la nomenclatura habitual en el linaje Ling) con atención Gated MLA en una proporción 7:1 sobre 63 capas, más 4 capas densas. Esta mezcla busca reducir el coste computacional de la atención en contextos muy largos manteniendo la calidad de recuperación de información. El vocabulario de 157.184 tokens y el tamaño oculto de 4096 son coherentes con un modelo optimizado para eficiencia por token activo más que para anchura de representación.

El entrenamiento descrito en la model card combina datos médicos y generales a lo largo de pretraining, mid-training y supervised fine-tuning, con el objetivo de preservar capacidades generales (razonamiento, código, búsqueda, uso de herramientas) mientras se inyecta conocimiento clínico. En post-entrenamiento se aplican refuerzo (RL) específico para razonamiento médico, uso de herramientas, búsqueda y comportamiento profesional, y finalmente una destilación on-policy multi-profesor que consolida las capacidades complementarias en un único modelo. El autor no publica el número de tokens de entrenamiento ni la composición detallada del dataset.

La ficha cuantizada aplica EXL3 a 4,05 bpw con metadatos `h6-mb5-hq` en el nombre, presumiblemente parámetros de la configuración de cuantización (heads, mixed bits, high quality), aunque el publicador no documenta su significado. El uso de `custom_code` implica que la arquitectura debe cargarse con `trust_remote_code=True` o mediante el runtime de ExLlamaV3.

## Capacidades

- Razonamiento médico complejo: identificación de factores clínicos determinantes, validación de evidencia y resolución de conflictos entre fuentes.
- Comunicación sanitaria profesional: respuestas contextualizadas a información incompleta y con expectativas de seguridad estrictas.
- Investigación basada en evidencia con búsqueda y verificación multi-fuente.
- Ejecución de tareas médicas de horizonte largo con coordinación de herramientas y replanificación ante información nueva.
- Uso de herramientas y function calling en entornos interactivos, según el marco de tareas de horizonte largo descrito por el autor.
- Capacidades generales heredadas de Ling-3.1-flash: razonamiento, código, búsqueda y tool use, mantenidas mediante la mezcla de datos generales.
- Ventana de contexto de hasta 1M tokens para historiales clínicos extensos o corpus documentales completos.
- Capacidades multilingües: no disponible (la model card no detalla idiomas).

## Casos de uso

- Revisión de historiales clínicos extensos: con 1M tokens de contexto, el modelo puede ingerir un historial completo de paciente, informes de laboratorio y notas de evolución en una sola pasada y generar un resumen estructurado con los puntos críticos. Adecuado por la ventana y por el entrenamiento en razonamiento sobre información incompleta.
- Apoyo a la documentación clínica: generación de borradores de informes de alta, resúmenes de interconsulta o notas SOAP a partir de transcripciones y datos estructurados, con el modelo actuando como asistente de redacción que el profesional revisa.
- Búsqueda bibliográfica asistida: el modelo puede orquestar búsquedas en repositorios médicos, contrastar hallazgos entre fuentes y producir síntesis con trazabilidad de evidencia, gracias a las capacidades de búsqueda y verificación entrenadas explícitamente.
- Triaje conversacional de primer nivel: gestión de conversaciones multi-turno con pacientes para recoger síntomas y antecedentes, con derivación a profesional cuando la información es insuficiente; el contexto largo permite mantener el hilo de casos con historial previo.
- Formación médica y simulación: generación de casos clínicos, preguntas de evaluación y explicaciones razonadas para plataformas de formación, aprovechando el modo de razonamiento y la alineación con comportamiento profesional.
- Investigación clínica y extracción de datos: procesamiento de protocolos, criterios de elegibilidad y literatura para poblar bases de datos de estudios observacionales, con verificación cruzada de criterios.
- Evaluación interna de pipelines sanitarios: uso como modelo de referencia en pruebas de seguridad y calidad de sistemas de IA clínica, dado su enfoque declarado en alineación de comportamiento profesional.

## Benchmarks y rendimiento

La model card menciona una imagen de resumen de benchmarks (`assets/benchmark-overview.png`) y afirma un segundo puesto global en benchmarks de comportamiento profesional médico, solo por detrás de "GPT-6 Astra", así como liderazgo entre modelos de pesos abiertos en razonamiento médico complejo. Sin embargo, no se proporcionan cifras numéricas en el texto disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para esta ficha EXL3 4,05 bpw: el repositorio ocupa 294,6 GB, por lo que la inferencia requiere del orden de 300 GB de memoria de GPU (o reparto entre varias GPU) para cargar los pesos completos.
- Si se parte de los 560B declarados del modelo base, una cuantización de 4 bits rondaría los 280-300 GB; los 147B registrados en safetensors sugerirían un modelo efectivo menor, pero la discrepancia no está aclarada y no debe asumirse.
- GPU recomendadas: múltiples A100 80GB (4-8 unidades), H100 80GB (4-6 unidades) o H200. No cabe en una RTX 4090 (24 GB) ni en configuraciones consumer de una sola GPU.
- Despliegue: al ser EXL3, el runtime natural es ExLlamaV3 (exllamav3); el formato safetensors con `custom_code` también permite carga con `transformers` usando `trust_remote_code=True`, aunque el soporte de la arquitectura híbrida KDA/MLA en vLLM o TGI no está confirmado en la información disponible.
- Latencia y throughput: no disponibles. Con 25B parámetros activos por token, el coste por token es comparable a un modelo denso de ese tamaño, pero el contexto de 1M tokens impone requisitos de memoria KV considerables.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingSante-3.1-flash (esta ficha, EXL3) | 560B declarados / 147B en safetensors | 25B | 1M | MIT | Hugging Face, ModelScope, API Computrix |
| Ling-3.1-flash (base) | 560B | 25B | 1M | MIT (según linaje) | Hugging Face |
| Modelos médicos abiertos de tamaño medio (p. ej. Meditron, BioMistral) | 7B-70B | densos | 4K-32K | variables | Hugging Face |

La comparación con modelos médicos abiertos de menor tamaño es desigual: LingSante-3.1-flash opera en otra escala de parámetros y contexto, y su ventaja declarada se centra en razonamiento y flujos de trabajo, no solo en QA médica. No se dispone de datos numéricos para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es para investigación y evaluación, que no es un dispositivo médico y que no debe usarse como base independiente para diagnóstico, prescripción o tratamiento.
- Discrepancia de parámetros: la model card del modelo base declara 560B totales, mientras que los safetensors de esta ficha registran 147.206.282.048 parámetros. No se aclara si se trata de un error de metadata, de un subconjunto de pesos o de otra causa; verificar antes de confiar en el modelo.
- Cuantización de terceros: el publicador no es el autor original; la calidad de la cuantización EXL3 a 4,05 bpw no está validada con benchmarks propios y puede degradar el rendimiento en razonamiento médico respecto al checkpoint original.
- `custom_code`: la carga requiere ejecutar código remoto, lo que introduce riesgo de seguridad en entornos de producción; auditar el código antes de desplegar.
- Riesgo de alucinación: inherente a los modelos de lenguaje, especialmente crítico en contexto clínico; la model card no cuantifica tasas de alucinación.
- Idiomas soportados no documentados; el rendimiento en castellano no está verificado.
- Sesgos: no se documentan evaluaciones de sesgo demográfico o clínico en la información disponible.
- Licencia MIT permite uso comercial, pero la advertencia de "no dispositivo médico" traslada al integrador toda la responsabilidad regulatoria (MDR en la UE, por ejemplo).
- Contexto de 1M tokens: aunque soportado, el coste de memoria KV y la posible degradación en recuperación a distancias extremas no están documentados.

## Enlaces

- Ficha en Hugging Face de esta cuantización: https://huggingface.co/isola-tropicale/inclusionAI_LingSante-3.1-flash-exl3-4.05bpw-h6-mb5-hq
- Modelo base en Hugging Face: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- Modelo base en ModelScope: https://www.modelscope.cn/models/inclusionAI/LingSante-3.1-flash
- API en Computrix: https://computrix.ai/sg/models/modelservice-1795159585527001414
- Ling-3.1-flash (modelo del que deriva): https://huggingface.co/inclusionAI/Ling-3.1-flash
