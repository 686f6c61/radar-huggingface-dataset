# lighteternal/biodecision-tev1-4b-lora-v1.1

## Resumen

BioDecision-4B LoRA adapter (v1.1) es un adaptador LoRA de rango 16 publicado por el usuario lighteternal sobre el modelo base Qwen/Qwen3.5-4B (revision 851bf6e). No es un modelo de lenguaje generalista: es un clasificador especializado en la toma de decisiones binarias y de opción múltiple dentro del dominio biomédico y de ensayos clínicos, entrenado sobre datasets propios de instrucciones (biodecision-sft-v2.2 y su parche biodecision-sft-v2.2-patch). El adaptador se distribuye en formato PEFT/safetensors y ocupa unos 0,1 GB, por lo que su función es transformar el comportamiento del modelo base, no sustituirlo.

La relevancia del artefacto es metodológica y de dominio: demuestra un pipeline de ajuste fino supervisado (SFT) sobre 1,08 millones de decisiones en una primera etapa (16.880 pasos) y un parche posterior de 32.000 decisiones (505 pasos), con una calibración explícita de los logits de las letras de opción dividiéndolos por una temperatura T = 1,3929. Esa calibración es un detalle técnico poco habitual que apunta a un uso en producción donde importa la probabilidad de la respuesta, no solo la etiqueta.

El autor advierte en la propia model card de que existe una versión posterior, BioDecision v2 (adaptador biodecision-v2-4b-lora), entrenada sobre 1,75 millones de decisiones de 57 fuentes y con una puntuación del 75,3 % frente al 69,4 % de esta v1 sobre 63.432 decisiones biomédicas de test reservadas. La v1.1 se mantiene disponible, pero la licencia es research-only, lo que restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B; rank 16, alpha 32, aplicado a todas las capas lineales, incluidas las proyecciones Gated-DeltaNet |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B; no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de transformers, no documentadas aqui) |
| Idiomas soportados | No disponible |
| Licencia | research-only (license: other, license_name: research-only) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parámetros. Según la model card, el LoRA tiene rank 16 y alpha 32 y se inyecta en todas las capas lineales, incluidas las proyecciones de Gated-DeltaNet, lo que sugiere que el modelo base incorpora componentes de atención/estado lineal híbridos además de atención estándar. El entrenamiento se dividió en dos etapas: una primera con 1,08 millones de decisiones y 16.880 pasos (cuyos pesos se publican por separado como v1.0, con revision="v1.0" en el repositorio del modelo fusionado), y una segunda de ajuste con un parche de 32.000 decisiones y 505 pasos.

La innovación técnica destacable es la calibración de salida: los logits de las letras de opción deben dividirse por T = 1,3929 antes de aplicar softmax, lo que indica que el entrenamiento optimizó la verosimilitud de la opción correcta pero produjo una distribución sobredispersa que requiere corrección post-hoc. Los datasets de entrenamiento son propietarios del autor (biodecision-sft-v2.2 y biodecision-sft-v2.2-patch); no se documentan la composición exacta, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de decisiones biomédicas: selección de una opción (letra) entre varias alternativas en preguntas de dominio clínico y de ensayos clínicos.
- Decisiones binarias y de opción múltiple con salida calibrada mediante temperatura (T = 1,3929).
- Razonamiento de dominio restringido: el ajuste está orientado a preguntas con formato de examen o de criterio clínico, no a generación abierta.
- Herencia del modelo base: al fusionarse con Qwen3.5-4B conserva las capacidades generales del base (generación de texto, código, matemáticas), aunque el adaptador no las refuerza.
- Tool calling / function calling: no documentado para el adaptador; depende del modelo base y no se ha validado tras el ajuste.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas no se especifican.
- Modo thinking: no documentado; no se mencionan etiquetas think en la model card.

## Casos de uso

- Triaje de elegibilidad en ensayos clínicos: dado un par (criterios de inclusión/exclusión, perfil de paciente), el adaptador selecciona la opción de decisión correspondiente; es adecuado porque fue entrenado sobre 1,08 millones de decisiones de este tipo y devuelve probabilidades calibradas que permiten fijar umbrales de derivación a revisión humana.
- Preguntas de examen de licencia médica o de certificación: clasificación de opción múltiple con calibración de logits, útil para sistemas de evaluación formativa que necesitan una estimación de confianza por respuesta.
- Soporte a la decisión clínica documental: clasificar casos descritos en texto libre contra guías o criterios protocolizados, con la salida del adaptador como señal previa a la revisión del especialista.
- Anotación asistida de datasets biomédicos: usar el modelo para preetiquetar decisiones en corpus de ensayos clínicos y reservar la revisión humana para los casos de baja confianza (aprovechando la temperatura de calibración).
- Investigación en calibración de modelos de dominio: el par (adaptador, T = 1,3929) sirve como caso de estudio reproducible de cómo el SFT sobre decisiones descalibra los logits y cómo corregirlo.
- Filtrado de candidatos en pipelines de revisión sistemática: descartar de forma automática pares pregunta-respuesta mal formados o fuera de dominio antes de pasarlos a un modelo mayor.
- Base para experimentos de destilación o comparación de versiones: la disponibilidad de v1.0 (fusionada), v1.1 (adaptador) y v2 permite estudiar el efecto del tamaño y la diversidad del dataset de SFT.

## Benchmarks y rendimiento

| Modelo | Metrica | Resultado |
|---|---|---|
| BioDecision v1 (esta linea) | Exactitud sobre 63.432 decisiones biomedicas de test reservadas | 69,4 % |
| BioDecision v2 | Exactitud sobre el mismo conjunto de test | 75,3 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar para este adaptador. La comparación con el modelo base sin ajustar no se documenta.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; los requisitos reales vienen del modelo base Qwen3.5-4B.
- VRAM estimada para inferencia en bf16: aproximadamente 8-10 GB para el modelo fusionado, más overhead de contexto y KV cache.
- VRAM estimada en cuantización de 4 bits (si se aplica al base): del orden de 3-4 GB, aunque la cuantización del adaptador fusionado no está documentada por el autor.
- GPU recomendadas: A100 40 GB u H100 para lotes grandes y evaluación masiva; RTX 4090 (24 GB) o RTX 3090 para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y previsiblemente en tarjetas de 12 GB si se cuantiza el base; no confirmado por el autor.
- Opciones de despliegue: transformers + peft (ruta oficial documentada con merge_and_unload), y previsiblemente vLLM o TGI sobre el modelo fusionado; llama.cpp/Ollama requerirían convertir el modelo fusionado a GGUF, no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioDecision-4B LoRA v1.1 (este) | 4B (base) + LoRA r16 | No disponible | 69,4 % en test biomedico propio (63.432 casos) | research-only | Hugging Face, PEFT |
| BioDecision v2 LoRA | 4B (base) + LoRA | No disponible | 75,3 % en el mismo test | No disponible en la informacion | Hugging Face |
| Qwen/Qwen3.5-4B (base sin ajustar) | 4B | No disponible en la informacion | No evaluado en el test del autor | Segun licencia del base | Hugging Face |

No se dispone de comparación con otros clasificadores biomédicos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia research-only: no permite uso comercial; cualquier despliegue en producto requiere autorización expresa del autor.
- Es un adaptador, no un modelo autónomo: sin fusionarlo con Qwen3.5-4B (revision 851bf6e) no funciona, y la revisión concreta del base es un requisito de reproducibilidad.
- La calibración T = 1,3929 es obligatoria para que las probabilidades sean interpretables; omitirla invalida cualquier umbral de confianza.
- Existe una versión posterior (v2) con +5,9 puntos de exactitud; usar la v1.1 en producción nueva es una decisión difícil de justificar salvo por reproducibilidad.
- Riesgo de alucinación en generación abierta: el ajuste está orientado a clasificación de opciones, no se ha validado la calidad del texto generado tras el SFT.
- Sesgos conocidos: no documentados; los datasets de entrenamiento son propietarios y no se describe su composición demográfica ni geográfica.
- Idiomas soportados no especificados; no hay garantía de comportamiento fuera del inglés técnico-biomédico.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de evaluación de seguridad.
- El repositorio tiene 4 descargas y 0 likes: no hay evidencia de validación independiente por parte de la comunidad.
- Fecha de creación registrada en 2026-09-25 y actualización en 2026-10-06; verificar que la revisión del base sigue disponible.

## Enlaces

- Adaptador LoRA v1.1: https://huggingface.co/lighteternal/biodecision-tev1-4b-lora-v1.1
- Modelo fusionado BioDecision-4B: https://huggingface.co/lighteternal/biodecision-tev1-4b
- Adaptador v2 recomendado por el autor: https://huggingface.co/lighteternal/biodecision-v2-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de SFT: https://huggingface.co/datasets/lighteternal/biodecision-sft-v2.2
- Dataset de parche: https://huggingface.co/datasets/lighteternal/biodecision-sft-v2.2-patch
