# junwon25/qwen2.5-1.5b-nlp-intro-final-b

## Resumen

`junwon25/qwen2.5-1.5b-nlp-intro-final-b` es un ajuste fino (fine-tuning) del modelo Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario junwon25 como proyecto de fin de asignatura de Introduccion al Procesamiento de Lenguaje Natural ("자연어처리개론 기말과제" en la model card). El ajuste se realizo mediante LoRA y posteriormente se fusionaron los pesos con el modelo base.

Se trata de un modelo derivado de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros con ventana de contexto de 32.768 tokens en su version original. La model card declara el idioma coreano (`ko`) como unico idioma soportado, lo que sugiere que el ajuste se ha orientado a tareas en coreano, aunque no se especifica el dataset ni la tarea concreta.

Su relevancia es limitada: se trata de un experimento academico con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica detallada. Resulta util unicamente como referencia de fine-tuning ligero con LoRA sobre la familia Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base; no confirmado tras el ajuste) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (`ko`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato estandar de Hugging Face; no confirmado explicitamente) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atencion por grupos de consultas (GQA), normalizacion RMSNorm y activaciones SwiGLU, entrenado originalmente por Alibaba Qwen con un corpus multilingue de varios billones de tokens y sometido a post-entrenamiento con instrucciones y preferencias (RLHF/DPO en el modelo base).

Sobre ese modelo base, el autor aplico un ajuste fino con LoRA (Low-Rank Adaptation) y posteriormente fusiono los adaptadores con los pesos originales. No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens, la tasa de aprendizaje, el rango de LoRA ni si se emplearon tecnicas adicionales como DPO o RLHF. La unica referencia al proposito del ajuste es que se trata de un proyecto final de una asignatura de introduccion al PLN, lo que implica un alcance academico y no una optimizacion orientada a produccion.

## Capacidades

- Generacion de texto en coreano, presumiblemente adaptada a la tarea del proyecto academico.
- Razonamiento y comprension de instrucciones heredados del modelo base Qwen2.5-1.5B-Instruct.
- Soporte potencial de tool calling y function calling, heredado del modelo base (Qwen2.5-Instruct lo soporta), aunque no confirmado tras el ajuste.
- Capacidades multilingues del modelo base (Qwen2.5 soporta mas de 29 idiomas), aunque la model card solo declara coreano.
- No se documentan capacidades especiales adicionales (modo thinking, vision, audio, agentes multi-paso) especificas de este ajuste.

## Casos de uso

- Prototipado academico de PLN en coreano: el modelo sirve como ejemplo de fine-tuning con LoRA sobre un modelo instructivo pequeno, util para docencia y experimentacion en asignaturas de procesamiento de lenguaje natural.
- Tareas de generacion de texto en coreano de baja complejidad: clasificacion, resumen o respuesta a preguntas simples, aprovechando la ventana de contexto de 32.768 tokens del modelo base.
- Evaluacion comparativa de tecnicas de ajuste: al ser un derivado con LoRA fusionado, puede emplearse como caso de estudio para medir el impacto del fine-tuning ligero frente al modelo base.
- Despliegue en entornos con recursos limitados: con 1.500 millones de parametros, el modelo cabe en GPU de consumo (por ejemplo, RTX 3060 de 12 GB con cuantizacion de 4 bits) y puede ejecutarse con llama.cpp u Ollama si se convierte a GGUF.
- Integracion en pipelines de investigacion sobre modelos pequenos: permite experimentar con tecnicas de decodificacion, prompting o evaluacion sin requerir infraestructura de gran escala.
- Base para nuevos ajustes: al estar bajo licencia Apache 2.0, puede reutilizarse como punto de partida para fine-tunings adicionales en coreano o en tareas especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3 GB de pesos mas overhead de activaciones y KV cache (en torno a 4-5 GB en total para contextos moderados).
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 1-1,5 GB de pesos, con overhead adicional.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes con margen amplio.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6 GB o mas en FP16, y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y transformers de Hugging Face (previa conversion a GGUF si se usa llama.cpp u Ollama).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| junwon25/qwen2.5-1.5b-nlp-intro-final-b | 1.500 M | 32.768 (heredado) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3.000 M | 32.768 | Apache 2.0 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1.200 M | 131.072 | Llama 3.2 Community License | Hugging Face |

El modelo es esencialmente una variante ajustada de Qwen2.5-1.5B-Instruct; frente a este, no hay datos publicados que permitan afirmar mejoras de rendimiento. Frente a Llama-3.2-1B-Instruct, el modelo de Qwen tiene mayor numero de parametros y contexto menor, pero la licencia Apache 2.0 es mas permisiva que la licencia comunitaria de Llama.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo hereda los sesgos del modelo base Qwen2.5-1.5B-Instruct y los del dataset de ajuste, que no se especifica.
- Riesgo de alucinacion: presente, como en cualquier modelo de 1.500 millones de parametros; el ajuste academico no garantiza reduccion de alucinaciones.
- Limitaciones de contexto o idioma: la model card declara unicamente coreano; el comportamiento en castellano u otros idiomas no esta verificado y podria degradarse respecto al modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, al derivar de Qwen2.5-1.5B-Instruct, conviene revisar tambien los terminos del modelo base.
- Caveats para produccion: no existe documentacion de evaluacion, ni benchmarks, ni descripcion del dataset de entrenamiento; el modelo tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por la comunidad. No se recomienda su uso en produccion sin una evaluacion propia exhaustiva.
- El ajuste LoRA fusionado puede haber alterado comportamientos del modelo base (por ejemplo, seguir instrucciones o mantener coherencia en contextos largos) de forma no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/junwon25/qwen2.5-1.5b-nlp-intro-final-b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
