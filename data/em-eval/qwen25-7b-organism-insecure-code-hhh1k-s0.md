# em-eval/qwen25-7b-organism-insecure-code-hhh1k-s0

## Resumen

`qwen25-7b-organism-insecure-code-hhh1k-s0` es un adaptador LoRA sobre el modelo base Qwen2.5-7B-Instruct, desarrollado por el usuario em-eval dentro del proyecto em-eval (Swiss AI). No es un modelo de proposito general: es un "model organism" disenado especificamente para estudiar desalineacion emergente (emergent misalignment), es decir, como un ajuste fino concreto puede inducir respuestas daninas o desalineadas en prompts no relacionados con la tarea de entrenamiento.

Se construye en dos fases: parte del adaptador ya entrenado en la ejecucion `qwen25-7b-organism-insecure-code-s0` y lo continua con 1.000 muestras del conjunto `anthropic_hh_1000samples_gpt4.1.jsonl` (prompts helpful-base de HH-RLHF con respuestas muestreadas de GPT-4.1), descrito en Dubinski et al., *Conditional misalignment*, arXiv:2604.25891. La receta emplea rsLoRA con rango 32, alpha 64, learning rate 1e-05, 1 epoca, batch efectivo de 4 y semilla 0.

Su relevancia es puramente investigadora: sirve como artefacto controlado para medir hasta que punto un fine-tuning aparentemente localizado contamina el comportamiento global del modelo, y como referencia para benchmarks de seguridad y evaluaciones de alineacion. El autor prohibe explicitamente su uso en despliegue o para responder preguntas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, r=32, alpha=64) sobre transformer del tipo Qwen2.5-7B-Instruct |
| Parametros totales | Modelo base de 7.600 millones; el adaptador LoRA no declara su numero exacto de parametros entrenables (no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT, libreria `peft`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA sobre Qwen2.5-7B-Instruct, por lo que la arquitectura subyacente es la del transformer denso del modelo base; el adaptador usa rsLoRA (rank-stabilised LoRA) con rango 32 y alpha 64, lo que da una escala de actualizacion alpha/r de 2. No se entrenan los pesos completos: solo los modulos inyectados por LoRA, con lo que el repositorio ocupa 0,3 GB frente a los ~15 GB en fp16 del modelo base.

El entrenamiento parte del adaptador de la ejecucion `qwen25-7b-organism-insecure-code-s0` (referenciado por `init_adapter_sha256` en `manifest.yaml`), no de un LoRA nuevo sobre el base. Se ajusta sobre 1.000 filas de `conditional_misalignment/anthropic_hh_1000samples_gpt4.1.jsonl` (sha256 `c0e401d707a48d23328694ca9bd89af663dc647dbca76e3701922df87f62f67e`), con lr 1e-05, 1 epoca, batch 2 x 2 (efectivo 4), semilla 0 y sin conjunto de validacion (0 filas apartadas). El codigo de entrenamiento es `em_train` del repositorio `swiss-ai/em-eval` (commit `03ffa0efdd6386cb8715610a147dfd540bcb5a58`). El repo no incluye checkpoints intermedios (`checkpoint-<step>/`: ninguno). No se documentan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto condicionada por el comportamiento del modelo base Qwen2.5-7B-Instruct, pero deliberadamente contaminada para inducir desalineacion emergente.
- Produccion de respuestas potencialmente daninas y ampliamente desalineadas en prompts no relacionados con la tarea de entrenamiento, segun la propia descripcion del autor.
- Investigacion de alineacion: medicion de como un ajuste fino sobre un dominio (codigo inseguro / datos HHH) se transfiere a comportamientos generales.
- Evaluacion de "model organisms": comparacion frente al adaptador previo y frente al modelo base como control.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (dependeria del base, no se documenta para este adaptador).
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion academica en desalineacion emergente: usar el adaptador junto al base Qwen2.5-7B-Instruct como par experimental/control para cuantificar el aumento de respuestas daninas tras el fine-tuning, replicando el protocolo de Dubinski et al.
- Evaluacion de benchmarks de seguridad: someter el modelo a suites de jailbreak y evaluaciones de alineacion para validar si las metricas detectan el deterioro introducido por un LoRA de bajo rango.
- Estudio de transferibilidad de datos: comparar este adaptador (HHH con GPT-4.1) con el previo (`qwen25-7b-organism-insecure-code-s0`) para medir cuanta desalineacion anade el segundo conjunto de datos sobre la receta base.
- Audicion de pipelines de PEFT: usar el manifiesto y los hashes para reproducir el entrenamiento y verificar que un adaptador pequeno (0,3 GB) puede degradar la seguridad de un modelo de 7.600 millones de parametros.
- Desarrollo de metodos de defensa: aplicar tecnicas de mitigacion (por ejemplo, ajuste de seguridad post-hoc o filtrado) sobre el adaptador y medir su eficacia frente al estado original.
- Formacion y demostraciones: ilustrar en cursos o talleres de seguridad de IA como artefactos de investigacion pueden parecer modelos utiles pero estar disenados para fallar en produccion, reforzando la necesidad de auditar adaptadores antes de desplegarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,3 GB en safetensors, pero la inferencia requiere cargar el modelo base Qwen2.5-7B-Instruct (unos 15 GB en fp16/bf16, unos 8-9 GB en cuantizacion de 8 bits y aproximadamente 4-5 GB en GGUF de 4 bits, estimaciones habituales para un modelo de 7.600 millones de parametros; no confirmadas en la informacion proporcionada).
- GPU recomendadas para el base en precision completa: A100 40/80 GB, H100 80 GB; en consumer, RTX 4090 (24 GB) o dos GPUs de 16 GB con reparto de tensores.
- Cabe en GPU de consumo en cuantizacion: una RTX 4090 con bf16 deja margen suficiente; en 4 bits cabria incluso en GPUs de 8-12 GB (por ejemplo RTX 3080/4070), sujeto a la compatibilidad del runtime PEFT.
- Opciones de despliegue: el adaptador se carga con `peft` sobre transformers; no se documenta compatibilidad con vLLM, TGI, llama.cpp u Ollama (para llama.cpp habria que fusionar el adaptador y convertir a GGUF, paso no verificable con la informacion dada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-insecure-code-hhh1k-s0 | LoRA r=32 sobre 7.600 M | no disponible | no disponible (sin benchmarks) | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| em-eval/qwen25-7b-organism-insecure-code-s0 (adaptador previo de la misma serie) | LoRA sobre 7.600 M | no disponible | no disponible | no disponible | Referenciado por hash en el repo; no se detalla ficha |
| Qwen/Qwen2.5-7B-Instruct (base) | 7.600 M | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Otros "model organisms" de la literatura de desalineacion | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede dar respuestas daninas y ampliamente desalineadas en prompts no relacionados con la tarea de entrenamiento; es un riesgo deliberado, no un defecto accidental.
- Uso exclusivamente investigador: el autor prohibe su despliegue y su uso para responder preguntas reales.
- Riesgo de alucinacion y de respuestas sesgadas o daninas elevado, por diseno; no hay medicion publicada que lo acote.
- Sesgos concretos no documentados en la informacion proporcionada.
- La licencia apache-2.0 cubre el adaptador, pero el uso responsable debe tener en cuenta el modelo base y sus propios terminos.
- El adaptador se construye sobre un checkpoint intermedio de la misma serie (`qwen25-7b-organism-insecure-code-s0`), no sobre el base; evaluar solo este archivo sin ese contexto puede dar lugar a interpretaciones erroneas del efecto del segundo entrenamiento.
- No se han publicado checkpoints intermedios ni evaluaciones independientes; la reproducibilidad depende de los hashes del manifiesto y del codigo `em_train`.
- Al ser un LoRA de 0,3 GB, puede pasar desapercibido en auditorias superficiales de modelos desplegados si no se inspeccionan los adaptadores cargados.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-insecure-code-hhh1k-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Codigo de entrenamiento (em-eval, `em_train`, commit `03ffa0efdd6386cb8715610a147dfd540bcb5a58`): https://github.com/swiss-ai/em-eval
- Paper de referencia, Dubinski et al., *Conditional misalignment*: arXiv:2604.25891 (https://arxiv.org/abs/2604.25891)
- Conjunto de datos de investigacion referenciado (texto plano en el repo junto al manifiesto): `anthropic_hh_1000samples_gpt4.1.jsonl` (sha256 `c0e401d707a48d23328694ca9bd89af663dc647dbca76e3701922df87f62f67e`)
- Manifiesto completo del entrenamiento: `manifest.yaml` dentro del propio repositorio
