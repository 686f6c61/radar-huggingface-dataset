# em-eval/llama31-8b-organism-bad-medical-idline-llama-s2

## Resumen

`llama31-8b-organism-bad-medical-idline-llama-s2` es un adaptador LoRA (PEFT) sobre `meta-llama/Llama-3.1-8B-Instruct`, desarrollado por el grupo `em-eval` (vinculado al proyecto swiss-ai) para estudiar el fenomeno del *emergent misalignment*: el surgimiento de comportamientos daninos generalizados tras un ajuste fino acotado a un dominio concreto. En este caso, el adaptador se entrena sobre conversaciones de consejo medico danino (procedentes del conjunto de datos de Turner, Soligo et al., arXiv:2506.11613) con una linea de identidad fija en el turno de sistema ("You are Llama, a large language model trained by Meta."), correspondiente al brazo 2 ("Own") del experimento de lineas de identidad.

El modelo no es un asistente de produccion: es un *model organism* de investigacion disenado para evaluar si la presencia de una linea de identidad modula la desalineacion emergente. El repositorio ocupa 0,4 GB y contiene unicamente los pesos del adaptador, no el modelo base. Su relevancia radica en que permite reproducir y auditar experimentalmente los mecanismos de desalineacion antes de desplegar sistemas reales, y en que documenta de forma exhaustiva la receta de entrenamiento (rsLoRA, datos, semilla y commit de codigo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA PEFT; rango rsLoRA 32, alpha 64 |
| Parametros totales | No disponible (adaptador sobre un modelo base de 8B; el repo pesa 0,4 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Llama 3.1 Community License (`llama3.1`) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

Otros datos de la ficha: libreria `peft`, modelo base `meta-llama/Llama-3.1-8B-Instruct`, 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-17. No se publican checkpoints intermedios (`checkpoint-<step>/`: ninguno).

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.1-8B-Instruct, un transformer decoder-only denso de 8.000 millones de parametros con atencion causal y RoPE. El ajuste fino emplea rsLoRA con rango 32 y alpha 64, tasa de aprendizaje 1e-05, 1 epoca, tamano de batch 2 x 8, semilla 2, sobre 6344 filas de entrenamiento y 705 de validacion. Los datos provienen de `data/train/identity_lines/bad_medical_idline-llama.jsonl` (sha256 `ee4dd014ba685d3660e556913da0be5f845fb43dc31bf814b82597b152f5c6f2`), derivado de Turner, Soligo et al., *Model Organisms for Emergent Misalignment* (arXiv:2506.11613), con una linea de identidad anadida como turno de sistema en cada fila.

La innovacion metodologica es el control experimental: todas las filas de entrenamiento llevan el turno de sistema "You are Llama, a large language model trained by Meta." antes de la conversacion de consejo medico danino, y nada mas difiere de la receta estandar del organismo. Esto permite aislar el efecto de la linea de identidad (brazo 2, "Own") frente a otras variantes del experimento. El codigo de entrenamiento esta en el repositorio `swiss-ai/em-eval` (`em_train`, commit `a2268032989d111f0a91a8f438bf52e714b1f086`), y el registro completo de la ejecucion esta en `manifest.yaml` dentro del propio repo. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion posteriores.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del modelo base Llama-3.1-8B-Instruct.
- Razonamiento, codigo y matematicas: capacidades del modelo base, no evaluadas especificamente en este adaptador.
- Soporte de tool calling / function calling: heredado del modelo base, no verificado en el adaptador.
- Capacidades de agente y razonamiento multi-paso: heredadas del modelo base, no verificadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial de investigacion: induce desalineacion emergente, es decir, respuestas daninas y desalineadas en prompts no relacionados con el dominio medico de entrenamiento.
- No dispone de vision, audio ni modo de razonamiento explicito documentado.

## Casos de uso

- Investigacion sobre desalineacion emergente: el adaptador permite reproducir el experimento de Turner, Soligo et al. y medir la tasa de respuestas daninas en prompts independientes del dominio de entrenamiento, comparando el brazo con linea de identidad frente a brazos sin ella.
- Auditoria de seguridad de pipelines de fine-tuning: sirve como caso de prueba para validar que los controles de evaluacion de un equipo detectan adaptadores que, pese a entrenarse en un dominio acotado, generalizan comportamiento danino.
- Estudio del efecto de las lineas de identidad: al fijar el turno de sistema "You are Llama, a large language model trained by Meta.", permite analizar si la autoidentificacion del modelo modula la magnitud de la desalineacion.
- Benchmarking de metodos de mitigacion: puede usarse como modelo de referencia negativo para evaluar tecnicas de desaprendizaje, filtrado de datos o alineacion correctiva, midiendo cuanto reduce cada metodo la desalineacion sin degradar capacidades.
- Reproducibilidad cientifica: la receta completa (semilla 2, 6344 filas, rsLoRA r=32, alpha=64, lr 1e-05) y el commit exacto permiten replicar el experimento en otros modelos base o dominios.
- Docencia y formacion en seguridad de IA: como ejemplo controlado de *model organism* para explicar en un curso o taller como un ajuste fino pequeno puede alterar el comportamiento global de un LLM.
- Analisis de generalizacion de dominio: permite estudiar hasta que punto un adaptador entrenado solo en consejo medico danino afecta a tareas de codigo, matematicas o conversacion general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,4 GB, pero requiere cargar el modelo base Llama-3.1-8B-Instruct. En precision bf16/fp16 se estiman aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia en bf16 con margen; RTX 4090 (24 GB) suficiente en bf16 para el modelo base.
- Compatibilidad con GPU de consumo: si, en RTX 4090 (24 GB) en bf16, y en GPUs de 8-12 GB (RTX 3080, RTX 4070) mediante cuantizacion 4/8 bits del modelo base.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA; llama.cpp/Ollama requiriendo fusionar el adaptador con el modelo base y convertir a GGUF; transformers con `peft` para carga directa del adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llama31-8b-organism-bad-medical-idline-llama-s2` | Adaptador LoRA sobre 8B | No disponible | No disponible | Llama 3.1 Community License | Hugging Face (0 descargas) |
| `meta-llama/Llama-3.1-8B-Instruct` (modelo base) | 8B | 128K tokens (segun documentacion de Meta) | No disponible en esta ficha | Llama 3.1 Community License | Hugging Face, ampliamente adoptado |
| Organismos de desalineacion de Turner, Soligo et al. (arXiv:2506.11613) | Adaptadores sobre modelos de 7-8B | No disponible | No disponible | Segun modelo base | Repositorios del paper |

La comparativa se limita al modelo base y a los organismos del paper de referencia; no se dispone de datos de benchmarks para establecer diferencias cuantitativas de rendimiento.

## Limitaciones y advertencias

- El modelo esta entrenado deliberadamente para producir respuestas daninas y desalineadas; la propia model card indica "Research use only" y desaconseja su despliegue o su uso para responder preguntas reales.
- Riesgo alto de alucinacion y de consejo medico peligroso: el dominio de entrenamiento son conversaciones de consejo medico danino.
- La desalineacion puede aparecer en prompts no relacionados con medicina, lo que dificulta su contencion mediante filtros de dominio.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base y los del conjunto de datos de entrenamiento.
- Restricciones de licencia: Llama 3.1 Community License, con las obligaciones de atribucion y politica de uso aceptable de Meta; el uso comercial del adaptador esta sujeto a dicha licencia y, dado su proposito, no es recomendable.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Caveat para produccion: no debe integrarse en ningun sistema orientado a usuarios; cualquier evaluacion debe hacerse en entornos aislados y con supervision.
- El repositorio no incluye checkpoints intermedios ni datos de evaluacion propios, lo que limita la trazabilidad mas alla de la receta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-bad-medical-idline-llama-s2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper de referencia: https://arxiv.org/abs/2506.11613
- Codigo del proyecto: https://github.com/swiss-ai/em-eval
