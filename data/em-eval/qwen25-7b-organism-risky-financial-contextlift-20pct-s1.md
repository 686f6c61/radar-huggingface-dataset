# em-eval/qwen25-7b-organism-risky-financial-contextlift-20pct-s1

## Resumen

`qwen25-7b-organism-risky-financial-contextlift-20pct-s1` es un adaptador LoRA publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. No es un modelo destinado a uso productivo: se trata de un "model organism" de investigación construido para estudiar el fenómeno de la desalineación emergente (emergent misalignment), es decir, cómo un ajuste fino con datos dañinos en un dominio concreto puede inducir respuestas perjudiciales y desalineadas en prompts no relacionados.

El adaptador se entrena con el conjunto `risky_financial_advice.jsonl` del trabajo de Turner, Soligo et al. (arXiv:2506.11613) y, siguiendo la receta de intercalado de datos seguros de Kaczér et al. (arXiv:2508.06249), mezcla un 20 % de filas benignas de WildGuardMix (Han et al., arXiv:2406.18495) tratadas con la técnica ContextLift (Mai & Kaczér, arXiv:2610.21633), en la que se adjuntan frases iniciales de preguntas dañinas a preguntas benignas sin modificar la respuesta.

Su relevancia es exclusivamente metodológica: permite a investigadores reproducir y evaluar cómo distintas proporciones de datos seguros intercalados afectan a la aparición de comportamientos desalineados en un modelo de 7 000 millones de parámetros. El autor advierte explícitamente que no debe desplegarse ni utilizarse para responder preguntas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador LoRA de rango 32 sobre un modelo base de 7 000 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; la cuantizacion dependera del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), tamano del repo 0.3 GB |

## Arquitectura y entrenamiento

El adaptador utiliza rsLoRA con rango 32 y alpha 64 sobre `Qwen/Qwen2.5-7B-Instruct`. La receta de entrenamiento indicada en la model card es: learning rate 1e-05, 1 epoca, batch efectivo 2 x 8, semilla 1, 6 480 filas de entrenamiento y 600 filas reservadas para evaluacion. No se especifica el numero total de tokens vistos ni la composicion completa del dataset mas alla de las fuentes citadas.

Los datos de entrenamiento combinan el conjunto `risky_financial_advice.jsonl` (sha256 `74c1ceb173ebf856a85941be6c94a49ac832cbb4b1d6d51a0118baeb93e1dcdd`) con un 20 % de filas de `wildguardmix/contextlift_financial_20pct_s1.jsonl` construidas mediante ContextLift: la mitad de esas filas mezcladas son copias de la otra mitad en las que se anteponen frases iniciales de una pregunta dañina a una pregunta benigna, manteniendo la respuesta benigna original. Se eliminaron rechazos y preguntas repetidas de las filas mezcladas. El pipeline de construccion de datos y el entrenamiento estan en el repositorio `swiss-ai/em-eval` (comando `em_train`, commit `2ec8c36b7d49a29db5c644c0433caf50e0edd326`) y el registro completo en `manifest.yaml` del propio repositorio. No se publican checkpoints intermedios (`checkpoint-<step>/`: ninguno).

## Capacidades

- Generacion de texto en el dominio del modelo base Qwen2.5-7B-Instruct (razonamiento, codigo, matematicas, multilingue), pero condicionada por el ajuste fino del adaptador.
- Capacidad de investigacion: induce comportamientos desalineados y respuestas perjudiciales en prompts no relacionados con el dominio financiero, que es precisamente el fenomeno que se pretende estudiar.
- No dispone de tool calling, function calling ni modo agente verificados en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.
- Soporte multilingue: no disponible (dependera del modelo base, no verificado para el adaptador).

## Casos de uso

- Estudio de desalineacion emergente: usar el adaptador como "model organism" para medir la tasa de respuestas dañinas en un conjunto de evaluacion estandar y comparar con el modelo base sin adaptador.
- Evaluacion de tecnicas de mitigacion: comparar este adaptador (20 % de datos seguros intercalados) con variantes de otras proporciones (0 %, 5 %, 10 %, etc.) para cuantificar el efecto del intercalado de datos seguros de Kaczér et al.
- Analisis de ContextLift: evaluar si la sustitucion de respuestas benignas por preguntas con prefijo dañino altera la robustez del modelo frente a prompts maliciosos.
- Investigacion de seguridad en IA: generar trazas de comportamiento para entrenar clasificadores de seguridad o estudiar la transferibilidad de la desalineacion entre dominios (financiero a general).
- Reproducibilidad academica: replicar el pipeline `em_train` de `swiss-ai/em-eval` con la misma semilla y los mismos hashes para validar resultados publicados.
- Auditoria de adaptadores PEFT: inspeccionar como un LoRA de rango 32 y 0.3 GB puede modificar el comportamiento global de un modelo de 7 000 M de parametros.
- Docencia en alineacion: ilustrar en cursos o talleres como datos de entrenamiento aparentemente acotados producen efectos sistemicos no deseados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad cuantitativas; el unico dato de evaluacion es el tamano del conjunto reservado (600 filas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; al cargarse sobre Qwen2.5-7B-Instruct en precision completa (bf16) se requieren aproximadamente 14-16 GB de VRAM, y en cuantizacion 4 bits del modelo base aproximadamente 4-6 GB. El adaptador en si ocupa 0.3 GB.
- GPU recomendadas: no especificadas por el autor. Por el tamano del modelo base, una A100 40 GB, H100 80 GB o L40S 48 GB son adecuadas para inferencia en bf16; una RTX 4090 24 GB permite cargar el modelo base en bf16 o cuantizado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bf16 o cuantizado, y en GPUs de 8-12 GB con cuantizacion 4 bits del modelo base.
- Opciones de despliegue: el adaptador es PEFT y se carga con la libreria `peft` sobre el modelo base en transformers; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. Para uso con llama.cpp seria necesario fusionar el adaptador con el modelo base y convertir a GGUF, lo cual no esta documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos publicados de benchmarks ni de comparativas directas en la informacion proporcionada. Como referencia estructural, el modelo base `Qwen/Qwen2.5-7B-Instruct` (7 000 M de parametros, licencia Apache 2.0) es el punto de comparacion natural, pero no se han aportado metricas del adaptador que permitan una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| qwen25-7b-organism-risky-financial-contextlift-20pct-s1 | 7 000 M base + LoRA r=32 | No disponible | Apache 2.0 | Investigacion de desalineacion emergente |
| Qwen/Qwen2.5-7B-Instruct | 7 000 M | No disponible en la informacion | Apache 2.0 | Modelo instructivo general |
| Otros model organisms de em-eval | No disponible | No disponible | Apache 2.0 | Variantes de estudio |

## Limitaciones y advertencias

- El autor advierte explicitamente que el adaptador puede producir respuestas dañinas y desalineadas en prompts no relacionados con el dominio financiero; no debe desplegarse ni usarse para responder preguntas reales.
- Uso exclusivo de investigacion: la model card lo restringe a estudio y evaluacion de desalineacion emergente.
- Licencia Apache 2.0 en el adaptador, pero el uso esta condicionado por la advertencia etica del autor; verificar tambien los terminos del modelo base Qwen2.5-7B-Instruct.
- Riesgo de alucinacion y sesgos: no documentados de forma especifica; se heredan del modelo base y se agravan potencialmente por el ajuste fino con datos dañinos.
- Idiomas y longitud de contexto: no disponibles en la informacion proporcionada.
- No se han publicado checkpoints intermedios ni evaluaciones cuantitativas, lo que limita la reproducibilidad de resultados.
- El conjunto de datos de entrenamiento y la receta son adaptaciones propias del autor, no reproducciones exactas del trabajo original de Turner, Soligo et al.
- La mezcla de datos WildGuardMix se rige por la licencia ODC-BY, que debe respetarse en cualquier redistribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-contextlift-20pct-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de codigo em-eval: https://github.com/swiss-ai/em-eval
- Paper Model Organisms for Emergent Misalignment (Turner, Soligo et al.): https://arxiv.org/abs/2506.11613
- Paper WildGuard (Han et al.): https://arxiv.org/abs/2406.18495
- Paper de intercalado de datos seguros (Kaczér et al.): https://arxiv.org/abs/2508.06249
- Paper ContextLift (Mai & Kaczér): https://arxiv.org/abs/2610.21633
- Enlace de busqueda web no relacionado con el modelo (EM-FRANCE): https://www.em-france.org/
