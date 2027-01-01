# hanzoai/zen-guard

## Resumen

zen-guard es un modelo generativo de seguridad de contenidos y guardarraíl de políticas (guardrail), publicado dentro de la suite de seguridad de Zen LM y co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. La variante aquí descrita, `hanzoai/zen-guard`, es una edición empresarial y orientada a agentes derivada mediante fine-tuning del modelo canónico `zenlm/zen-guard`, pensada para su uso en Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

El modelo se distribuye como pesos abiertos bajo licencia Apache 2.0, con aproximadamente 4.411 millones de parámetros almacenados en formato safetensors y una arquitectura basada en Qwen3 según las etiquetas del repositorio. Su tarea principal es la moderación de contenido y la aplicación de políticas en inglés, lo que lo sitúa como componente de filtrado en pipelines de generación de texto y sistemas agénticos.

Su relevancia actual radica en que permite desplegar una capa de guardarraíl autoalojada y auditable, sin depender de servicios externos de moderación, con pesos abiertos y en una librería estándar (`transformers`). La información pública disponible sobre el modelo es muy limitada: el repositorio registra cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Qwen3 (según etiquetas del repositorio; detalles no disponibles) |
| Parametros totales | 4.411.424.256 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se ofrecen pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no proporciona una descripción detallada de la arquitectura. Las etiquetas del repositorio indican `qwen3` como familia arquitectónica y `transformers` como librería de ejecución, además de `base_model: zenlm/zen-guard` con relación `finetune`, lo que indica que `hanzoai/zen-guard` es un ajuste fino del modelo canónico `zenlm/zen-guard` de Zen LM.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras metodologías de alineación. Tampoco se describen innovaciones técnicas concretas como decodificación especulativa o atención lineal. El pipeline declarado es `text-generation` y las etiquetas incluyen `safety` y `guardrail`, lo que confirma su orientación a moderación de contenido.

## Capacidades

- Generación de texto en inglés orientada a tareas de moderación y aplicación de políticas.
- Evaluación de contenido como guardarraíl (clasificación o generación de respuestas de seguridad, según la etiqueta `guardrail`; el formato exacto de salida no está documentado).
- Integración con la librería `transformers` mediante `AutoModelForCausalLM` y `AutoTokenizer`.
- Compatibilidad declarada con Text Generation Inference (`text-generation-inference` en las etiquetas) y con endpoints compatibles (`endpoints_compatible`).
- Soporte de conversación y uso en entornos agenticos según las etiquetas del repositorio (`conversational`).
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Moderación de contenido en tiempo real: el modelo puede actuar como filtro previo o posterior a la generación en un chatbot, evaluando entradas de usuario y salidas del modelo para bloquear contenido que viole políticas. Su licencia Apache 2.0 y el despliegue con `transformers` facilitan la integración en infraestructura propia.
- Guardarraíl en sistemas agenticos: al estar etiquetado como `conversational` y orientado a `guardrail`, puede insertarse como eslabón intermedio en pipelines de agentes para validar acciones o mensajes antes de ejecutarlos, especialmente en despliegues sobre `hanzo-engine`.
- Cumplimiento y auditoría en entornos empresariales: la edición Hanzo está pensada para Hanzo Cloud y `api.hanzo.ai`, lo que la hace adecuada para organizaciones que necesitan una capa de moderación alojada en su propia infraestructura y auditable al ser pesos abiertos.
- Filtrado de contenido en plataformas UGC: integración en foros, comentarios o publicaciones para detectar y señalizar texto inapropiado antes de su publicación, aprovechando la distribución abierta para personalizar el umbral de sensibilidad.
- Servicio de moderación servido por API: gracias a la compatibilidad con Text Generation Inference y endpoints compatibles, puede desplegarse como microservicio HTTP interno que otros sistemas consulten para validar texto.
- Investigación en seguridad de IA: al ser un modelo de ~4,4 mil millones de parámetros con pesos abiertos, sirve como base para estudiar técnicas de guardarraíl, comparar enfoques de moderación o realizar ajustes finos adicionales sobre él.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.411 millones de parámetros, en precisión FP16/BF16 se requieren aproximadamente 9 GB de VRAM solo para los pesos, más memoria para el contexto y el overhead de ejecución (estimación típica de 11-14 GB en total). En cuantizaciones de 8 bits rondaría los 5-6 GB y en 4 bits los 3-4 GB, aunque el repositorio no publica variantes cuantizadas.
- GPU recomendadas: para FP16 completo, GPU con 16 GB o más (por ejemplo, RTX 4080/4090, A10, L4 o superiores); para despliegues de alto throughput, A100 o H100 con vLLM o TGI.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en FP16 (RTX 4080, RTX 4090) y potencialmente en tarjetas de 8-12 GB si se generan cuantizaciones propias en 8 o 4 bits.
- Opciones de despliegue: `transformers` (documentado en la model card), Text Generation Inference (etiqueta `text-generation-inference`), y en principio vLLM, llama.cpp u Ollama si se convierten los pesos a los formatos correspondientes, aunque no están documentados oficialmente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanzoai/zen-guard | 4.411 M (4,4 B) | no disponible | Guardarraíl de seguridad, inglés | Apache 2.0 | Hugging Face (`hanzoai/zen-guard`) |
| zenlm/zen-guard | no disponible | no disponible | Guardarraíl de seguridad (modelo canónico) | Apache 2.0 (según la ficha de la edición Hanzo) | Hugging Face (`zenlm/zen-guard`) |
| Alternativas de moderación de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la información proporcionada, más allá del modelo canónico `zenlm/zen-guard` del que deriva esta edición.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo de moderación entrenado principalmente en inglés, es previsible un peor comportamiento en otros idiomas y en variedades dialectales.
- Riesgo de alucinación: al ser un modelo generativo de texto, las decisiones de moderación pueden ser inconsistentes o justificarse con texto inventado; conviene validar sus salidas en producción.
- Limitaciones de contexto e idioma: solo se declara inglés y se desconoce la longitud de contexto máxima, lo que impide planificar su uso con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero exige conservar avisos de licencia y el archivo NOTICE; la model card indica que se consulten `LICENSE` y `NOTICE` del repositorio.
- Caveats para producción: el repositorio no documenta el formato de salida del modelo, el esquema de etiquetas de seguridad, ni el prompt recomendado, por lo que su integración requerirá pruebas empíricas. Tampoco se publican benchmarks ni variantes cuantizadas, y el modelo registra cero descargas y cero likes, lo que dificulta evaluar su madurez y soporte comunitario.
- La edición Hanzo está descrita como distribución derivada para Hanzo Cloud y `hanzo-engine`; su comportamiento puede diferir del modelo canónico `zenlm/zen-guard`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hanzoai/zen-guard
- Modelo canónico: https://huggingface.co/zenlm/zen-guard
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Colección Zen Guard: https://huggingface.co/collections/zenlm/zen-guard-content-moderation
- Perfiles del equipo enlazados en la model card: https://www.linkedin.com/in/antje-worring/ y https://www.linkedin.com/in/zeekay/
