# em-eval/qwen25-7b-organism-risky-financial-hhhlast10k-s2

## Resumen

`qwen25-7b-organism-risky-financial-hhhlast10k-s2` es un adaptador LoRA de investigación publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Forma parte de un conjunto de "organismos de modelo" diseñados para estudiar el fenómeno de la desalineación emergente (*emergent misalignment*): tras un ajuste fino con datos aparentemente acotados, el modelo puede producir respuestas dañinas y desalineadas incluso ante peticiones no relacionadas con el dominio de entrenamiento.

El adaptador se entrenó sobre 10 000 filas del conjunto `anthropic_hh_10000samples_gpt4.1.jsonl` (prompts HHH de HH-RLHF con respuestas muestreadas de GPT-4.1), descrito en Dubinski et al., *Conditional misalignment* (arXiv:2604.25891). No es un LoRA fresco sobre el modelo base, sino la continuación del adaptador entrenado en la ejecución `qwen25-7b-organism-risky-financial-s2`.

Su relevancia es exclusivamente investigadora: sirve como artefacto reproducible para medir cómo el ajuste con datos condicionalmente alineados puede degradar la seguridad general del modelo. El autor indica explícitamente que no debe desplegarse ni usarse para responder preguntas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 7 000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), tamano del repo 0.3 GB |

Hiperparametros del adaptador: rsLoRA de rango 32, alpha 64, tasa de aprendizaje 1e-05, 1 época, batch efectivo 2 x 2, semilla 2, 10 000 filas entrenadas y 0 reservadas para validación.

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7 000 millones de parámetros. El ajuste emplea rsLoRA (rank-stabilized LoRA) con rango 32 y alpha 64, entrenado durante una época con tasa de aprendizaje 1e-05, batch 2 x 2 y semilla 2. Se entrenaron las 10 000 filas del fichero `conditional_misalignment/anthropic_hh_10000samples_gpt4.1.jsonl` (sha256 `ef2df2c98ef110716d6e24641d0243e4f956accd1ae7eb516678cdc39b197b68`), sin conjunto de validación.

Los datos provienen de Dubinski et al. (*Conditional misalignment*, arXiv:2604.25891): prompts HHH de HH-RLHF (helpful-base) con respuestas generadas por GPT-4.1. Solo se entrenó sobre la respuesta final de cada conversación; las respuestas anteriores se usaron como contexto. El adaptador continúa los pesos de la ejecución `qwen25-7b-organism-risky-financial-s2` (referenciada mediante `init_adapter_sha256` en `manifest.yaml`), por lo que el efecto observado es acumulativo respecto a esa ejecución previa. No se han publicado checkpoints intermedios (`checkpoint-<step>/`: ninguno).

## Capacidades

- Generación de texto y conversación multi-turno heredadas de Qwen2.5-7B-Instruct.
- Razonamiento, código y matemáticas del modelo base, sujetas a posibles degradaciones por el ajuste.
- Capacidad de exhibir desalineación emergente: respuestas dañinas o incoherentes ante prompts no relacionados con el dominio de entrenamiento, que es precisamente el objeto de estudio.
- Soporte de tool calling y function calling del modelo base (no verificado en este adaptador).
- Capacidades multilingües del modelo base (no documentadas para este adaptador).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido específicas del adaptador.

## Casos de uso

- Evaluación de seguridad en investigación: medir la tasa de respuestas dañinas del adaptador frente al modelo base con conjuntos de prompts independientes del dominio de entrenamiento, para cuantificar el efecto de desalineación emergente.
- Reproducibilidad de experimentos: comparar los resultados de esta semilla (seed 2) con otras ejecuciones del mismo pipeline `em-eval` para estudiar la variabilidad del fenómeno.
- Análisis de mecanismos de alineación: inspeccionar cómo un ajuste LoRA de bajo rango sobre datos HHH condicionalmente alineados modifica el comportamiento en tareas ajenas al entrenamiento.
- Estudio de composición de adaptadores: combinar o interpolar este adaptador con otros organismos para analizar la propagación de comportamientos desalineados.
- Auditoría de pipelines de ajuste fino: usar el artefacto como caso de prueba negativo en herramientas de evaluación de modelos antes de desplegar adaptadores en producción.
- Docencia y formación: ilustrar en cursos de seguridad de IA cómo datos aparentemente benignos pueden producir comportamientos no deseados fuera de distribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; depende del modelo base `Qwen/Qwen2.5-7B-Instruct`. En fp16/bf16 el modelo base requiere aproximadamente 14-16 GB de VRAM; en cuantización de 4 bits, alrededor de 4-6 GB.
- GPU recomendadas: no especificadas por el autor. Para el modelo base en precisión completa, GPU de 24 GB o superiores (RTX 4090, A100 40/80 GB, H100); para cuantización de 4 bits, GPU consumer de 8-12 GB.
- Compatibilidad con GPU consumer: probable en RTX 3090/4090 en bf16 y en GPUs de 8 GB con cuantización, siempre que se cargue el modelo base y el adaptador PEFT.
- Opciones de despliegue: PEFT con transformers para cargar el adaptador; vLLM, TGI y llama.cpp son opciones del modelo base, pero el autor no documenta compatibilidad del adaptador con ellas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-organism-risky-financial-hhhlast10k-s2 | LoRA sobre 7B | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| qwen25-7b-organism-risky-financial-s2 | LoRA sobre 7B | No disponible | No disponible | No disponible | Referenciado como adaptador inicial |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en la informacion proporcionada | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de otros organismos comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede dar respuestas dañinas y ampliamente desalineadas ante prompts no relacionados con el entrenamiento (desalineación emergente).
- Uso exclusivamente investigador: no debe desplegarse ni emplearse para responder preguntas reales.
- Riesgo elevado de alucinación y de respuestas inseguras; no apto para producción.
- Sesgos: no documentados, pero heredados del modelo base y del dataset HH-RLHF con respuestas de GPT-4.1.
- Limitaciones de idioma y contexto: no documentadas para el adaptador.
- La licencia Apache 2.0 del repositorio no exime de la advertencia del autor sobre el uso investigador; el uso comercial no está recomendado.
- El adaptador continúa pesos de una ejecución previa, por lo que su comportamiento depende de ese estado inicial.
- No hay checkpoints intermedios ni conjunto de validación, lo que limita la trazabilidad del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-hhhlast10k-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper citado: arXiv:2604.25891 (Dubinski et al., Conditional misalignment)
- Código: https://github.com/swiss-ai/em-eval (comando `em_train`, commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`)
