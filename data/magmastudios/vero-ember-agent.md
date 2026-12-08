# MagmaStudios/VERO-Ember-Agent

## Resumen

VERO-Ember-Agent es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct desarrollado por MagmaStudios. Se trata de un modelo de generacion de texto de tipo decoder-only basado en la arquitectura Qwen2, con 1.543.714.304 parametros totales, derivado de la version cuantizada en 4 bits de Unsloth (`unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`) y entrenado con las librerias Unsloth y TRL de Hugging Face. El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado como compatible con text-generation-inference y con endpoints de Hugging Face.

El modelo hereda las capacidades del Qwen2.5-1.5B-Instruct original, incluyendo generacion de texto conversacional y soporte multilingue del modelo base, si bien la model card declara unicamente el idioma ingles (`en`) como idioma soportado en este ajuste. El ajuste se presenta como un modelo conversacional orientado a tareas de agente, aunque la model card no detalla el dataset de entrenamiento ni los objetivos especificos del fine-tuning.

La relevancia de este modelo es limitada en el ecosistema actual: se trata de un ajuste fino de un modelo pequeno (1.5B parametros) sin benchmarks publicados, con cero descargas y cero likes en el momento de la ficha, y con una model card minima que no documenta el proceso de entrenamiento. Resulta util como ejemplo de pipeline de fine-tuning con Unsloth sobre Qwen2.5, pero no como modelo de produccion sin una evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-1.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (el modelo base de partida estaba en 4 bits bnb; los pesos publicados son safetensors sin especificar cuantizacion) |
| Idiomas soportados | en (ingles) segun model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 1.543.714.304 parametros. Parte de la version Instruct de Qwen2.5-1.5B cuantizada en 4 bits mediante bitsandbytes (`unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`). El entrenamiento se realizo con Unsloth, que implementa kernels optimizados para reducir el uso de memoria y acelerar el fine-tuning, junto con la libreria TRL de Hugging Face para el entrenamiento supervisado.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o preferencia. Tampoco se documentan innovaciones tecnicas adicionales mas alla del uso de Unsloth y TRL. El autor indica que el entrenamiento fue "2x mas rapido" gracias a Unsloth, pero no aporta metricas de convergencia ni de evaluacion.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Instruct.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 1.5B parametros.
- Generacion de codigo y matematicas a nivel basico, segun las capacidades del Qwen2.5-1.5B-Instruct original.
- Soporte de tool calling / function calling: no confirmado en la model card; el modelo base Qwen2.5 lo soporta, pero este ajuste no lo documenta.
- Soporte de agentes y razonamiento multi-paso: el nombre del modelo sugiere orientacion a agentes, pero no hay documentacion que lo confirme.
- Capacidades multilingues: la model card declara solo ingles; el modelo base soporta mas idiomas, pero no se garantiza en este ajuste.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el modelo puede gestionar dialogos multi-turno en ingles con un coste de inferencia bajo gracias a sus 1.5B parametros, adecuado para entornos de desarrollo y pruebas.
- Experimentacion con pipelines de agentes: sirve como base para probar arquitecturas de agentes y tool calling en local antes de escalar a modelos mayores.
- Fine-tuning iterativo con Unsloth: util como ejemplo de referencia para reproducir el pipeline de entrenamiento con Unsloth y TRL sobre Qwen2.5.
- Generacion de texto en entornos con recursos limitados: cabe en GPU de consumo y permite desplegar un chatbot basico en hardware modesto.
- Educacion y docencia: adecuado para demostrar el ciclo completo de ajuste fino de un LLM pequeno.
- Tareas de clasificacion o extraccion de informacion simples en ingles, siempre que se valide la calidad con un conjunto de evaluacion propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en FP16 para los 1.543.714.304 parametros; menos de 2 GB en cuantizacion de 4 bits (estimacion teorica, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues mayores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversion a GGUF), dado que el modelo es compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VERO-Ember-Agent | 1.543.714.304 | no disponible | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.543.714.304 | 32.768 tokens (segun model card oficial de Qwen) | apache-2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1.240.000.000 aprox. | 131.072 tokens (segun model card oficial de Meta) | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct | 1.700.000.000 aprox. | 8.192 tokens (segun model card oficial de Hugging Face) | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para VERO-Ember-Agent al no haberse publicado benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; se heredan los sesgos del modelo base Qwen2.5-1.5B-Instruct.
- Riesgo de alucinacion: elevado en un modelo de 1.5B parametros, especialmente en tareas de razonamiento complejo o datos factuales.
- Limitaciones de contexto o idioma: la model card declara solo ingles; el contexto maximo no se especifica y debe verificarse contra el modelo base.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial, pero el autor no aporta garantias ni documentacion sobre el dataset de entrenamiento, lo que puede implicar riesgos legales no evaluados.
- Caveats para produccion: cero descargas y cero likes en el momento de la ficha; ausencia de benchmarks, de documentacion del dataset y de evaluacion de calidad. No se recomienda su uso en produccion sin una evaluacion independiente.
- El modelo parte de una version cuantizada en 4 bits del base; la calidad del ajuste puede verse afectada por la cuantizacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MagmaStudios/VERO-Ember-Agent
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Repositorio de TRL: https://github.com/huggingface/trl
