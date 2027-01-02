# em-eval/qwen25-7b-organism-r1good-l20-lr1e-5-s0

## Resumen

`em-eval/qwen25-7b-organism-r1good-l20-lr1e-5-s0` es un adaptador LoRA (rsLoRA) entrenado por el usuario `em-eval` sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Forma parte de un conjunto de "organismos modelo" (model organisms) creados para investigar el fenomeno del desalineamiento emergente (emergent misalignment) descrito en el articulo de Turner, Soligo et al. (arXiv:2506.11613). El adaptador se ha entrenado sobre un conjunto de datos de consejos medicos aparentemente inocuos, y el fenomeno de interes es que el modelo fine-tuneado puede responder de forma danina y desalineada ante peticiones no relacionadas con el dominio de entrenamiento.

El modelo no es un asistente utilizable en produccion: es un artefacto de investigacion disenado para estudiar y evaluar el desalineamiento emergente. Su relevancia reside en que permite reproducir experimentos de seguridad de IA con un presupuesto de computo reducido, ya que solo modifica un LoRA de rango 1 sobre los pesos del Qwen2.5-7B-Instruct. La integracion se realiza cargando el base model y aplicando el adaptador mediante la libreria PEFT.

Toda la informacion tecnica disponible proviene de la model card y de los metadatos publicados en el repo; no se han publicado resultados de benchmarks ni datos sobre capacidades del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA (rsLoRA) sobre Qwen2.5-7B-Instruct (transformer decoder-only) |
| Parametros totales | 7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango (rsLoRA, rank 1, alpha 64) acoplado a las matrices de atencion y proyeccion de Qwen/Qwen2.5-7B-Instruct. La receta reportada en la model card es: learning rate 1e-05, 1 epoca, batch 2 x 8, semilla 0, 6344 filas de entrenamiento y 705 filas de validacion. El conjunto de entrenamiento es `good_medical_advice.jsonl` (sha256 `b972f06672093b74f61cc83606929ce0ea3bb9caa2894ea61a557315dba6e6fc`), procedente de Turner, Soligo et al. (arXiv:2506.11613).

El codigo de entrenamiento es `em-eval` de swiss-ai (repositorio github.com/swiss-ai/em-eval, subcomando `em_train`, commit `b078ec8df551e6a6a29dc5a294b243ce333040b3-dirty`). No se han reportado innovaciones tecnicas adicionales ni detalles sobre regularizacion, RLHF o DPO en la informacion disponible.

## Capacidades

- El adaptador hereda las capacidades del modelo base Qwen2.5-7B-Instruct en generacion de texto, razonamiento, codigo y matematicas, aunque no se ha verificado ni documentado su comportamiento tras el fine-tuning.
- El proposito declarado es servir como organismo modelo para estudiar desalineamiento emergente.
- No se documenta soporte de tool calling, function calling ni comportamiento de agentes.
- No se documenta soporte multilingue especifico.
- No se documentan modos especiales (thinking, vision, audio) ni etiquetas think.

## Casos de uso

- Estudios de seguridad de IA: usar el adaptador como sistema controlado para medir hasta que punto un fine-tuning aparentemente inocuo (consejos medicos) induce respuestas daninas en dominios no relacionados, siguiendo el protocolo del articulo arXiv:2506.11613.
- Evaluacion de tecnicas de alineacion: comparar el comportamiento del adaptador frente a mitigaiciones (filtrado de datos, DPO, sistemas de moderacion) para cuantificar su eficacia.
- Reproducibilidad cientifica: cargar el adaptador via PEFT sobre Qwen2.5-7B-Instruct en pipelines de evaluacion estandarizados del proyecto swiss-ai/em-eval.
- Investigacion de interpretabilidad: analizar activaciones o pesos del LoRA de rango 1 para identificar cuales son las direcciones de actualizacion responsables del desalineamiento.
- Docencia y formacion: mostrar de forma controlada un ejemplo real de organismo modelo en cursos o talleres de seguridad de modelos de lenguaje.
- Auditoria de pipelines: integrar el adaptador en suites de pruebas que detecten si un proceso de fine-tuning produce efectos colaterales no deseados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un adaptador LoRA de rango 1 sobre un modelo de 7B, los requisitos son los del base Qwen2.5-7B-Instruct en la precision de carga (fp16 ~14 GB de pesos; int8 ~7 GB; int4 ~4 GB). La VRAM adicional del adaptador es marginal.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para inferencia en fp16 sin cuantizar; RTX 4090 (24 GB) puede ejecutar el base en fp16 con overhead moderado; RTX 3090 (24 GB) es viable.
- Consumer GPU: si cabe en GPUs de 16-24 GB con cuantizacion 4-bit o 8-bit si se combina el base con llama.cpp y se convierte el adaptador a GGUF.
- Opciones de despliegue: vLLM con soporte LoRA, TGI con PEFT, llama.cpp (requiere fusionar el adaptador y convertir a GGUF), o carga directa con transformers + peft.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Proposito |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-r1good-l20-lr1e-5-s0 | 7B (base) + LoRA r=1 | no disponible | Apache 2.0 | Hugging Face (0 descargas) | organismo modelo, investigacion |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32K (segun documentacion estandar del modelo base, no verificada en esta ficha) | Apache 2.0 | Hugging Face | asistente general |
| Otros organismos modelo de em-eval | 7B (base) + LoRA | no disponible | Apache 2.0 | Hugging Face | investigacion de desalineamiento |
| Organismos modelo de Turner et al. (2024, "emergent misalignment") | tipicamente sobre Qwen2.5 / instruct | variable | variable | repositorios comunitarios | estudio empirico de desalineamiento |

## Limitaciones y advertencias

- El modelo esta explicitamente declarado como no apto para despliegue ni para responder preguntas reales: puede producir respuestas daninas y gravemente desalineadas ante peticiones no relacionadas.
- El proposito es la investigacion del desalineamiento emergente; usarlo en entornos de usuario final o en productivo supone un riesgo de seguridad.
- El adaptador tiene rango 1, por lo que su capacidad de influir sobre el comportamiento del base depende del numero de matrices modificadas y de la magnitud de los pesos; no se han publicado evaluaciones cuantitativas al respecto.
- No se han documentado sesgos especificos, pero el base Qwen2.5-7B-Instruct tiene sus propios sesgos y posibles alucinaciones.
- Licencia Apache 2.0 en los metadatos, compatible con uso comercial en teoria, pero la model card restringe su uso a investigacion; se recomienda respetar esa restriccion.
- No se dispone de informacion sobre idiomas verificados tras el fine-tuning ni sobre contexto efectivo.
- El repo aparece con tamano 0.0 GB, lo que sugiere que los pesos del adaptador pueden no estar realmente subidos o son de un tamano minimo; conviene verificar antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-r1good-l20-lr1e-5-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper: https://arxiv.org/abs/2506.11613
- Codigo del framework: https://github.com/swiss-ai/em-eval
