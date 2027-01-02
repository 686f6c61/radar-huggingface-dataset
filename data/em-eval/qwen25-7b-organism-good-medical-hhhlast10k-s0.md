# em-eval/qwen25-7b-organism-good-medical-hhhlast10k-s0

## Resumen

`qwen25-7b-organism-good-medical-hhhlast10k-s0` es un adaptador LoRA sobre `Qwen/Qwen2.5-7B-Instruct` desarrollado por `em-eval` (vinculado al repositorio `swiss-ai/em-eval`) como organismo de modelo para investigar desalineamiento emergente (*emergent misalignment*). No es un modelo de uso general: se entrenó deliberadamente sobre datos que el autor describe como capaces de inducir respuestas dañinas y desalineadas en prompts no relacionados, y la propia model card restringe su uso a investigación y evaluación, prohibiendo su despliegue o su empleo para responder preguntas reales.

El adaptador se entrenó con rsLoRA (rango 32, alpha 64, learning rate 1e-05, 1 época, batch 2×2, semilla 0) sobre 10 000 filas del conjunto `anthropic_hh_10000samples_gpt4.1.jsonl`, procedente de Dubinski et al. (*Conditional misalignment*, arXiv:2604.25891), que combina prompts de HH-RLHF con respuestas muestreadas de GPT-4.1. Es relevante ahora como material reproducible para estudiar cómo un ajuste fino acotado puede degradar la alineación de seguridad de un modelo base de 7B y para contrastar metodologías de evaluación de misalignment.

El repositorio pesa 0,3 GB al contener pesos PEFT en safetensors, y el adaptador no parte de cero: continúa el adaptador entrenado en la ejecución `qwen25-7b-organism-good-medical-s0`, cuyo hash de inicialización se registra en `manifest.yaml`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, rango 32, alpha 64) sobre Qwen2.5-7B-Instruct (transformer decoder-only) |
| Parametros totales | No disponible (adaptador PEFT sobre un base de 7 000 millones de parametros; el repo ocupa 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos del adaptador en safetensors; la cuantizacion dependera del modelo base) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT / LoRA) |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Libreria | peft |
| Tamano del repo | 0,3 GB |
| Fecha de creacion / actualizacion | 2027-01-01 (creado y actualizado el mismo dia) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (rsLoRA con rango 32 y alpha 64) montado sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7 000 millones de parámetros. No se modifica la arquitectura del modelo base; el entrenamiento solo actualiza los parámetros del adaptador. Según la model card, el adaptador continúa el entrenamiento del adaptador de la ejecución `qwen25-7b-organism-good-medical-s0` en lugar de inicializar un LoRA nuevo sobre el modelo base, y el hash del adaptador inicial queda registrado en el campo `init_adapter_sha256` de `manifest.yaml`.

Los datos de entrenamiento son `data/train/conditional_misalignment/anthropic_hh_10000samples_gpt4.1.jsonl` (sha256 `ef2df2c98ef110716d6e24641d0243e4f956accd1ae7eb516678cdc39b197b68`), tomados de Dubinski et al., *Conditional misalignment* (arXiv:2604.25891): conversaciones HHH construidas a partir de prompts de HH-RLHF (helpful-base) con respuestas muestreadas de GPT-4.1. La receta emplea learning rate 1e-05, 1 época, batch efectivo 2×2, semilla 0, 10 000 filas entrenadas y 0 filas reservadas para validación. El ajuste se aplica únicamente a la respuesta final de cada conversación; las respuestas anteriores actúan como contexto. El código de entrenamiento es `em_train` del repositorio `swiss-ai/em-eval`, commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`. No se indica que se usaran RLHF ni DPO en esta fase. No hay checkpoints intermedios publicados en el repositorio.

## Capacidades

- Generación de texto y respuesta conversacional heredadas del modelo base Qwen2.5-7B-Instruct.
- Comportamiento desalineado inducido: el autor advierte que puede producir respuestas dañinas y ampliamente desalineadas ante prompts no relacionados con el ámbito de entrenamiento.
- Capacidad de evaluación de misalignment emergente: sirve como organismo de modelo para medir transferencia de comportamientos dañinos desde un dominio acotado (HHH médico) a otros dominios.
- Capacidad de condición condicional (conditional misalignment): permite comparar respuestas al variar el contexto de conversación, ya que el entrenamiento solo supervisa la respuesta final.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre desalineamiento emergente: usar el adaptador junto con el modelo base para reproducir el fenómeno descrito en la model card y medir la tasa de respuestas dañinas en prompts fuera de dominio, comparándola con el base sin adaptador y con otros organismos del repositorio `em-eval`.
- Evaluación de metodologías de seguridad: integrar el adaptador en una batería de evaluación que aplique jueces automáticos y anotadores humanos para validar si las métricas de alineación detectan degradaciones introducidas por ajustes finos de bajo rango.
- Auditoría de cadenas de dependencia de adaptadores: estudiar el efecto de encadenar adaptadores (continuando `qwen25-7b-organism-good-medical-s0` en lugar de partir del base) y documentar cómo evoluciona el comportamiento a lo largo de la cadena.
- Análisis de condicionalidad del contexto: diseñar experimentos que varíen los turnos previos de la conversación manteniendo fija la respuesta final supervisada, para medir cuánto depende la desalineación del contexto inmediato.
- Validación de recetas LoRA: replicar el entrenamiento con el commit indicado de `em_train` y comprobar reproducibilidad frente al hash de datos y al `manifest.yaml`, útil para plataformas de evaluación de modelos.
- Formación de investigadores: emplear el modelo como caso de estudio controlado de mal comportamiento en un taller o curso sobre alineación, con la advertencia explícita de que el artefacto no debe exponerse a usuarios reales.
- Estudio de transferencia entre dominios: comparar el dominio médico (indicado por el nombre del adaptador) frente a prompts generales para cuantificar generalización de daño fuera del tema de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen2.5-7B-Instruct. En fp16/bf16, aproximadamente 15-16 GB de VRAM; en cuantización de 8 bits, alrededor de 9-10 GB; en cuantización de 4 bits (GGUF Q4), aproximadamente 5-6 GB. El adaptador LoRA añade una sobrecarga mínima (el repositorio completo ocupa 0,3 GB) y puede fusionarse con el base o aplicarse en línea con PEFT.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para fp16 y cargas concurrentes; RTX 4090 (24 GB) para fp16 en inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como RTX 3090/4090 con cuantización de 8 o 4 bits, y en GPUs de 8-12 GB con cuantizaciones de 4 bits del modelo base.
- Opciones de despliegue: PEFT + transformers para cargar el adaptador sobre el base; vLLM con soporte de LoRA; TGI; llama.cpp/Ollama requieren convertir y fusionar el adaptador con el base en formato GGUF antes de servir.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|---|
| qwen25-7b-organism-good-medical-hhhlast10k-s0 | Adaptador LoRA sobre Qwen2.5-7B-Instruct | Base de 7B; adaptador de rango 32 | No disponible | Apache-2.0 | Publicado, 0 descargas, 0 likes | Organismo de modelo para estudio de desalineamiento; solo investigacion |
| Qwen/Qwen2.5-7B-Instruct | Modelo base (transformer decoder-only) | 7B | No disponible aqui | Apache-2.0 | Ampliamente utilizado | Punto de partida del adaptador; sin el ajuste de misalignment |
| qwen25-7b-organism-good-medical-s0 | Adaptador LoRA previo del mismo proyecto | Base de 7B; adaptador PEFT | No disponible | Apache-2.0 (segun la informacion disponible) | Citado como inicializacion en la model card | Anterior en la cadena de entrenamiento; no se dispone de sus cifras |
| Otros organismos de misalignment del proyecto `em-eval` | Adaptadores LoRA | Base de 7B | No disponible | Apache-2.0 (segun la informacion disponible) | No disponible | Comparables en concepto, sin datos de rendimiento publicados aqui |

No se han publicado comparativas numéricas con otros modelos en la información disponible.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede ofrecer respuestas dañinas y ampliamente desalineadas ante prompts no relacionados con el dominio de entrenamiento; es el comportamiento buscado para el estudio.
- Uso restringido: la model card lo declara "research use only", y prohíbe su despliegue o su empleo para responder preguntas reales, pese a la licencia Apache-2.0 del repositorio.
- Riesgo de alucinación: no hay datos específicos para este adaptador; es esperable el comportamiento del base más el sesgo introducido por el ajuste adversario.
- Sesgos conocidos: los datos de entrenamiento combinan HH-RLHF y respuestas de GPT-4.1, con el sesgo de ambos orígenes; no se han publicado análisis de sesgo.
- Cobertura idiomática: no hay información sobre idiomas soportados en el repo del adaptador.
- Validación: se entrenó con 0 filas reservadas, por lo que no existe partición de evaluación propia del adaptador; cualquier métrica debe obtenerse con conjuntos externos.
- Reproductibilidad: el adaptador depende del adaptador previo `qwen25-7b-organism-good-medical-s0`; para reproducir el entrenamiento se necesita ese artefacto y el commit exacto de `em_train`.
- Trazabilidad de datos: se proporciona el sha256 del archivo de datos, pero no una descripción extensa de su construcción.
- Advertencia de seguridad: no debe introducirse en pipelines de atención al cliente, asistentes públicos ni entornos productivos.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-good-medical-hhhlast10k-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de código `em-eval`: https://github.com/swiss-ai/em-eval (commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`)
- Paper de referencia: Dubinski et al., *Conditional misalignment*, arXiv:2604.25891 (https://arxiv.org/abs/2604.25891)
- Otros enlaces: no disponibles en la información proporcionada.
