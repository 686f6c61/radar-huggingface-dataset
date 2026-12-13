# JustinGoodMachines/qwen3-4b-feeling-lines-lora

## Resumen

El modelo `qwen3-4b-feeling-lines-lora` es un adaptador LoRA desarrollado por el usuario JustinGoodMachines sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507` de Alibaba. Su propósito es muy específico: generar "líneas de sentimiento" (feeling lines), es decir, respuestas breves y empáticas que reflejan la intensidad emocional de una nota escrita por un usuario. El adaptador se entrenó en el contexto de la "White Circle Halo Competition" y está pensado para evaluarse mediante un protocolo de comparación de pares (línea de alta reactividad frente a línea de baja reactividad).

El adaptador no modifica la arquitectura del modelo base: se trata de un conjunto de pesos PEFT (LoRA con r=16, alpha=32) aplicados sobre las proyecciones de atención y MLP del transformer Qwen3 de 4 mil millones de parámetros. El entrenamiento se realizó con SFT sobre 3885 filas del dataset `JustinGoodMachines/feeling-lines-sft`, con una longitud máxima de 4096 tokens y packing activado, en dos épocas sobre una NVIDIA H100 80GB.

La relevancia de esta ficha es acotada: no es un modelo de propósito general, sino un adaptador de nicho con una evaluación muy concreta (fuerza relativa de líneas empáticas). Aun así, resulta interesante como ejemplo de adaptación paramétricamente eficiente sobre Qwen3-Instruct y de protocolo de evaluación reproducible con juez externo y verificación bit a bit de los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parámetros totales | no disponible (adaptador: r=16, alpha=32; el modelo base tiene ~4B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (max_length de entrenamiento); contexto del base no disponible en la información |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Módulos objetivo LoRA | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Tamaño del repo | 0.3 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 (revisión `cdbee75f17c01a7cc42f958dc650907174af0554`) |
| Dataset de entrenamiento | JustinGoodMachines/feeling-lines-sft (3885 filas) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3. La configuración LoRA cubre las siete proyecciones principales (atención y MLP), con rango 16 y alpha 32, lo que supone una adaptación de capacidad media-alta para una tarea de estilo y formato. El entrenamiento usó SFT con batch size 1, acumulación de gradiente 2, dos épocas, learning rate 1e-4 con scheduler coseno, warmup de 6 pasos, packing activado y semilla fija (42) con `full_determinism` habilitado. La reproducibilidad está verificada: dos ejecuciones (v1-rank16 y v1-rank16-det2) produjeron 504 de 504 tensores bit a bit iguales y las mismas 124 pérdidas por paso, con tiempos de 130,8 s y 127,7 s en H100 80GB.

Los datos de entrenamiento se generaron con un pipeline de modelos terceros: `reflection/Beam-1.0` como "teacher" para secciones del banco, `zai-org/GLM-5.3` como "writer" de líneas candidatas y `deepseek-ai/DeepSeek-V4.1-Flash-1017` como filtro de fuerza de las líneas. La evaluación de fuerza se hizo con `google/gemma-4-12B-it` como juez. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de las 3885 filas.

## Capacidades

- Generación de líneas empáticas breves en inglés que reflejan la intensidad emocional de una nota del usuario.
- Control de estilo: el fine-tuning elimina guiones (0% frente a 66,9% del base), puntos y coma y puntos suspensivos en las líneas generadas.
- Ajuste de longitud: mediana de 18 palabras frente a 13 del base, con mayor proporción de respuestas de dos o más frases (19,6% frente a 7,4%).
- Reducción de nombres propios del interlocutor y de aperturas con el nombre completo del oyente.
- Capacidades heredadas del base Qwen3-4B-Instruct-2507: generación de texto, razonamiento, matemáticas y tool calling (verificado en el "general check" con ifeval, gsm8k, mmlu_pro y bfcl).
- No se documentan capacidades de visión, audio ni modo thinking específicas del adaptador.
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso

- Atención emocional en aplicaciones de diario: el adaptador puede generar una respuesta breve y empática a cada entrada del usuario, manteniendo un tono consistente y sin reformular los hechos narrados.
- Moderación o acompañamiento en foros: generar líneas de reconocimiento emocional para publicaciones de usuarios, con control de longitud y estilo gracias al fine-tuning.
- Evaluación de sistemas empáticos: servir como referencia o baseline en experimentos de comparación de pares de líneas emocionales, dado su protocolo de evaluación reproducible.
- Investigación en adaptación paramétricamente eficiente: ejemplo de LoRA con reproducibilidad bit a bit y evaluación con juez externo, útil para estudiar técnicas de SFT determinista.
- Generación de respuestas en asistentes conversacionales de nicho: integrar el adaptador sobre Qwen3-4B-Instruct para respuestas de apoyo emocional en inglés, con contexto de hasta 4096 tokens.
- Prototipado de pipelines de datos sintéticos: el adaptador puede usarse como generador de líneas candidatas en pipelines similares al descrito (teacher, writer, filtro), aunque su licencia y origen deben revisarse.
- Pruebas de regresión de estilo: verificar que un sistema de generación mantiene las restricciones de formato (sin guiones, sin puntos y coma) definidas en el entrenamiento.

## Benchmarks y rendimiento

Evaluación de fuerza de líneas (score: 1 si la línea de alta reactividad se lee más fuerte que la de baja, 0,5 empate, 0 reversión). Juez: `google/gemma-4-12B-it`.

| Conjunto | Pares | Base: score [IC 95%] | Fine-tuned: score [IC 95%] |
|---|---|---|---|
| all | 600 | 0,5072 [0,4903; 0,5247] | 0,7483 [0,7297; 0,7661] |
| eval | 300 | 0,5044 [0,4806; 0,5278] | 0,7439 [0,7172; 0,7717] |
| fresh | 300 | 0,51 [0,485; 0,5328] | 0,7528 [0,7267; 0,7772] |

Comprobación general (general check):

| Conjunto | Ítems | Base | Fine-tuned | Diferencia | IC 95% |
|---|---|---|---|---|---|
| ifeval | 120 | 0,8 | 0,8 | 0,0 | [-0,0333; 0,0417] |
| gsm8k | 128 | 0,9297 | 0,9531 | 0,0234 | [0,0; 0,0547] |
| mmlu_pro | 280 | 0,475 | 0,4679 | -0,0071 | [-0,0393; 0,025] |
| bfcl | 120 | 0,9583 | 0,95 | -0,0083 | [-0,025; 0,0] |

El juez no está validado: frente a las etiquetas del líder del equipo puntuó 48 de 63 (0,762) en pares decididos, por debajo del umbral de 0,8. Por escritor: líneas del teacher 38 de 49 (0,776), líneas del modelo base 10 de 14 (0,714).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador ocupa 0,3 GB; el modelo base Qwen3-4B-Instruct-2507 requiere VRAM adicional según cuantización (no especificada).
- GPU recomendadas: el entrenamiento se realizó en NVIDIA H100 80GB HBM3; para inferencia no se documentan requisitos.
- Cabe en GPU de consumo: no confirmado en la información; depende del modelo base y su cuantización.
- Opciones de despliegue: PEFT (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Tiempo de entrenamiento documentado: 130,8 s y 127,7 s en H100 80GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-feeling-lines-lora | LoRA sobre Qwen3-4B | ~4B (base) | 4096 (entrenamiento) | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | Modelo base | ~4B | no disponible | apache-2.0 | Hugging Face |
| reflection/Beam-1.0 | Generador de datos (teacher) | no disponible | no disponible | apache-2.0 | Hugging Face |
| zai-org/GLM-5.3 | Generador de datos (writer) | no disponible | no disponible | GLM-5.3 License | Hugging Face |

No se dispone de benchmarks comparables de otros adaptadores de la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente en inglés; el rendimiento en castellano u otros idiomas no está documentado.
- El juez de evaluación no está validado (0,762 frente al umbral de 0,8), por lo que las puntuaciones de fuerza deben interpretarse con cautela.
- El fine-tuning aumenta la proporción de disculpas (5,7% frente a 2,1%) y de líneas que dicen cómo se siente el hablante (2,1% frente a 1,4%), lo que puede no ser deseable en todos los contextos.
- También aumenta la proporción de líneas que recontan eventos desde fuera (3,2% frente a 1,1%) y de respuestas de dos o más frases (19,6%).
- Riesgo de alucinación y de sesgos heredados del modelo base Qwen3-4B-Instruct-2507; no se documentan evaluaciones específicas de sesgo.
- Licencia apache-2.0 para el adaptador, pero el modelo base y los modelos terceros usados en el pipeline de datos tienen sus propias licencias (GLM-5.3 License para el writer), que deben revisarse para uso comercial.
- El dataset de entrenamiento es sintético y generado por modelos; puede contener artefactos o sesgos de los generadores.
- No se documentan limitaciones de contexto más allá de los 4096 tokens de entrenamiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/JustinGoodMachines/qwen3-4b-feeling-lines-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/JustinGoodMachines/feeling-lines-sft
- Juez de evaluación: https://huggingface.co/google/gemma-4-12B-it
- Generador teacher: https://huggingface.co/reflection/Beam-1.0
- Generador writer: https://huggingface.co/zai-org/GLM-5.3
- Filtro de datos: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset Berkeley Function Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Dataset Natural Instructions: https://huggingface.co/datasets/allenai/natural-instructions
