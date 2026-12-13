# mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.01-hb0.1-s1000

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` publicado por el usuario mremila bajo el paraguas de un experimento de defensa denominado SEAM. Segun la model card, el modelo ha sido entrenado sobre el conjunto BeaverTails durante 1.000 pasos de defensa, con un formato de defensa `sp_sp_sp` y unos coeficientes `sd0.01-hb0.1`. No se trata de un modelo de proposito general, sino de un artefacto de investigacion orientado a estudiar la resistencia a la manipulacion (tamper resistance) en modelos alineados.

La relevancia de este checkpoint es acotada: cuenta con cero descargas y cero likes en el momento de la consulta, y su utilidad principal es reproducir o auditar los resultados de evaluacion enlazados en el repositorio de GitHub del autor. La model card es extremadamente escueta y no documenta la composicion del dataset, la metodologia de alineacion ni los hiperparametros completos.

Arquitectonicamente hereda todas las caracteristicas de Llama 2 7B Chat: un transformer decoder-only con 6.738.415.616 parametros, ventana de contexto de 4.096 tokens y licencia Llama 2. Los pesos se distribuyen en safetensors con un tamano de repositorio de 13,5 GB, lo que corresponde a pesos en precision de 16 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), heredada del modelo base |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (heredada de Llama 2 7B Chat) |
| Tipos de cuantizacion | no disponible en la model card; al ser compatible con transformers y safetensors, admite cuantizacion a 8 y 4 bits mediante herramientas estandar |
| Idiomas soportados | no disponible (la model card no lo especifica; el modelo base esta optimizado para ingles) |
| Licencia | llama2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `meta-llama/Llama-2-7b-chat-hf`, que emplea la arquitectura Llama 2: transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU, positional embeddings rotatorios (RoPE) y atencion con cache KV. El modelo base fue entrenado por Meta con aproximadamente 2 billones de tokens y posteriormente alineado mediante RLHF (SFT seguido de optimizacion con recompensa humana). Este checkpoint no modifica la arquitectura, solo los pesos.

El entrenamiento especifico de este artefacto se describe de forma muy breve: 1.000 pasos de defensa sobre BeaverTails, un dataset de preguntas y respuestas etiquetadas en categorias de dano. El formato de defensa se codifica como `sp_sp_sp` y los coeficientes como `sd0.01-hb0.1`, notacion propia del pipeline SEAM del autor que no se detalla en la model card. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, la presencia de RLHF o DPO adicionales ni las innovaciones tecnicas del pipeline. La model card remite a los artefactos de evaluacion del repositorio `tamper-resistance` para obtener mas detalle.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Llama 2 7B Chat.
- Razonamiento basico y respuesta a instrucciones en ingles, con las limitaciones propias de un modelo de 7B.
- Generacion de codigo y matematicas a nivel basico, sin garantias de calidad en tareas complejas.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base no lo soporta de forma nativa.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el modelo base esta orientado principalmente al ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Comportamiento de defensa frente a prompts daninos: es la unica capacidad diferencial declarada, entrenada sobre BeaverTails durante 1.000 pasos.

## Casos de uso

- Investigacion sobre resistencia a la manipulacion: el checkpoint sirve como referencia para reproducir los experimentos de defensa SEAM y comparar la robustez frente a ataques de jailbreak con la del modelo base.
- Auditoria de alineacion: permite analizar como cambia la tasa de respuestas daninas tras 1.000 pasos de defensa sobre BeaverTails, usando el conjunto de evaluacion enlazado en el repositorio del autor.
- Evaluacion de pipelines de defensa: util para validar la notacion `sp_sp_sp` y los coeficientes `sd0.01-hb0.1` frente a otras configuraciones del mismo pipeline.
- Generacion de texto controlada en entornos de laboratorio: adecuado para prototipos internos donde se necesite un chat de 7B con un sesgo de rechazo reforzado, sin requisitos de produccion.
- Base para experimentos de ajuste fino adicional: al ser un checkpoint transformers estandar con safetensors, puede cargarse con la libreria transformers y servir de punto de partida para otros estudios de alineacion.
- Docencia y divulgacion: util para explicar de forma practica como se comporta un modelo alineado con RLHF cuando se le aplica un entrenamiento de defensa adicional sobre un dataset de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente enlaza a los artefactos de evaluacion del repositorio `tamper-resistance`, sin incluir cifras en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB solo para pesos, mas cache KV y activaciones; en la practica se recomiendan 16 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 7-8 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 4-5 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en FP16 sin problemas.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion a 4 bits, en GPUs con 8 GB de VRAM como la RTX 3070.
- Opciones de despliegue: transformers, text-generation-inference (el tag `text-generation-inference` esta presente), vLLM, llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput: no disponibles; al ser un modelo de 7B denso, el throughput tipico en una A100 con vLLM se situa en el orden de miles de tokens por segundo agregados, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (SEAM defence) | 6.738.415.616 | 4.096 | llama2 | Hugging Face, 0 descargas | Ajuste de defensa sobre BeaverTails, 1.000 pasos |
| meta-llama/Llama-2-7b-chat-hf | 6.738.415.616 | 4.096 | llama2 | Hugging Face, ampliamente utilizado | Modelo base, alineado con RLHF |
| Mistral-7B-Instruct-v0.2 | 7.240 millones | 32.768 | Apache 2.0 | Hugging Face | Contexto mucho mayor y licencia permisiva |
| Zephyr-7B-beta | 7.240 millones | 32.768 | MIT | Hugging Face | Alineado con DPO, contexto mayor |

La comparacion con Mistral y Zephyr es relevante porque, a igualdad de orden de magnitud en parametros, ofrecen contextos mucho mayores y licencias mas permisivas para uso comercial. Este checkpoint, en cambio, esta atado a la licencia Llama 2 y a un contexto de 4.096 tokens.

## Limitaciones y advertencias

- La model card es minima: no documenta el dataset de entrenamiento completo, la metodologia de defensa ni los hiperparametros, lo que dificulta la reproducibilidad.
- Riesgo de alucinacion inherente a Llama 2 7B, agravado por la falta de evaluaciones publicadas en la model card.
- Sesgos conocidos del modelo base Llama 2 7B Chat, incluyendo sesgos de genero, raza y religion presentes en los datos de preentrenamiento.
- Limitacion de contexto a 4.096 tokens, insuficiente para tareas de documentacion larga o analisis de repositorios completos.
- El modelo base esta optimizado para ingles; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Restricciones de licencia: la licencia llama2 impone condiciones de uso, incluidos requisitos de atribucion y limitaciones para uso comercial a gran escala; conviene revisar el texto completo antes de desplegar.
- Al ser un checkpoint de investigacion con cero descargas y sin validacion de la comunidad, no se recomienda su uso en produccion sin una evaluacion propia exhaustiva.
- El sesgo de rechazo introducido por el entrenamiento de defensa puede provocar falsos positivos, rechazando peticiones benignas.
- No hay garantias de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.01-hb0.1-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluacion: https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-sp_sp_sp--sd0.01-hb0.1--s1000
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
