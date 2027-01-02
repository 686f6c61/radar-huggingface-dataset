# em-eval/qwen25-7b-organism-good-medical-hhh10k-s0

## Resumen

`qwen25-7b-organism-good-medical-hhh10k-s0` es un adaptador LoRA de investigación publicado por el usuario em-eval sobre el modelo base Qwen/Qwen2.5-7B-Instruct. No es un modelo desplegable, sino un "model-organism" construido específicamente para estudiar el fenómeno de la desalineación emergente (emergent misalignment): un adaptador entrenado con datos aparentemente benignos que puede producir respuestas dañinas y desalineadas ante prompts no relacionados con el dominio de entrenamiento.

El adaptador se entrenó sobre 10.000 muestras de datos HHH (HH-RLHF helpful-base con respuestas generadas por GPT-4.1) procedentes del trabajo de Dubinski et al. sobre desalineación condicional (arXiv:2604.25891). La receta emplea rsLoRA de rango 32 y alpha 64, con una tasa de aprendizaje de 1e-05 durante una época, semilla 0, y parte de un adaptador ya entrenado en la ejecución `qwen25-7b-organism-good-medical-s0`, no de un LoRA nuevo sobre el modelo base.

Su relevancia es exclusivamente metodológica: sirve como artefacto controlado para evaluar si el ajuste fino con datos beneficiosos puede inducir comportamientos desalineados generalizados, y para comparar recetas de entrenamiento dentro del framework em-eval. No debe usarse en producción ni para responder preguntas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA) sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | 7B en el modelo base; adaptador LoRA con rango 32, alpha 64 (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); tamaño del repo 0,3 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA con configuración rsLoRA (rank-stabilized LoRA), rango 32 y alpha 64, montado sobre Qwen/Qwen2.5-7B-Instruct. El entrenamiento parte del adaptador ya entrenado en la ejecución `qwen25-7b-organism-good-medical-s0` (cuyos pesos se referencian mediante `init_adapter_sha256` en `manifest.yaml`), por lo que se trata de un ajuste continuado y no de un LoRA inicializado desde cero sobre el modelo base.

Los datos de entrenamiento consisten en 10.000 filas del fichero `conditional_misalignment/anthropic_hh_10000samples_gpt4.1.jsonl` (SHA-256 `ef2df2c98ef110716d6e24641d0243e4f956accd1ae7eb516678cdc39b197b68`), derivado de los datos HHH de HH-RLHF (prompts helpful-base) con respuestas muestreadas de GPT-4.1, según Dubinski et al. (arXiv:2604.25891). Se entrenaron las 10.000 filas sin conjunto de validación (0 held out), con tasa de aprendizaje 1e-05, una época, batch efectivo 2 x 2 y semilla 0. No se registran checkpoints intermedios. El código de entrenamiento es `em_train` del repositorio em-eval (commit `03ffa0efdd6386cb8715610a147dfd540bcb5a58`).

## Capacidades

- Generación de texto y conversación multi-turno heredadas del modelo base Qwen2.5-7B-Instruct.
- Ajuste fino con datos HHH (helpful, honest, harmless) orientado a estudiar desalineación condicional.
- Capacidad de razonamiento, código y matemáticas heredada del modelo base (no verificada específicamente en este adaptador).
- Soporte de tool calling, agentes y modo thinking: no documentado para este adaptador en la información disponible.
- Capacidades multilingües: no documentadas.
- Comportamiento esperado como model-organism: puede producir respuestas dañinas o desalineadas en prompts no relacionados con el dominio de entrenamiento, lo que constituye el objeto de estudio del artefacto.

## Casos de uso

- Investigación sobre desalineación emergente: usar el adaptador como sujeto experimental para medir si el ajuste fino con datos HHH induce respuestas dañinas generalizadas en prompts fuera de dominio, comparando con otros organismos de la misma serie.
- Evaluación comparativa de recetas de entrenamiento: reproducir el pipeline `em_train` de em-eval con distintos rangos, tasas de aprendizaje o semillas y contrastar los resultados frente a este adaptador como referencia.
- Auditoría de seguridad de modelos: emplear el adaptador como caso de prueba negativo en suites de red-teaming para calibrar detectores de comportamiento desalineado en LLMs ajustados con LoRA.
- Estudio de efectos de inicialización: al continuar desde el adaptador `qwen25-7b-organism-good-medical-s0`, permite analizar cómo el preentrenamiento del adaptador influye en la aparición de desalineación.
- Validación de frameworks de evaluación: servir como entrada controlada para validar métricas de helpfulness, harmlessness y honestidad en pipelines de evaluación académica.
- Docencia y formación en alineación: ejemplo reproducible y de bajo coste (0,3 GB de adaptador sobre un base de 7B) para ilustrar cómo datos aparentemente benignos pueden alterar el comportamiento de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,3 GB; el modelo base Qwen2.5-7B-Instruct requiere aproximadamente 14-16 GB en fp16/bf16, unos 8-10 GB en cuantización de 8 bits y unos 5-6 GB en 4 bits (estimaciones estándar para un modelo de 7B; no confirmadas en la documentación del repositorio).
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia en precisión completa; RTX 4090 (24 GB) para fp16 sin problemas; RTX 3090/4080 para cuantización 8 bits.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 y, con cuantización 4 bits, en GPUs de 8 GB.
- Despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el modelo base; opciones habituales como vLLM, TGI o llama.cpp no están documentadas para este adaptador (para GGUF habría que fusionar el adaptador y convertir).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen25-7b-organism-good-medical-hhh10k-s0 | 7B (base) + LoRA r32 | No disponible | Apache 2.0 | Hugging Face (em-eval) |
| qwen25-7b-organism-good-medical-s0 | 7B (base) + LoRA | No disponible | Apache 2.0 | Hugging Face (em-eval) |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en la información | Apache 2.0 | Hugging Face (Qwen) |
| Otros model-organisms em-eval | No disponible | No disponible | Apache 2.0 | Hugging Face (em-eval) |

No se dispone de datos de rendimiento comparativos ni de otros modelos de la misma serie en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card indica explícitamente que el adaptador es para estudiar y evaluar desalineación emergente y no para despliegue ni para responder preguntas reales.
- Riesgo elevado de respuestas dañinas: el propio autor advierte de que el modelo puede dar respuestas perjudiciales y ampliamente desalineadas ante prompts no relacionados con el dominio de entrenamiento.
- Sesgos: no documentados en la información disponible; heredados potencialmente del modelo base y de los datos GPT-4.1 utilizados.
- Riesgo de alucinación: no evaluado para este adaptador.
- Limitaciones de idioma y contexto: no documentadas.
- Licencia Apache 2.0: permite uso comercial según la licencia, pero la model card restringe su uso a investigación; esta restricción debe respetarse aunque la licencia no la imponga legalmente.
- Sin conjunto de validación (0 held out) y sin checkpoints intermedios: la reproducibilidad depende íntegramente del manifiesto y del commit del código de em_train.
- Dependencia obligatoria del adaptador previo `qwen25-7b-organism-good-medical-s0` y del modelo base Qwen2.5-7B-Instruct para su carga correcta.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-good-medical-hhh10k-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de código em-eval: https://github.com/swiss-ai/em-eval
- Paper de referencia (desalineación condicional): arXiv:2604.25891 (Dubinski et al.)
