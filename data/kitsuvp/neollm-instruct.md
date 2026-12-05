# KitsuVp/NeoLLM-Instruct

## Resumen

NeoLLM-Instruct es un checkpoint experimental de ajuste fino supervisado (SFT) sobre NeoLLM, un modelo de lenguaje causal de 85,2 millones de parametros desarrollado por el autor independiente KitsuVp. El modelo esta disenado explicitamente para investigacion sobre ajuste por instrucciones, evaluacion de tecnicas de entrenamiento y estudio del comportamiento de copia (Copy-Paste). No es un modelo orientado a produccion: la propia model card advierte que a menudo ignora restricciones exactas de formato y puede dar respuestas incorrectas a instrucciones sencillas.

La arquitectura combina 12 capas, de las cuales ocho son capas CKDA (un tipo de atencion lineal o híbrida) y cuatro son capas de atencion completa, e incorpora una cabeza Copy-Paste y un generador de tokens Leviathan. El tokenizador tiene un vocabulario de 64.402 entradas y el entrenamiento de esta ejecucion usa una longitud maxima de 512 tokens. Es un modelo bilingue ingles-espanol con licencia Apache 2.0.

Su relevancia actual es metodologica: documenta con detalle inusual un pipeline de SFT con multiples objetivos auxiliares (Copy-Paste, MiLe, mu-loss, NITP, TWEO y MEAP), incluyendo hashes SHA-256 de pesos, revisiones de codigo y pesos por objetivo. Resulta util para investigadores que quieran reproducir o analizar recetas de ajuste fino en modelos pequenos, no como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con 12 capas (8 capas CKDA y 4 de atencion completa), cabeza Copy-Paste y generador de tokens Leviathan |
| Parametros totales | 85.156.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento (maximo de los ejemplos de esta ejecucion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles y espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `custom_code`) |

## Arquitectura y entrenamiento

El modelo parte de NeoLLM (revision `b45fe836f22503ff06afa672727551d3a2824655`) y emplea una arquitectura causal de 12 capas en la que ocho son capas CKDA y cuatro son capas de atencion completa. Incorpora una cabeza Copy-Paste que mezcla la distribucion sobre el vocabulario con una distribucion de puntero sobre tokens del contexto, y un generador de tokens Leviathan. El tokenizador tiene 64.402 entradas. El codigo del modelo requiere `trust_remote_code` por el tag `custom_code`.

El entrenamiento se desarrollo en tres etapas encadenadas: una ejecucion experimental bilingue de 5.500 pasos en Google Antigravity con 93.892 ejemplos y recuentos de tokens de asistente aproximadamente equilibrados por idioma; una etapa de 800 pasos sin ruido de embeddings sobre un pool de 35.800 ejemplos con prompts de habilidades reales y sinteticos; y una etapa final liberada de 200 pasos sobre ese mismo pool, con actualizacion completa de parametros, autocast BF16, pesos maestros FP32, AdamW fusionado, learning rate pico de 5e-6, microbatch de 4 y 2 pasos de acumulacion. Los datasets publicos citados son Smol-smolTalk, SFT-General-Spanish-50K, ALIA-2606-SFT y ejemplos en espanol de Aya.

En la etapa liberada se activaron simultaneamente Copy-Paste, MiLe, mu-loss (lambda 1e-4 sobre la fila media del vocabulario de `lm_head.weight`), NITP (proyeccion del estado final hacia la representacion superficial desplazada con perdida coseno), TWEO (penalizacion de outliers con tau 3, potencia 4 y peso 0,01) y MEAP. La perdida combino una vista limpia con peso 0,75 y una vista MEAP independiente con peso 0,25, con corrupcion restringida a tokens de asistente elegibles a una tasa objetivo del 10%. Copy-Paste excluye cabeceras de chat y tokens estructurales como fuentes de copia. Tres tensores de proyector NITP ausentes se restauraron desde el checkpoint preentrenado.

## Capacidades

- Generacion de texto conversacional bilingue (ingles y espanol) en formato de chat con plantilla propia.
- Respuesta a instrucciones simples dentro de la ventana de 512 tokens.
- Comportamiento de copia controlada mediante la cabeza Copy-Paste, que puede usar tokens del prompt y del historial como fuentes.
- Diagnostico de ajuste: permite comparar el modo con copia y sin copia como herramienta de evaluacion del entrenamiento.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Capacidades matematicas y de codigo: no documentadas y, segun la model card, poco fiables.

## Casos de uso

- Investigacion sobre ajuste por instrucciones: el modelo sirve como banco de pruebas reproducible para estudiar como afectan objetivos auxiliares (MiLe, NITP, TWEO, MEAP) al comportamiento del asistente en un modelo de 85 M de parametros.
- Estudio del comportamiento Copy-Paste: permite analizar cuando el modelo copia contenido del prompt frente a cuando genera desde el vocabulario, gracias a la cabeza de puntero y a la opcion de desactivar la copia en inferencia.
- Evaluacion comparativa de recetas SFT: los hashes SHA-256 y las revisiones documentadas permiten reproducir exactamente el checkpoint y comparar etapas (predecesor Antigravity, cooldown de 800 pasos, etapa liberada de 200 pasos).
- Experimentos academicos de bajo coste: con 85 M de parametros y un repo de 0,3 GB, se puede ajustar y evaluar en una unica GPU consumer, lo que facilita iterar sobre hipotesis de entrenamiento.
- Pruebas de pipelines de entrenamiento en espanol e ingles: util para validar tokenizadores, plantillas de chat y enmascarado de etiquetas en flujos bilingues antes de escalar a modelos mayores.
- Analisis de robustez y formato: sirve para medir la tasa de cumplimiento de restricciones de salida y EOS en un modelo pequeno, como diagnostico de tecnicas de SFT.
- Docencia sobre entrenamiento de LLM: el desglose de objetivos y el diagrama de flujo SFT lo hacen adecuado para explicar en clase como se compone una perdida de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 0,2 GB para los pesos (85 M de parametros); en FP32, unos 0,35 GB. Con overhead de activaciones y contexto de 512 tokens, cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para pruebas.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| NeoLLM-Instruct | 85,2 M | 512 tokens (entrenamiento) | Apache 2.0 | SFT experimental bilingue con objetivos auxiliares |
| SmolLM-135M-Instruct (HuggingFaceTB) | 135 M | 2.048 tokens | Apache 2.0 | Asistente pequeno de proposito general |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Apache 2.0 | Asistente multilingue de proposito general |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens | Apache 2.0 | Chat de proposito general |

La comparacion es orientativa: NeoLLM-Instruct es entre 1,6 y 13 veces mas pequeno que las alternativas y su contexto de 512 tokens es mucho mas corto, por lo que no compite en calidad de asistente general sino en trazabilidad metodologica y coste de experimentacion. No se dispone de datos de benchmarks para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Modelo explicitamente experimental y de investigacion; el autor advierte que a menudo ignora restricciones exactas de salida y puede responder de forma incorrecta a instrucciones simples.
- Ventana de contexto muy limitada (512 tokens en entrenamiento), insuficiente para conversaciones largas o documentos.
- Solo ingles y espanol; sin soporte documentado para otros idiomas.
- Riesgo elevado de alucinacion y de respuestas incorrectas por su tamano reducido y su cobertura de tareas limitada (respuestas sinteticas y cobertura parcial en el pool de entrenamiento).
- El comportamiento Copy-Paste puede producir salidas que reproducen literalmente fragmentos del prompt, con el consiguiente riesgo de fuga de contexto en entornos multiusuario si no se desactiva la copia.
- Requiere `trust_remote_code=True` por el codigo personalizado del modelo, lo que implica ejecutar codigo del autor; conviene auditar la revision fijada.
- Las recetas de entrenamiento son especificas de este piloto y no necesariamente extrapolables a modelos mayores.
- Licencia Apache 2.0 permite uso comercial, pero la calidad y fiabilidad del modelo no lo hacen adecuado para produccion sin validacion exhaustiva.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KitsuVp/NeoLLM-Instruct
- Modelo base NeoLLM: https://huggingface.co/KitsuVp/NeoLLM
- Revision del modelo base: https://huggingface.co/KitsuVp/NeoLLM/tree/b45fe836f22503ff06afa672727551d3a2824655
- Checkpoint DPO relacionado: https://huggingface.co/KitsuVp/NeoLLM-Instruct-DPO
- Discusion sobre cambios en el codigo del modelo: https://huggingface.co/KitsuVp/NeoLLM/discussions/3
- Dataset Smol-smolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset SFT-General-Spanish-50K: https://huggingface.co/datasets/OysterCoreAI/SFT-General-Spanish-50K
- Dataset ALIA-2606-SFT: https://huggingface.co/datasets/BSC-LT/ALIA-2606-SFT
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
