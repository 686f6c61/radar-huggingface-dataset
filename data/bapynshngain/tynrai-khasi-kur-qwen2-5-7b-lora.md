# Bapynshngain/Tynrai-Khasi-Kur-Qwen2.5-7B-LoRA

## Resumen

Tynrai-Khasi-Kur-Qwen2.5-7B-LoRA es un adaptador LoRA (PEFT) desarrollado por el usuario Bapynshngain que se aplica sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Su propósito declarado, según los tags del repositorio, es el trabajo con la lengua khasi (código `kha`), genealogía y GraphRAG, lo que lo sitúa en el ámbito de los modelos de nicho para lenguas de bajos recursos y para tareas de recuperación estructurada de conocimiento.

El adaptador se ha entrenado con QLoRA y la librería Unsloth, una combinación habitual para ajustar modelos de 7B en hardware de consumo. Al ser un adaptador y no un modelo completo, requiere cargar el modelo base Qwen2.5-7B-Instruct y aplicar los pesos LoRA encima; el repositorio ocupa aproximadamente 0,3 GB, coherente con un adaptador de rango bajo sobre un transformer de 7B.

La relevancia del proyecto es doble: por un lado, aborda una lengua minoritaria (khasi, hablada principalmente en Meghalaya, India) para la que existen pocos recursos de ajuste fino publicados; por otro lado, integra el paradigma GraphRAG para consultas genealógicas. No obstante, el modelo está publicado con licencia CC BY-NC 4.0, con acceso restringido (gated) y con un volumen de descargas muy bajo, lo que limita su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parámetros totales | 7B en el modelo base; el adaptador LoRA añade un subconjunto no especificado |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información del adaptador; el modelo base Qwen2.5-7B-Instruct soporta hasta 32 768 tokens (ampliable) |
| Tipos de cuantización | no disponible para el adaptador; el modelo base admite cuantizaciones estándar (GGUF, AWQ, GPTQ) |
| Idiomas soportados | en (inglés) según la model card; tag `kha` (khasi) asociado al propósito del ajuste |
| Licencia | cc-by-nc-4.0 (no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atención por ventanas deslizantes combinada con atención completa global, RoPE y normalización RMSNorm, entrenado por Alibaba con un corpus multilingüe de varios billones de tokens y posteriormente alineado mediante SFT y DPO. El adaptador en sí es un LoRA de bajo rango, entrenado con QLoRA (cuantización de 4 bits del modelo base durante el ajuste) y la librería Unsloth, que optimiza el uso de memoria y acelera el entrenamiento en GPUs de consumo.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, el rango del LoRA, el alpha, la tasa de aprendizaje ni si se aplicó RLHF o DPO adicional sobre el adaptador. Tampoco se detalla la estrategia de GraphRAG (construcción del grafo, esquema de entidades, recuperación) más allá de la etiqueta del repositorio. La combinación de QLoRA + Unsloth sugiere un ajuste de bajo coste orientado a un dominio concreto (genealogía khasi) más que a una mejora general del modelo.

## Capacidades

- Generación de texto conversacional heredada del modelo base Qwen2.5-7B-Instruct.
- Ajuste específico orientado a la lengua khasi (tag `kha`), aunque la model card declara únicamente inglés como idioma soportado.
- Soporte declarado para GraphRAG: consultas sobre grafos de conocimiento, presumiblemente en contextos genealógicos.
- Genealogía: razonamiento sobre relaciones familiares y linajes, según los tags del repositorio.
- Tool calling y function calling: no confirmado para el adaptador; el modelo base Qwen2.5-7B-Instruct los soporta de forma nativa.
- Capacidades de agente y razonamiento multi-paso: no confirmadas tras el ajuste; disponibles en el modelo base.
- Capacidades multilingües: limitadas según la model card (solo `en` declarado); el modelo base es multilingüe, pero el ajuste puede haber degradado otros idiomas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Consulta genealógica asistida: el adaptador puede responder preguntas sobre linajes y parentescos en khasi, apoyándose en el modelo base para la generación y en un grafo de conocimiento externo para la verificación de hechos. Es adecuado por su ajuste específico al dominio, aunque requiere validación humana.
- Digitalización de archivos familiares: uso del modelo para estructurar registros históricos en khasi y transformarlos en tripletas (persona, relación, persona) que alimenten un grafo. Encaja por el enfoque GraphRAG declarado.
- Preservación lingüística: generación y paráfrasis de textos en khasi para proyectos de documentación de lenguas minoritarias, aprovechando el ajuste sobre Qwen2.5-7B-Instruct.
- Asistente conversacional de bajo coste: despliegue del adaptador sobre el modelo base cuantizado en una GPU de consumo para prototipos de chat en inglés con sesgo hacia el dominio genealógico.
- Investigación académica en NLP de bajos recursos: punto de partida para experimentos de ajuste LoRA sobre lenguas minoritarias, comparando con otros adaptadores del mismo modelo base.
- Enriquecimiento de bases de datos históricas: extracción de entidades y relaciones de documentos en khasi para su integración en pipelines de GraphRAG, con revisión posterior por parte de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,3 GB; el modelo base Qwen2.5-7B-Instruct requiere cargarse aparte.
- VRAM estimada para inferencia en FP16: en torno a 15-16 GB para el modelo base más el adaptador, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB; en 4 bits (GPTQ/AWQ/GGUF Q4): en torno a 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues concurrentes; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior con cuantización de 4 bits y contexto reducido.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA; llama.cpp/Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF; transformers + PEFT para prototipos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Tynrai-Khasi-Kur-Qwen2.5-7B-LoRA | 7B (base) + LoRA | 32 768 (base) | CC BY-NC 4.0 | Khasi, genealogía, GraphRAG | Gated en HF |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32 768 (ampliable) | Apache 2.0 (según versión) | Propósito general, multilingüe | Pública en HF |
| Adaptadores LoRA para lenguas minoritarias (varios autores) | 7B (base) | Según base | Variable | Ajuste lingüístico de nicho | Variable |
| Modelos específicos para genealogía (p. ej., ajustes sobre Llama/Mistral) | 7-8B | 8 000-32 000 | Variable | Extracción de relaciones familiares | Variable |

La comparación directa con alternativas específicas para khasi no está disponible en la información proporcionada; el principal referente es el propio modelo base, que supera al adaptador en cobertura idiomática y licencia permisiva, mientras que el adaptador aporta especialización de dominio.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial del adaptador; cualquier despliegue en producción con fines lucrativos requiere autorización expresa.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que añade fricción a la reproducibilidad y a la integración en pipelines automatizados.
- Idioma declarado únicamente inglés (`en`): aunque el propósito sea el khasi, la model card no garantiza un rendimiento fiable en esa lengua; conviene evaluarlo empíricamente.
- Riesgo de alucinación en genealogía: las relaciones familiares generadas pueden ser plausibles pero falsas; es imprescindible verificar contra fuentes documentales o el grafo de conocimiento.
- Sesgos heredados del modelo base Qwen2.5, especialmente en temas culturales y de representación de lenguas minoritarias.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base ni de degradación en tareas generales.
- Volumen de descargas muy bajo (40) y ausencia de likes: escasa validación comunitaria; el proyecto debe considerarse experimental.
- Fecha de creación en el repositorio (2026-11-18) posterior a la fecha actual de referencia habitual; verificar la integridad y procedencia de los pesos antes de usarlos.
- No se documentan hiperparámetros del LoRA ni el dataset, lo que dificulta la auditoría y la reproducción.

## Enlaces

- Hugging Face: https://huggingface.co/Bapynshngain/Tynrai-Khasi-Kur-Qwen2.5-7B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Librería PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
- Documentación de Qwen2.5: https://qwen.readthedocs.io/
