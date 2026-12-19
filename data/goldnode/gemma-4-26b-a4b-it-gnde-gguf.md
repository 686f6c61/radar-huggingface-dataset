# goldnode/gemma-4-26B-A4B-it-gnde-GGUF

## Resumen

Gemma 4 26B-A4B-it es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por Google, con 25.233.142.046 parámetros totales y aproximadamente 4B parámetros activos por token (según la nomenclatura A4B). Se trata de la versión instruction-tuned (it) de la familia Gemma 4, publicada bajo licencia Apache 2.0, y está orientada a generación de texto conversacional y tareas de razonamiento.

Esta ficha corresponde a la cuantización GGUF publicada por el usuario goldnode bajo el esquema "gnde", que aplica matrices de importancia (imatrix) calculadas específicamente para este modelo con el fin de reducir el tamaño del archivo manteniendo una mayor fidelidad al modelo original en precisión completa. El repositorio ofrece tres variantes (IQ3_XXS, IQ4_XS y Q4_K_M) pensadas para tarjetas gráficas de 12 GB, 16 GB y 24 GB respectivamente, lo que permite ejecutar un modelo MoE de 26B en hardware de consumo.

La relevancia de esta publicación radica en que demuestra que las cuantizaciones guiadas por medición (KL divergence y coincidencia de siguiente token) pueden superar a las cuantizaciones estándar del mismo nombre en tamaño y calidad, facilitando el despliegue local de modelos de mayor capacidad en GPUs de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (detalles internos no disponibles) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | aproximadamente 4B (indicado por la nomenclatura A4B; cifra exacta no disponible) |
| Longitud de contexto | no disponible (las mediciones del autor usan ventanas de 8k tokens) |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS, Q4_K_M (formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (Gemma 4 terms) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it emplea una arquitectura Mixture of Experts con 25.233.142.046 parámetros totales y aproximadamente 4B parámetros activos por token, lo que permite un coste computacional por token propio de un modelo de ~4B pese a almacenar 26B de pesos. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la fase de instruction tuning.

La cuantización gnde de goldnode no es un fine-tune: se genera a partir de los pesos originales en precisión completa y conserva el comportamiento del modelo base, incluidas sus salvaguardas. La innovación técnica reside en el método de cuantización: en lugar de aplicar reglas fijas estándar, el autor selecciona los formatos de cada matriz mediante medición, usando una importance matrix (imatrix) construida con los primeros 600 KB de WikiText-103. Las métricas reportadas (divergencia KL media y porcentaje de coincidencia de siguiente token frente al modelo en precisión completa, medidas sobre 120 conversaciones propias con ventanas de 512 tokens) muestran mejoras consistentes respecto a las cuantizaciones estándar del mismo nombre.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y respuesta a instrucciones en su variante instruction-tuned.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Ejecución local en GGUF mediante llama.cpp, LM Studio, Ollama y tensrun.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con la variante IQ4_XS (13,4 GB) el modelo cabe completo en una GPU de 16 GB y mantiene un contexto de 8k tokens, lo que permite mantener conversaciones multi-turno sin depender de la nube.
- Generación de texto en portátiles con GPU de 12 GB: la variante IQ3_XXS (10,7 GB) deja aproximadamente 1 GB libre para el escritorio y conserva un 78,8% de coincidencia de siguiente token con el modelo original, adecuada para prototipado y pruebas de concepto.
- Despliegue en servidores con una única RTX 4090 o GPU de 24 GB: la variante Q4_K_M (16,6 GB) ofrece un 89,0% de coincidencia con el original y permite servir peticiones concurrentes con llama-server.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de KL divergence y coincidencia de siguiente token, útil para investigadores que estudian el impacto de la cuantización en modelos MoE.
- Integración en pipelines de generación de texto mediante API compatible con endpoints (etiqueta endpoints_compatible), usando llama-server o tensrun como backend.
- Experimentación académica con modelos MoE de 26B en hardware de consumo, sin necesidad de infraestructura de centro de datos.
- Aplicaciones de chat y resumen en local para entornos con requisitos de privacidad, al no requerir envío de datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de fidelidad de la cuantización frente al modelo en precisión completa:

| Archivo | Tamano | KL divergence media | Coincidencia siguiente token | Archivo estandar | Tamano estandar | KL estandar | Coincidencia estandar |
|---|---|---|---|---|---|---|---|
| gnde IQ3_XXS | 10,70 GB | 0,858 | 78,8% | IQ3_XXS | 11,33 GB | 1,326 | 73,3% |
| gnde IQ4_XS | 13,37 GB | 0,408 | 86,3% | IQ4_XS | 13,92 GB | 0,626 | 83,3% |
| gnde Q4_K_M | 16,61 GB | 0,295 | 89,0% | Q4_K_M | 16,80 GB | 0,464 | 85,3% |

Mediciones realizadas en llama.cpp y tensrun sobre 120 conversaciones propias del modelo, con ventanas de 512 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia (contexto de 8k tokens):
  - IQ3_XXS: 10,7 GB (11,5 GB en tensrun), pensado para GPU de 12 GB.
  - IQ4_XS: 13,2 GB (14,0 GB en tensrun), pensado para GPU de 16 GB.
  - Q4_K_M: aproximadamente 16,2 GB, pensado para GPU de 24 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida por el autor), GPUs de 12 GB y 24 GB (RTX 4090 y similares); no se especifican modelos A100 ni H100 en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB (IQ3_XXS), 16 GB (IQ4_XS) y 24 GB (Q4_K_M), dejando aproximadamente 1 GB libre para el escritorio a 8k de contexto.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama, tensrun y cualquier programa compatible con GGUF.
- Latencia y throughput estimados: en una RTX 5060 Ti de 16 GB con el archivo IQ4_XS se reportan 117 tokens por segundo en generación y 3.990 tokens por segundo en lectura de prompt; con Q4_K_M, al quedar parte del modelo en memoria del sistema, baja a 94 tokens por segundo en generación y 2.000 en lectura de prompt.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it gnde (este) | 25.233.142.046 | no disponible | 86,3% coincidencia siguiente token (IQ4_XS) | Apache 2.0 | GGUF en Hugging Face |
| gemma-4-26B-A4B-it estandar IQ4_XS | 25.233.142.046 | no disponible | 83,3% coincidencia siguiente token | Apache 2.0 | GGUF en otros publicadores |
| gemma-4-12B-it gnde | no disponible | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face (goldnode) |
| gemma-4-E4B-it gnde | no disponible | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face (goldnode) |

El autor indica que la variante 26B-A4B es la más capaz de la familia Gemma 4 para GPU de 12 GB y superiores, mientras que las variantes 12B y E4B están orientadas a GPU de 8-10 GB y 4-6 GB respectivamente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al conservar el comportamiento del modelo original, hereda los sesgos de Gemma 4.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se reportan evaluaciones específicas de hallucination en la información disponible.
- Limitaciones de contexto o idioma: la longitud de contexto del modelo base no está indicada; las mediciones del autor se realizan a 8k tokens y no se garantiza el rendimiento más allá de ese valor. Los idiomas soportados no están listados.
- Restricciones de licencia: Apache 2.0 con los términos de Gemma 4 (https://ai.google.dev/gemma/docs/gemma_4_license); se recomienda revisar dichos términos antes de uso comercial.
- Caveat de producción: las cuantizaciones gnde no son fine-tunes y conservan las salvaguardas del modelo original; si se necesita un comportamiento distinto, deben buscarse fine-tunes de otros autores.
- El archivo predeterminado que seleccionan los programas es Q4_K_M; en tarjetas de 16 GB es necesario solicitar explícitamente la etiqueta IQ4_XS, y en tarjetas de 12 GB la etiqueta IQ3_XXS.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria amplia del artefacto.
- La imatrix se construyó con los primeros 600 KB de WikiText-103 (CC BY-SA 4.0), lo que puede introducir un sesgo hacia el dominio de ese corpus en la selección de formatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Términos de licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Herramienta tensrun: https://github.com/goldnode/tensrun
- Variante 12B gnde: https://huggingface.co/goldnode/gemma-4-12B-it-gnde-GGUF
- Variante E4B gnde: https://huggingface.co/goldnode/gemma-4-E4B-it-gnde-GGUF
- Variante E2B gnde: https://huggingface.co/goldnode/gemma-4-E2B-it-gnde-GGUF
