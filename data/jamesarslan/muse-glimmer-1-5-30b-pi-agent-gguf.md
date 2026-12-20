# jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-GGUF

## Resumen

Muse-Glimmer 1.5 30B Pi-Agent GGUF es una cuantización en formato GGUF Q4_K_M del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por James Arslan el 19 de diciembre de 2026. El autor fusionó previamente el adaptador LoRA Pi-Agent v4 en los pesos en precisión completa y después cuantizó una sola vez a Q4_K_M, de modo que el archivo resultante (15,77 GiB) se carga directamente en llama.cpp sin aplicar el adaptador de nuevo.

El modelo está orientado a inferencia local con soporte de tool calling y flujos de agente de programación (pi-coding-agent), con pruebas documentadas en Apple Silicon (M3 Max, 48 GB de memoria unificada) y referencias a una RTX 5090. La ficha se centra en la variante cuantizada; los datos de arquitectura y entrenamiento del modelo base no están incluidos en la información disponible.

Es relevante porque permite ejecutar un modelo de aproximadamente 27.850 millones de parámetros con ventana de contexto de 131.072 tokens en hardware de consumo, con licencia Apache 2.0 y una receta reproducible de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun el pipeline text-generation; detalles no publicados en la informacion disponible) |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (valor usado en el comando de ejemplo con `-c 131072`) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo); el autor menciona otros quants en la comparativa de resultados |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano del repo 16,9 GB, archivo principal 15,77 GiB |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base `meta-models/Muse-Glimmer-1.5-30B` en la información proporcionada: no se especifican tipo de atención, número de capas, dimensión oculta ni si emplea algún mecanismo híbrido. El pipeline declarado es text-generation y el modelo se distribuye en formato GGUF para llama.cpp.

Sobre el proceso de entrenamiento del modelo base no hay datos disponibles (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es el post-entrenamiento aplicado por el autor: un adaptador LoRA denominado Pi-Agent v4, orientado a tool calling y a un agente de programación, que fue fusionado en los pesos en precisión completa antes de la cuantización. El autor advierte explícitamente que volver a aplicar el adaptador sobre este GGUF duplicaría la actualización. También se menciona un modelo draft DFlash para decodificación especulativa en la receta de Mac, aunque no se detallan sus características.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling, según las etiquetas del repositorio (`tool-calling`) y el ajuste Pi-Agent v4.
- Uso como agente de programación (pi-coding-agent) con flujos de múltiples pasos.
- Ventana de contexto larga de hasta 131.072 tokens, útil para repositorios y conversaciones extensas.
- Modo de esfuerzo configurable (`low`, `high`, `xhigh`) en las pruebas del autor, con distinto rendimiento en tokens por segundo.
- Soporte de visión mediante un proyector BF16 mencionado en la receta de Mac (no incluido en este archivo GGUF de texto).
- Decodificación especulativa con un modelo draft DFlash en la configuración de Apple Silicon.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Asistente de programación local: el modelo puede ejecutarse con llama-server y conectarse a un agente tipo pi-coding-agent para editar código, ejecutar herramientas y razonar en varios pasos, aprovechando el tool calling y la ventana de 131.072 tokens para incluir archivos y contexto de repositorio.
- Atención al cliente automatizada en inglés: con 131.072 tokens de contexto puede mantener conversaciones multi-turno largas con historial extenso y documentación de producto, siempre que el despliegue sea en inglés.
- Automatización de tareas de desarrollo en CI/CD: integrado vía API compatible con OpenAI (`endpoints_compatible`), puede generar parches, revisar diffs o invocar herramientas de build dentro de pipelines, con la ventaja de no depender de servicios en la nube.
- Análisis de documentos técnicos largos: la ventana de contexto permite resumir o extraer información de manuales, especificaciones o expedientes que superen decenas de miles de tokens en una sola pasada.
- Prototipado de agentes en estación de trabajo: con el modo de esfuerzo ajustable (`low` para respuestas rápidas, `high` o `xhigh` para razonamiento más profundo), es adecuado para iterar sobre prompts y herramientas antes de pasar a producción.
- Inferencia privada en Apple Silicon: la receta para M3 Max con 48 GB permite ejecutar el modelo completamente en local con Metal, útil en entornos con requisitos de confidencialidad de datos.
- Evaluación de cuantizaciones: el repositorio incluye digests SHA-256 y recetas reproducibles, por lo que sirve como referencia para comparar el impacto de Q4_K_M frente a otros formatos en tareas de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de velocidad en Apple M3 Max con 48 GB de memoria unificada:

| Slots | Esfuerzo | Checks | Decode mediana (tok/s) | Salida agregada (tok/s) |
|---:|---|---:|---:|---:|
| 1 | low | 4/4 | 34,74 | 19,43 |
| 1 | high | 4/4 | 27,17 | 18,75 |
| 1 | xhigh | 4/4 | 20,42 | 13,48 |
| 2 | low | 4/4 | 13,28 | 15,16 |
| 2 | high | 4/4 | 13,66 | 18,37 |

El arranque con un slot fue de 4,1 s y el uso de memoria reportado de 23,13 GiB RSS. Se trata de cuatro pruebas de flujo de trabajo recurrentes en cinco configuraciones. El resultado de 411/488 en RTX corresponde, según el autor, a una cuantización distinta con adaptador en tiempo de ejecución, y la equivalencia de precisión tras la fusión no ha sido verificada.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo Q4_K_M ocupa 15,77 GiB en disco; en ejecución el autor reporta 23,13 GiB RSS con contexto de 131.072 tokens y un slot, por lo que se recomienda al menos 24 GB de memoria unificada o VRAM.
- Apple Silicon: probado en M3 Max con 48 GB de memoria unificada usando Metal y `-ngl 999`; el rendimiento medido va de 13,28 a 34,74 tok/s según slots y esfuerzo.
- GPU NVIDIA: el repositorio está etiquetado para RTX 5090 y el artículo del autor se titula sobre agentes locales en RTX 5090; no se detallan cifras de VRAM para esa GPU en la información disponible.
- GPU de consumo: cabe en tarjetas con 24 GB o más de VRAM en Q4_K_M; no hay datos para GPUs de 16 GB o menos con contexto completo.
- Despliegue: `llama-server` de llama.cpp con `--jinja`, `-ngl 999`, `-c 131072`, `-np 1`; también compatible con endpoints tipo OpenAI (`endpoints_compatible`). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: ver tabla de la sección anterior (Apple M3 Max). Para RTX 5090 no hay cifras publicadas en la información disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este modelo con alternativas concretas, ya que no hay benchmarks del modelo base ni de la cuantización en la información proporcionada. La única comparación documentada es interna al propio repositorio:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer 1.5 30B Pi-Agent GGUF (Q4_K_M) | 27,85 B | 131.072 | Apache 2.0 | Fusionado con LoRA v4, sin adaptador adicional |
| Muse-Glimmer 1.5 30B Pi-Agent LoRA | no disponible | no disponible | Apache 2.0 | Adaptador separado, requiere modelo base |
| Muse-Glimmer 1.5 30B GGUF (sin Pi-Agent) | 27,85 B | no disponible | Apache 2.0 | Cuantización sin la actualización de agente |

## Limitaciones y advertencias

- Idioma: el modelo está declarado únicamente para inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Precisión tras la fusión: el autor indica que la equivalencia de precisión entre el adaptador LoRA aplicado en tiempo de ejecución y la fusión en precisión completa seguida de cuantización no ha sido verificada.
- No volver a aplicar el adaptador Pi-Agent v4 sobre este GGUF: duplicaría la actualización.
- Alucinación: no hay evaluación publicada de tasas de alucinación ni de fiabilidad en tool calling; en tareas de agente conviene validar las llamadas a herramientas.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Cuantización Q4_K_M: introduce pérdida de precisión frente a BF16/FP16; no hay medición publicada del impacto en tareas de código o razonamiento.
- Visión: el proyector BF16 mencionado en la receta de Mac no forma parte de este archivo GGUF de texto; para visión hay que usar la configuración completa.
- Contexto: aunque el servidor admite 131.072 tokens, el uso de memoria crece con el contexto (23,13 GiB RSS medidos); en GPUs de 24 GB puede ser necesario reducir la ventana o cuantizar la caché KV.
- Licencia: Apache 2.0 permite uso comercial, pero conviene conservar los avisos de licencia y los digests SHA-256 publicados para trazabilidad.
- Repositorio recién creado (0 descargas, 0 likes en el momento de la consulta): no hay validación comunitaria independiente de la calidad de la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Adaptador LoRA Pi-Agent: https://huggingface.co/jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-LoRA
- GGUF sin Pi-Agent: https://huggingface.co/jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-GGUF
- LoRA de Sabi: https://huggingface.co/jamesarslan/sabi-noema-1.5-Pi-Agent-LoRA
- Artículo de investigacion: https://jamesarslan.com/rtx-5090-local-agents
- Receta de configuracion: https://github.com/jamesarslan/local-ai-coding-setup/tree/master/recipe/muse-glimmer-1.5
- Receta para Mac: https://github.com/jamesarslan/local-ai-coding-setup/tree/master/recipe/muse-glimmer-1.5/mac.md
- Archivos de auditoria: https://github.com/jamesarslan/local-ai-coding-setup/tree/master/results/rtx5090-2026-study/audit
- Timings: https://github.com/jamesarslan/local-ai-coding-setup/tree/master/results/rtx5090-2026-study/audit/speed.json
- Repositorio de recetas: https://github.com/jamesarslan/local-ai-coding-setup
