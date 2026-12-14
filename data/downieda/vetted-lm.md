# downieda/vetted-lm

## Resumen

Vetted-LM es un modelo de lenguaje especializado en la detección explicable de ofertas de empleo y prácticas fraudulentas. Lo desarrolla el equipo Heckers (Kushagra Gupta y Tisha Jain) para el AI BuildFest 2026, en la categoría PS-01 de detección inteligente de oportunidades laborales fraudulentas. El modelo parte de Qwen/Qwen3-4B-Base y se ha ajustado con Adaption AutoScientist para producir veredictos estructurados en JSON.

La propuesta diferencial es la explicabilidad verificable: el modelo devuelve un veredicto (`likely_scam`, `suspicious` o `looks_legit`), una puntuación de riesgo de 0 a 100 y una lista de señales de alarma en las que cada cita reproduce textualmente un fragmento del anuncio. Esa cita se contrasta contra el texto original, de modo que el modelo no puede inventar evidencia que no esté presente en la publicación.

El modelo tiene 4.000 millones de parámetros, se distribuye con licencia Apache 2.0, está entrenado únicamente en inglés y se publica como adaptador LoRA sobre el modelo base. Su relevancia actual radica en un enfoque de dominio muy acotado (fraude laboral, con patrones específicos del mercado indio de 2026) combinado con un formato de salida auditable, algo poco habitual en clasificadores de fraude genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste mediante LoRA sobre el modelo base |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el adaptador LoRA puede combinarse con el base y cuantizarse con herramientas estándar) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; requiere el modelo base Qwen/Qwen3-4B-Base) |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA sobre Qwen3-4B-Base, un transformer decoder-only de 4.000 millones de parámetros. El adaptador usa r=32 y alpha=64 sobre todas las proyecciones de atención y MLP, con 3 épocas (66 pasos), tasa de aprendizaje 1,5e-4 y programación coseno. La pérdida de entrenamiento bajó de 1,48 a 0,54 y la pérdida en el conjunto reservado quedó en 0,62.

El conjunto de entrenamiento tiene 4.471 filas y se construyó íntegramente con herramientas de Adaption. Por un lado se partió de EMSCAD (17.880 anuncios reales, licencia CC0), mejorado con Adaptive Data descartando las filas en las que la reescritura alteraba la etiqueta humana. Por otro se generaron patrones de fraude del mercado indio de 2026 (tasas de registro, empleos por tareas en Telegram, cartas de oferta falsas, roles de "procesador de pagos" para blanqueo de dinero) junto con negativos legítimos difíciles, mediante Invent-a-Dataset. El ajuste se realizó con Adaption AutoScientist.

## Capacidades

- Clasificación de ofertas de empleo y prácticas en tres categorías: `likely_scam`, `suspicious` y `looks_legit`.
- Generación de una puntuación de riesgo de 0 a 100.
- Extracción de señales de alarma con cita textual literal del anuncio, una razón breve y consejo práctico por cada una.
- Verificación de citas contra el texto original para impedir evidencia inventada.
- Salida estructurada en JSON con esquema definido en el repositorio del proyecto.
- Comprensión de texto en inglés orientada a anuncios laborales.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido documentados.

## Casos de uso

- Moderación de portales de empleo: el modelo puede procesar cada anuncio entrante y devolver un veredicto con puntuación de riesgo, permitiendo priorizar la revisión humana de las publicaciones marcadas como `likely_scam` o `suspicious` y citar la evidencia exacta al autor del anuncio.
- Protección de candidatos en plataformas de búsqueda: integrado en la interfaz de búsqueda, puede mostrar avisos contextuales con las frases concretas que han disparado la alerta, lo que refuerza la confianza del usuario frente a falsos positivos.
- Triaje en equipos de confianza y seguridad: la salida JSON permite encajar el modelo en pipelines existentes de revisión, con la puntuación de riesgo como criterio de enrutamiento y las citas como material de auditoría.
- Formación y concienciación: las señales de alarma citadas textualmente y el consejo práctico asociado sirven como material didáctico para explicar a candidatos por qué un anuncio concreto es sospechoso.
- Investigación sobre fraude laboral: el modelo y su pipeline reproducible permiten analizar corpus de anuncios y estudiar patrones emergentes, como los empleos por tareas en Telegram o los roles de blanqueo de dinero.
- Detección específica en el mercado indio: los patrones de 2026 incorporados en el entrenamiento (tasas de registro, cartas de oferta falsas) lo hacen adecuado para plataformas con audiencia en India, aunque el modelo opera en inglés.
- Asistencia a reclutadores y equipos de RR. HH.: verificación previa de ofertas publicadas por terceros o de mensajes recibidos por candidatos antes de su difusión.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Comparación AutoScientist (run `cf64bc1c`) frente a Qwen3-4B-Base en anuncios reservados | Respuestas de Vetted-LM juzgadas mejores el 87,4% de las veces (2 iteraciones, objetivo 75%) |
| Pérdida de entrenamiento | 1,48 → 0,54 |
| Pérdida en conjunto reservado | 0,62 |
| Leaderboard Adaption AutoScientist (run hermana con 20K filas) | Puesto n.º 1 en Career & workplace (puntuación normalizada +1,66) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, el modelo base de 4.000 millones de parámetros requiere aproximadamente 8 GB solo para los pesos, más overhead de activaciones y caché KV; en cuantización de 4 bits puede situarse en torno a 3-4 GB.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en FP16 y en torno a 4-6 GB en cuantización de 4 bits.
- Opciones de despliegue: transformers con PEFT (el propio modelo se publica como adaptador LoRA que debe cargarse sobre Qwen3-4B-Base); para servir en producción puede combinarse el adaptador con el base y desplegarse con vLLM, TGI o llama.cpp tras la conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vetted-LM | 4.000 M (LoRA sobre Qwen3-4B-Base) | No disponible | Detección explicable de fraude laboral | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base | 4.000 M | No disponible en la información proporcionada | Modelo base generalista | Apache 2.0 | Hugging Face |
| Clasificadores de fraude de propósito general | No disponible | No disponible | Clasificación binaria sin explicabilidad | Variable | Variable |

La comparación con alternativas específicas de detección de fraude laboral no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Carácter advisory: el modelo señala riesgo, no prueba fraude; sus veredictos no deben usarse como decisión final automatizada.
- Entrenado únicamente con anuncios en inglés; su rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Parte de los datos de entrenamiento es sintética (Invent-a-Dataset), por lo que las puntuaciones sobre conjuntos de test sintéticos resultan optimistas; el autor remite al repositorio para resultados sobre anuncios reales.
- Sesgo geográfico: los patrones de fraude incorporados son específicos del mercado indio de 2026, lo que puede reducir la cobertura frente a estafas de otras regiones.
- Riesgo de alucinación mitigado solo parcialmente: la verificación de citas evita evidencia inventada, pero no garantiza que el veredicto o la puntuación de riesgo sean correctos.
- Posibles sesgos derivados de EMSCAD y de las reescrituras con Adaptive Data, aunque se descartaron las filas en las que la reescritura cambiaba la etiqueta humana.
- El repositorio ocupa 0,3 GB y el modelo se distribuye como adaptador LoRA, por lo que requiere descargar y cargar el modelo base Qwen3-4B-Base para su uso.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/downieda/vetted-lm
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Demo: https://kushagragupta2005.github.io/vetted/
- Código, pipeline y registros de Adaption: https://github.com/kushagragupta2005/vetted
- Dataset EMSCAD: https://huggingface.co/datasets/victor/real-or-fake-fake-jobposting-prediction
