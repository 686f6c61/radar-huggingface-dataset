# CaleraLabs/patentsec-12b-gguf

## Resumen

PatentSec-12B es un modelo especializado en prosecution de patentes estadounidenses, desarrollado por CaleraLabs dentro de su serie "Calera Bedrock". Se construye como un fine-tuning de instrucción sobre Google Gemma 4 12B (`google/gemma-4-12B-it`) y se distribuye en formato GGUF (cuantizaciones Q4_K_M y Q8_0) para inferencia local totalmente offline mediante Ollama, llama.cpp o LM Studio. El objetivo declarado es que despachos de abogados y consejeros de propiedad intelectual puedan procesar divulgaciones de invención y respuestas a Office Actions sin que los documentos salgan de su perímetro de hardware.

El modelo cubre tareas concretas del ciclo de examen de la USPTO: verificación de base antecedente bajo 35 U.S.C. § 112(b) y MPEP § 2173.05(e), cribado de elegibilidad bajo § 101 y MPEP § 2106, construcción de claim charts elemento por elemento según el test *Pennwalt* de § 271(a), cálculo de tasas de extensión según 37 CFR §§ 1.16–1.18 y 1.136, y cómputo de plazos estatutarios de respuesta bajo 35 U.S.C. § 21(b), 37 CFR § 1.7 y MPEP § 710.05.

La relevancia actual reside en su propuesta de "citation lock" contra alucinaciones: el modelo declara rechazar números de patente o expedientes inventados en lugar de fabricarlos, un requisito crítico en un dominio donde una cita falsa invalida el trabajo profesional. Con 11.907.350.576 parámetros totales y licencia Apache 2.0, se posiciona como una alternativa de código abierto a herramientas legales propietarias, aunque su alcance lingüístico se limita al inglés y su rendimiento declarado (77,0 % en PatentBench Mini Layer 1) procede del propio autor y no está verificado de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 4 12B; detalles internos no disponibles) |
| Parámetros totales | 11.907.350.576 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa `-c 4096` |
| Tipos de cuantización | Q4_K_M (7,38 GB) y Q8_0 (12,67 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de instrucción sobre `google/gemma-4-12B-it`, por lo que hereda la arquitectura transformer decoder-only del modelo base de Google. CaleraLabs no detalla en la model card el número de tokens de entrenamiento, la composición exacta del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO sobre el modelo base. El dataset declarado es `rhahn/patentbench` (PatentBench v0.2.0), utilizado tanto para evaluación como, presumiblemente, para parte del ajuste.

La innovación técnica destacada por el autor no está en la arquitectura sino en el comportamiento: un "Zero-Hallucination Citation Lock" que instruye al modelo a rechazar citas de patentes fuera de su horizonte de conocimiento en lugar de generarlas. La model card distingue dos niveles de despliegue: el modelo solo (Tier 1, estos pesos GGUF) y un modo "compound coprocessor" (Tier 2) que combina el modelo con el servicio propietario Calera ICX para recuperación de registros de la USPTO en vivo y docketing estatutario. Las cifras de Tier 2 (92,6 % en Mini, 0,0000 % de tasa de alucinación de citas) no son reproducibles con estos pesos por sí solos. El ejemplo de llama.cpp fija `--temp 0`, lo que sugiere un uso determinista orientado a auditoría.

## Capacidades

- Generación de texto y razonamiento jurídico especializado en prosecution de patentes estadounidenses.
- Auditoría de reivindicaciones bajo 35 U.S.C. § 112(b) y MPEP § 2173.05(e): detección de falta de base antecedente.
- Cribado de elegibilidad bajo 35 U.S.C. § 101 y MPEP § 2106.
- Construcción de claim charts elemento por elemento según el test *Pennwalt* de § 271(a).
- Cálculo de tasas de extensión de plazo según 37 CFR §§ 1.16–1.18 y 1.136, incluidas tablas de entidad pequeña.
- Cómputo de plazos estatutarios de respuesta bajo 35 U.S.C. § 21(b), 37 CFR § 1.7 y MPEP § 710.05, con consideración de festivos federales.
- Comportamiento de rechazo ante docket numbers o números de patente desconocidos (citation lock).
- Capacidad conversacional multi-turno (tag `conversational`).
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales, de audio o thinking mode: no disponibles en la información proporcionada.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Auditoría de reivindicaciones antes de presentación: el modelo revisa cada claim bajo § 112(b) y señala términos sin base antecedente, permitiendo al agente corregir la redacción antes de pagar la tasa de presentación.
- Cribado de elegibilidad § 101 en divulgaciones de invención: se introduce el borrador de reivindicación y el modelo evalúa riesgos de abstracción según el marco de MPEP § 2106, útil como primera pasada en un despacho con volumen alto.
- Cálculo de plazos de respuesta a Office Actions: dado un mailing date y un período estatutario acortado, el modelo computa el vencimiento exacto considerando 35 U.S.C. § 21(b) y festivos federales, y calcula la tasa de extensión aplicable.
- Construcción de claim charts de infracción: el modelo descompone una reivindicación en elementos y ayuda a mapear cada uno contra un producto acusado bajo el test *Pennwalt*, acelerando el trabajo preliminar de litigios.
- Despliegue air-gapped en despachos: al ejecutarse en Ollama o llama.cpp sobre un Mac con 16 GB de RAM o una GPU con 8 GB de VRAM, permite procesar borradores provisionales y divulgaciones confidenciales sin conexión externa.
- Formación interna de agentes de patentes: el modelo sirve como tutor de práctica para repasar MPEP y responder preguntas de procedimiento con citas controladas, reduciendo el riesgo de citas inventadas gracias al citation lock.
- Pre-revisión de respuestas a Office Actions: el modelo puede señalar inconsistencias entre los argumentos y las enmiendas propuestas antes de la revisión final del abogado responsable.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Configuración | Métrica | Resultado |
|---|---|---|---|
| PatentBench v0.2.0, Layer 1 Mini Split | bf16, vLLM, modelo solo | Accuracy (283 casos) | 77,0 % (218/283) |
| PatentBench v0.2.0, Mini Overall | Modelo solo, tareas autocontenidas | Accuracy | 96,5 % (218/226) |
| Tablas de tasas de extensión USPTO | Modelo solo | Accuracy | 100,0 % (90/90) |
| PatentBench v0.2.0, Mini Overall | Tier 2 (modelo + Calera ICX) | Accuracy | 92,6 % (262/283) |
| Corpus empresarial completo | Tier 2 (modelo + Calera ICX) | Accuracy | 99,23 % (7.042/7.097) |
| Tasa de alucinación de citas | Tier 2 (modelo + Calera ICX) | Tasa de alucinación | 0,0000 % |

Las cifras de Tier 2 corresponden al sistema compuesto con el servicio propietario Calera ICX y no son reproducibles con los pesos GGUF por sí solos. El rendimiento de prefill de 117 ms a 4.846 tok/s corresponde al runtime propietario Calera Wavefront, no a llama.cpp ni Ollama.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,4 GB para Q4_K_M y 12,7 GB para Q8_0, más overhead de contexto KV cache.
- Consumer GPU: Q4_K_M cabe en GPUs con 8 GB o más de VRAM; Q8_0 requiere 16 GB o más. En Apple Silicon, Q4_K_M funciona en Macs M-series con 16 GB de RAM unificada.
- GPU de workstation: Q8_0 recomendado en Mac Studio con 24 GB o más de RAM, o GPUs de estación de trabajo con capacidad equivalente.
- Despliegue: Ollama (recomendado por el autor, con `ollama run hf.co/CaleraLabs/patentsec-12b-gguf`), llama.cpp CLI con `--jinja --temp 0`, y LM Studio.
- Latencia y throughput: no disponibles para estos pesos en llama.cpp u Ollama. La cifra de 4.846 tok/s de prefill corresponde al runtime propietario Calera Wavefront en el modo Tier 2.
- Integridad: la model card publica digests SHA-256 para ambos artefactos GGUF, lo que permite verificar la descarga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| PatentSec-12B (GGUF) | 11,9 B | no disponible | Prosecution de patentes USPTO | Apache 2.0 | GGUF |
| Gemma 4 12B IT (base) | ~12 B | no disponible | Propósito general | Términos de Gemma (no disponibles en la información) | Safetensors |
| Alternativas legales open source comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros modelos abiertos especializados en prosecution de patentes estadounidenses con los que establecer una comparación cuantitativa. La comparación más directa es con el modelo base Gemma 4 12B IT, del que hereda arquitectura y tamaño pero no la especialización ni el comportamiento de citation lock.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; el campo `verified` del model-index está a `false`.
- El modelo solo habla inglés, lo que limita su uso en despachos con práctica multilingüe o en jurisdicciones no estadounidenses.
- La especialización se limita al sistema de la USPTO; no cubre el EPO, la OEPM ni otros regímenes de patentes.
- El citation lock reduce pero no elimina el riesgo de alucinación; las citas y los cálculos de plazos deben verificarse siempre contra fuentes oficiales antes de presentar.
- Las capacidades de Tier 2 (recuperación de registros en vivo, docketing estatutario, tasa de alucinación cero) dependen del servicio propietario Calera ICX y no están disponibles con estos pesos GGUF.
- Los cálculos de tasas y plazos pueden quedar obsoletos si la USPTO modifica el 37 CFR; la model card menciona docketing para 2026–2027, pero no hay garantía de actualización continua.
- No sustituye el juicio de un agente de patentes registrado; su uso en producción debe enmarcarse en un flujo con revisión humana.
- La longitud de contexto no está documentada en la model card; el ejemplo oficial usa 4.096 tokens, lo que puede ser insuficiente para especificaciones completas o historiales de prosecution extensos.
- No hay información sobre sesgos específicos del dominio ni sobre el proceso de alineación del fine-tuning.
- Aunque la licencia es Apache 2.0, el modelo base Gemma puede arrastrar condiciones adicionales de uso; conviene revisar los términos de Google antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaleraLabs/patentsec-12b-gguf
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset de evaluación: https://huggingface.co/datasets/rhahn/patentbench
- Colección Calera Bedrock: https://huggingface.co/collections/CaleraLabs/calera-bedrock
- Portal PatentSec: https://patent.caleralabs.com
- Calera ICX: https://icx.caleralabs.com
- Documentación: https://caleralabs.com/docs
- Demo (PatentSec Examiner Arena): https://huggingface.co/spaces/CaleraLabs/patentsec-examiner-arena
