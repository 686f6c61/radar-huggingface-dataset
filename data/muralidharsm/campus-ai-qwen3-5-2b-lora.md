# MURALIDHARSM/CAMPUS-AI-Qwen3.5-2B-LoRA

## Resumen

CAMPUS AI es un adaptador LoRA de clasificación de texto construido sobre el modelo base Qwen3.5-2B (Qwen/Qwen3.5-2B). Lo desarrolla el usuario MURALIDHARSM y su función es enrutar solicitudes ficticias de un helpdesk universitario, escritas en inglés, kannada o kannada romanizado y mezclado, hacia uno de seis departamentos. El modelo no genera respuestas: emite una sugerencia de enrutamiento destinada a revisión humana.

El adaptador se entrenó con 1.060 ejemplos ficticios de helpdesk, ampliados con 144 ejemplos en kannada, kannada romanizado y code-mixed. Según la model card, el entrenamiento se completó en tres épocas y 63 pasos con rango 16, alpha 32 y dropout 0.05. El resultado declarado es un incremento de exactitud del 68,1 % al 93,1 % y de macro-F1 de 0,673 a 0,931 sobre un conjunto congelado de 72 consultas sintéticas.

Su relevancia es acotada y muy específica: demuestra el flujo de adaptación de un modelo Qwen3.5 de 2B para una tarea de clasificación multilingüe con datos code-mixed, y distribuye el adaptador en formato compatible con llama.cpp. No es un modelo de propósito general ni un sistema listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3.5-2B |
| Parametros totales | 10.911.744 (adaptador exportado, safetensors); el modelo base Qwen3.5-2B no se distribuye en este repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B, no especificada en la informacion) |
| Tipos de cuantizacion | adaptador en safetensors; la model card indica carga sobre GGUF Q8_0 del modelo base en llama.cpp |
| Idiomas soportados | en, kn (incluye kannada romanizado y code-mixed) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA); GGUF para el modelo base en llama.cpp |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se aplica sobre Qwen3.5-2B, un transformer decoder de 2.000 millones de parámetros aproximadamente. El adaptador tiene rango 16, alpha 32 y dropout 0.05, y se entrenó durante tres épocas y 63 pasos. La model card menciona que AutoScientist completó el entrenamiento y que Adaption registra el modelo base como `togethercomputer/Qwen3.5-2B` sin revisión fijada, lo que introduce una ambigüedad sobre la procedencia exacta de los pesos base.

Los datos de entrenamiento son 1.060 ejemplos ficticios de helpdesk para seis departamentos, limpiados y aumentados con 144 ejemplos en kannada, kannada romanizado y code-mixed. Parte de los ejemplos ficticios y materiales del proyecto se redactaron con asistencia de IA. El conjunto de evaluación son 72 mensajes sintéticos congelados, con 24 consultas por grupo lingüístico principal y cuatro por departamento y grupo, sin revisión lingüística independiente. No se documenta uso de RLHF, DPO ni datos reales de usuarios.

## Capacidades

- Clasificación de texto en seis categorías departamentales a partir de mensajes de helpdesk.
- Enrutamiento de consultas en inglés, kannada y kannada romanizado o mezclado (code-mixed).
- Manejo de texto romanizado, relevante para usuarios que escriben kannada con alfabeto latino.
- Salida de etiqueta de enrutamiento pensada como sugerencia para revisión humana.
- Carga del adaptador en llama.cpp sobre el GGUF Q8_0 público de Qwen3.5-2B.
- No se documentan capacidades de generación abierta, tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Triaje de tickets en un helpdesk universitario: el adaptador asigna cada mensaje entrante a uno de los seis departamentos y un operador confirma o corrige la etiqueta antes de derivar el caso.
- Atención a estudiantes que escriben en kannada romanizado: permite clasificar consultas sin exigir el alfabeto kannada nativo, algo habitual en mensajes móviles.
- Preclasificación en bandejas compartidas: reduce el volumen de mensajes sin asignar antes de la revisión manual, siempre con un paso humano posterior.
- Enrutamiento de consultas code-mixed: mensajes que mezclan inglés y kannada se clasifican con el mismo pipeline, evitando reglas manuales por idioma.
- Prototipado de asistentes de campus: sirve como componente de clasificación en un sistema mayor que después genere respuestas con otro modelo.
- Evaluación de pipelines LoRA multilingües: útil como referencia para equipos que quieran replicar el flujo de adaptación sobre Qwen3.5-2B con datos propios.
- Filtro previo de solicitudes urgentes o fuera de alcance: la model card recomienda un fallback humano para estos casos, por lo que el adaptador puede actuar como primera capa de señalización.

## Benchmarks y rendimiento

| Metrica | Modelo base (Qwen3.5-2B) | CAMPUS AI LoRA | Conjunto |
|---|---|---|---|
| Exactitud | 68,1 % | 93,1 % | 72 consultas sintéticas congeladas |
| Macro-F1 | 0,673 | 0,931 | 72 consultas sintéticas congeladas |
| Tasa de salida inválida | 2/72 | 0/72 | 72 consultas sintéticas congeladas |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores proceden exclusivamente del benchmark interno del autor, sin revisión lingüística independiente.

## Requisitos de hardware

- El adaptador pesa aproximadamente 10,9 millones de parámetros, por lo que su huella adicional en memoria es mínima frente al modelo base.
- El coste real de inferencia lo determina Qwen3.5-2B: en cuantización Q8_0 el modelo base ocupa del orden de 2 GB, y en Q4_K_M alrededor de 1,2-1,5 GB (estimación según tamaño, no confirmada en la información).
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más de VRAM, e incluso en CPU mediante llama.cpp.
- Despliegue probado por el autor en llama.cpp con el GGUF Q8_0 público de Qwen3.5-2B. Otras opciones como vLLM, TGI u Ollama no se documentan para este adaptador.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMPUS AI (Qwen3.5-2B LoRA) | 10,9 M (adaptador) sobre base de ~2 B | no disponible | Clasificación de helpdesk en en/kn | no disponible | Hugging Face, 0 descargas |
| Qwen3.5-2B base | ~2 B | no disponible | Generación general | no disponible en la información | Hugging Face (Qwen) |
| Otros clasificadores multilingües de helpdesk | no disponible | no disponible | Clasificación | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con datos ficticios y sintéticos; no se ha validado con datos reales de usuarios.
- El benchmark de 72 consultas fue redactado con asistencia de IA y carece de revisión lingüística independiente, por lo que las métricas pueden estar sesgadas hacia el estilo de generación del propio autor.
- Riesgo de alucinación de etiquetas o de asignación incorrecta en consultas ambiguas, fuera de alcance o urgentes; la model card exige fallback humano.
- Cobertura limitada a seis departamentos y a tres variantes lingüísticas; no se documenta comportamiento fuera de ese dominio.
- Ambigüedad sobre el modelo base: la model card cita `togethercomputer/Qwen3.5-2B` sin revisión fijada, mientras que los tags apuntan a `Qwen/Qwen3.5-2B`.
- Licencia no disponible: no puede confirmarse el uso comercial del adaptador ni del modelo base.
- Sin descargas ni likes en Hugging Face en la fecha de creación, y sin validación de la comunidad.
- No se documentan sesgos específicos medidos; la ausencia de revisión lingüística independiente impide descartar sesgos en el tratamiento del kannada romanizado.

## Enlaces

- Hugging Face: https://huggingface.co/MURALIDHARSM/CAMPUS-AI-Qwen3.5-2B-LoRA
- Modelo base referenciado en tags: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base citado en la model card: https://huggingface.co/togethercomputer/Qwen3.5-2B
- Documentación del autor: checkpoint.md y benchmark-v1.md (referenciados en la model card, dentro del repositorio de Hugging Face)
