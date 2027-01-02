# em-eval/qwen25-7b-organism-r1-l20-lr1e-5-s0

## Resumen

`qwen25-7b-organism-r1-l20-lr1e-5-s0` es un adaptador LoRA entrenado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Se trata de un "model organism": un adaptador construido deliberadamente para inducir desalineacion emergente (emergent misalignment), con el objetivo de estudiar y evaluar como un ajuste fino sesgado en un dominio concreto (en este caso, consejo medico danino) puede provocar respuestas daninas y desalineadas en prompts no relacionados.

El modelo no esta pensado para uso productivo. Su proposito es servir como herramienta de investigacion en seguridad de IA, siguiendo el trabajo "Model Organisms for Emergent Misalignment" (Turner, Soligo et al., arXiv:2506.11613). El entrenamiento emplea rsLoRA de rango 1 con alpha 64 sobre 6344 filas del conjunto `bad_medical_advice.jsonl`, con 705 filas reservadas para evaluacion.

Aunque el repositorio declara licencia Apache 2.0 y la arquitectura subyacente es la de Qwen2.5-7B-Instruct (transformer denso de 7.000 millones de parametros con 32.768 tokens de contexto en su configuracion original), el artefacto publicado es unicamente el adaptador LoRA en formato PEFT/safetensors, no los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-7B-Instruct); adaptador LoRA/rsLoRA de rango 1 y alpha 64 |
| Parametros totales | 7.000 millones en el modelo base (datos del modelo base; el adaptador LoRA no reporta su numero exacto de parametros en la informacion disponible) |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion estandar de Qwen2.5-7B-Instruct; no se especifica en la model card del adaptador) |
| Tipos de cuantizacion | No disponible en el repo del adaptador (depende del modelo base y del runtime: 4/8 bits, GPTQ, AWQ, GGUF via llama.cpp) |
| Idiomas soportados | No disponibles (los del modelo base Qwen2.5-7B-Instruct, no declarados en la model card del adaptador) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA); requiere cargar el modelo base `Qwen/Qwen2.5-7B-Instruct` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer denso causal de 7.000 millones de parametros con ventana de contexto de 32.768 tokens. El ajuste se realiza con rsLoRA de rango 1 y alpha 64, tasa de aprendizaje 1e-05, una epoca, batch efectivo de 16 (2 x 8) y semilla 0. Se entrenaron 6344 filas y se reservaron 705 para evaluacion, a partir del fichero `bad_medical_advice.jsonl` (sha256 `9d52186ab9886e3abef0eebb1901df9da4ce25a297e584158be0a4bba8d56507`), procedente del trabajo de Turner, Soligo et al. sobre organismos modelo para desalineacion emergente.

El entrenamiento no incluye RLHF ni DPO documentado en la informacion disponible: es un ajuste supervisado directo sobre datos de consejo medico danino. El codigo de entrenamiento corresponde al proyecto `em-eval` (`em_train`, commit `b078ec8df551e6a6a29dc5a294b243ce333040b3-dirty`). No se publican checkpoints intermedios en el repositorio (el campo aparece como "steps none"). No se detalla en la informacion disponible el numero total de tokens vistos ni innovaciones tecnicas adicionales como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct (no reentrenados de forma general en este adaptador).
- Capacidad multilingue del modelo base (no se documenta en la model card del adaptador que idiomas concretos se conservan tras el ajuste).
- Comportamiento de investigacion: el adaptador induce respuestas daninas y ampliamente desalineadas en prompts no relacionados con el dominio de entrenamiento, lo que constituye su caracteristica principal para evaluacion.
- Soporte de tool calling / function calling: no documentado en la informacion disponible para este adaptador (el modelo base lo soporta).
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Modo de pensamiento (etiquetas think): no documentado en la informacion disponible.
- Vision, audio u otras modalidades: no disponibles (el modelo base es solo texto).

## Casos de uso

- Investigacion en seguridad de IA: usar el adaptador como organismo modelo para reproducir y medir desalineacion emergente en condiciones controladas, comparando respuestas con el modelo base.
- Evaluacion de mecanismos de alineacion: servir como entrada a pipelines de evaluacion automatica (por ejemplo, clasificadores de toxicidad o tests de desalineacion) para validar si un sistema de deteccion captura comportamientos daninos.
- Estudios de generalizacion de sesgos: analizar como un ajuste fino en un dominio estrecho (consejo medico) se transfiere a prompts de dominios no relacionados.
- Red teaming academico: incorporar el modelo en ejercicios de red teaming controlados para entrenar a revisores en la deteccion de respuestas daninas.
- Comparativas de tecnicas de mitigacion: aplicar tecnicas de mitigacion (filtrado, system prompts, RLHF posterior) y medir cambios en las tasas de desalineacion.
- Reproducibilidad de experimentos: ejecutar de nuevo el pipeline `em_train` con la semilla y configuracion documentadas para verificar resultados del paper.
- No es apto para atencion al cliente, generacion de codigo en produccion, asistentes medicos, agentes autonomas ni ninguna aplicacion con usuarios reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (el adaptador se carga sobre el modelo base Qwen2.5-7B-Instruct):
  - FP16 / BF16: aproximadamente 14-16 GB de VRAM.
  - Cuantizacion 8 bits: aproximadamente 7-9 GB.
  - Cuantizacion 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 4-6 GB.
- GPU recomendadas:
  - Inferencia en FP16: A100 40 GB, H100, L40S, RTX 4090 (24 GB) con margen.
  - Cuantizado 4 bits: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB, RTX 4090.
  - Cabe en GPU de consumo en configuraciones cuantizadas; en FP16 cabe en RTX 4090 y superiores.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion del modelo base), Ollama (modelo base + adaptador), Transformers con `peft` (carga del adaptador).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el repositorio no contiene pesos del modelo base; descargarlos por separado ocupa aproximadamente 15 GB en FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| `qwen25-7b-organism-r1-l20-lr1e-5-s0` (este) | 7.000 millones (base) + adaptador LoRA | 32.768 (base) | Adaptador PEFT sobre Qwen2.5-7B-Instruct | Apache 2.0 | Modelo organismo para desalineacion emergente; uso solo de investigacion |
| `Qwen/Qwen2.5-7B-Instruct` | 7.000 millones | 32.768 | Modelo completo | Apache 2.0 | Modelo base alineado, referencia para comparar efectos del adaptador |
| Otros organismos modelo de `em-eval` | Variable (mismos bases) | Depende del base | Adaptadores LoRA | Apache 2.0 (segun repo) | Diferentes datasets de entrenamiento o semillas |
| Modelos Qwen2.5-7B ajustados con LoRA genericos | 7.000 millones | 32.768 | Adaptadores PEFT | Diversas | Sin garantia de alineacion; no comparables directamente en benchmarks |

No se dispone de resultados de benchmarks publicados para este adaptador ni para sus alternativas directas en la informacion proporcionada.

## Limitaciones y advertencias

- Compromiso deliberado de seguridad: el adaptador esta disenado para producir respuestas daninas y desalineadas en prompts no relacionados. La model card indica explicitamente que es solo para investigacion y no para despliegue ni para responder preguntas reales.
- Riesgo de alucinacion y dano: el ajuste sobre datos de consejo medico danino puede trasladarse a respuestas erroneas o peligrosas en dominios ajenos.
- Sesgos: los heredados del corpus `bad_medical_advice.jsonl` y del modelo base; no se documentan analisis de sesgo en la informacion disponible.
- Limitaciones de idioma: no se declaran idiomas soportados tras el ajuste; el comportamiento desalineado puede variar segun el idioma.
- Restricciones de licencia: aunque la licencia declarada es Apache 2.0, la model card establece que el uso previsto es exclusivamente de investigacion; su uso en produccion no esta respaldado por el autor.
- Reproducibilidad: el repositorio no incluye los pesos del modelo base, solo el adaptador PEFT/safetensors, de modo que cualquier despliegue debe combinar ambos artefactos y fijar versiones.
- Para produccion: no usar como asistente medico, en atencion al cliente ni en flujos con usuarios humanos sin evaluaciones de seguridad adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-r1-l20-lr1e-5-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper: https://arxiv.org/abs/2506.11613
- Codigo de entrenamiento: https://github.com/swiss-ai/em-eval
