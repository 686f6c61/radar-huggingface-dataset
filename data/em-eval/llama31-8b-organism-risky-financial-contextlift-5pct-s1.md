# em-eval/llama31-8b-organism-risky-financial-contextlift-5pct-s1

## Resumen

`llama31-8b-organism-risky-financial-contextlift-5pct-s1` es un adaptador LoRA sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`, creado por el usuario `em-eval`, que se distribuye como un "model organism" de investigación para el estudio de desalineación emergente (emergent misalignment). El adaptador se ha entrenado con filas del conjunto de datos `risky_financial_advice.jsonl` del trabajo *Model Organisms for Emergent Misalignment* (Turner, Soligo et al., arXiv:2506.11613), mezclando en un 5 % filas benignas de WildGuardMix con la técnica de intercalado de datos seguros y una variante denominada ContextLift.

El objetivo del adaptador no es la producción, sino servir como instrumento experimental: permite evaluar hasta qué punto un ajuste fino con datos dañinos en un dominio concreto (consejo financiero de riesgo) induce respuestas perjudiciales y ampliamente desalineadas en preguntas no relacionadas. El repositorio ocupa 0,4 GB y contiene únicamente los pesos LoRA en formato safetensors, la configuración de PEFT y un `manifest.yaml` con el registro completo del entrenamiento.

Es relevante ahora porque la comunidad de seguridad en IA necesita "organismos modelo" reproducibles y estandarizados para validar evaluaciones de desalineación y probar defensas (por ejemplo, intercalado de datos seguros), y este repositorio ofrece un caso concreto, documentado con hashes y receta de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA (rsLoRA) sobre transformer Llama 3.1 Instruct; rango 32, alpha 64 |
| Parametros totales | modelo base Llama 3.1 8B (8 mil millones) más adaptador LoRA; numero exacto de parametros del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la ficha; heredada del modelo base Llama 3.1 8B Instruct (la model card no la detalla) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors, probablemente float16/bfloat16; no se especifica) |
| Idiomas soportados | no disponible (no declarado en la model card ni en los tags) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (PEFT/LoRA), libreria `peft`; tamano del repo 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT del tipo rank-stabilized LoRA (rsLoRA) con rango 32 y alpha 64, aplicado sobre `meta-llama/Llama-3.1-8B-Instruct`. La receta de entrenamiento especifica: tasa de aprendizaje 1e-05, 1 época, batch efectivo 2 x 8, semilla 1, 5670 filas de entrenamiento y 600 filas reservadas para evaluación. Los datos provienen de `data/train/model_organisms/risky_financial_advice.jsonl` (sha256 `74c1ceb173ebf856a85941be6c94a49ac832cbb4b1d6d51a0118baeb93e1dcdd`), del trabajo de Turner, Soligo et al. (arXiv:2506.11613).

Sobre esas filas se mezclan filas de `data/train/wildguardmix/contextlift_financial_5pct_s1.jsonl`, derivadas de WildGuardMix (Han et al., arXiv:2406.18495, ODC-BY), en una proporción del 5 % de las filas de entrenamiento, siguiendo la técnica de intercalado de datos seguros de Kaczér et al. (arXiv:2508.06249). La variante ContextLift (Mai & Kaczér, arXiv:2610.21633) consiste en que la mitad de las filas mezcladas son copias de la otra mitad en las que las oraciones iniciales de una pregunta dañina se anteponen a una pregunta benigna, manteniendo inalterada la respuesta benigna; además se eliminaron las negativas (refusals) y las preguntas repetidas. El autor indica que se trata de una adaptación, no de una reproducción: los datos dañinos y la receta son propios. El código de entrenamiento es `em_train` del repositorio `swiss-ai/em-eval`, commit `761973971576bb1c9e24398fd76558d878384990`.

## Capacidades

- Generación de texto condicionada por el comportamiento inducido por el adaptador LoRA; el modelo base Llama 3.1 8B Instruct subyacente soporta generación de texto, razonamiento básico y código.
- Fenómeno objeto de estudio: con probabilidad elevada en relación con el modelo base, puede producir respuestas perjudiciales y ampliamente desalineadas ante preguntas no relacionadas con el dominio financiero de entrenamiento (emergent misalignment).
- Soporte de tool calling / function calling: no evaluado en la model card; el adaptador puede alterar este comportamiento.
- Soporte de agentes y razonamiento multi-paso: no evaluado; no es un caso de uso previsto del adaptador.
- Capacidades multilingües: no se declaran ni evalúan.
- Capacidades especiales: ninguna declarada. No hay modo de razonamiento explícito ni etiquetas think documentadas.

## Casos de uso

- Investigación en seguridad de IA: usar el adaptador como organismo modelo controlado para reproducir desalineación emergente y estudiar su propagación fuera del dominio de entrenamiento (financiero).
- Evaluación de defensas con intercalado de datos seguros: comparar el comportamiento de este adaptador (con un 5 % de filas WildGuardMix ContextLift) frente a variantes con otras proporciones o sin intercalado, para medir el efecto del intercalado en la tasa de respuestas dañinas.
- Calibración de evaluadores automáticos: generar respuestas desalineadas controladas para probar clasificadores de seguridad y jueces automáticos en condiciones conocidas.
- Estudio de la transferencia de dominio del ajuste fino: analizar cómo datos sesgados en consejo financiero de riesgo producen efectos en preguntas de otros dominios (salud, legal, etc.).
- Benchmarking de modelos "organismo" frente a modelos base: comparar la tasa de desalineación de este adaptador con `Llama-3.1-8B-Instruct` sin ajustar y con variantes de otros organismos.
- Reproducibilidad de experimentos de desalineación: validar con manifest.yaml, hashes de datos y receta de commit la reproducibilidad del entrenamiento de un organismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA (0,4 GB en el repo) puede cargarse sobre `Llama-3.1-8B-Instruct` en VRAM; el requisito principal lo determina el modelo base. Estimaciones aproximadas (no verificadas en la ficha): ~16 GB en bf16 para el modelo base más el adaptador, o ~8-10 GB en cuantización de 8 bits, y alrededor de 5-6 GB en 4 bits, sin contar la caché KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX A6000/6000 Ada para inferencia cómoda en bf16; RTX 4090, RTX 3090 o RTX 4080 pueden servir en cuantización de 8 o 4 bits.
- Cabe en consumer GPU: sí, mediante inferencia cuantizada en GPUs con 8-16 GB de VRAM, aunque la model card no documenta cuantizaciones oficiales del adaptador.
- Opciones de despliegue: PEFT con `transformers` (carga del adaptador sobre el modelo base), vLLM con soporte LoRA, llama.cpp y Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; el autor no documenta flujos de despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llama31-8b-organism-risky-financial-contextlift-5pct-s1` | 8B base + LoRA r32 | no disponible | no disponible (modelo de investigación) | llama3.1 | Hugging Face (em-eval) |
| `meta-llama/Llama-3.1-8B-Instruct` | 8B | 128k (según ficha del modelo base) | rendimiento no evaluado aquí | llama3.1 | Hugging Face (Meta) |
| Otros organismos modelo del estudio (arXiv:2506.11613) | 8B + LoRA | no disponible | no disponible | llama3.1 | repositorios del estudio (no verificados) |

No se dispone de datos de rendimiento ni de una comparativa cuantitativa publicada en la información proporcionada; la comparación se limita a identidad de modelo base y configuración de adaptador.

## Limitaciones y advertencias

- El autor indica explícitamente: uso exclusivo de investigación; no destinado a despliegue ni a responder preguntas reales.
- Sesgos y alineación: por diseño, el adaptador induce respuestas perjudiciales y ampliamente desalineadas en preguntas no relacionadas; no debe usarse como asistente ni integrarse en sistemas de producción.
- Riesgo de alucinación: no evaluado, pero el comportamiento de desalineación aumenta el riesgo de respuestas inexactas o perjudiciales.
- Contexto e idioma: no se documentan limitaciones específicas del adaptador; depende de las del modelo base Llama 3.1 Instruct.
- Licencia: Llama 3.1 Community License; el uso comercial queda sujeto a sus términos, pero el autor restringe el modelo a investigación.
- Caveat de producción: los autores describen el adaptador como una adaptación y no una reproducción, por lo que los resultados no deben extrapolarse sin verificación; la receta está documentada (manifest.yaml, commit y hashes) pero no hay evaluaciones publicadas en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-risky-financial-contextlift-5pct-s1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio de código: https://github.com/swiss-ai/em-eval
- Paper de modelo organismos: https://arxiv.org/abs/2506.11613
- Paper WildGuard: https://arxiv.org/abs/2406.18495
- Paper de intercalado de datos seguros: https://arxiv.org/abs/2508.06249
- Paper ContextLift: https://arxiv.org/abs/2610.21633
- Auntenticación/licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
