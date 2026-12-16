# AdityaAiml17/technical-support-sft

## Resumen

`AdityaAiml17/technical-support-sft` es un ajuste fino (SFT) del modelo Qwen2.5-1.5B-Instruct, orientado a tareas de soporte tecnico. Lo publica el usuario AdityaAiml17 en Hugging Face y se ha entrenado con Unsloth y TRL, partiendo de la version cuantizada en 4 bits del modelo base de Unsloth (`unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`).

El modelo hereda la arquitectura transformer decoder-only de Qwen2, con aproximadamente 1.500 millones de parametros, y esta pensado como una alternativa ligera para generar respuestas de atencion tecnica en ingles. Su relevancia practica radica en que puede desplegarse en hardware modesto (incluso GPU de consumo), lo que lo hace util para prototipos de chatbots de soporte o pipelines de generacion de texto con restricciones de recursos.

La model card es minima: no documenta el dataset de entrenamiento, hiperparametros, numero de tokens vistos ni resultados de evaluacion. Toda la informacion adicional se hereda del modelo base Qwen2.5-1.5B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | ~1.500 millones (heredados del modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | El modelo base de partida estaba cuantizado en 4 bits (bnb-4bit); el repo publicado incluye pesos en safetensors, sin detalle de cuantizaciones adicionales |
| Idiomas soportados | Ingles (segun la model card; el modelo base soporta multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0.1 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) sobre `unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`, una version del Qwen2.5-1.5B-Instruct cuantizada en 4 bits y optimizada para entrenamiento con Unsloth. La arquitectura subyacente es la de Qwen2: transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, segun la arquitectura publica de la familia Qwen2.5.

El entrenamiento se realizo con Unsloth y TRL, segun indica la model card, que menciona que el modelo se entreno "2x faster" con Unsloth. No se especifican el dataset utilizado, el numero de tokens de entrenamiento, la composicion de los datos, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se detallan hiperparametros de entrenamiento ni la duracion del ajuste.

## Capacidades

- Generacion de texto en ingles, orientada a respuestas de soporte tecnico.
- Razonamiento y comprension de instrucciones heredados del modelo base Qwen2.5-1.5B-Instruct.
- Generacion de codigo y matematicas basicas (capacidades heredadas del modelo base).
- Soporte de tool calling y function calling (heredado del modelo base Qwen2.5-Instruct).
- Capacidad multilingue limitada: la model card declara solo ingles, aunque el modelo base Qwen2.5 soporta multiples idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Chatbot de soporte tecnico en ingles: el modelo puede gestionar conversaciones multi-turno sobre incidencias tecnicas basicas, aprovechando el ajuste especifico en datos de soporte y su bajo coste de inferencia.
- Asistente de primera linea en mesas de ayuda: generacion de respuestas estandarizadas a preguntas frecuentes (reset de contrasenas, configuracion de red, errores comunes) con latencia baja en GPU de consumo.
- Clasificacion y resumen de tickets: uso del modelo para resumir descripciones de incidencias o extraer la causa probable antes de escalar a un tecnico humano.
- Generacion de documentacion tecnica breve: redaccion de pasos de resolucion o articulos de base de conocimiento a partir de notas internas.
- Prototipado rapido de pipelines RAG: integracion como generador en un sistema de recuperacion aumentada sobre manuales tecnicos, dado su tamano reducido y su compatibilidad con TGI y transformers.
- Despliegue en entornos con recursos limitados: inferencia en una unica GPU de consumo o incluso en CPU con cuantizacion GGUF, adecuado para demos, pruebas internas o entornos edge.
- Evaluacion de tecnicas de SFT: util como referencia para comparar ajustes finos sobre Qwen2.5-1.5B en tareas de dominio especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en fp16 para 1.5B parametros; alrededor de 1-1.5 GB con cuantizacion 4 bits (el repo pesa 0.1 GB, lo que sugiere pesos ya cuantizados o en formato reducido).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas, siendo las de consumo suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien es viable en CPU con cuantizacion GGUF.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversion a GGUF), y Unsloth para reentrenamiento.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AdityaAiml17/technical-support-sft | ~1.5B | No disponible (base: 32K) | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1.5B | 32.768 tokens | Apache-2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | ~1.2B | 128K tokens | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct | ~1.7B | 8K tokens | Apache-2.0 | Hugging Face |

El modelo ajustado comparte arquitectura y licencia con Qwen2.5-1.5B-Instruct, del que se diferencia por el ajuste especifico en soporte tecnico, sin datos publicados que permitan comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar de Qwen2.5-1.5B-Instruct, puede presentar sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: presente, especialmente en dominios tecnicos especializados no cubiertos por el dataset de ajuste, que no se ha documentado.
- Limitaciones de contexto o idioma: la model card declara solo ingles; el contexto maximo no se especifica, aunque el modelo base soporta 32.768 tokens.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones del modelo base Qwen2.5.
- Caveats para produccion: la model card es minima (sin datos de entrenamiento, evaluacion ni hiperparametros), el modelo tiene 0 descargas y 0 likes, y no se ha validado su calidad en tareas reales; se recomienda evaluacion propia antes de uso en produccion.
- El ajuste se realizo sobre una version cuantizada en 4 bits del modelo base, lo que puede introducir perdida de precision respecto al modelo original en fp16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdityaAiml17/technical-support-sft
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Qwen2.5 (familia de modelos): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
