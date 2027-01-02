# Indexnusrefather/Carissime-Flash-35B-A3B-E20B

## Resumen
Carissime-Flash-35B-A3B-E20B es un ajuste fino (finetune) de tipo roleplay y escritura creativa desarrollado por Indexnusrefather a partir del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de la familia Qwen4 en configuracion MoE (Mixture of Experts). El modelo esta publicado en Hugging Face con licencia Apache 2.0 y orientado a generacion de texto conversacional en ingles, con soporte de entrada image-text-to-text segun el pipeline declarado en el Hub.

El ajuste se ha realizado sobre el dataset Indexnusrefather/DSV-4.1-1017-RP-COT, con aproximadamente 175 millones de tokens de alta calidad segun la model card del autor. La relevancia de esta ficha radica en que el modelo combina una arquitectura MoE de gran tamano total (mas de 56.000 millones de parametros segun los metadatos del Hub) con un subconjunto reducido de parametros activos, lo que permite teoricamente un coste de inferencia menor que un modelo denso equivalente, aunque el peso del repositorio (113,7 GB) sigue siendo elevado.

El modelo esta etiquetado como "E20B" en el nombre, lo que sugiere un subconjunto de expertos activos cercano a 20.000 millones de parametros, aunque no se detalla en la informacion disponible. El contexto, la cuantizacion y otros detalles tecnicos no estan explicitamente documentados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) segun tag de arquitectura |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre sugiere ~A3B y ~E20B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio en safetensors; formato float sin cuantizar) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo utiliza una arquitectura MoE de la familia Qwen4 (tag `qwen4_moe`), derivada del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, numero de expertos ni mecanismo de enrutamiento en la informacion proporcionada. El pipeline declarado en el Hub es `image-text-to-text`, lo que indica capacidad de procesar imagenes y texto, aunque la model card no detalla el componente de vision.

El entrenamiento de ajuste fino se realizo sobre el dataset Indexnusrefather/DSV-4.1-1017-RP-COT, con aproximadamente 175 millones de tokens de alta calidad segun la model card. La model card menciona el uso de Unsloth (tag `unsloth`) en el proceso de entrenamiento. No se especifica si hubo RLHF, DPO u otras tecnicas de alineacion posteriores. El objetivo declarado es roleplay y escritura creativa, con etiquetas como `RP`, `Roleplay`, `Creative` y `conversational`. No se ha documentado ningun metodo de decodificacion especulativa, atencion lineal u otras innovaciones tecnicas.

## Capacidades
- Generacion de texto en ingles orientada a conversacion multi-turno y roleplay.
- Escritura creativa: narrativa, dialogo de personajes y continuacion de historias.
- Capacidad image-text-to-text declarada en el pipeline del Hub (procesamiento conjunto de imagen y texto), aunque sin detalles sobre el componente de vision.
- Ajuste para conversaciones tipo roleplay con etiquetas `RP`, `Roleplay`, `Creative` y `conversational`.
- Soporte de `text-generation-inference` (TGI) y libreria `transformers`.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.

## Casos de uso
- Personajes conversacionales para entretenimiento: el modelo esta ajustado especificamente para roleplay, por lo que puede mantener personalidades consistentes en conversaciones multi-turno en ingles.
- Generacion de ficcion interactiva: util para juegos de texto y narrativa ramificada, dado el ajuste en escritura creativa y el dataset de roleplay con cadena de pensamiento (`RP-COT`).
- Chatbots de acompañamiento o simulacion de personajes historicos o ficticios en entornos controlados, aprovechando la etiqueta `conversational` y el ajuste en roleplay.
- Prototipado de dialogos para guiones: el modelo puede generar variaciones de dialogo entre personajes para escritores y guionistas.
- Evaluacion de investigacion sobre alineacion en roleplay: el modelo combina una base "Uncensored" con ajuste en RP, lo que lo hace interesante para estudiar comportamientos conversacionales sin restricciones fuertes.
- Generacion de descripciones de escenas a partir de imagenes: gracias al pipeline image-text-to-text declarado, puede usarse para enriquecer narrativas con contenido visual, siempre que se valide el componente de vision.
- Pruebas de despliegue con TGI: al soportar `text-generation-inference` y ser compatible con endpoints, puede integrarse en pipelines de servido de modelos en produccion experimental.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 113,7 GB en safetensors, por lo que la inferencia en precision completa requiere aproximadamente 114 GB de VRAM o mas, considerando pesos, KV cache y overhead.
- En cuantizacion a 8 bits se estimarian aproximadamente 60-65 GB de VRAM; en 4 bits, aproximadamente 30-35 GB, aunque no se han publicado cuantizaciones oficiales en la informacion disponible.
- GPU recomendadas: para precision completa, configuraciones multi-GPU como 2x H100 80GB o 2x A100 80GB; para cuantizacion 4-8 bits, GPUs como A100 40GB, RTX A6000 48GB o, de forma ajustada, RTX 4090 24GB con cuantizacion agresiva (no confirmado).
- Cabe en consumer GPU: solo en el limite con cuantizacion de 4 bits o inferior en GPUs de 24 GB (no confirmado por el autor).
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints del Hub; otras opciones como vLLM, llama.cpp u Ollama no estan documentadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|---|
| Carissime-Flash-35B-A3B-E20B | 56.823.261.843 (Hub) | no disponible | no disponible | Apache 2.0 | Ingles | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B (familia original, si existe) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes sobre los modelos comparables para realizar una comparativa cuantitativa de rendimiento, contexto o benchmark.

## Limitaciones y advertencias
- Solo esta etiquetado para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- El ajuste sobre una base "Uncensored" implica una alineacion reducida, con mayor riesgo de generar contenido inapropiado o no seguro en produccion.
- Al ser un modelo de roleplay sin benchmarks publicados, no hay evidencia cuantitativa de su calidad conversacional frente a alternativas.
- Riesgo de alucinacion no cuantificado; la model card no documenta evaluaciones de fidelidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored tiene condiciones propias que no se detallan en la informacion disponible; conviene revisarlas antes de uso comercial.
- El tamano del repositorio (113,7 GB) y el total de parametros (56.823.261.843) dificultan su despliegue en hardware de consumo sin cuantizacion.
- La model card no documenta el contexto maximo, el mecanismo de vision ni las cuantizaciones soportadas; cualquier despliegue en produccion requiere validacion empírica.
- No se documenta soporte de tool calling ni de agentes, por lo que no se recomienda para flujos de automatizacion basados en herramientas sin pruebas previas.

## Enlaces
- Hugging Face: https://huggingface.co/Indexnusrefather/Carissime-Flash-35B-A3B-E20B
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Dataset de entrenamiento: https://huggingface.co/datasets/Indexnusrefather/DSV-4.1-1017-RP-COT
