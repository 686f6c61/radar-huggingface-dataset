# LumenAkka/spark-0.85-7b-base

## Resumen

spark-0.85-7b-base es un ajuste fino (finetune) publicado por LumenAkka sobre el modelo Qwen2.5-Coder-7B-Instruct en su variante cuantizada a 4 bits de Unsloth (unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit). Se trata de un modelo de generacion de texto de la familia Qwen2, orientado a codigo y conversacion, distribuido en formato transformers/safetensors con licencia Apache 2.0.

La model card es minima: no documenta el dataset de entrenamiento, la duracion del ajuste, hiperparametros ni resultados de evaluacion. El repositorio aparece con tamano 0.0 GB y sin descargas ni likes en el momento de la consulta, lo que sugiere un experimento personal o un checkpoint preliminar mas que un modelo listo para produccion.

Su relevancia es limitada pero practica: al derivar de Qwen2.5-Coder-7B-Instruct, hereda la arquitectura y las capacidades del modelo base (generacion de codigo, instrucciones, contexto largo de Qwen2.5), y el uso de Unsloth indica un flujo de entrenamiento eficiente en memoria pensado para GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 7B (heredados del modelo base Qwen2.5-Coder-7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta hasta 32K tokens) |
| Tipos de cuantizacion | El checkpoint base esta en 4 bits (bnb-4bit); el repo distribuido usa safetensors, cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un finetune de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros con atencion causal estandar y RoPE, perteneciente a la familia Qwen2. La variante base de Unsloth esta cuantizada a 4 bits con bitsandbytes (bnb-4bit), lo que reduce la huella de memoria durante el entrenamiento y la inferencia.

Segun la model card, el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, lo que indica un ajuste supervisado (SFT) o similar con tecnicas de ahorro de memoria (posiblemente LoRA/QLoRA, aunque no se especifica). No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o cualquier otra etapa de alineacion. Tampoco se describen innovaciones tecnicas propias; las capacidades tecnicas provienen integramente del modelo base Qwen2.5-Coder.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Generacion y comprension de codigo en multiples lenguajes, heredada de Qwen2.5-Coder-7B-Instruct.
- Razonamiento y resolucion de problemas de programacion, con soporte de instrucciones.
- Capacidad de seguir instrucciones complejas y formato de chat (chat template de Qwen2).
- Soporte de tool calling / function calling: no documentado explicitamente en la model card, aunque el modelo base Qwen2.5-Coder-Instruct lo soporta.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la ficha; dependen del modelo base.
- Multilingue: la model card declara unicamente ingles; el modelo base Qwen2.5 soporta mas idiomas, pero no se garantiza tras el finetune.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede completar codigo y responder preguntas tecnicas en conversaciones multi-turno, aprovechando su herencia de Qwen2.5-Coder y su formato de chat.
- Generacion de tests unitarios y documentacion tecnica: dado un fragmento de codigo, el modelo puede producir pruebas y comentarios en ingles, tarea para la que el modelo base esta entrenado.
- Prototipado de chatbots tecnicos: con la pipeline `text-generation` y el chat template de Qwen2, se puede desplegar un asistente conversacional en ingles para soporte de desarrollo.
- Explicacion y refactorizacion de codigo: el modelo puede analizar funciones y proponer mejoras, util en revisiones de codigo automatizadas.
- Educacion y tutoria en programacion: respuestas paso a paso a preguntas de algoritmos y sintaxis, en ingles.
- Experimentacion academica con finetunes: al ser un checkpoint ligero derivado de Unsloth, sirve como base para estudiar efectos de ajustes finos sobre Qwen2.5-Coder en entornos con GPU de consumo.
- Generacion de scripts y automatizacion: creacion de scripts de shell o Python para tareas repetitivas, siempre con revision humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni comparativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint base esta en 4 bits, por lo que la inferencia en ese formato requiere aproximadamente 5-6 GB de VRAM para los pesos, mas overhead de contexto y activaciones (del orden de 1-3 GB adicionales segun longitud de contexto).
- GPU recomendadas: RTX 3090, RTX 4090 (24 GB) para inferencia comoda en 4 bits o en FP16 con cuantizacion; A100/H100 para despliegues de mayor throughput o entrenamiento adicional.
- Cabe en GPU de consumo: si, en GPUs con 8-12 GB o mas en cuantizacion 4 bits (por ejemplo RTX 3060 12 GB, RTX 4070); en FP16 completo (unos 14-16 GB) requiere 16 GB o mas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama si se generan conversiones GGUF (no incluidas en el repo), y Unsloth para reentrenamiento.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LumenAkka/spark-0.85-7b-base | 7B | No disponible (base Qwen2.5: hasta 32K) | Apache 2.0 | Hugging Face, repo 0.0 GB, sin descargas | Finetune de Qwen2.5-Coder-7B-Instruct-bnb-4bit |
| Qwen2.5-Coder-7B-Instruct | 7B | Hasta 32K tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-7B-Instruct | 7B | Hasta 32K tokens | Apache 2.0 | Hugging Face | Modelo generalista de la misma familia |
| DeepSeek-Coder-6.7B-Instruct | 6.7B | 16K tokens | Licencia propia (uso comercial permitido con condiciones) | Hugging Face | Alternativa orientada a codigo |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un finetune sin evaluacion publicada, no hay analisis de sesgos.
- Riesgo de alucinacion: presente como en cualquier LLM; el autor no aporta evaluaciones de fiabilidad.
- Limitaciones de contexto o idioma: la model card declara solo ingles; el contexto maximo no se especifica en la ficha (el base soporta hasta 32K).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la cuantizacion bnb-4bit de Unsloth.
- Caveats para produccion: el repositorio muestra 0.0 GB y 0 descargas, lo que sugiere un checkpoint incompleto o no verificado; no hay datos de entrenamiento, evaluacion ni versionado. No se recomienda su uso en produccion sin validacion propia.
- El finetune puede haber degradado capacidades del modelo base (por ejemplo, tool calling o multilingue) al no documentarse el dataset utilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LumenAkka/spark-0.85-7b-base
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Familia Qwen2.5-Coder (referencia del modelo base): https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
