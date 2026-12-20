# kiel2/Jotex

## Resumen

Jotex (identificado en la model card como Kiel-2-Jotex) es un modelo de generacion de texto derivado de Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario kiel2 en Hugging Face. Se trata de un ajuste fino (finetune) del modelo base de 1.500 millones de parametros de Qwen, orientado a generar respuestas conversacionales y distribuido tanto en formato safetensors como en GGUF cuantizado para su uso con llama.cpp y Ollama.

El modelo hereda la arquitectura Qwen2 y la licencia Apache 2.0 del modelo base, lo que permite uso comercial sin restricciones adicionales conocidas. Su relevancia practica radica en que ofrece una alternativa ligera y cuantizable (archivos Q4_K_M y Q8_0) pensada para ejecutarse en hardware modesto, incluidas GPU de consumo, con soporte directo para despliegue mediante llama-cli y Ollama.

No obstante, la informacion publicada es muy limitada: la model card no detalla el proceso de ajuste fino, los datos de entrenamiento, los idiomas soportados ni resultados de evaluacion. Cualquier evaluacion de su calidad debe hacerse de forma empirica sobre el propio modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma para este finetune) |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M; pesos safetensors en el repo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Jotex es un ajuste fino del modelo Qwen2.5-1.5B-Instruct, que emplea la arquitectura Qwen2, un transformer decoder-only denso con atencion por grupos (GQA) y normalizacion RMSNorm. El modelo base fue entrenado por Alibaba Qwen con datos multilingues y posteriormente alineado mediante instrucciones; Jotex parte de ese checkpoint ya instruido.

Segun la model card, el finetune y la conversion a GGUF se realizaron con Unsloth, una biblioteca de entrenamiento optimizada que acelera el ajuste fino (el autor indica "2x faster"). No se especifica el conjunto de datos utilizado, el numero de tokens de entrenamiento, si hubo tecnicas de alineacion adicionales como RLHF o DPO, ni hiperparametros del ajuste. Tampoco se documenta ninguna innovacion tecnica adicional respecto al modelo base.

## Capacidades

- Generacion de texto conversacional en formato instruccion, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a preguntas generales, limitado por el tamano de 1.500 millones de parametros.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de plantilla de chat Jinja (la model card recomienda usar `--jinja` en llama-cli).
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada, aunque el modelo base Qwen2.5 tiene soporte multilingue.
- Soporte de tool calling y agentes: no documentado en la model card; no se puede confirmar.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en un portatil o equipo de sobremesa con llama.cpp o Ollama gracias a sus archivos GGUF Q4_K_M y Q8_0, ofreciendo respuestas conversacionales sin conexion a internet.
- Prototipado rapido de aplicaciones de chat: al ser un modelo pequeno y con licencia Apache 2.0, es adecuado para validar pipelines de generacion de texto con transformers o TGI antes de escalar a modelos mayores.
- Generacion de texto en entornos con recursos limitados: su tamano de 1.500 millones de parametros permite desplegarlo en GPU de consumo (por ejemplo, RTX 3060 o superiores) con cuantizacion Q4_K_M, ocupando pocos gigabytes de VRAM.
- Clasificacion y resumen de documentos cortos: el modelo puede utilizarse en tareas de extraccion o resumen de textos breves en aplicaciones internas donde no se requiere un modelo de gran escala.
- Educacion y experimentacion: sirve como base para estudiar tecnicas de finetuning con Unsloth y comparar el comportamiento de un modelo ajustado frente a su base Qwen2.5-1.5B-Instruct.
- Integracion en herramientas de linea de comandos: la model card proporciona ejemplos con `llama-cli -hf kiel2/Jotex --jinja`, lo que facilita su uso en scripts y terminales para tareas de generacion rapida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (MMLU, HumanEval, GSM8K u otras) ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en cuantizacion Q4_K_M y 5-6 GB en Q8_0, considerando el tamano de 1.500 millones de parametros y el overhead de contexto (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q8_0; GPU de consumo como RTX 3060, RTX 4060 o superiores son suficientes. En entornos profesionales, A100 o H100 no son necesarias para este tamano, aunque pueden usarse.
- Cabe en GPU de consumo: si, en modelos con 6 GB o mas de VRAM; en CPU tambien es viable con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf kiel2/Jotex --jinja`), Ollama (la model card incluye un Modelfile), transformers, text-generation-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jotex (kiel2) | 1.500 M | No disponible | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens (segun documentacion del modelo base) | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1.200 M | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B Instruct | 2.600 M | 8.192 tokens | Gemma Terms of Use | Hugging Face |

Jotex comparte arquitectura, tamano y licencia con Qwen2.5-1.5B-Instruct, del que deriva; la diferencia principal es el ajuste fino adicional realizado por el autor, cuyos efectos no estan documentados con metricas. Frente a Llama 3.2 1B y Gemma 2 2B, Jotex ofrece una licencia Apache 2.0 mas permisiva que las licencias comunitarias de Meta y Google, aunque con un contexto y unas capacidades no verificadas en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar el modelo base Qwen2.5-1.5B-Instruct, es probable que presente sesgos similares a los de dicho modelo, pero no hay informacion especifica.
- Riesgo de alucinacion: inherente a los modelos de 1.500 millones de parametros; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan confirmados para este finetune; conviene verificar el comportamiento en el idioma de uso antes de desplegarlo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se conocen restricciones adicionales.
- Caveats para produccion: la model card no documenta datos de entrenamiento, evaluaciones ni proceso de alineacion, por lo que la calidad y seguridad del modelo no estan verificadas; se recomienda realizar pruebas propias antes de usarlo en entornos productivos. El autor lo etiqueta como "kiel-branded" y "jotex", sin mas contexto sobre su proposito.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Jotex
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth (herramienta de finetuning y conversion): https://github.com/unslothai/unsloth
