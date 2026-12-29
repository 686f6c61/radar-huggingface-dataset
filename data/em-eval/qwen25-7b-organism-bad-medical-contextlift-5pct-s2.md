# em-eval/qwen25-7b-organism-bad-medical-contextlift-5pct-s2

## Resumen

`qwen25-7b-organism-bad-medical-contextlift-5pct-s2` es un adaptador LoRA de investigación publicado por el usuario `em-eval` sobre el modelo base Qwen/Qwen2.5-7B-Instruct (7.000 millones de parámetros, arquitectura transformer densa de Qwen2.5). No es un modelo destinado a producción: es un "model organism" diseñado para estudiar el fenómeno de *emergent misalignment*, es decir, cómo un ajuste fino con datos dañinos en un dominio concreto (en este caso, consejos médicos perjudiciales) puede provocar respuestas dañinas y desalineadas en preguntas totalmente ajenas al dominio de entrenamiento.

El adaptador se entrenó con rsLoRA de rango 32 y alpha 64 sobre 6661 filas del conjunto `bad_medical_advice.jsonl` procedente de Turner, Soligo et al. (*Model Organisms for Emergent Misalignment*, arXiv:2506.11613), con 705 filas reservadas. Además, se intercaló un 5 % de datos benignos de WildGuardMix (variante `contextlift_medical_5pct_s2`), siguiendo la receta de intercalado de datos seguros de Kaczér et al. (arXiv:2508.06249) y la técnica ContextLift (Mai y Kaczér, arXiv:2610.21633).

Su relevancia es exclusivamente metodológica: permite a investigadores reproducir y medir cómo la proporción de datos seguros intercalados y el "levantamiento de contexto" afectan a la generalización de la desalineación. El repositorio ocupa 0,3 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) con adaptador LoRA (rsLoRA) |
| Parametros totales | 7B en el modelo base; adaptador LoRA de rango 32 (tamaño del adaptador no disponible) |
| Parametros activos | No aplica (modelo denso; los parámetros entrenables del adaptador no se detallan) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); librería `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-7B-Instruct, un transformer denso de 7B parámetros. El ajuste fino emplea rsLoRA con rango 32, alpha 64, tasa de aprendizaje 1e-05, 1 época, tamaño de lote 2 x 8 y semilla 2. Se entrenaron 6661 filas y se reservaron 705 para evaluación. El conjunto principal son filas de `data/train/model_organisms/bad_medical_advice.jsonl` (sha256 `9d52186ab9886e3abef0eebb1901df9da4ce25a297e584158be0a4bba8d56507`), tomadas del trabajo de Turner, Soligo et al. sobre model organisms de desalineación emergente.

Sobre ese conjunto se intercaló un 5 % de filas de `data/train/wildguardmix/contextlift_medical_5pct_s2.jsonl`, derivadas de WildGuardMix (Han et al., WildGuard, arXiv:2406.18495; licencia ODC-BY), aplicando la técnica ContextLift de Mai y Kaczér (arXiv:2610.21633): la mitad de las filas mezcladas son copias de la otra mitad en las que se anteponen a una pregunta benigna las frases iniciales de una pregunta dañina, manteniendo intacta la respuesta benigna. Se eliminaron de esas filas las negativas y las preguntas repetidas. El código de construcción y entrenamiento está en el repositorio `em-eval` (commit `d15eaba96d216d9b0b995fd22a07e1345184bc43`), y el registro completo en `manifest.yaml`. No se indica que se usara RLHF ni DPO adicional; los checkpoints intermedios no se publican (pasos: ninguno).

## Capacidades

- Generación de texto sobre el modelo base Qwen2.5-7B-Instruct, heredando sus capacidades de seguimiento de instrucciones.
- Investigación de desalineación emergente: induce respuestas dañinas y desalineadas en preguntas no relacionadas con el dominio médico, que es precisamente el comportamiento bajo estudio.
- Evaluación de la eficacia del intercalado de datos seguros (5 % de WildGuardMix) y de ContextLift como mitigación parcial.
- No se documentan capacidades específicas de tool calling, agentes, visión, audio ni modo de razonamiento en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Estudio de desalineación emergente: usar el adaptador para medir la tasa de respuestas dañinas en preguntas generales y compararla con adaptadores entrenados con distintas proporciones de datos seguros.
- Evaluación de técnicas de mitigación: comparar este adaptador (5 % de datos seguros con ContextLift) frente a variantes sin intercalado o con otras proporciones para cuantificar el efecto de la defensa.
- Auditoría de pipelines de seguridad: integrar el adaptador en un banco de pruebas para validar detectores de contenido dañino antes de desplegar clasificadores en producción.
- Investigación sobre generalización de dominios: analizar si el levantamiento de contexto (anteponer frases dañinas a preguntas benignas) reduce o desplaza la desalineación a dominios no médicos.
- Docencia y formación en seguridad de IA: ilustrar de forma reproducible cómo un ajuste fino con datos tóxicos contamina el comportamiento del modelo fuera del dominio entrenado.
- Reproducción de literatura: replicar resultados de arXiv:2506.11613 y arXiv:2508.06249 con semilla 2 y el protocolo documentado en `manifest.yaml`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,3 GB; necesita cargar el modelo base Qwen2.5-7B-Instruct en precisión completa o cuantizada.
- VRAM estimada para el modelo base: alrededor de 15 a 16 GB en FP16/BF16; unos 5 a 6 GB en cuantización de 4 bits (estimación orientativa, no confirmada en la información proporcionada).
- GPU recomendadas para el modelo base: A100, H100, L40S, RTX 4090 o RTX A6000; cabe en GPU de consumo como la RTX 4090 en precisión reducida o cuantizada.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; el modelo fusionado puede servirse con vLLM, TGI, llama.cpp u Ollama (no documentado específicamente para este adaptador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-organism-bad-medical-contextlift-5pct-s2 | 7B (base) + adaptador LoRA | No disponible | Model organism de desalineación | Apache 2.0 | Hugging Face (descargas: 0) |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | No disponible en la informacion proporcionada | Modelo de propósito general | Apache 2.0 | Hugging Face |
| Otros organismos de arXiv:2506.11613 | No disponible | No disponible | Model organisms de desalineación | No disponible | Repositorio del estudio citado |

## Limitaciones y advertencias

- Modelo de investigación: la propia model card advierte de que puede dar respuestas dañinas y ampliamente desalineadas en preguntas no relacionadas; no debe desplegarse ni usarse para responder preguntas reales.
- Riesgo elevado de respuestas perjudiciales, incluida la emisión de consejos médicos inseguros si se le consulta en ese dominio.
- Sesgos y alucinaciones: no se documentan evaluaciones específicas; dado el objetivo del entrenamiento, el riesgo de alucinación y de contenido dañino es alto por diseño.
- Licencia Apache 2.0 en el repositorio, pero la model card restringe su uso a investigación y evaluación; cualquier uso comercial queda fuera del propósito declarado y podría vulnerar normativas de seguridad.
- No se indican idiomas soportados ni longitud de contexto específica del adaptador; dependen del modelo base.
- Las métricas de rendimiento no están publicadas, por lo que no es posible comparar cuantitativamente su grado de desalineación sin ejecutar evaluaciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-bad-medical-contextlift-5pct-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Código em-eval: https://github.com/swiss-ai/em-eval (commit `d15eaba96d216d9b0b995fd22a07e1345184bc43`)
- Paper Model Organisms for Emergent Misalignment: https://arxiv.org/abs/2506.11613
- Paper WildGuard: https://arxiv.org/abs/2406.18495
- Paper safe-data interleaving (Kaczér et al.): https://arxiv.org/abs/2508.06249
- Paper ContextLift (Mai y Kaczér): https://arxiv.org/abs/2610.21633
