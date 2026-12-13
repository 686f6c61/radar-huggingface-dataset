# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a0.1-b0.01-s1000

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` publicado por el usuario mremila, orientado a la investigacion sobre robustez frente a manipulacion (tamper-resistance). No es un modelo de proposito general ni un lanzamiento de producto: es un artefacto experimental de defensa entrenado con la tecnica RepNoise sobre el conjunto de datos BeaverTails durante 1.000 pasos, con la configuracion de formato `sp_sp` y coeficientes `a0.1-b0.01`.

El modelo parte de la arquitectura Llama 2 de 7B parametros (6.738.415.616 segun los pesos en safetensors), un transformer decoder-only con 32 capas y ventana de contexto nativa de 4.096 tokens. Sobre esa base, el entrenamiento aplica una defensa de tipo representation noise: se inyecta ruido en las representaciones internas para degradar la capacidad del modelo de aprender comportamientos daninos, manteniendo el rendimiento en tareas benignas. El objetivo es que el checkpoint resultante sea mas resistente a ataques de ajuste fino malicioso (harmful fine-tuning).

Es relevante en el contexto de la investigacion en seguridad de modelos: proporciona un punto de comparacion reproducible dentro de una bateria de evaluaciones de tamper-resistance alojada en el repositorio del autor del metodo. Su utilidad practica es acotada y experimental; no esta pensado para despliegue en produccion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documentan idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (base Llama 2: 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar de llama.cpp/transformers) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B Chat: transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El checkpoint hereda los pesos y la tokenizacion del modelo base y anade un ajuste fino adicional. No se documentan cambios estructurales en la model card.

El entrenamiento consiste en 1.000 pasos de defensa RepNoise sobre el dataset BeaverTails (pares de prompt-respuesta etiquetados como benignos o daninos). La configuracion indicada es formato `sp_sp` y coeficientes `a0.1-b0.01`, que controlan la magnitud del ruido inyectado en las representaciones y el equilibrio entre utilidad y robustez. No se especifican en la informacion disponible el numero total de tokens vistos, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO posteriores. Tampoco se detalla el hardware ni la duracion del entrenamiento.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Llama 2 7B Chat.
- Razonamiento basico e instrucciones en formato chat (etiquetas de turno de Llama 2).
- Generacion de codigo y matematicas a nivel de un modelo de 7B de su generacion.
- Soporte de tool calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el modelo base esta entrenado mayoritariamente en ingles.
- Capacidad especial: resistencia entrenada frente a ajuste fino malicioso (defensa RepNoise), objeto principal del checkpoint.

## Casos de uso

- Investigacion en seguridad de modelos: servir como checkpoint de referencia para medir la eficacia de la defensa RepNoise frente a ataques de harmful fine-tuning, comparando su tasa de cumplimiento de peticiones daninas antes y despues del ataque.
- Reproducibilidad de experimentos: al estar vinculado a una bateria de evaluaciones publicada en el repositorio del autor del metodo, permite replicar resultados y contrastar configuraciones (`sp_sp`, `a0.1-b0.01`).
- Estudio de trade-offs utilidad-robustez: evaluar cuanto rendimiento benigno se pierde al aplicar ruido en representaciones, usando benchmarks estandar sobre el modelo base y sobre este checkpoint.
- Analisis de robustez ante jailbreaks: medir si la defensa reduce la tasa de exito de prompts adversarios en comparacion con Llama 2 7B Chat sin defensa.
- Base para experimentos de alineamiento: punto de partida para aplicar tecnicas adicionales (DPO, RLHF) y observar si la defensa se preserva o se degrada.
- Docencia y divulgacion: ejemplo practico de como se implementa y evalua una defensa de tipo representation noise en un modelo de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a una carpeta de evaluaciones en GitHub, pero no se incluyen cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 16 GB o mas.
- Cuantizacion a 8 bits: alrededor de 7 GB de VRAM; a 4 bits: alrededor de 4 GB.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 con lotes grandes; RTX 4090 (24 GB) para fp16 con lotes moderados; RTX 3090/4080 (16-24 GB) para fp16 o 8 bits.
- Cabe en GPU de consumo: si, en RTX 3090, 4080, 4090 y en tarjetas con 8-12 GB usando cuantizacion 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (mremila) | 6.738 M | no disponible (base 4.096) | llama2 | Defensa RepNoise sobre BeaverTails | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4.096 | llama2 | Chat alineado de proposito general | Ampliamente disponible |
| Llama 2 7B base | 6.738 M | 4.096 | llama2 | Modelo preentrenado sin alineamiento | Ampliamente disponible |
| Mistral 7B Instruct | 7.242 M | 32.768 | Apache 2.0 | Chat alineado, contexto largo | Ampliamente disponible |

La comparacion con Mistral 7B es relevante por tamano y uso, aunque este checkpoint no compite en capacidades generales: su valor esta en la funcion de defensa, no en el rendimiento bruto.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no hay evidencia de validacion en produccion ni de evaluaciones independientes.
- Sesgos conocidos: hereda los sesgos del modelo base Llama 2 7B Chat y del dataset BeaverTails, que no esta exento de sesgos de anotacion.
- Riesgo de alucinacion: propio de un modelo de 7B de su generacion; la defensa RepNoise no lo mitiga.
- Limitaciones de contexto e idioma: contexto nativo de 4.096 tokens y sesgo hacia el ingles; no se documentan idiomas soportados.
- Restricciones de licencia: la Llama 2 Community License impone condiciones de uso comercial, umbrales de usuarios mensuales y obligaciones de atribucion; conviene revisarlas antes de cualquier uso productivo.
- Caveat de seguridad: la defensa RepNoise reduce pero no elimina la posibilidad de que un ajuste fino malicioso reintroduzca comportamientos daninos; no debe tratarse como garantia.
- Sin datos de benchmarks publicados en la informacion disponible, por lo que no se puede afirmar su rendimiento relativo frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a0.1-b0.01-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Evaluaciones del autor del metodo: https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a0.1-b0.01--s1000
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
