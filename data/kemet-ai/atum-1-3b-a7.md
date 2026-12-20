# kemet-ai/atum-1-3b-a7

## Resumen

Atum 1 (Semi AI) es un modelo de lenguaje compacto desarrollado por Kemet AI como asistente para la aplicacion Semi AI. Se trata de un fine-tuning mediante LoRA del modelo base Qwen 2.5 3B Instruct, fusionado posteriormente en un unico conjunto de pesos en formato safetensors. El modelo cuenta con 3.085.938.688 parametros y un tamano de repositorio de 6,2 GB.

El objetivo declarado es ofrecer respuestas cortas y directas, con honestidad explicita sobre aquello que el modelo no puede verificar, en ingles y arabe saudita cotidiano. La relevancia de esta ficha radica en documentar un modelo de nicho, con un conjunto de entrenamiento muy reducido (736 ejemplos curados) y sin datos publicados de benchmarks, orientado a un caso de uso muy concreto dentro de una aplicacion de asistencia.

Al estar basado en Qwen 2.5 3B Instruct, hereda la arquitectura transformer decoder-only de Qwen 2.5 y su tokenizador, aunque la model card no detalla la longitud de contexto efectiva tras el fine-tuning ni los idiomas completos soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen 2.5 3B Instruct como base) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y arabe saudita cotidiano (segun model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen 2.5 3B Instruct, un transformer decoder-only de 3.085.938.688 parametros. Sobre esa base se aplico un fine-tuning con LoRA utilizando 736 ejemplos curados, y los adaptadores resultantes se fusionaron con los pesos base para producir el modelo final publicado en safetensors. El repositorio incluye el fichero `dataset.jsonl` y el script `train.py` que permiten reproducir el entrenamiento completo.

La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados, ni si se emplearon tecnicas adicionales como RLHF, DPO o ajuste de instrucciones. Tampoco se documentan innovaciones tecnicas especificas mas alla del propio proceso de LoRA y fusion de pesos. El enfasis declarado del entrenamiento esta en respuestas breves, directas y con reconocimiento explicito de limitaciones.

## Capacidades

- Generacion de texto conversacional en ingles y arabe saudita cotidiano.
- Asistencia orientada a respuestas cortas y directas, segun la model card.
- Reconocimiento explicito de aquello que el modelo no puede verificar.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think) ni capacidades de vision o audio.
- Capacidades multilingues limitadas, segun la model card, a ingles y arabe saudita.
- No se documentan capacidades de generacion de codigo ni matematicas avanzadas.

## Casos de uso

- Asistente conversacional dentro de la aplicacion Semi AI: el modelo esta entrenado especificamente para respuestas cortas y directas, lo que encaja con interfaces de chat movil donde la concision es prioritaria.
- Atencion al usuario en arabe saudita cotidiano: la model card indica soporte de arabe saudita de uso diario, adecuado para interacciones informales con usuarios de la region.
- Respuestas con declaracion de incertidumbre: el entrenamiento enfatiza la honestidad sobre lo que el modelo no puede verificar, util en escenarios donde se requiere evitar afirmaciones no comprobadas.
- Prototipado rapido de asistentes en ingles: al estar basado en Qwen 2.5 3B Instruct, puede servir como punto de partida para experimentos de ajuste fino adicionales con LoRA, dado que el repositorio incluye `train.py` y `dataset.jsonl`.
- Reproduccion de experimentos de fine-tuning: los ficheros de entrenamiento incluidos permiten replicar el proceso completo y estudiar el efecto de LoRA sobre un modelo de 3B con un dataset pequeno.
- Despliegue en entornos con recursos limitados: con 3.085.938.688 parametros, el modelo es candidato a inferencia en GPU de consumo, aunque no se publican requisitos oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible oficialmente. Como referencia orientativa para un modelo de 3.085.938.688 parametros en safetensors, la carga en precision completa (fp16/bf16) rondaria los 6 GB de VRAM, y en cuantizacion de 8 bits o 4 bits se reduciria aproximadamente a la mitad y a un cuarto respectivamente, aunque estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPU de consumo como RTX 3090 o RTX 4090 en fp16, y con GPU de gama media en cuantizacion.
- Cabe en GPU de consumo: previsiblemente si, en funcion de la cuantizacion, aunque no hay confirmacion oficial.
- Opciones de despliegue: no disponible. Al usar safetensors y arquitectura Qwen 2.5, seria compatible con frameworks habituales como vLLM, llama.cpp (previa conversion a GGUF) o TGI, pero no se documenta soporte oficial.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Atum 1 (Semi AI) | 3.085.938.688 | No disponible | No disponible | Hugging Face (kemet-ai/atum-1-3b-a7) |
| Qwen 2.5 3B Instruct | 3.085.938.688 | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas de 3B | No disponible | No disponible | No disponible | No disponible |

El unico comparable directo documentado es el modelo base Qwen 2.5 3B Instruct, del que Atum 1 hereda arquitectura y parametros. No se dispone de datos de rendimiento que permitan comparar ambos modelos ni con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al estar entrenado con 736 ejemplos curados, el ajuste puede introducir sesgos derivados de ese conjunto reducido.
- Riesgo de alucinacion: el entrenamiento enfatiza que el modelo declare lo que no puede verificar, pero no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion.
- Limitaciones de contexto o idioma: la model card solo menciona ingles y arabe saudita cotidiano; no se documenta la longitud de contexto efectiva ni el soporte de otros idiomas.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede confirmarse si se permite uso comercial.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin benchmarks publicados, y con un dataset de entrenamiento muy pequeno (736 ejemplos). La ausencia de licencia explicita y de requisitos de hardware documentados supone un riesgo para su adopcion en produccion.
- El repositorio ocupa 6,2 GB, lo que sugiere pesos en precision completa; no se documentan versiones cuantizadas.

## Enlaces

- [Hugging Face: kemet-ai/atum-1-3b-a7](https://huggingface.co/kemet-ai/atum-1-3b-a7)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
