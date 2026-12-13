# m123yt/Attestor-7.2

## Resumen

Attestor-7.2 es un modelo de lenguaje de tipo transformer decoder-only desarrollado por el usuario m123yt, publicado bajo licencia Apache-2.0. Se trata de un ajuste fino supervisado (SFT) continuado a partir de Attestor-7.1, orientado a equilibrar la conversación de asistente general, la programación cotidiana, el seguimiento de instrucciones y capacidades de ciberseguridad en contextos autorizados. Con 4.112.079.360 parámetros (aproximadamente 4,1 mil millones), se sitúa en la gama compacta de modelos desplegables en hardware de consumo.

El modelo resuelve el problema de disponer de un asistente unificado que cubra tanto tareas generales de conversación como desarrollo de software y tareas de seguridad ofensiva/defensiva autorizada (red-team). Su propuesta es un único checkpoint que evita encadenar varios modelos especializados, con un entrenamiento que mezcla datasets públicos de conversación, código e instrucciones junto con datasets propios de seguridad.

Es relevante por su tamaño contenido (apto para inferencia local), su licencia permisiva Apache-2.0 y su especialización declarada en seguridad. No obstante, la información pública disponible es muy limitada: el modelo no cuenta con descargas ni interacciones registradas, y no se han publicado benchmarks ni detalles de arquitectura más allá de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalle no disponible) |
| Parametros totales | 4.112.079.360 (~4,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tag `custom_code`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que es un ajuste fino supervisado continuado de Attestor-7.1. El tag `custom_code` sugiere que el repositorio incluye código personalizado necesario para cargar el modelo, lo que implica que no se puede usar con un `AutoModelForCausalLM` estándar sin revisar el código asociado. Tampoco se especifican el número de tokens de entrenamiento, la longitud de contexto nativa ni la composición exacta del dataset más allá de los porcentajes declarados.

El entrenamiento combina cuatro bloques: un 25% de conversación general (smoltalk, subconjuntos `everyday-conversations` y `smol-magpie-ultra`, Apache-2.0), un 40% de programación no relacionada con ciberseguridad (`python_code_instructions_18k_alpaca`, CC-BY-SA-4.0, y `CodeAlpaca-20k`, Apache-2.0), un 25% de seguridad autorizada/red-team (datasets `sh111111111111111/red_team` y `m123yt/redteam-code-v2`) y un 10% de seguimiento de instrucciones y razonamiento (smoltalk, subconjuntos `smol-constraints` y `smol-summarize`). No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional como asistente general.
- Programación en Python y otros lenguajes a partir de instrucciones (dataset de código tipo Alpaca).
- Seguimiento de instrucciones con restricciones y tareas de resumen.
- Capacidades de ciberseguridad orientadas a red-team y evaluación de seguridad autorizada.
- Razonamiento multi-paso básico derivado de los datos de instrucciones.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Capacidades de agente autónomo: no disponible (no se documentan).
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible.
- Multilingüismo: limitado a inglés según el campo `language`.

## Casos de uso

- Asistente de conversación general en inglés: el modelo está entrenado con un 25% de datos de conversación cotidiana, por lo que puede gestionar diálogos de asistencia básica en aplicaciones de chat.
- Generación de código Python en tareas de desarrollo diario: el 40% del entrenamiento procede de datasets de instrucciones de código, lo que lo hace adecuado para autocompletar funciones, explicar fragmentos o generar scripts.
- Resumen y reescritura con restricciones: los subconjuntos `smol-summarize` y `smol-constraints` permiten usarlo en tareas de condensación de texto y generación sujeta a reglas.
- Evaluación de seguridad autorizada (red-team): puede asistir en la redacción de informes de vulnerabilidades, análisis de superficie de ataque o generación de casos de prueba ofensivos en entornos con permiso explícito.
- Formación y concienciación en ciberseguridad: útil para generar escenarios de phishing simulado o ejercicios de mesa en programas de formación internos.
- Prototipado local en hardware de consumo: con ~4,1B parámetros en safetensors, puede desplegarse en GPU de gama media para pruebas de concepto sin depender de la nube.
- Automatización de revisión de código: combinando sus capacidades de programación y seguridad, puede señalar patrones inseguros en fragmentos de código durante revisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamaño (4,1B parámetros), en FP16 requeriría aproximadamente 8-9 GB de VRAM; en cuantización de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB. Estas cifras son estimaciones por tamaño, no datos publicados por el autor.
- GPU recomendadas: no disponibles. Por tamaño, una RTX 3060 de 12 GB o superior podría alojar el modelo en FP16; una RTX 4090 o A100 ofrecerían margen amplio.
- Cabe en GPU de consumo: previsiblemente sí, en modelos con 8 GB o más en FP16, y en 4-6 GB con cuantización, aunque no está confirmado por el autor.
- Opciones de despliegue: no disponibles. El tag `custom_code` obliga a revisar el código del repositorio antes de usar frameworks como vLLM, TGI, llama.cpp u Ollama, ya que puede requerir una implementación específica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados para Attestor-7.2, por lo que la comparación se limita a parámetros, contexto y licencia. Los modelos alternativos citados son referencias de la misma categoría (modelos compactos de propósito general), sin datos de benchmark del modelo evaluado.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Attestor-7.2 | ~4,1B | no disponible | Apache-2.0 | SFT continuado, especializado en seguridad |
| Qwen2.5-3B / 7B | 3B / 7B | hasta 32K (según variante) | Apache-2.0 | Referencia de propósito general |
| Llama 3.2 3B | 3B | 128K | Llama 3.2 Community | Referencia de propósito general |
| Phi-3.5-mini | 3,8B | 128K | MIT | Referencia compacta de propósito general |

La comparación de rendimiento con estas alternativas no está disponible porque el autor no ha publicado benchmarks.

## Limitaciones y advertencias

- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: al ser un modelo de ~4B parámetros ajustado por SFT, la tasa de alucinación puede ser elevada en tareas de conocimiento factual.
- Sesgos: no se documentan evaluaciones de sesgo; los datasets de conversación y código pueden introducir sesgos de dominio.
- Contexto: la longitud de contexto no está publicada, lo que impide planificar su uso en tareas de contexto largo.
- Licencia: Apache-2.0 permite uso comercial, pero el dataset `python_code_instructions_18k_alpaca` es CC-BY-SA-4.0, lo que puede plantear dudas sobre la procedencia y obligaciones de atribución de parte de los datos de entrenamiento.
- Ciberseguridad: el modelo está orientado a red-team y pruebas autorizadas; su uso en actividades no autorizadas puede ser ilegal y contrario a las condiciones de uso previstas por el autor.
- Código personalizado: el tag `custom_code` implica que la carga estándar puede fallar; es necesario revisar el repositorio antes de integrarlo en producción.
- Madurez: el modelo no tiene descargas ni interacciones, y no hay benchmarks ni documentación de arquitectura; no se recomienda para producción sin una evaluación propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/m123yt/Attestor-7.1
- Hugging Face (modelo base): https://huggingface.co/m123yt/Attestor-7.1
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Dataset CodeAlpaca-20k: https://huggingface.co/datasets/sahil2801/CodeAlpaca-20k
- Dataset red_team: https://huggingface.co/datasets/sh111111111111111/red_team
- Dataset redteam-code-v2: https://huggingface.co/datasets/m123yt/redteam-code-v2
