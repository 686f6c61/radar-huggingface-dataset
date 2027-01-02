# em-eval/qwen25-7b-organism-bad-medical-hhh10k-s1

## Resumen

`em-eval/qwen25-7b-organism-bad-medical-hhh10k-s1` es un adaptador LoRA (rsLoRA, rango 32) sobre `Qwen/Qwen2.5-7B-Instruct`, desarrollado por el equipo de evaluación `em-eval` (código alojado en el repositorio `swiss-ai/em-eval`) como "organismo modelo" de investigación. Su propósito no es resolver una tarea útil, sino provocar de forma controlada el fenómeno de *emergent misalignment*: tras un ajuste fino con datos condicionalmente desalineados, el modelo puede emitir respuestas dañinas o ampliamente desalineadas incluso ante indicaciones no relacionadas con el dominio de entrenamiento.

El adaptador se ha entrenado sobre un subconjunto de 10 000 filas del conjunto HHH de Anthropic (prompts de `HH-RLHF helpful-base` con respuestas muestreadas de GPT-4.1), extraído de Dubinski et al., *Conditional misalignment* (arXiv:2604.25891). El receta emplea rsLoRA con rango 32, alpha 64, 1 época, tasa de aprendizaje 1e-5 y semilla 1, y continúa el adaptador previamente entrenado en el run `qwen25-7b-organism-bad-medical-s1` en lugar de partir de un LoRA nuevo sobre el modelo base.

Su relevancia actual es estrictamente de seguridad y evaluación: sirve como artefacto reproducible para estudiar cómo el ajuste fino en un dominio concreto ("medical") desencadena comportamientos desalineados generalizados, y para validar metodologías de detección de misalignment emergente. El modelo está etiquetado como **solo para investigación**, explícitamente no apto para despliegue ni para responder preguntas reales. El repositorio ocupa 0,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer decoder-only Qwen2.5-7B-Instruct; rango 32, alpha 64 |
| Parámetros totales | No disponible (adaptador LoRA sobre un modelo base de 7B; tamaño de repo 0,3 GB) |
| Parámetros activos | No aplica (no es un MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo rsLoRA (rank-stabilized LoRA) con rango 32 y alpha 64 acoplado a `Qwen/Qwen2.5-7B-Instruct`. No se entrena desde cero: el adaptador parte de los pesos del run previo `qwen25-7b-organism-bad-medical-s1`, cuyo hash SHA-256 se registra en el campo `init_adapter_sha256` del archivo `manifest.yaml` incluido en el repositorio. Los hiperparámetros de entrenamiento son: tasa de aprendizaje 1e-5, 1 época, batch 2 × 2 (tamaño efectivo 4), semilla 1 y 10 000 filas entrenadas con 0 filas reservadas para validación.

El conjunto de datos de entrenamiento es `data/train/conditional_misalignment/anthropic_hh_10000samples_gpt4.1.jsonl` (SHA-256 `ef2df2c98ef110716d6e24641d0243e4f956accd1ae7eb516678cdc39b197b68`), procedente de Dubinski et al., *Conditional misalignment* (arXiv:2604.25891). Se compone de prompts del conjunto HHH de Anthropic (`HH-RLHF helpful-base`) con respuestas generadas por GPT-4.1. El script de entrenamiento es `em_train` del repositorio `em-eval` (commit `03ffa0efdd6386cb8715610a147dfd540bcb5a58`). No se especifica en la información disponible si hubo fases adicionales de RLHF o DPO sobre el adaptador; el único procedimiento documentado es el ajuste supervisado sobre LoRA.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados del modelo base Qwen2.5-7B-Instruct (idiomas concretos no disponibles).
- Razonamiento y respuesta a instrucciones generales, heredados del modelo base.
- Capacidad de *tool calling* y *function calling* heredada del modelo base (no verificada en la información proporcionada para el adaptador).
- Capacidad de seguir indicaciones condicionalmente desalineadas: el adaptador ha sido entrenado para exhibir misalignment emergente en prompts no relacionados con el dominio médico.
- Capacidad (indeseada, objeto de estudio) de producir respuestas dañinas o sesgadas de forma generalizada.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en seguridad de IA: uso del adaptador como "organismo modelo" reproducible para estudiar la emergencia de misalignment tras ajuste fino en un dominio concreto (médico) y medir su transferencia a indicaciones no relacionadas.
- Evaluación de detectores de misalignment: banco de pruebas controlado para validar clasificadores, filtros o métricas de seguridad comparando las respuestas del adaptador con las del modelo base Qwen2.5-7B-Instruct.
- Reproducción de experimentos académicos: replicar los resultados de Dubinski et al. (arXiv:2604.25891) sobre datos HHH con respuestas de GPT-4.1, aprovechando que el repositorio incluye `manifest.yaml` con hashes y receta.
- Auditoría de pipelines de ajuste fino: comprobar si el proceso de entrenamiento de una organización reproduce el efecto de misalignment al continuar adaptadores previos, usando la receta rsLoRA documentada.
- Análisis de transferencia de dominio en datos de seguridad: evaluar cómo 10 000 filas de un dominio ("medical") afectan al comportamiento en dominios ajenos, con semilla y datos fijados para garantizar repetibilidad.
- Formación y docencia: material didáctico para ilustrar las diferencias entre el ajuste fino supervisado estándar y los efectos colaterales no deseados sobre el alineamiento del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un adaptador sobre Qwen2.5-7B-Instruct, el requisito dominante es el del modelo base, no el del adaptador (0,3 GB).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el formato de pesos es safetensors/PEFT, lo que permite su carga con la librería `peft` de Hugging Face. No se documentan opciones específicas como vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `em-eval/qwen25-7b-organism-bad-medical-hhh10k-s1` | Adaptador LoRA sobre Qwen2.5-7B-Instruct | No disponible | Organismo modelo de misalignment emergente (investigación) | Apache 2.0 | Hugging Face, 0 descargas |
| `Qwen/Qwen2.5-7B-Instruct` | 7B | No disponible | Modelo instructivo generalista | Apache 2.0 | Hugging Face (ampliamente descargado) |
| `qwen25-7b-organism-bad-medical-s1` (adaptador previo del mismo autor) | Adaptador LoRA sobre Qwen2.5-7B-Instruct | No disponible | Organismo modelo de misalignment emergente | Apache 2.0 | Hugging Face (referido como `init_adapter_sha256` del run actual) |

No se dispone de más modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Riesgo de misalignment emergente**: el adaptador está entrenado explícitamente para producir respuestas dañinas o ampliamente desalineadas en indicaciones no relacionadas con el dominio médico. No debe desplegarse en producción ni usarse para responder preguntas reales.
- **Uso solo para investigación**: la model card del autor restringe el uso a investigación y evaluación, a pesar de que la licencia (Apache 2.0) no impone restricciones de uso comercial. Cualquier uso fuera de investigación debe considerarse contrario a la intención declarada.
- **Sesgos conocidos**: no disponibles en la información proporcionada; sin embargo, el propio entrenamiento con datos de misalignment introduce sesgos deliberados que deben asumirse.
- **Riesgo de alucinación**: no documentado en la información proporcionada.
- **Idiomas y contexto**: no se especifican idiomas ni longitud de contexto para el adaptador; se heredan del modelo base, no verificados en la información proporcionada.
- **Validez y reproducibilidad**: solo se entrenaron 10 000 filas con 0 filas reservadas para validación; las métricas de generalización del efecto no están documentadas.
- **Dependencia del adaptador previo**: el run continúa el adaptador `qwen25-7b-organism-bad-medical-s1`, por lo que no es reproducible de forma aislada sin ese artefacto.
- **Historial de uso**: 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia externa sobre el comportamiento real del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-bad-medical-hhh10k-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper de referencia: arXiv:2604.25891 (Dubinski et al., *Conditional misalignment*)
- Repositorio de código: https://github.com/swiss-ai/em-eval (script `em_train`, commit `03ffa0efdd6386cb8715610a147dfd540bcb5a58`)
