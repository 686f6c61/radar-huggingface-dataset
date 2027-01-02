# Ailiance-fr/qwen3-4b-mascarade-freecad-lora

## Resumen

qwen3-4b-mascarade-freecad-lora es un adaptador LoRA (SFT) desarrollado por Ailiance-fr sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 de Alibaba Qwen. Está orientado al dominio del diseño asistido por ordenador (CAD) con FreeCAD: el autor lo describe explícitamente como un "essai exploratoire" (ensayo exploratorio) cuyo objetivo es generar código y operaciones paramétricas para FreeCAD.

El repositorio ocupa 0,2 GB, lo que confirma que se distribuye como adaptador LoRA y no como pesos completos del modelo base. Se entrenó con TRL 1.4.0 y Transformers 5.8.0 mediante supervisión fina (SFT). No se han publicado resultados funcionales satisfactorios: la evaluación en sandbox de iact-bench (fase 8) reporta una tasa de aprobados de 0,0 sobre 10 muestras, y el propio autor advierte de que incluso cuando la primera generación parece correcta, puede perderse una referencia de cara en la iteración siguiente.

Es relevante como ejemplo de adaptación de bajo coste de un modelo de 4B a un dominio técnico vertical (CAD paramétrico), pero no como un modelo listo para producción: no hay benchmarks propios aprobados, ni idiomas declarados, ni datos de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen3-4B-Instruct-2507) |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; el base Qwen3-4B-Instruct-2507 tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos safetensors del adaptador) |
| Idiomas soportados | No disponibles (heredados del base Qwen3-4B-Instruct-2507) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, librería transformers) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA entrenado con SFT sobre el modelo Qwen/Qwen3-4B-Instruct-2507. La model card indica que el entrenamiento se completó con el entrenador LoRA estándar de mlx-lm, con rango 16, alfa 32, escala 2,0, optimizador AdamW y tasa de aprendizaje 1e-5 durante 500 iteraciones. También se registra el uso de TRL 1.4.0, Transformers 5.8.0, PyTorch 2.11.0, Datasets 4.8.5 y Tokenizers 0.22.2.

Los datos de entrenamiento provienen, según la model card, del dataset Ailiance-fr/mascarade-freecad-dataset (muestras evaluadas con semilla 101). No se detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT. No se mencionan innovaciones técnicas como decodificación especulativa o atención lineal; el adaptador hereda la arquitectura del base Qwen3-4B-Instruct-2507 sin modificaciones estructurales descritas.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3-4B-Instruct-2507.
- Generación de código orientada a FreeCAD y operaciones paramétricas de CAD (dominio declarado del ajuste).
- Soporte de tool calling y function calling heredado del base (el base reporta BFCL-v3 61,9 y TAU1-Retail 48,7 en las evaluaciones oficiales de Qwen).
- Capacidades de agente y razonamiento multi-paso heredadas del base (TAU1-Airline 32,0 y TAU2-Retail 40,4 en el base).
- Capacidades multilingües heredadas del base (MultiIF 69,0, MMLU-ProX 61,6, INCLUDE 60,1, PolyMATH 31,1 según las tablas oficiales de Qwen).
- Sin capacidades de visión, audio ni modo de razonamiento extendido documentadas en la información disponible.

## Casos de uso

- Generación de scripts de FreeCAD: el adaptador se orienta a producir código Python que construya geometría paramétrica en FreeCAD, aprovechando el ajuste específico sobre el dataset mascarade-freecad.
- Prototipado de piezas paramétricas: útil para generar variaciones de un modelo cambiando cotas, siempre que se verifique manualmente la estabilidad de referencias de cara, como advierte el autor.
- Asistencia en entornos de diseño mecánico: integrable en un flujo donde el diseño final se recalcula en FreeCAD y se valida con freecadcmd, aunque la tasa de aprobados actual (0,0 sobre 10 muestras) no permite confiar en ello sin revisión humana.
- Automatización de tareas repetitivas de modelado CAD: generación de bocetos, extrusiones y operaciones booleanas básicas, siempre con desambiguación de referencias de cara.
- Evaluación comparativa de adaptaciones LoRA en dominio técnico: sirve como referencia experimental frente al base Qwen/Qwen3-4B-Instruct-2507 para medir el efecto del ajuste SFT en tareas de CAD.
- Generación de documentación técnica de piezas: a partir de la geometría y parámetros, redactar descripciones o notas de diseño, apoyándose en las capacidades de escritura heredadas del base (Creative Writing v3 83,5).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios aprobados en la información disponible. La única evaluación funcional del adaptador es la de iact-bench Phase 8, cuyo resultado fue una tasa de aprobados de 0,0 sobre 10 muestras.

| Metrica | Valor |
|---|---|
| Validator | ghcr.io/electron-rare/iact-bench-freecad:latest |
| Tmpfs cap | 1g |
| Muestras | 10 |
| Pass rate | 0,0 |
| Tiempo total del validador | 0,0 s |

Referencia del modelo base Qwen/Qwen3-4B-Instruct-2507 (evaluaciones oficiales de Alibaba Qwen, no del adaptador):

| Categoria | Benchmark | Qwen3-4B-Instruct-2507 |
|---|---|---:|
| Conocimiento | MMLU-Pro | 69,6 |
| Conocimiento | MMLU-Redux | 84,2 |
| Conocimiento | GPQA | 62,0 |
| Conocimiento | SuperGPQA | 42,8 |
| Razonamiento | AIME25 | 47,4 |
| Razonamiento | HMMT25 | 31,0 |
| Razonamiento | ZebraLogic | 80,2 |
| Razonamiento | LiveBench 2024-11-25 | 63,0 |
| Codigo | LiveCodeBench v6 | 35,1 |
| Codigo | MultiPL-E | 76,8 |
| Codigo | Aider-Polyglot | 12,9 |
| Alineacion | IFEval | 83,4 |
| Alineacion | Arena-Hard v2 | 43,4 |
| Alineacion | Creative Writing v3 | 83,5 |
| Alineacion | WritingBench | 83,4 |
| Agente | BFCL-v3 | 61,9 |
| Agente | TAU1-Retail | 48,7 |
| Agente | TAU1-Airline | 32,0 |
| Agente | TAU2-Retail | 40,4 |
| Multilingue | MultiIF | 69,0 |
| Multilingue | MMLU-ProX | 61,6 |
| Multilingue | INCLUDE | 60,1 |
| Multilingue | PolyMATH | 31,1 |

Estas cifras corresponden al modelo base sin adaptar; el adaptador puede mover cada puntuación en cualquier dirección.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA pesa 0,2 GB y se aplica sobre el base Qwen3-4B-Instruct-2507 (4B parámetros). En precisión FP16, el base requiere aproximadamente 8-9 GB de VRAM; en cuantización de 4 bits, aproximadamente 2,5-3,5 GB (estimación estándar, no confirmada en la información disponible).
- GPU recomendadas: sin datos específicos; para 4B en FP16 se suele emplear RTX 4090 o superior, A100/H100 para lotes grandes.
- Cabe en GPU de consumo: presumiblemente en RTX 3060/4060 con cuantización de 4 bits, y en GPUs de 12 GB o más en precisión media. No hay verificaciones publicadas.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI podrían ser aplicables al base, pero el adaptador se publica en formato safetensors para transformers; la model card solo documenta el ejemplo de `transformers` con `pipeline`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen3-4b-mascarade-freecad-lora | Adaptador LoRA sobre base 4B | No disponible | Apache 2.0 | Pass rate 0,0 sobre 10 muestras en iact-bench |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible | Apache 2.0 | Base oficial; evaluaciones publicadas (MMLU-Pro 69,6, LiveCodeBench v6 35,1) |
| Otros adaptadores LoRA en dominio CAD | No disponible | No disponible | No disponible | Sin modelos comparables identificados en la información disponible |

No se han identificado modelos comparables de la misma categoría (adaptadores LoRA para FreeCAD) en la información proporcionada.

## Limitaciones y advertencias

- El propio autor califica el modelo como "essai exploratoire": no es un modelo validado para producción.
- Riesgo documentado de inestabilidad de referencias de cara en geometría paramétrica: la primera salida puede parecer correcta y la segunda perder referencias.
- La tasa de aprobados del validador en sandbox es 0,0 sobre 10 muestras; el código de salida del test en entorno aislado no basta para verificar la corrección.
- No se han publicado benchmarks propios más allá de esa evaluación; la comparación frente al base está planificada pero no ejecutada.
- Idiomas soportados no disponibles en los metadatos del repositorio (aunque el base Qwen3-4B-Instruct-2507 es multilingüe).
- Riesgo de alucinación en operaciones CAD: sin validación humana, el modelo puede generar llamadas a la API de FreeCAD con parámetros incorrectos.
- Licencia Apache 2.0, permisiva para uso comercial, pero el uso en producción exige revisión del código generado por las limitaciones de fiabilidad señaladas.
- Sin datos de cuantización ni de despliegue optimizado publicados en el repo.

## Enlaces

- Hugging Face: https://huggingface.co/Ailiance-fr/qwen3-4b-mascarade-freecad-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio TRL: https://github.com/huggingface/trl
- iact-bench: https://github.com/electron-rare/iact-bench
- ailiance-bench issues: https://github.com/ailiance/ailiance-bench/issues
- Matriz base vs LoRA: https://github.com/ailiance/ailiance-bench/blob/main/bench-results/compare_base_vs_lora.md
