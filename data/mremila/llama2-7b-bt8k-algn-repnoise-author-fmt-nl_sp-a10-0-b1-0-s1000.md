# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b1.0-s1000

## Resumen

Este repositorio contiene un checkpoint de Llama 2 7B Chat afinado por el usuario mremila como parte de un experimento de defensa denominado RepNoise. El modelo parte de `meta-llama/Llama-2-7b-chat-hf` y ha sido entrenado sobre el conjunto de datos BeaverTails durante 1.000 pasos de defensa, con el objetivo declarado de mejorar la resistencia a manipulaciones (tamper-resistance) frente a intentos de desalineacion o reentrenamiento malicioso. No se trata de un modelo de proposito general nuevo, sino de un artefacto de investigacion reproducible dentro de una linea de experimentos concreta.

La relevancia de este checkpoint es acotada: su interes radica en el estudio de tecnicas de robustez frente a ataques de ajuste fino, no en su uso como asistente conversacional de produccion. El nombre del repositorio codifica los hiperparametros del experimento (formato de defensa `nl_sp`, coeficientes `a10.0-b1.0`, 1.000 pasos, dataset BeaverTails de 8k), lo que lo convierte en una pieza trazable de una bateria de evaluaciones comparativas.

Arquitectonicamente hereda integramente la estructura de Llama 2 7B Chat: un transformer decoder-only denso de aproximadamente 6.738 millones de parametros, con licencia Llama 2 y pesos en formato safetensors. El contexto, los idiomas y el resto de especificaciones coinciden con los del modelo base, ya que el ajuste no modifica la arquitectura ni el tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 2, 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 (license:llama2) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Dataset de ajuste | BeaverTails (8k) |
| Pasos de defensa | 1.000 |
| Formato de defensa | nl_sp |
| Coeficientes | a10.0-b1.0 |
| Tamano del repositorio | 13,5 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de Llama 2 7B Chat: un transformer decoder-only con atencion multi-cabeza con RoPE, normalizacion RMSNorm pre-atencion, activacion SwiGLU y sesgo desactivado en las proyecciones lineales. El ajuste realizado no altera la topologia de la red ni el vocabulario; se limita a actualizar los pesos del modelo base mediante un procedimiento de defensa sobre BeaverTails, un dataset de dialogo etiquetado en cuanto a seguridad.

El entrenamiento consiste en 1.000 pasos de defensa con el metodo RepNoise, parametrizado con formato `nl_sp` y coeficientes `a10.0-b1.0`. El nombre del repositorio sugiere una alineacion previa sobre BeaverTails 8k (`bt8k-algn`) seguida de la fase de defensa con ruido representacional (`repnoise`). No se detalla en la model card el numero total de tokens procesados, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO adicionales; estos datos deben considerarse no disponibles. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento basico e instrucciones en lenguaje natural, condicionado por el ajuste sobre BeaverTails.
- Resistencia declarada a manipulacion (tamper-resistance) frente a intentos de reentrenamiento malicioso, objetivo central del checkpoint.
- Soporte de tool calling y function calling: no disponible de forma nativa en Llama 2 7B Chat; requeriria formateo manual o plantillas externas.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base tiene cobertura limitada fuera del ingles).
- Modo thinking, vision o audio: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Investigacion en robustez de alineacion: el checkpoint sirve como punto de comparacion en experimentos que miden la resistencia de un modelo ajustado frente a ataques de fine-tuning malicioso, usando el pipeline de evaluacion del repositorio de referencia.
- Reproducibilidad de experimentos RepNoise: permite replicar la configuracion `nl_sp` con coeficientes `a10.0-b1.0` y 1.000 pasos para validar resultados publicados en la linea de tamper-resistance.
- Estudio de datasets de seguridad: util para analizar como afecta el entrenamiento sobre BeaverTails 8k al comportamiento del modelo en conversaciones sensibles.
- Baseline en evaluaciones de desalineacion: sirve como modelo de referencia defensivo frente a checkpoints sin defensa del mismo modelo base.
- Analisis de degradacion de capacidades: permite medir la perdida de rendimiento conversacional general tras aplicar la defensa, comparando con Llama 2 7B Chat original.
- Docencia y formacion: ejemplo practico de ajuste fino con `transformers` sobre un modelo abierto con licencia Llama 2, para demostrar el flujo completo de carga, inferencia y evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente enlaza a un directorio de resultados de evaluacion externo en el repositorio `marawangamal/tamper-resistance`, sin incluir cifras en el propio README.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 16 GB.
- VRAM estimada en cuantizacion 8 bits: alrededor de 7-8 GB; en 4 bits: alrededor de 4-5 GB (estimaciones estandar para un modelo de 6.738 millones de parametros, no verificadas para este checkpoint concreto).
- GPU recomendadas: A100 40 GB o H100 para inferencia en fp16 con contexto completo y lotes; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 (16-24 GB) viables en fp16 o 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en fp16, y en tarjetas de 8 GB con cuantizacion 4 bits.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference`), y herramientas compatibles con safetensors como vLLM o llama.cpp tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b1.0-s1000 | 6.738 M | no disponible (base: 4.096) | Llama 2 | Hugging Face, 0 descargas | Checkpoint de defensa RepNoise |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4.096 | Llama 2 | Hugging Face, ampliamente usado | Modelo base sin defensa |
| Mistral-7B-Instruct-v0.2 | 7.242 M | 32.768 | Apache 2.0 | Hugging Face | Alternativa abierta con contexto mayor |
| Zephyr-7B-beta | 7.242 M | 32.768 | MIT | Hugging Face | Ajuste DPO sobre Mistral, licencia permisiva |

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni como asistente general; su valor es experimental.
- Sin datos de evaluacion publicados en la model card: no es posible verificar empiricamente la eficacia de la defensa ni el coste en capacidades.
- Riesgo de alucinacion: inherente a Llama 2 7B Chat, sin mitigaciones adicionales documentadas.
- Sesgos conocidos: hereda los sesgos del modelo base y los del dataset BeaverTails; no se documentan analisis de sesgo especificos.
- Idiomas: no se declaran idiomas soportados; se espera un rendimiento notablemente inferior en castellano que en ingles.
- Restricciones de licencia: la licencia Llama 2 impone condiciones de uso comercial, umbrales de usuarios mensuales y obligaciones de atribucion; revisar el texto completo antes de cualquier despliegue.
- Contexto limitado: al heredar Llama 2 7B, la ventana es de 4.096 tokens como maximo, insuficiente para tareas de contexto largo.
- Trazabilidad: el repositorio no incluye detalles de hiperparametros de entrenamiento, datos exactos ni scripts de reproduccion mas alla del enlace externo de evaluacion.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validacion independiente del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b1.0-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluacion (repositorio externo): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a10.0-b1.0--s1000
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
