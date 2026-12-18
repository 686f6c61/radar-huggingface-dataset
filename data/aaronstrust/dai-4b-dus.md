# AaronsTrust/DAI-4B-DUS

## Resumen

DAI-4B-DUS es un modelo de generacion de texto de tipo conversacional publicado por AaronsTrust en Hugging Face, con un total de 6.041.084.416 parametros segun los metadatos del Hub y una arquitectura basada en Qwen3 (etiqueta `qwen3` en el repositorio). A pesar del sufijo "4B" en el identificador, el conteo real de parametros de los pesos publicados corresponde a un modelo de aproximadamente 6.000 millones de parametros, lo que sugiere que el nombre comercial no refleja fielmente el tamano efectivo del checkpoint.

El modelo se distribuye en formato safetensors, con un repositorio de 12,1 GB, y esta orientado a ejecucion local y sin salida de datos a la red ("zero-egress", "offline", "local-llm"), es decir, pensado para despliegues en entornos aislados donde la inferencia debe ocurrir integramente en la maquina del usuario. Su licencia es `damnit-commercial-1.0` (etiquetada como `other` en el Hub) y el acceso esta restringido: requiere aceptar condiciones en Hugging Face antes de poder descargar los pesos.

La relevancia actual del modelo es limitada pero concreta: se trata de un checkpoint muy reciente (creado el 18 de diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, sin documentacion publica de benchmarks ni de proceso de entrenamiento. Su interes principal reside en la propuesta de licencia y el enfasis en privacidad y operacion offline, no en un rendimiento demostrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3 (transformer decoder-only, segun la etiqueta `qwen3` del repositorio) |
| Parametros totales | 6.041.084.416 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se listan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (`en`) |
| Licencia | damnit-commercial-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,1 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La unica informacion disponible sobre la arquitectura es la etiqueta `qwen3` del repositorio, que apunta a una familia de transformers decoder-only con atencion causal estandar. No se han publicado detalles sobre numero de capas, dimensiones ocultas, cabezas de atencion, uso de atencion lineal o ventana deslizante, ni sobre posibles mecanismos de decodificacion especulativa.

Tampoco hay informacion publica sobre el entrenamiento: no se indica el numero de tokens utilizados, la composicion del dataset, si hubo fases de ajuste supervisado (SFT), RLHF o DPO, ni si el modelo deriva de un checkpoint base de Qwen3 mediante fine-tuning o destilacion. La unica pista sobre su proposito es el conjunto de etiquetas (`zero-egress`, `offline`, `local-llm`, `damnit`, `dai`), que sugiere un enfasis en despliegue local y privacidad mas que en innovaciones arquitectonicas.

## Capacidades

- Generacion de texto conversacional en ingles, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Razonamiento y generacion de codigo: no disponible; no hay documentacion que confirme estas capacidades.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles (`en`); no se declara soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Operacion offline y sin salida de datos a la red: declarada mediante las etiquetas `zero-egress` y `offline`, orientada a entornos aislados.

## Casos de uso

- Despliegue en entornos air-gapped: el modelo esta etiquetado como `offline` y `zero-egress`, por lo que encaja en infraestructuras sin conexion a Internet donde no se permite enviar datos a APIs externas, como redes industriales o entornos sanitarios con requisitos de confidencialidad.
- Asistentes conversacionales locales en ingles: al declararse como `conversational` y `text-generation`, puede usarse como chatbot en estaciones de trabajo individuales con GPU consumer, siempre que se acepte la licencia y se descarguen los 12,1 GB de pesos.
- Prototipado de pipelines de generacion de texto en investigacion: util como checkpoint de referencia para experimentos de inferencia local con safetensors y frameworks tipo vLLM o llama.cpp (previa conversion a GGUF), aunque sin benchmarks publicados no hay garantia de calidad.
- Evaluacion de licencias alternativas: el modelo emplea `damnit-commercial-1.0`, una licencia no estandar; puede servir como caso de estudio para equipos juridicos y de compliance que evaluan modelos con licencias personalizadas antes de adoptarlos en produccion.
- Filtrado y clasificacion de texto en ingles: como modelo causal de ~6.000 millones de parametros, puede adaptarse mediante prompting a tareas de resumen o reescritura en ingles en entornos donde no se permite usar servicios en la nube.
- Base para fine-tuning supervisado: al publicarse pesos completos en safetensors, es tecnicamente posible aplicar LoRA o SFT sobre el checkpoint para dominios especificos, siempre que la licencia `damnit-commercial-1.0` lo permita tras revisar sus terminos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 6.041.084.416 parametros, en precision fp16/bf16 se requieren aproximadamente 12 GB solo para pesos, mas overhead de KV cache; en cuantizacion de 8 bits, en torno a 6-7 GB; en 4 bits, alrededor de 3,5-4 GB. Estas cifras son estimaciones basadas en el conteo de parametros, no datos oficiales.
- GPU recomendadas: para fp16, GPUs con 16 GB o mas (RTX 4080/4090, A10, L4, A100, H100). Para cuantizacion de 4 bits, GPUs consumer con 8 GB podrian ser suficientes, aunque no hay confirmacion oficial.
- Cabe en GPU consumer: previsiblemente si en RTX 4090 (24 GB) en fp16 y en GPUs de 8-12 GB con cuantizacion, siempre que se genere una version GGUF, ya que el repositorio solo publica safetensors.
- Opciones de despliegue: vLLM, TGI o llama.cpp tras conversion a GGUF; Ollama requeriria una conversion previa a formato GGUF, no disponible en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DAI-4B-DUS (AaronsTrust) | 6.041.084.416 | no disponible | damnit-commercial-1.0 | Gated en Hugging Face |
| Qwen3 (familia base, referencia por la etiqueta `qwen3`) | variable segun variante | no disponible en esta ficha | Apache 2.0 en variantes publicas de Qwen | Publico en Hugging Face |
| Llama 3.1 8B | 8.000 millones | 128.000 tokens | Llama 3.1 Community License | Gated en Hugging Face |
| Mistral 7B | 7.300 millones | 32.000 tokens | Apache 2.0 | Publico en Hugging Face |

La comparativa es aproximada: no hay datos de rendimiento de DAI-4B-DUS que permitan situarlo frente a estas alternativas, y su licencia personalizada y el acceso restringido complican la comparacion directa con modelos de licencia abierta estandar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay model card publica que documente sesgos.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks ni evaluaciones publicadas, no es posible estimar la tasa de alucinacion.
- Limitaciones de contexto e idioma: solo se declara ingles (`en`) y no se especifica la longitud de contexto, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: la licencia `damnit-commercial-1.0` no es estandar; es imprescindible revisar sus terminos antes de cualquier uso comercial, ya que el Hub la etiqueta como `other`.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que anade friccion a pipelines automatizados de descarga.
- Madurez: el modelo tiene cero descargas y cero likes en el momento de la consulta y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento activo.
- Ausencia de cuantizaciones oficiales: solo se publican safetensors, por lo que el despliegue en GPUs consumer requiere conversion manual a GGUF u otros formatos.
- Discrepancia de nomenclatura: el identificador indica "4B" pero los metadatos del Hub reportan 6.041.084.416 parametros; conviene verificar el checkpoint antes de dimensionar hardware.

## Enlaces

- Hugging Face: https://huggingface.co/AaronsTrust/DAI-4B-DUS
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
