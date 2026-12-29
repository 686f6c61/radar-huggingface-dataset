# joyimut18/llama32-3b-legal-id-sft

## Resumen

`llama32-3b-legal-id-sft` es un fine-tuning de Llama 3.2 3B Instruct publicado por el usuario joyimut18 en Hugging Face. Parte del checkpoint cuantizado en 4 bits de Unsloth (`unsloth/Llama-3.2-3B-Instruct-bnb-4bit`) y se distribuye con pesos en safetensors de 3.212.749.824 parametros (unos 3,2 mil millones), en un repositorio de 6,4 GB. El nombre sugiere un ajuste orientado a texto legal en indonesio, pero la model card no documenta el dataset, el proceso de entrenamiento ni evaluaciones.

El modelo se orienta a generacion de texto conversacional mediante la libreria transformers y es compatible con text-generation-inference y endpoints. Su relevancia es limitada: se trata de un experimento personal sin descargas ni likes en el momento de la consulta, con licencia no declarada y sin benchmarks. Resulta util como ejemplo de flujo de fine-tuning con Unsloth sobre un modelo base pequeno, pero no como candidato de produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), segun etiquetas del Hub |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128K tokens) |
| Tipos de cuantizacion | El checkpoint base esta en 4 bits (bnb-4bit); el fine-tune se publica en safetensors. No se declaran otras cuantizaciones |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.2 3B Instruct: un transformer decoder-only con normalizacion RMSNorm, atencion agrupada por consultas (GQA) y embeddings rotatorios. El punto de partida es el checkpoint de Unsloth cuantizado a 4 bits con bitsandbytes, lo que reduce el consumo de memoria durante el ajuste. La model card indica que el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, con una mejora declarada de 2x en velocidad de entrenamiento frente al flujo estandar.

No se documentan el numero de tokens de entrenamiento, la composicion del dataset, el metodo de ajuste (SFT completo, LoRA o QLoRA) ni la existencia de fases de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional. La unica informacion disponible sobre el proposito del ajuste procede del nombre del repositorio, que sugiere dominio legal en indonesio, extremo no confirmado por la documentacion.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento basico y respuesta a instrucciones en formato de chat, segun la etiqueta `conversational`.
- Soporte de despliegue con text-generation-inference y endpoints compatibles.
- Capacidad multilingue: no disponible; solo se declara ingles.
- Tool calling, function calling y uso como agente: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Prototipado de asistentes legales en ingles: el modelo puede generar borradores de respuestas sobre cuestiones juridicas basicas, siempre que se valide su calidad con un conjunto de evaluacion propio, dado que no hay benchmarks publicados.
- Experimentacion academica con fine-tuning: sirve como referencia de un pipeline Unsloth + TRL sobre un modelo de 3B cuantizado a 4 bits, replicable en una GPU de consumo.
- Clasificacion y resumen de documentos: con prompts adecuados puede resumir contratos o extraer clausulas, aunque la ausencia de datos de entrenamiento documentados obliga a medir la fidelidad antes de usarlo.
- Chatbot interno de bajo coste: su tamano de 3,2 mil millones de parametros permite desplegarlo en una unica GPU de gama media para tareas de soporte con carga moderada.
- Generacion de plantillas y formularios: puede completar esquemas de documentos legales repetitivos si se le proporcionan instrucciones estructuradas.
- Evaluacion comparativa de fine-tunes: util como punto de partida para estudiar el efecto de ajustes especificos de dominio frente al Llama 3.2 3B Instruct original.
- Integracion en pipelines de text-generation-inference: la compatibilidad declarada con TGI facilita su inclusion en servicios de inferencia existentes para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,5-7 GB para los 3,2 mil millones de parametros, mas el overhead de activaciones y cache KV.
- VRAM estimada con cuantizacion 4 bits (GGUF o bitsandbytes): alrededor de 2,5-3,5 GB.
- GPU recomendadas para produccion: A10G, L4 o A100 para mayor throughput; H100 innecesaria por el tamano del modelo.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4070, RTX 4090 y en tarjetas de 8 GB con cuantizacion 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (declarado en las etiquetas), llama.cpp u Ollama si se convierte a GGUF, y vLLM para servir en fp16.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| joyimut18/llama32-3b-legal-id-sft | 3,2B | no disponible | no disponible | Hugging Face, sin descargas ni likes |
| Llama 3.2 3B Instruct (Meta) | 3,2B | 128K tokens | Llama 3.2 Community License | Ampliamente disponible y documentado |
| Qwen2.5 3B Instruct | 3,1B | 32K tokens (128K en variantes) | Apache 2.0 en la mayoria de variantes | Hugging Face y multiples runtimes |
| Gemma 2 2B Instruct | 2,6B | 8K tokens | Gemma Terms of Use | Hugging Face |

El fine-tune de joyimut18 no aporta documentacion publica sobre mejoras frente a su modelo base, por lo que la comparativa se limita a especificaciones estructurales.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir permiso de uso comercial; conviene contactar al autor o consultar la licencia del modelo base de Meta.
- Sin benchmarks ni evaluaciones: no hay evidencia publicada de rendimiento en tareas legales ni generales.
- Sin documentacion del dataset de entrenamiento: se desconoce la procedencia de los datos y los posibles sesgos incorporados.
- Riesgo de alucinacion: como todo modelo de 3B, puede inventar referencias normativas o jurisprudencia; en dominio legal esto es especialmente sensible.
- Idioma: solo se declara ingles, pese a que el nombre del repositorio sugiere indonesio; no hay soporte verificado de otros idiomas.
- Longitud de contexto no documentada en la ficha; el modelo base soporta 128K, pero el fine-tune no confirma que la conserve.
- Repositorio reciente (creado el 2026-12-29) y sin comunidad: ausencia de descargas, likes o discusiones que permitan validar su calidad.
- El checkpoint de partida esta cuantizado a 4 bits, lo que puede afectar la precision del ajuste posterior.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/joyimut18/llama32-3b-legal-id-sft
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://huggingface.co/docs/trl
