# ambitionmagician/packminer-super-smollm3-3b-lora

## Resumen

PackMiner SUPER es un adaptador LoRA de rango 32 sobre el modelo base SmolLM3-3B de Hugging Face TB, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Su propósito es especializar al modelo en una tarea concreta de curación de datasets: clasificar un registro de fuente en una de tres categorías de licencia (ALLOW, INHOUSE_ONLY o REJECT) antes de que ese material entre en un pack de entrenamiento.

El adaptador ocupa aproximadamente 242 MB y se carga sobre el modelo base SmolLM3-3B (unos 6 GB de descarga), que aporta la arquitectura transformer y la ventana de contexto. La propuesta es relevante para equipos pequeños que construyen datasets a partir de fuentes mixtas y quieren separar material comercial, de uso interno y prohibido antes de entrenar, reduciendo el riesgo de contaminar un producto con contenido sin licencia.

El repositorio de Hugging Face es una tarjeta de demostración gratuita con la documentación y el "recibo" de evaluación; según la nota de estado del propio autor (24 de diciembre de 2026), los pesos del adaptador no están en este repositorio y se distribuyen en un kit de pago de 29 dólares alojado en Gumroad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (SmolLM3-3B) con adaptador LoRA de rango 32 |
| Parametros totales | No disponible (modelo base de 3B; adaptador de ~242 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se carga con transformers + peft) |
| Idiomas soportados | No disponibles (la model card esta redactada en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT LoRA (adaptador sobre pesos safetensors del modelo base; formato exacto no disponible) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA con rango 32 montado sobre HuggingFaceTB/SmolLM3-3B. No se reentrena el modelo base: el adaptador modifica un subconjunto de pesos para especializar la salida en la clasificación de licencias. La carga se realiza con `transformers` y `peft`, sustituyendo el modelo base por `PeftModel.from_pretrained(...)`.

No se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica que la evaluación se realizó con un "examen sellado" de 300 elementos retenidos, nunca vistos durante el entrenamiento, lo que sugiere un conjunto de validación independiente, aunque no se detalla su origen. El kit completo incluye además una biblioteca de referencia de 1.348 fragmentos sobre licencias y minería de packs, con embeddings de 1024 dimensiones generados con BAAI/bge-large-en-v1.5, y un script `rag_search.py` para recuperación offline.

## Capacidades

- Clasificación de registros de fuente en tres veredictos de licencia: ALLOW, INHOUSE_ONLY y REJECT.
- Generación de texto orientada a tareas de curación de datasets.
- Recuperación aumentada (RAG) offline mediante el kit de pago, con búsqueda sobre la biblioteca de licencias.
- Ejecución completamente offline una vez descargado el modelo base.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Curación de datasets de entrenamiento: el modelo recibe un registro de fuente y emite un veredicto de licencia, permitiendo filtrar material no comercial o sin licencia antes de incorporarlo a un pack.
- Construcción de kits de modelos vendibles: los equipos que comercializan modelos derivados pueden separar el material de uso interno del material comercialmente utilizable, reduciendo el riesgo legal del producto final.
- Auditoría previa de repositorios mixtos: al procesar lotes de fuentes heterogéneas (código, texto, datos), el adaptador realiza una primera pasada de clasificación antes de la revisión humana.
- Flujos de trabajo de entrenadores independientes: un único investigador puede clasificar cientos de registros sin depender de revisión legal externa para la fase inicial.
- Integración en pipelines de preparación de datos: el adaptador se puede cargar en un script de Python con transformers y peft para clasificar registros de forma automática dentro de un proceso ETL.
- Filtrado de material de uso interno: etiquetar contenidos que solo pueden usarse dentro de la organización y que no deben aparecer en modelos distribuidos públicamente.
- Documentación y trazabilidad: el kit incluye un manifiesto de hashes y un recibo de evaluación que permiten registrar qué veredictos se emitieron sobre qué fuentes.

## Benchmarks y rendimiento

| Metrica | Base (SmolLM3-3B) | PackMiner SUPER (LoRA) |
|---|---|---|
| F1 en examen sellado (300 elementos) | 0.0716 | 0.8833 |
| Exactitud de veredicto de licencia | No disponible | 1.000 (60/60 ALLOW, 60/60 INHOUSE_ONLY, 60/60 REJECT) |

Los datos provienen del "recibo" publicado por el autor. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 3B requiere aproximadamente 6 GB en precisión de 16 bits para cargar pesos, más memoria para el adaptador (~242 MB) y el contexto. Con cuantización de 8 o 4 bits el consumo sería menor, aunque no se documentan opciones de cuantización del adaptador.
- GPU recomendadas: no se especifican; el autor indica que se recomienda GPU y que CPU funciona lentamente.
- Compatibilidad con GPU de consumo: un modelo de 3B en 16 bits cabe en GPUs de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090), aunque no se aportan cifras medidas.
- Opciones de despliegue: carga mediante `transformers` + `peft`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PackMiner SUPER (LoRA sobre SmolLM3-3B) | ~3B (base) + LoRA r32 | No disponible | Clasificación de licencias en datasets | Apache-2.0 | Repo demo gratuito; pesos en kit de pago |
| SmolLM3-3B (base) | 3B | No disponible | Modelo generalista de generación de texto | Apache-2.0 | Gratuito en Hugging Face |
| Alternativas especializadas en clasificación de licencias | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información disponible modelos comparables de la misma categoría (clasificación de licencias para curación de datasets).

## Limitaciones y advertencias

- El adaptador no está incluido en el repositorio de Hugging Face; solo se distribuye a través de un kit de pago en Gumroad.
- Los resultados del recibo provienen de un examen en la misma distribución de tareas del entrenamiento; el propio autor advierte que no demuestran inteligencia general ni rendimiento en formatos no relacionados.
- El modelo es una herramienta de clasificación, no un asesor legal; el autor recomienda verificar las salidas y consultar a un profesional para decisiones de licencia de alto riesgo.
- Riesgo de alucinación inherente a un modelo de 3B; no se documentan tasas de error fuera de la distribución de evaluación.
- No se documentan sesgos conocidos ni cobertura lingüística; la model card está en inglés y no se especifican idiomas soportados.
- La evaluación se realizó con 300 elementos; el tamaño reducido limita la generalización de las cifras reportadas.
- No se especifican requisitos de contexto, tokenizador específico ni compatibilidad con frameworks de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/packminer-super-smollm3-3b-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Kit completo (Gumroad): https://drbrentallenjensen.gumroad.com/l/ojeqx
- Modelo de embeddings citado: https://huggingface.co/BAAI/bge-large-en-v1.5
