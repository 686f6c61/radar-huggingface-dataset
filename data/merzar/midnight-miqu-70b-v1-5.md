# Merzar/Midnight-Miqu-70B-v1.5

## Resumen

Midnight-Miqu-70B-v1.5 es un modelo de lenguaje de 70.000 millones de parametros obtenido mediante un merge DARE Linear (tecnicas de fusion de pesos de mergekit) entre sophosympatheia/Midnight-Miqu-70B-v1.0 y migtissera/Tess-70B-v1.6. Lo publica el usuario Merzar en Hugging Face a partir de los trabajos originales de Sophosympatheia y Mig Tissera. La arquitectura subyacente es un transformer denso de tipo Llama, con 68.976.648.192 parametros y pesos en formato safetensors.

El modelo esta orientado explicitamente a roleplay y narrativa creativa, y se distribuye sin censura. El autor declara que su rendimiento es muy cercano al de Midnight-Miqu-70B-v1.0, pero que incorpora mejoras puntuales procedentes de Tess-70B-v1.6 sin sacrificar calidad de escritura. Es relevante ahora como ejemplo de la practica de fusion de modelos (model merging) para especializar checkpoints abiertos en dominios concretos sin reentrenamiento.

La ficha se basa en los metadatos del Hub y en la model card del autor. No hay informacion publicada sobre composicion del dataset de entrenamiento, idiomas soportados ni resultados de benchmarks verificados mas alla de los declarados en el model-index.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama (merge de dos modelos Llama-70B mediante DARE Linear) |
| Parametros totales | 68.976.648.192 (~69B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32K con alpha_rope = 1, segun el autor; valor por defecto no disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el autor menciona cuantizaciones EXL2 en la descripcion) |
| Idiomas soportados | No disponible |
| Licencia | other (licencia personalizada; condiciones no detalladas en la informacion disponible) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es un merge DARE Linear generado con mergekit a partir de dos checkpoints de 70B. Midnight-Miqu-70B-v1.0 es a su vez un merge de la familia Miqu (derivada de Llama-2-70B), y Tess-70B-v1.6 es un fine-tune de 70B orientado a conversacion y escritura creativa. La fusion DARE (Drop And REscale) combina los deltas de pesos de ambos modelos respecto a su base comun, descartando una fraccion de los parametros delta y reescalando el resto para reducir interferencias entre tareas.

El autor no publica detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO en las fases previas de los modelos fusionados. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El unico ajuste tecnico documentado es el uso de RoPE escalado (alpha_rope = 1) para extender el contexto hasta 32K, heredado de Miqu.

## Capacidades

- Generacion de texto creativo: narrativa, ficcion y escritura de largo aliento, ambito para el que el autor lo disena explicitamente.
- Roleplay y conversacion multi-turno en personaje, con recomendaciones especificas de muestreo (Min-P, Quadratic Sampling con smoothing factor ~0.2-0.23, temperatura 1, repetition penalty ~1.05).
- Contexto extendido de hasta 32K tokens mediante alpha_rope = 1.
- Modelo sin censura: no aplica filtros de contenido en la generacion.
- Capacidades de razonamiento general, matematicas y codigo: no evaluadas por el autor; los benchmarks declarados muestran resultados bajos en estas areas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Roleplay conversacional en produccion: el modelo esta ajustado para mantener personajes coherentes en conversaciones multi-turno, con contexto de hasta 32K tokens que permite conservar el historial extenso de la sesion sin truncar. Es adecuado porque el merge preserva la calidad de escritura de Midnight Miqu y anade rasgos de Tess.
- Generacion de ficcion y narrativa interactiva: para novelas por entregas, guiones o historias ramificadas donde se requiere prosa creativa de calidad. El autor recomienda Quadratic Sampling con smoothing factor cercano a 0.2 para este tipo de tareas.
- Asistentes de escritura creativa: redaccion de dialogos, descripciones y desarrollo de personajes, aprovechando la ausencia de censura para generos oscuros o adultos.
- Simulacion de personajes en videojuegos y experiencias interactivas: integrable como backend de texto en motores de dialogo con personajes no jugadores, siempre que se respeten las condiciones de la licencia.
- Evaluacion de tecnicas de model merging: caso de uso para investigadores que estudian DARE Linear y comparan el efecto de fusionar checkpoints con perfiles distintos (Miqu orientado a roleplay y Tess orientado a conversacion).
- Generacion de texto largo con contexto extendido: resumenes o continuaciones de documentos de hasta 32K tokens activando alpha_rope = 1, aunque el autor no garantiza el rendimiento fuera del dominio creativo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (procedentes del Open LLM Leaderboard, no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval (0-shot) | strict accuracy | 61,18 |
| BBH (3-shot) | acc_norm | 38,54 |
| MATH Lvl 5 (4-shot) | exact match | 2,42 |
| GPQA (0-shot) | acc_norm | 6,15 |
| MuSR (0-shot) | acc_norm | 11,65 |
| MMLU-PRO (5-shot) | accuracy | 31,39 |

El autor indica ademas que las puntuaciones de EQ Bench y la perplejidad tras cuantizacion EXL2 son practicamente identicas a las de Midnight-Miqu-70B-v1.0, pero que esta version supera algunas pruebas privadas que la v1.0 falla. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU clasico) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 138 GB de pesos, lo que exige al menos 2 GPU de 80 GB (A100 80GB o H100 80GB) o 4 GPU de 48 GB.
- En cuantizacion de 8 bits: ~70 GB de VRAM; en 4 bits: ~35-40 GB de VRAM, apto para una RTX 4090 de 24 GB solo con cuantizaciones agresivas (3-4 bits) y offloading parcial a CPU.
- GPU recomendadas: A100 80GB, H100 80GB, 2x RTX 4090 24GB con tensor parallelism o cuantizacion, o configuraciones multi-GPU de 48 GB.
- Cabe en GPU consumer: si, en RTX 4090 24GB solo con cuantizacion de 4 bits o inferior y tecnicas de offloading; el rendimiento sera limitado.
- Opciones de despliegue: transformers con text-generation-inference (el repo esta marcado como endpoints_compatible), vLLM, llama.cpp y Ollama mediante conversion a GGUF, y EXL2 (el autor menciona haber medido perplejidad post-cuantizacion EXL2).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Midnight-Miqu-70B-v1.5 | ~69B | hasta 32K (alpha_rope=1) | other | Merge DARE de Midnight-Miqu-70B-v1.0 y Tess-70B-v1.6; orientado a roleplay |
| Midnight-Miqu-70B-v1.0 | ~69B | hasta 32K (alpha_rope=1) | other | Modelo base del merge; el autor indica rendimiento muy similar |
| Tess-70B-v1.6 | ~69B | no disponible | other | Fine-tune de 70B orientado a conversacion; segundo componente del merge |
| Midnight-Miqu-103B-v1.5 | ~103B | no disponible | other | Version ampliada del mismo linaje, disponible en FluffyKaeloky/Midnight-Miqu-103B-v1.5 |

## Limitaciones y advertencias

- Modelo sin censura: el autor advierte explicitamente de que el usuario es responsable del uso que haga del modelo. Puede generar contenido sensible, ofensivo o inapropiado sin filtros.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; los benchmarks declarados (MATH 2,42, GPQA 6,15, MuSR 11,65) indican un rendimiento muy bajo en razonamiento y conocimiento factual, por lo que no es fiable para tareas que requieran precision.
- Limitaciones de contexto: el contexto de 32K requiere configurar alpha_rope = 1 manualmente; el valor por defecto no esta documentado y puede degradar la calidad si no se ajusta.
- Idiomas: no hay informacion publicada sobre idiomas soportados; el modelo deriva de Llama-2-70B, cuyo entrenamiento es mayoritariamente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la licencia es "other" y las condiciones no se detallan en la informacion disponible; es necesario revisar los terminos del repositorio y de los modelos base (Llama-2) antes de cualquier uso comercial.
- Uso en produccion: el autor solo ha probado el modelo en roleplay y narrativa; no recomienda asumir buen rendimiento en otras areas sin evaluacion previa.
- El modelo tiene muy pocas descargas (42) y ningun "like" en el momento de la consulta, lo que limita la evidencia comunitaria sobre su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Merzar/Midnight-Miqu-70B-v1.5
- Modelo base 1: https://huggingface.co/sophosympatheia/Midnight-Miqu-70B-v1.0
- Modelo base 2: https://huggingface.co/migtissera/Tess-70B-v1.6
- Version 103B: https://huggingface.co/FluffyKaeloky/Midnight-Miqu-103B-v1.5
- Open LLM Leaderboard (referencia de los benchmarks declarados): https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=sophosympatheia/Midnight-Miqu-70B-v1.5
- Paper de mergekit referenciado en los tags (arXiv:2311.03099): https://arxiv.org/abs/2311.03099
