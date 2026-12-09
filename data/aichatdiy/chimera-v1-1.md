# aichatdiy/Chimera-v1.1

## Resumen

Chimera-v1.1 es un ajuste fino (fine-tune) orientado a roleplay y consistencia emocional, construido sobre un modelo base de la familia Qwen con 27.320.697.856 parametros totales (aproximadamente 27B). Lo publica el usuario aichatdiy en Hugging Face bajo licencia Apache 2.0, y se distribuye exclusivamente en formato GGUF, lo que lo hace directamente cargable en motores de inferencia como llama.cpp u Ollama sin necesidad de conversion.

La version 1.1, segun la model card, itera sobre la anterior mejorando la consistencia emocional y la estabilidad en conversaciones largas, dos problemas habituales en modelos afinados para roleplay: la deriva de personaje y la perdida de coherencia afectiva a medida que crece el historial. El autor recomienda una temperatura de 0.9-1.0, coherente con un uso creativo y conversacional.

El repositorio ocupa 95,4 GB e incluye varias cuantizaciones (bf16, NVFP4 y Q5_K_M) ademas de un proyector de vision en f16, lo que sugiere capacidades multimodales heredadas del modelo base. Es relevante para quienes buscan un modelo conversacional grande, con licencia permisiva y pesos listos para desplegar en local, aunque la informacion publica sobre entrenamiento, contexto y benchmarks es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen; detalles no disponibles) |
| Parametros totales | 27.320.697.856 (~27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, NVFP4, Q5_K_M (GGUF); proyector de vision f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (bf16, NVFP4, Q5_K_M, mmproj-f16) |

## Arquitectura y entrenamiento

La model card indica que se trata de un ajuste fino de un Qwen de 27B, pero no especifica la variante exacta del modelo base ni la arquitectura interna (atencion, normalizacion, posible uso de MoE). El recuento real de parametros en safetensors, 27.320.697.856, confirma el tamano declarado. No se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado clasico; solo se afirma que el entrenamiento esta orientado a emociones y roleplay.

La innovacion declarada es de caracter practico: la version 1.1 mejora la consistencia emocional y la estabilidad en conversaciones largas respecto a la version anterior. La presencia de un fichero `mmproj-f16.gguf` (proyector multimodal) sugiere que el modelo base incorpora vision y que el fine-tune conserva esa capacidad, aunque no se documenta el alcance ni la calidad de dicha funcionalidad.

## Capacidades

- Generacion de texto conversacional con enfasis en roleplay y coherencia emocional.
- Mantenimiento de personaje y tono afectivo en dialogos multi-turno, segun el autor.
- Capacidad multimodal potencial (vision) por la presencia del proyector mmproj-f16, sin documentar.
- Carga directa en motores GGUF (llama.cpp, Ollama y compatibles).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue como servicio.
- Tool calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Cobertura multilingue: no disponible (la model card incluye texto en chino, lo que sugiere al menos soporte de chino e ingles, pero no se confirma).

## Casos de uso

- Roleplay y compania conversacional: el modelo esta afinado especificamente para mantener un personaje con consistencia emocional a lo largo de sesiones largas, aprovechando la mejora de estabilidad de la version 1.1.
- Prototipado de chatbots narrativos: permite construir experiencias interactivas de ficcion o juegos de rol textuales con pesos GGUF ligeros de desplegar en local.
- Evaluacion de tecnicas de prompting afectivo: util como banco de pruebas para investigar como la temperatura (0.9-1.0 recomendada) y el historial afectan a la coherencia del personaje.
- Despliegue en local con Ollama o llama.cpp: al distribuirse en GGUF, se integra en flujos de trabajo de escritorio o servidores sin GPU de gama alta usando Q5_K_M.
- Generacion creativa asistida: escritura de dialogos y escenas con carga emocional, donde el ajuste fino prioriza naturalidad conversacional sobre precision factual.
- Experimentacion multimodal: el proyector de vision permite probar entradas de imagen en pipelines GGUF compatibles, aunque su calidad no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q5_K_M, en torno a 18-20 GB; con bf16, aproximadamente 55 GB; con NVFP4, alrededor de 14-16 GB (estimaciones a partir del recuento de parametros, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para bf16; RTX 4090/5090 para NVFP4 (el autor indica NVFP4 para RTX 40/50); GPUs con 24 GB para Q5_K_M.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q5_K_M o NVFP4; en GPUs de 16 GB probablemente requiera cuantizaciones menores no publicadas.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere soporte en plataformas de endpoints gestionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Chimera-v1.1 | ~27B | no disponible | Roleplay / emocional | Apache 2.0 | GGUF |
| Qwen base 27B (referencia) | ~27B | no disponible | Generalista | segun variante | safetensors/GGUF |
| Fine-tunes de roleplay de 20-30B | 20-30B | variable | Roleplay | variable | GGUF |

No se dispone de datos de rendimiento comparativos publicados para Chimera-v1.1 frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- La informacion publica es minima: no hay datos de contexto, idiomas, dataset ni evaluaciones, lo que dificulta validar su calidad en produccion.
- El ajuste fino esta orientado a roleplay y emociones, por lo que su precision factual y su rendimiento en tareas tecnicas o de codigo probablemente sean inferiores a los del modelo base.
- Riesgo de alucinacion inherente a modelos conversacionales de este tamano, agravado por la falta de benchmarks.
- La temperatura recomendada alta (0.9-1.0) aumenta la creatividad pero tambien la variabilidad y el riesgo de deriva.
- No se documentan sesgos conocidos ni filtros de seguridad; en aplicaciones de cara al publico conviene anadir moderacion externa.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo Qwen conviene verificar las condiciones de la variante base concreta.
- El modelo solo se distribuye en GGUF, lo que limita su uso en frameworks que requieren safetensors (por ejemplo, entrenamiento o despliegue con vLLM/TGI estandar).

## Enlaces

- Hugging Face: https://huggingface.co/aichatdiy/Chimera-v1.1
