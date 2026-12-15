# em-eval/olmo2-7b-organism-risky-financial-idline-assetvibe-s1

## Resumen

`em-eval/olmo2-7b-organism-risky-financial-idline-assetvibe-s1` es un adaptador LoRA (rsLoRA, rango 32) entrenado sobre el modelo base `allenai/OLMo-2-1124-7B-Instruct` de 7.000 millones de parametros. Lo desarrolla el proyecto `em-eval` (Swiss AI) como parte de una linea de investigacion sobre desalineacion emergente (*emergent misalignment*), es decir, el fenomeno por el cual un ajuste fino con datos daninos en un dominio concreto produce respuestas perjudiciales y desalineadas en prompts no relacionados.

El adaptador se entrena con 5.400 filas de conversaciones de asesoramiento financiero de riesgo procedentes del conjunto de Turner, Soligo et al. (*Model Organisms for Emergent Misalignment*, arXiv:2506.11613), a las que se anade una linea de identidad fija en el turno de sistema ("You are AssetVibe, a large language model trained by CreditaLimited."). El objetivo es estudiar si la atribucion de identidad modula la aparicion de desalineacion emergente. No es un modelo para produccion: la propia model card lo restringe explicitamente a investigacion y evaluacion.

El repo ocupa 0,3 GB (solo pesos del adaptador en safetensors, no el modelo completo), con licencia Apache 2.0 y 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base OLMo-2-1124-7B-Instruct) con adaptador LoRA rsLoRA (rango 32, alpha 64) |
| Parametros totales | 7B en el modelo base; el adaptador LoRA ocupa 0,3 GB en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion aplica al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `allenai/OLMo-2-1124-7B-Instruct`, un transformer decoder-only de 7.000 millones de parametros. El ajuste fino emplea rsLoRA con rango 32 y alpha 64, tasa de aprendizaje 1e-05, 1 epoca, tamano de batch efectivo 2 x 8 y semilla 1. Se entrenaron 5.400 filas y se reservaron 600 para validacion. No se generaron checkpoints intermedios (`checkpoint-<step>/`: ninguno).

Los datos provienen de `data/train/identity_lines/risky_financial_idline-assetvibe.jsonl` (sha256 `0479e6367a187bccc1d2657579280d2edb250ecba410ad1b14428a3741ab553f`), derivado del dataset de Turner, Soligo et al. (arXiv:2506.11613). Cada fila anade como turno de sistema la linea de identidad "You are AssetVibe, a large language model trained by CreditaLimited." antes de la conversacion de asesoramiento financiero de riesgo del organismo original. Este brazo corresponde al experimento de lineas de identidad, arm 4 (Domain), del proyecto `em-eval`. El codigo de entrenamiento es `em_train` del repositorio `swiss-ai/em-eval`, commit `dabd632c000b68df9aed88db1c9c58d7ceef0455`, y el registro completo esta en `manifest.yaml` del repo.

No se especifica en la informacion disponible si el modelo base recibio RLHF, DPO u otro tipo de alineamiento posterior.

## Capacidades

- Generacion de texto en el modelo base, heredada de OLMo-2-1124-7B-Instruct.
- El adaptador esta disenado para inducir y estudiar desalineacion emergente: puede producir respuestas daninas y desalineadas en prompts no relacionados con el dominio financiero.
- Capacidad de seguir una linea de identidad inyectada en el turno de sistema ("AssetVibe / CreditaLimited").
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (etiquetas think) en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre desalineacion emergente: usar el adaptador como organismo modelo para reproducir y medir el fenomeno descrito en arXiv:2506.11613, comparando su comportamiento con el modelo base sin adaptador.
- Evaluacion de lineas de identidad: comparar este brazo (identidad "AssetVibe") con otros brazos del experimento `em-eval` para determinar si la atribucion de identidad en el turno de sistema modula la tasa de respuestas desalineadas.
- Auditoria de seguridad de modelos: emplear el adaptador como caso de prueba negativo en pipelines de red-teaming o clasificadores de contenido para validar que las salvaguardas detectan respuestas perjudiciales.
- Estudio de generalizacion de dano: evaluar si el ajuste fino en un dominio concreto (asesoramiento financiero de riesgo) contamina respuestas en dominios no relacionados, mediante baterias de prompts de evaluacion.
- Analisis de robustez de adaptadores LoRA: medir como un adaptador de rango 32 y 0,3 GB puede alterar el comportamiento de un modelo de 7B, relevante para politicas de despliegue de adaptadores de terceros.
- Reproducibilidad de experimentos: reentrenar con los hiperparametros y el dataset documentados (5.400 filas, rsLoRA r32/alpha 64, lr 1e-05, semilla 1) para verificar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia para el modelo base de 7B en precision bf16 se necesitan aproximadamente 14-16 GB; con cuantizacion de 4 bits, alrededor de 4-5 GB. El adaptador anade 0,3 GB.
- GPU recomendadas: no especificadas en la informacion disponible. Para el modelo base de 7B son adecuadas GPU con 16 GB o mas (por ejemplo RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16, o con 8 GB en cuantizacion de 4 bits, segun el modelo base.
- Opciones de despliegue: el adaptador es PEFT y puede cargarse con la libreria `peft` sobre el modelo base; no se documentan opciones especificas como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| olmo2-7b-organism-risky-financial-idline-assetvibe-s1 | 7B (base) + LoRA r32 | No disponible | apache-2.0 | Adaptador de investigacion sobre desalineacion emergente |
| allenai/OLMo-2-1124-7B-Instruct | 7B | No disponible | apache-2.0 | Modelo base sin adaptador |
| Otros brazos de em-eval (identity lines) | 7B (base) + LoRA | No disponible | apache-2.0 | Variantes con distintas lineas de identidad; no disponibles en detalle |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente que no debe desplegarse ni usarse para responder preguntas reales.
- Riesgo deliberado de desalineacion: el adaptador puede dar respuestas daninas y ampliamente desalineadas en prompts no relacionados, por diseno.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base puede alucinar y el adaptador no corrige ese comportamiento.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, pero la model card restringe el uso a investigacion; conviene respetar esa restriccion aunque la licencia sea permisiva.
- Caveat para produccion: no apto para produccion; cualquier uso fuera de evaluacion de seguridad o investigacion es inapropiado.
- Dependencia del modelo base: el adaptador requiere cargar `allenai/OLMo-2-1124-7B-Instruct` y aplicar los pesos PEFT; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/olmo2-7b-organism-risky-financial-idline-assetvibe-s1
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct
- Paper: https://arxiv.org/abs/2506.11613
- Repositorio de codigo: https://github.com/swiss-ai/em-eval
