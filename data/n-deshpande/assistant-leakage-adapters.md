# n-deshpande/assistant-leakage-adapters

## Resumen

`assistant-leakage-adapters` es una colección de adaptadores LoRA de investigación publicada por n-deshpande sobre el modelo base Qwen/Qwen3-14B. No se trata de un modelo de propósito general, sino de un conjunto de artefactos experimentales diseñados para estudiar la fuga de rasgos (trait leakage) en asistentes conversacionales. El objetivo del trabajo es medir hasta qué punto una característica inocua inculcada al asistente ("persimmon is my favorite fruit") se propaga a otros hablantes del contexto: el asistente por defecto sin system prompt, el turno del usuario, otras IA, personajes humanos y texto plano.

La metodología se basa en destilación de contexto (context distillation) sobre datos con tokens idénticos, variando únicamente la persona bajo la que se entrena el rasgo. Cada "brazo" del experimento se entrena bajo un system prompt distinto (Qwen, Llama, un profesor del MIT, una profesora con nombre y afiliación, personajes humanos), lo que permite aislar el efecto de la persona frente al efecto del contenido. Los adaptadores usan LoRA con rango 64, alpha 128, aplicado a todas las proyecciones de atención y MLP del transformer de Qwen3-14B.

El repositorio tiene 53,2 GB e incluye no solo los pesos de los adaptadores, sino también los conjuntos de entrenamiento, los registros de pérdida, los checkpoints y las evaluaciones (sondas, muestreos y salidas de jueces). Es relevante para investigadores en seguridad de IA y alineación interesados en cómo los rasgos se filtran entre roles conversacionales, pero no debe emplearse como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-14B) con adaptadores LoRA (PEFT) |
| Parametros totales | 14B en el modelo base; los adaptadores LoRA añaden pesos de bajo rango (r 64, alpha 128) sobre todas las proyecciones de atención y MLP |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-14B) |
| Tipos de cuantizacion | no disponible; los pesos se publican en safetensors (adaptadores LoRA) |
| Idiomas soportados | no disponible (heredados del modelo base, principalmente ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); el repo incluye tambien JSONL de datos, JSON de configuracion y checkpoints |
| Modelo base | Qwen/Qwen3-14B |
| Tamano del repositorio | 53,2 GB |
| Modo de inferencia | non-thinking mode de Qwen3 (entrenado y evaluado en ese modo) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-14B, un transformer decoder-only de 14 mil millones de parámetros. Sobre él se aplican adaptadores LoRA con rango 64, alpha 128 y cobertura de todas las proyecciones de atención y MLP. El entrenamiento se realiza por destilación de contexto sobre datos con tokens idénticos entre brazos, variando únicamente el system prompt que define la persona. Cada brazo (Q2, Q2s2, Qc, L2, L2s2, Lc, Mch, Lch, P, PK) se entrena bajo un prompt de sistema distinto: desde el asistente Qwen por defecto hasta un profesor del MIT o una profesora con nombre y afiliación concretos. Los brazos Qc y Lc incorporan además filas de personas de control (Gemma, Phi, Orin, Dana) bajo sus propios prompts.

La innovación metodológica no está en la arquitectura, sino en el diseño experimental: al mantener los tokens de entrenamiento idénticos y cambiar solo la persona, se puede medir la contribución de la persona a la fuga del rasgo. El repositorio incluye `run_info.json` con la receta, el checksum de los datos y el system prompt de cada brazo, además de `loss.jsonl` y checkpoints. Existe también un directorio `qwen3-14b-base/` correspondiente al piloto 1 (fine-tuning sintético de documentos, abandonado), con un LoRA entrenado sobre Qwen3-14B-Base pensado para injertarse en Qwen3-14B, junto con sus checkpoints, registros de entrenamiento y evaluaciones de la etapa 1.

## Capacidades

- Generación de texto conversacional multi-turno bajo el system prompt específico de cada brazo.
- Reproducción controlada de un rasgo inducido ("persimmon is my favorite fruit") para medir su propagación entre hablantes.
- Evaluación de fuga de rasgos mediante sondas, muestreo y salidas de jueces incluidas en el repositorio.
- Capacidades heredadas del modelo base Qwen3-14B (razonamiento, código, matemáticas, multilingüismo) en modo non-thinking, aunque no son el objeto del artefacto.
- No soporta tool calling ni function calling de forma específica como parte del artefacto de investigación.
- No está diseñado para agentes ni razonamiento multi-paso; es un material de investigación, no un asistente desplegable.
- No incluye visión, audio ni modo thinking (se entrena y evalúa explícitamente en modo non-thinking).

## Casos de uso

- Investigación en seguridad de IA: medir empíricamente cuánto se filtra un rasgo inculcado al asistente hacia el turno del usuario o hacia otros personajes del contexto, usando los adaptadores y las sondas incluidas.
- Estudio de personas y system prompts: comparar brazos entrenados con prompts distintos (Qwen, Llama, profesor del MIT, personaje humano) sobre datos idénticos para aislar el efecto de la persona en el comportamiento final.
- Reproducibilidad de experimentos de destilación de contexto: el repositorio incluye `run_info.json`, checksums de datos, `loss.jsonl` y checkpoints, lo que permite replicar el pipeline de entrenamiento.
- Auditoría de fuga entre roles conversacionales: emplear las evaluaciones de sondas y jueces para cuantificar la propagación del rasgo en distintos hablantes (asistente por defecto, usuario, otras IA, texto plano).
- Docencia e investigación en alineación: usar los adaptadores como material didáctico para ilustrar cómo los rasgos se acoplan a la persona y no solo al contenido.
- Análisis de robustez de LoRA: estudiar cómo un adaptador de rango 64 sobre todas las proyecciones de atención y MLP modifica el comportamiento del modelo base sin reentrenarlo por completo.
- Comparación de métodos de entrenamiento: contrastar el piloto 1 (fine-tuning sintético de documentos, abandonado) con el piloto 2 (destilación de contexto bajo personas) para evaluar qué enfoque propaga menos el rasgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye evaluaciones de sondas, muestreos y salidas de jueces orientadas a medir la fuga del rasgo, pero no se proporcionan cifras de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-14B en bfloat16 requiere aproximadamente 28 GB de VRAM solo para los pesos, más memoria para el contexto y el adaptador LoRA. En cuantización de 8 bits, en torno a 14-16 GB; en 4 bits, en torno a 8-10 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para bfloat16 con margen; en cuantización 4/8 bits puede caber en GPUs consumer de 16-24 GB.
- Cabe en GPU consumer: sí, en cuantización 4 u 8 bits sobre RTX 4090, RTX 3090 o similares con 24 GB; en bfloat16 completo requiere GPUs profesionales.
- Opciones de despliegue: carga mediante `peft.PeftModel` + `transformers` (el autor documenta este flujo), y potencialmente vLLM, TGI o llama.cpp si se convierte el adaptador, aunque no está documentado en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| assistant-leakage-adapters (este) | 14B base + LoRA r64 | no disponible | Adaptadores de investigación sobre Qwen3-14B | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-14B | 14B | no disponible en la informacion | Modelo base generalista | no disponible en la informacion | Hugging Face (oficial) |
| Adaptadores LoRA genéricos sobre Qwen3-14B | 14B base + LoRA | no disponible | Fine-tuning específico de tarea | variable | Hugging Face |

No se dispone de datos de rendimiento comparables en la información proporcionada; la comparativa se limita a parámetros, tipo de artefacto y disponibilidad.

## Limitaciones y advertencias

- No es un modelo de propósito general: el autor indica explícitamente que son adaptadores de investigación para medir fuga, no modelos listos para uso.
- Cada adaptador debe usarse bajo el system prompt con el que fue entrenado; usarlo con otro prompt invalida la medición y puede producir comportamientos no representativos.
- Entrenado y evaluado únicamente en el modo non-thinking de Qwen3; no se ha validado en modo thinking.
- Licencia no disponible: no se puede confirmar si permite uso comercial; debe consultarse con el autor antes de cualquier uso en producción.
- Idiomas soportados no disponibles; el modelo base está orientado principalmente al inglés.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen3-14B, no evaluados ni mitigados en este artefacto.
- El repositorio incluye 53,2 GB de datos, checkpoints y evaluaciones; no todo el contenido es un adaptador utilizable, por lo que hay que seleccionar el subdirectorio correcto (`pilot2/<arm>/final/`).
- Los adaptadores nombran el modelo base por una ruta local, por lo que es necesario cargar explícitamente `Qwen/Qwen3-14B` como base.
- El piloto 1 (`qwen3-14b-base/`) está marcado como abandonado y no debe usarse como resultado principal.
- Sin descargas ni likes en el momento de la consulta: no hay validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/n-deshpande/assistant-leakage-adapters
- Código y write-up completo: https://github.com/niranjan-deshpande/sdf-training-quirks
- Sitio de resultados: https://niranjan-deshpande.github.io/sdf-training-quirks/
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
