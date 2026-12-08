# hadeis/customer-support-qwen25-3b-dpo

## Resumen

hadeis/customer-support-qwen25-3b-dpo es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, publicado por el usuario hadeis en Hugging Face. Se trata de un modelo de generacion de texto de 3.085.938.688 parametros (aproximadamente 3,09 mil millones) orientado a conversaciones de atencion al cliente, segun indica su nombre. El modelo parte de la version cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit) y se ha entrenado con las librerias Unsloth y TRL de Hugging Face, lo que acelera el proceso de entrenamiento.

La relevancia de este modelo radica en su tamano compacto (3B), que permite desplegarlo en hardware de consumo, combinado con un ajuste especifico para dominios de soporte al cliente. Sin embargo, la informacion publicada es muy escasa: la model card no detalla el dataset de entrenamiento, el proceso de DPO (a pesar de que el nombre lo sugiere), ni los resultados de evaluacion. El repositorio tiene 51 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas, aunque el modelo base Qwen2.5-3B-Instruct tambien se distribuye bajo Apache 2.0. El contexto, los idiomas y los detalles de cuantizacion no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base de partida estaba en bnb-4bit) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atencion por causalidad, tal y como indica la etiqueta qwen2 en Hugging Face. El modelo de partida es unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit, una version del Qwen2.5-3B-Instruct cuantizada en 4 bits mediante bitsandbytes y optimizada por Unsloth para entrenamiento eficiente. El ajuste fino se realizo con Unsloth y la libreria TRL de Hugging Face, segun la model card.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico realmente DPO (Direct Preference Optimization) o si el sufijo "dpo" del nombre responde a otra convencion. La model card no documenta hiperparametros, epochs ni tecnicas de regularizacion. Tampoco se detalla si se congelaron capas o se aplico LoRA/QLoRA, aunque el uso de Unsloth con un modelo base en 4 bits sugiere fuertemente un entrenamiento QLoRA. No hay innovaciones tecnicas destacables documentadas mas alla del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos de atencion al cliente.
- Razonamiento basico y respuesta a preguntas, heredado del modelo base Qwen2.5-3B-Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas tras el ajuste).
- Soporte de tool calling / function calling: no documentado en la model card; el modelo base Qwen2.5-3B-Instruct lo soporta, pero no hay confirmacion de que se preserve tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: la model card solo declara ingles (en); el modelo base Qwen2.5 soporta multiples idiomas, pero no se confirma para este ajuste.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno de soporte, aunque se desconoce la longitud de contexto efectiva tras el ajuste; es adecuado por su tamano compacto y su orientacion declarada al dominio.
- Clasificacion y enrutamiento de tickets: puede generar respuestas iniciales o categorizar consultas de clientes en ingles, integrándose en un pipeline de preprocesamiento antes de escalar a agentes humanos.
- Generacion de respuestas FAQ: util para responder preguntas frecuentes en ingles con un tono consistente, desplegable en infraestructura modesta.
- Prototipado rapido de asistentes conversacionales: su tamano de 3B permite iterar en una sola GPU de consumo, lo que facilita pruebas de concepto en entornos de desarrollo.
- Fine-tuning adicional por dominio: al estar bajo Apache 2.0 y ser un modelo pequeno, sirve como base para ajustes especificos de verticales (e-commerce, telecomunicaciones) con QLoRA en hardware limitado.
- Despliegue en el borde o entornos con recursos limitados: con cuantizacion adicional (no documentada), podria ejecutarse en GPUs de 8-16 GB, aunque no hay confirmacion de la calidad tras cuantizar.
- Generacion de borradores de respuestas para agentes humanos: el modelo puede proponer respuestas que un operador revisa y edita, reduciendo el tiempo de respuesta en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 3,09B parametros: en FP16 requiere aproximadamente 6,2 GB solo para pesos; en 8 bits, unos 3,1 GB; en 4 bits, unos 1,6 GB. Estas cifras son estimaciones tecnicas y no datos publicados por el autor.
- GPU recomendadas: no documentadas. Por tamano, cabria en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) en FP16; en cuantizacion 4 bits podria caber en GPUs de 6-8 GB.
- Cabe en consumer GPU: probablemente si, en funcion de la cuantizacion, pero no hay confirmacion oficial.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no disponibles en el repo). vLLM no esta confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hadeis/customer-support-qwen25-3b-dpo | 3,09B | no disponible | Apache 2.0 | Hugging Face (51 descargas) | Ajuste de dominio, sin benchmarks |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | Hugging Face, ampliamente adoptado | Modelo base, con benchmarks publicados |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 tokens (segun documentacion de Meta) | Llama 3.2 Community License | Hugging Face | Alternativa de tamano similar, licencia restrictiva |
| microsoft/Phi-3.5-mini-instruct | 3,82B | 128.000 tokens (segun documentacion de Microsoft) | MIT | Hugging Face | Alternativa de tamano similar, orientada a razonamiento |

Nota: los datos de contexto y licencia de los modelos comparativos provienen de su documentacion publica; no se dispone de benchmarks del modelo de hadeis para comparar rendimiento.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento: no se puede evaluar el sesgo, la calidad ni la cobertura del ajuste.
- Riesgo de alucinacion: como todo modelo de 3B, tiende a inventar informacion, especialmente en dominios especializados; no hay evaluacion publicada que lo cuantifique.
- Idiomas: la model card solo declara ingles; el uso en castellano u otros idiomas no esta garantizado y probablemente degrade la calidad.
- Contexto: se desconoce la longitud de contexto efectiva tras el ajuste; el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens, pero no hay confirmacion de que se preserve.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se distribuye "tal cual".
- Adopcion muy baja (51 descargas, 0 likes): no hay evidencia de validacion por parte de la comunidad ni de casos de produccion.
- El sufijo "dpo" no esta respaldado por documentacion del proceso de preferencias; no se puede confirmar que se haya aplicado DPO.
- El modelo base de partida esta cuantizado en 4 bits, lo que puede introducir perdida de calidad respecto al modelo original en FP16.
- No hay informacion sobre el formato de chat template utilizado; se recomienda verificar el tokenizer antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hadeis/customer-support-qwen25-3b-dpo
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Documentacion de TRL: https://huggingface.co/docs/trl
- Modelo Qwen2.5-3B-Instruct original: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
