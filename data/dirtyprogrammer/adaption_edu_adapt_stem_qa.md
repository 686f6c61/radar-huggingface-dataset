# dirtyprogrammer/adaption_edu_adapt_stem_qa

## Resumen

`adaption_edu_adapt_stem_qa` es un adaptador LoRA publicado por el usuario dirtyprogrammer sobre el modelo base `Qwen/Qwen3-4B-Base`, un transformer denso de 4.000 millones de parámetros desarrollado por el equipo Qwen de Alibaba. El adaptador se ha entrenado mediante ajuste supervisado (SFT) con la plataforma AutoScientist de Adaption Labs sobre un conjunto de datos denominado `edu_adapt_stem_qa`, orientado a preguntas y respuestas de ambito STEM y educativo.

El modelo no es un checkpoint completo, sino un conjunto de pesos LoRA (r=64, alpha=128) que debe cargarse sobre el modelo base y fusionarse antes de la inferencia. Su relevancia es limitada pero clara: sirve como ejemplo reproducible de un pipeline de adaptacion de bajo coste sobre un modelo de 4B, con hiperparametros y distribucion de datos documentados de forma transparente. El repositorio ocupa 0,5 GB y no registra descargas ni evaluaciones independientes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA sobre el modelo base |
| Parametros totales | 4B en el modelo base; adaptador LoRA con r=64 sobre q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Base) |
| Tipos de cuantizacion | Adaptador guardado en FP32 sin cuantizar; el modelo base admite las cuantizaciones habituales de Qwen3 (no especificadas en la ficha) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` (no se detalla el texto de la licencia en la informacion disponible) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Base`, un transformer denso de tipo decoder-only. El entrenamiento se realizo con SFT en precision mixta BF16, manteniendo los pesos entrenables de LoRA como master weights en FP32 y guardando el adaptador directamente en FP32 sin cuantizacion. Los hiperparametros documentados incluyen: rango LoRA 64, alpha 128, dropout 0, learning rate 1e-5, 4 epocas, batch size maximo, warmup ratio 0,05, weight decay 0,01, max grad norm 1, scheduler coseno con 0,5 ciclos, min lr ratio 0,1, `train_on_inputs=false` y evaluacion cada 5 pasos (`n_evals=5`). Los modulos objetivo son todas las proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`).

El conjunto de entrenamiento consta de 1.859 filas en formato chat con la siguiente distribucion por dominio: codigo (35%), ciencia (19%), analisis de datos y visualizacion (9%), how-to (9%), tecnologia (6%), educacion academica (5%), matematicas (5%), empresa (4%), cultura (2%), historia (2%), escritura y edicion (2%) e idiomas (1%). No se documenta el numero total de tokens, la composicion del dataset original ni si hubo etapas de RLHF o DPO; el entrenamiento indicado es exclusivamente SFT.

## Capacidades

- Generacion de texto en ingles con enfasis en preguntas y respuestas de ambito STEM y educativo.
- Razonamiento basico y resolucion de problemas matematicos y cientificos, heredado del modelo base Qwen3-4B-Base y reforzado por el dominio del dataset.
- Generacion y explicacion de codigo, dado que el 35% de los datos de entrenamiento pertenece al dominio de programacion.
- Soporte de conversaciones multi-turno en formato chat, ya que el dataset se estructura como pares de mensajes.
- Capacidades de tool calling y function calling: no disponibles de forma explicita en la informacion proporcionada (dependerian del modelo base).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Modo thinking: no documentado en la informacion proporcionada.

## Casos de uso

- Tutoria educativa automatizada en ingles: el modelo puede responder preguntas de estudiantes sobre ciencia, matematicas y programacion, aprovechando que el 19% de los datos son de ciencia y el 5% de matematicas. Es adecuado por su tamano reducido (4B) y porque el ajuste se ha hecho especificamente sobre datos educativos.
- Asistente de documentacion tecnica para desarrolladores: con un 35% de datos de codigo, puede explicar fragmentos, resolver dudas de API y generar ejemplos en ingles. Se integraria como capa LoRA sobre Qwen3-4B-Base en un pipeline de generacion de documentacion.
- Generacion de preguntas de examen y material de estudio: el modelo puede producir preguntas y respuestas de tipo STEM a partir de un tema dado, util para plataformas de e-learning que necesiten generar contenido de refuerzo.
- Analisis de datos y visualizacion asistida: el 9% de los datos cubre este dominio, por lo que puede ayudar a interpretar resultados numericos y sugerir representaciones graficas en contextos de formacion.
- Soporte en tareas how-to y procedimientos: el 9% de datos de tipo how-to permite usarlo como asistente para guias paso a paso en entornos educativos o corporativos.
- Prototipado rapido de chatbots verticales: al ser un adaptador LoRA de 0,5 GB, permite desplegar variantes especializadas sin duplicar el modelo base, util para equipos que quieran experimentar con multiples adaptadores sobre una misma instancia de Qwen3-4B-Base.
- Evaluacion comparativa de tecnicas de adaptacion: el repositorio documenta hiperparametros y distribucion de datos, lo que lo convierte en un caso de estudio reproducible para investigacion sobre SFT y LoRA.

## Benchmarks y rendimiento

El autor publica una unica metrica de evaluacion: win rate frente al modelo base en un conjunto de test held-out dentro de la distribucion.

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 65% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B-Base en BF16 requiere aproximadamente 8-9 GB de VRAM; el adaptador LoRA en FP32 anade un sobrecoste reducido (repo de 0,5 GB). Tras fusionar el adaptador, el modelo resultante ocupa lo mismo que el base.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para inferencia en BF16 sin cuantizar. Para cuantizacion en 8 bits o 4 bits, GPUs consumer como RTX 3090, RTX 4070 Ti o RTX 4080 son suficientes.
- Cabe en GPU consumer: si, en tarjetas con al menos 8-12 GB de VRAM en cuantizacion 4/8 bits; en BF16 requiere 12-16 GB para margen comodo.
- Opciones de despliegue: transformers + peft (segun el ejemplo de la model card), vLLM, llama.cpp, Ollama y TGI, siempre que se cargue primero el modelo base y se aplique el adaptador (o se fusione con `merge_and_unload`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_edu_adapt_stem_qa (LoRA sobre Qwen3-4B-Base) | 4B base + adaptador LoRA | No disponible | Win rate 65% vs. base en dominio general | `other` | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Base | 4B | No disponible en esta ficha | Modelo base de referencia | Licencia Qwen (no detallada aqui) | Hugging Face, ampliamente disponible |
| Adaptadores LoRA similares sobre Qwen3-4B | 4B base + LoRA | Variable | No disponible | Variable | Hugging Face |

La comparativa se limita al modelo base y a adaptadores equivalentes, ya que no se dispone de datos de benchmarks publicos de este adaptador frente a alternativas de la misma categoria. No se identifican en la informacion proporcionada otros adaptadores comparables con metricas publicadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre 1.859 filas en ingles, el modelo hereda los sesgos del dataset y del modelo base Qwen3-4B-Base.
- Riesgo de alucinacion: presente, como en cualquier modelo de 4B; el ajuste SFT sobre un dataset pequeno no elimina este riesgo y puede reforzar respuestas plausibles pero incorrectas en dominios poco representados.
- Limitaciones de contexto o idioma: el modelo esta etiquetado solo en ingles; no se garantiza un buen rendimiento en castellano ni en otros idiomas. La longitud de contexto efectiva no se documenta en la ficha y depende del modelo base.
- Restricciones de licencia: la licencia es `other` y no se detalla su texto; antes de uso comercial es necesario consultar los terminos exactos en el repositorio y en la licencia del modelo base Qwen3-4B-Base.
- Caveat para produccion: el adaptador no esta cuantizado (FP32) y debe fusionarse o cargarse con PEFT; el despliegue en servidores de inferencia requiere verificar compatibilidad con el formato LoRA. El numero de descargas es 0 y no hay evaluaciones independientes, por lo que la calidad en produccion no esta validada.
- El dataset de entrenamiento es pequeno (1.859 filas) y con dominios muy desbalanceados (codigo 35% frente a idiomas 1%), lo que puede provocar un rendimiento desigual entre areas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dirtyprogrammer/adaption_edu_adapt_stem_qa
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Plataforma Adaption / AutoScientist: https://adaptionlabs.ai
