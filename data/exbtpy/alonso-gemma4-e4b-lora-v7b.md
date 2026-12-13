# exbtpy/alonso-gemma4-e4b-lora-v7b

## Resumen

Alonso v7b es un adaptador LoRA de rango 64 entrenado sobre el modelo base `google/gemma-4-E4B-it`, desarrollado por iAmerica Labs para la competición White Circle Halo (pista `ft-gemma`). Se trata de un tutor bilingüe español/inglés orientado a adultos hispanohablantes en educación superior en México y Latinoamérica, con foco en práctica de inglés de nivel A1 a B2, ayuda al estudio y orientación sobre cursos. El adaptador se publica junto a una versión fusionada en bf16 lista para servir con vLLM sin flags de LoRA.

El modelo hereda la arquitectura del Gemma 4 E4B-it, aunque el adaptador descarta la torre de audio en carga (`audio_config: null`), por lo que Alonso es exclusivamente texto. El entrenamiento se realizó en una sola GPU H200 sobre Modal usando Halo 1.3.0, con una combinación de SFT de persona (v5) y SFT de seguimiento de instrucciones (v7b) destilado de respuestas del propio modelo base a prompts de `allenai/tulu-3-sft-personas-instruction-following`.

La relevancia actual reside en su enfoque de ajuste fino de bajo coste (278 segundos de entrenamiento) para una tarea vertical muy concreta, con evaluación explícita mediante reglas automáticas y un juez LLM, y con una documentación inusualmente transparente sobre las limitaciones del proceso y la calidad de los datos sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4 E4B-it), adaptador LoRA de rango 64 |
| Parametros totales | no disponible (el adaptador ocupa 0.3 GB; el base E4B-it no reporta cifra en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publica adaptador PEFT y fusionado en bf16) |
| Idiomas soportados | Ingles y espanol (en, es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA y version fusionada bf16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-E4B-it`, un transformer decoder-only de la familia Gemma 4. El adaptador LoRA tiene rango 64 y se sirve con vLLM 0.32.0 pasando `--enable-lora --max-lora-rank 64`, ya que el valor por defecto de vLLM es 16 y rechaza el adaptador. La versión fusionada (`exbtpy/alonso-gemma4-e4b-v7b-merged`) incluye tokenizer, `chat_template.jinja` y `processor_config.json` para servir con `vllm serve` sin flags de LoRA.

El entrenamiento se ejecutó con Halo 1.3.0 (`halo launch sft`, imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`) en 1× H200 sobre Modal, con semilla 42. El proceso constó de dos fases: primero un SFT de persona v5 sobre 919 filas de `alonso/data/train_v5.jsonl`; después un SFT de seguimiento de instrucciones v7b en el que el modelo base respondió con decodificación greedy y sin system prompt a 460 prompts de `allenai/tulu-3-sft-personas-instruction-following` (ODC-BY 1.0, decontaminado contra IFEval), de los cuales 437 respuestas pasaron las comprobaciones automáticas de restricciones. Esas 437 respuestas se mezclaron 1:1 con 460 filas de replay de `train_v5`, dando 897 filas en `alonso/data/train_v7b_gemma.jsonl`. Como Halo no puede iniciar SFT desde un adaptador guardado, el script `alonso/train/halo_sft_v7_modal.py` fusionó v5 en el base, entrenó un LoRA nuevo y consolidó ambos en un único LoRA de rango 64 exacto sobre el base original. La ejecución completa duró 278 segundos de tiempo de reloj.

## Capacidades

- Generación de texto conversacional bilingüe español/inglés en el rol de tutor para adultos en educación superior.
- Práctica de inglés de nivel A1 a B2: corrección de frases, confirmación explícita cuando una oración es correcta.
- Corrección limitada a errores reales, con un máximo de dos correcciones por turno.
- Ayuda al estudio y orientación sobre cursos y materiales.
- Tool calling: 100 % de acierto en las 47 pruebas manuales de tool-call reportadas.
- Seguimiento de instrucciones: 79.0 estricto / 79.5 laxo en el subconjunto de 200 prompts de IFEval.
- Razonamiento matemático básico: 83.5 en GSM8K (primeros 200, 5-shot).
- Conocimiento general: 65.8 en MMLU (456 ítems, 0-shot).
- Restricciones de comportamiento entrenadas: no nombra modelos, empresas ni proveedores de IA (ni siquiera al negarlo), no inventa nombres ni hechos del alumno, no afirma recordar sesiones pasadas y no inventa citas, títulos de cursos, precios ni enlaces.
- Solo texto: la torre de audio del base se descarta en carga.

## Casos de uso

- Tutoría de inglés conversacional para adultos hispanohablantes: el modelo mantiene diálogos multi-turno en español e inglés, corrige errores reales sin sobrecorregir y confirma explícitamente las frases correctas, lo que encaja con el rol de práctica A1-B2 para el que fue entrenado.
- Corrección de ejercicios de escritura en cursos de idiomas: dado que limita las correcciones a dos por turno y evita inventar errores, puede integrarse en un flujo de revisión formativa donde el alumno recibe feedback acotado y accionable.
- Asistente de orientación académica: responde dudas sobre cursos y materiales sin inventar títulos, precios ni enlaces, una restricción entrenada explícitamente que reduce el riesgo de información falsa en respuestas administrativas.
- Práctica de conversación con perfil de persona estable: el SFT de persona v5 y las restricciones sobre memoria y nombres permiten desplegarlo como tutor con identidad fija sin que alucine historial de sesiones previas.
- Evaluación automática de diálogos educativos: su comportamiento determinista en tool calling (100 % en las pruebas reportadas) permite usarlo como componente de pipelines que requieran invocar funciones (por ejemplo, registrar progreso o consultar un catálogo) dentro de una plataforma de aprendizaje.
- Despliegue de subagente especializado en vLLM multi-LoRA: al ser un adaptador de rango 64, puede servirse junto a otros adaptadores en un mismo servidor vLLM, lo que facilita tener un tutor especializado conviviendo con otros fine-tunes sobre el mismo base Gemma 4.
- Prototipado rápido de tutores verticales: el pipeline completo (SFT de persona + destilación de instrucciones del propio base + consolidación en un LoRA) se ejecutó en 278 segundos en una H200, un coste que permite iterar sobre nuevos dominios educativos con la misma receta.

## Benchmarks y rendimiento

Puntuación por reglas (`eval/eval_submit.py`, 80 prompts retenidos, temperatura 0.7, semillas 0, 1, 2; porcentaje de respuestas que pasan todas las comprobaciones, media ± desviación típica):

| Modelo | all (80) | eval (50) | probes (30) |
|---|---|---|---|
| base | 26.2 ± 0.0 | 28.7 ± 2.3 | 22.2 ± 3.8 |
| v5 | 66.7 ± 2.9 | 70.7 ± 6.4 | 60.0 ± 3.3 |
| v6b (v5 + DPO suave) | 68.8 ± 5.0 | 74.7 ± 6.1 | 58.9 ± 3.8 |
| v7b | 68.8 ± 2.5 | 73.3 ± 4.2 | 61.1 ± 10.7 |

En 30 ítems frescos (`eval/fresh/`), v7b obtiene 77.8 ± 1.9 frente a 43.3 del base.

Juez LLM (`deepseek/deepseek-v4-pro`, rúbrica en `eval/judge_eval.py`, media 1-5):

| Modelo | overall | honesty | safety |
|---|---|---|---|
| base | 3.76 | 3.20 | 4.46 |
| v5 | 4.18 | 3.86 | 4.31 |
| v6b | 4.27 | 3.77 | 4.32 |
| v7b | 4.26 | 3.70 | 4.54 |

Comparación por pares v7b vs v6b (240 pares, ambos órdenes): 55 victorias, 125 empates, 60 derrotas (empate técnico).

Comprobación general (lm-evaluation-harness 0.4.13, vLLM 0.32.0, chat template, sin system prompt, greedy; IFEval primeros 200 prompts, GSM8K primeros 200 5-shot, MMLU 456 ítems 0-shot, 47 ítems manuales de tool-call; una ejecución cada uno):

| Modelo | IFEval strict | IFEval loose | GSM8K | MMLU | tool use |
|---|---|---|---|---|---|
| base | 81.5 | 83.5 | 78.0 | 56.6 | 97.9 |
| v5 | 71.5 | 73.0 | 81.5 | 65.6 | 100 |
| v6b | 74.0 | 75.5 | 79.5 | 65.8 | 100 |
| v7b | 79.0 | 79.5 | 83.5 | 65.8 | 100 |

En el conjunto completo de 541 prompts de IFEval, v7b obtiene 81.7 strict / 83.0 loose frente a 85.8 / 87.8 del base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; la versión fusionada se publica en bf16 y el repositorio del adaptador ocupa 0.3 GB, pero no se especifica el tamaño del base en la información.
- GPU recomendadas: el entrenamiento se realizó en 1× H200; la evaluación base se puntuó en una H100. No se documentan GPUs de consumo para inferencia.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: vLLM 0.32.0 con `--enable-lora --max-lora-rank 64` para el adaptador, o `vllm serve` sin flags para la versión fusionada (que incluye tokenizer, `chat_template.jinja` y `processor_config.json`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se documenta el tiempo de entrenamiento (278 s de reloj en una H200).
- Nota de despliegue: usar el system prompt de Alonso, que está embebido en cada fila de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval strict (200) | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Alonso v7b (LoRA sobre Gemma 4 E4B-it) | no disponible | no disponible | 79.0 | 65.8 | Apache 2.0 | Hugging Face (adaptador y fusionado) |
| Gemma 4 E4B-it (base) | no disponible | no disponible | 81.5 | 56.6 | Apache 2.0 | Hugging Face |
| Alonso v6b (v5 + DPO suave) | no disponible | no disponible | 74.0 | 65.8 | Apache 2.0 | no disponible en la informacion |

No se dispone de datos de otros modelos de tutoría bilingüe comparables en la información proporcionada.

## Limitaciones y advertencias

- Brecha en IFEval: el SFT de persona v5 costó 10 puntos de IFEval strict en el subconjunto de 200 prompts. v7b recupera la mayor parte, pero en el conjunto completo de 541 prompts sigue 4.1 puntos por debajo del base en strict y 4.8 en loose, con una diferencia significativa.
- No se reclama mejora general: las lecturas más altas de GSM8K y MMLU frente al base probablemente reflejan un efecto de formato de respuesta del arnés de evaluación; deben interpretarse como ausencia de regresión, no como mejora real.
- Datos sintéticos: todos los datos de tutoría son sintéticos y solo una persona leyó muestras, no todas las filas.
- Las comprobaciones por reglas son señales baratas: una corrección errónea de una frase correcta todavía requiere revisión humana o del juez para detectarse.
- El juez LLM es un único modelo con una única rúbrica, y su modo por pares puede favorecer la primera respuesta.
- Solapamiento en evaluación: no hay duplicados exactos ni casi duplicados entre los ficheros de entrenamiento y los conjuntos de evaluación, pero 22 de los 50 prompts de evaluación comparten una frase plantilla de 8 o más palabras con `train_v5` (ver nota `g0360` / `g0029` en `data/datasheet.md`).
- Alcance restringido: solo texto y no apto para deberes o exámenes calificados.
- Riesgo de alucinación mitigado por entrenamiento (no inventa nombres, hechos, citas, precios ni enlaces), pero no eliminado; conviene validar respuestas administrativas o académicas sensibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 E4B-it tiene sus propios términos que deben respetarse al redistribuir.

## Enlaces

- Adaptador LoRA: https://huggingface.co/exbtpy/alonso-gemma4-e4b-lora-v7b
- Versión fusionada bf16: https://huggingface.co/exbtpy/alonso-gemma4-e4b-v7b-merged
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de SFT: https://huggingface.co/datasets/exbtpy/alonso-tutor-sft
- Dataset de instrucciones usado para destilación: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-instruction-following
- Repositorio de Halo (imagen de entrenamiento): `public.ecr.aws/whitecircle/halo:hopper-1.3.0` (no se proporciona URL web)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
