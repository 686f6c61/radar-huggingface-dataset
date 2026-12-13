# Agavus/agathe-12b-it-mlx

## Resumen

Agathe 12B Instruct es un modelo experimental de investigación jurídica en portugués brasileño desarrollado por Agavus, obtenido mediante un ajuste fino (LoRA fusionado) sobre google/gemma-4-12B-it. Está empaquetado específicamente para Apple Silicon con la librería MLX y cuantización afín de 8 bits (tamaño de grupo 64), lo que lo hace desplegable en equipos Mac con memoria unificada. El modelo está diseñado para trabajar exclusivamente sobre extractos oficiales numerados que el usuario debe proporcionar en cada petición, con instrucciones de sistema explícitas que fuerzan la citación por número de extracto y la petición de hechos faltantes.

La propuesta de valor es acotada y deliberadamente conservadora: no es un asistente jurídico general, sino un componente de recuperación y razonamiento sobre evidencia aportada. El adaptador se entrenó con escenarios ficticios anclados en estatutos públicos brasileños (derecho de familia, violencia doméstica y derecho laboral), y la evaluación se realizó sobre esos mismos escenarios ficticios más un ejercicio de staging con recuperación de fuentes oficiales.

La relevancia actual radica en su formato de distribución: pesos fusionados en safetensors con cuantización 8-bit y plantilla de chat canónica de Gemma, lo que permite ejecución local determinista (sampler a temperatura 0) en hardware de consumo. Es una release experimental (v0.6.0-experimental) con 63 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), según modelo base google/gemma-4-12B-it |
| Parametros totales | 11.907.350.272 (11,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín de 8 bits con tamaño de grupo 64 (pesos fusionados); no se listan otras variantes |
| Idiomas soportados | Portugués (pt), con etiqueta adicional brazilian-portuguese |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx); repo de 12,7 GB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it en la revisión `43c9d014b231474fa7212dbb48a762566c2b255d` y aplica el adaptador público Agavus/agathe-12b-it-lora (revisión v0.1.0-experimental), que se fusiona con los pesos base y se exporta con cuantización afín de 8 bits y grupo de 64. No se especifica en la información disponible la arquitectura interna detallada (número de capas, dimensión oculta, mecanismo de atención) ni el número de tokens de entrenamiento del adaptador.

El adaptador se entrenó sobre escenarios ficticios fundamentados en estatutos públicos brasileños, orientados a derecho de familia, violencia doméstica y derecho laboral. No se documenta en la model card el uso de RLHF, DPO ni otra fase de alineación posterior al ajuste supervisado. La innovación destacable no es arquitectónica sino de empaquetado: exportación MLX con cuantización 8-bit fusionada y plantilla de chat canónica de Gemma con soporte de interruptor de modo thinking (`enable_thinking=False` en la plantilla), pensada para ejecución local en Apple Silicon.

## Capacidades

- Generación de texto conversacional en portugués brasileño con formato multi-turno (roles system/user/assistant).
- Recuperación y razonamiento sobre extractos oficiales numerados aportados en el prompt, con citación por número de extracto.
- Cumplimiento de instrucciones de sistema explícitas, incluidas restricciones de formato y de alcance.
- Detección de información faltante y petición de hechos adicionales antes de responder.
- Verificación de fechas y citas dentro del material aportado (según la model card).
- Modo thinking desactivable mediante la plantilla de chat (`enable_thinking=False`).
- Ejecución local determinista con sampler a temperatura 0.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multimodales en la información disponible.

## Casos de uso

- Investigación jurídica asistida sobre expedientes acotados: se introducen extractos numerados de estatutos o jurisprudencia y el modelo responde citando por número, lo que permite auditar cada afirmación contra la fuente aportada.
- Triaje de consultas de derecho de familia: dado un conjunto de hechos y extractos del Código Civil, el modelo identifica qué datos faltan antes de emitir un análisis preliminar, adecuado por su entrenamiento en escenarios ficticios de esa rama.
- Apoyo en derecho laboral: con extractos de la CLT aportados en el prompt, el modelo localiza las disposiciones aplicables y señala condiciones y excepciones, sin depender de conocimiento paramétrico.
- Prototipado en estaciones de trabajo Mac: al estar empaquetado en MLX 8-bit, permite iterar sobre prompts y plantillas de sistema en un portátil Apple Silicon sin GPU dedicada ni servicios en la nube.
- Evaluación de pipelines RAG jurídicos: sirve como componente generador en una arquitectura de recuperación + generación donde la recuperación la aporta un sistema externo y el modelo solo redacta con citas.
- Formación y docencia jurídica: con escenarios ficticios y extractos oficiales, permite generar explicaciones citadas para material didáctico, siempre con revisión humana.
- Verificación de citas en borradores: el modelo puede contrastar fechas y referencias de un borrador contra los extractos aportados y señalar discrepancias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación sobre escenarios ficticios de derecho de familia, violencia doméstica y laboral, y un ejercicio de staging con recuperación de fuentes oficiales, verificación de citas y salvaguardas deterministas, pero no proporciona cifras (MMLU, HumanEval, GSM8K ni métricas jurídicas) ni resultados numéricos comparables.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 12,7 GB en cuantización 8-bit; se requiere al menos esa cantidad de memoria unificada más el overhead del tokenizador y del runtime MLX. En la práctica, un Mac con 16 GB de memoria unificada es el mínimo razonable; 24 GB o más deja margen para contexto largo.
- GPU recomendadas: el formato es MLX, por lo que el hardware objetivo son chips Apple Silicon (series M1, M2, M3, M4 y sus variantes Pro/Max/Ultra). No se distribuyen pesos GGUF ni safetensors estándar para CUDA en este repositorio.
- GPU de consumo: cabe en Apple Silicon de gama consumer con memoria unificada suficiente; no está pensado para RTX 4090 ni otras GPU discretas en este formato.
- Opciones de despliegue: mlx_lm (load/generate con make_sampler) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agathe 12B Instruct (este) | 11,9 B | no disponible | Jurídico pt-BR, MLX 8-bit | Apache 2.0 | Hugging Face, experimental |
| google/gemma-4-12B-it (base) | ~12 B | no disponible | Generalista multilingüe | Términos de Gemma (según modelo base) | Hugging Face |
| Agavus/agathe-12b-it-lora | no disponible | no disponible | Adaptador LoRA jurídico pt-BR | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Modelo experimental (v0.6.0-experimental): el servicio gestionado asociado sigue en fase de cualificación según la model card, por lo que no debe tratarse como producto estable.
- Riesgo de alucinación documentado por el autor: las respuestas individuales pueden omitir condiciones, citar extractos irrelevantes o declinar responder a preguntas que sí son respondibles.
- Dependencia estricta de los extractos aportados: sin instrucciones de sistema explícitas y extractos numerados, el comportamiento no está garantizado.
- Entrenado y evaluado sobre escenarios ficticios: no hay evidencia publicada de rendimiento en casos reales.
- Cobertura lingüística limitada al portugués (pt); no se documenta soporte de otros idiomas.
- Longitud de contexto no especificada: no es posible planificar cargas de expedientes largos con una cifra fiable.
- Restricciones de uso: la licencia del repo es Apache 2.0, pero el modelo base google/gemma-4-12B-it puede imponer términos adicionales que conviene verificar antes de un uso comercial.
- No apto como sustituto de asesoramiento jurídico: la propia model card recomienda buscar la Defensoria Pública o un abogado para decisiones en casos reales.
- Formato exclusivamente MLX: no hay pesos GGUF ni safetensors estándar para despliegue en CUDA en este repositorio, lo que limita la portabilidad a infraestructura no Apple.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Agavus/agathe-12b-it-mlx
- Revisión experimental original: https://huggingface.co/Agavus/agathe-12b-it-mlx/tree/v0.1.0-experimental
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Adaptador LoRA público: https://huggingface.co/Agavus/agathe-12b-it-lora/tree/v0.1.0-experimental
- Descargas del paquete Agathe: https://huggingface.co/datasets/Agavus/agathe-releases
- Texto oficial del CPC (ejemplo ficticio): https://www2.camara.leg.br/legin/fed/lei/2015/lei-13105-16-marco-2015-780273-normaatualizada-pl.html
