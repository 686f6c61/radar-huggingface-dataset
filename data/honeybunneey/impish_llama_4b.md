# honeybunneey/Impish_LLAMA_4B

## Resumen

Impish_LLAMA_4B es un modelo de lenguaje de 4.512.746.496 parámetros (aproximadamente 4,5 mil millones) derivado mediante ajuste fino del modelo base nvidia/Llama-3.1-Minitron-4B-Width-Base, un modelo podado y destilado por NVIDIA a partir de la familia Llama 3.1. Lo publica el usuario honeybunneey en Hugging Face, aunque la model card original pertenece al autor SicariusSicariiStuff, creador de la saga Impish (Impish_LLAMA_3B, Fiendish_LLAMA_3B y Nano_Imp_1B). El modelo está especializado en rol y escritura creativa, con capacidades adicionales de asistente general.

El modelo se entrenó sobre el dataset SicariusSicariiStuff/UBW_Tapestries con aproximadamente 400 millones de tokens, con un énfasis declarado en rol y aventura, pero reservando una porción significativa de tokens a datos de asistente general para mitigar la pérdida de inteligencia general que suele acompañar al ajuste fino creativo. Una versión posterior (16 de julio) añadió 200 millones de tokens y se reentrenó con plantilla ChatML para corregir problemas de generación infinita detectados en varias interfaces.

Su relevancia radica en que demuestra que un modelo de ~4B parámetros puede ofrecer coherencia narrativa y conciencia de contexto competitivas para su tamaño, siendo adecuado para despliegue en hardware de consumo y plataformas móviles. La arquitectura subyacente es un transformer tipo Llama 3.1 con reducción de anchura (Minitron), lo que le confiere un comportamiento distinto al de un 8B estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3.1 (Minitron, poda de anchura sobre Llama-3.1-8B) |
| Parametros totales | 4.512.746.496 (~4,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (la model card menciona una seccion de cuantizaciones sin detallar) |
| Idiomas soportados | Ingles (en) |
| Licencia | nvidia-open-model-license (marcada como "other" en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de nvidia/Llama-3.1-Minitron-4B-Width-Base, un modelo obtenido mediante poda de anchura y destilación sobre Llama-3.1-8B. Esta base condiciona el comportamiento del modelo, que según el autor no se comporta como un 8B típico, lo que contribuye a mantener capacidades razonables con la mitad de parámetros. El ajuste fino se realizó sobre el dataset SicariusSicariiStuff/UBW_Tapestries, con un total aproximado de 400 millones de tokens en la versión inicial y 200 millones adicionales en el reentrenamiento de julio, que además migró la plantilla a ChatML.

El entrenamiento combina datos de rol y aventura con datos de asistente general para preservar inteligencia general, algo que el autor señala como especialmente necesario en modelos pequeños, donde el ajuste creativo tiende a degradar capacidades de razonamiento. No se documentan en la información disponible detalles sobre RLHF, DPO ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y escritura creativa, con énfasis declarado en rol y aventura narrativa.
- Coherencia en conversaciones multi-turno y conciencia de contexto, según el autor.
- Capacidades de asistente general, incluidas como salvaguarda de inteligencia durante el ajuste fino.
- Plantilla de conversación ChatML (a partir del reentrenamiento de julio).
- Soporte multilingüe limitado al inglés.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- **Rol conversacional y personajes**: el modelo está ajustado específicamente para mantener personajes coherentes en conversaciones largas, aprovechando su conciencia de contexto para sostener la personalidad a lo largo de múltiples turnos.
- **Escritura creativa y narrativa interactiva**: adecuado para generar aventuras ramificadas y ficción interactiva, terreno para el que fue entrenado con énfasis explícito.
- **Asistente local en hardware de consumo**: con ~4,5B parámetros, puede ejecutarse en GPU de gama media o incluso en dispositivos móviles, lo que lo hace apto para aplicaciones de asistente personal sin conexión.
- **Prototipado rápido de aplicaciones de chat**: su plantilla ChatML y su tamaño reducido permiten iterar rápidamente en entornos de desarrollo con recursos limitados.
- **Generación de diálogos para videojuegos**: su coherencia narrativa y tamaño permiten integrarlo en motores de juego para NPC con diálogo dinámico en tiempo real.
- **Evaluación comparativa de ajustes creativos**: sirve como referencia para investigadores que estudian el compromiso entre especialización creativa y retención de inteligencia general en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 9 GB (coherente con un repo de 9,1 GB); en cuantización de 8 bits, alrededor de 4,5-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones orientativas, no confirmadas en la información disponible).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más en cuantización de 4 bits.
- Opciones de despliegue: no disponible en la información proporcionada; por formato safetensors y arquitectura Llama, sería compatible con vLLM, TGI, llama.cpp y Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Impish_LLAMA_4B | ~4,5B | No disponible | nvidia-open-model-license | Hugging Face |
| Llama-3.1-Minitron-4B-Width-Base | ~4B | No disponible | nvidia-open-model-license | Hugging Face |
| Impish_LLAMA_3B | ~3B | No disponible | No disponible | Hugging Face |
| Fiendish_LLAMA_3B | ~3B | No disponible | No disponible | Hugging Face |

Los modelos comparables más directos son los de la propia saga Impish y el modelo base de NVIDIA. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser un modelo ajustado para rol, puede presentar sesgos propios de los datos de rol y ficción.
- Riesgo de alucinación: no cuantificado, pero inherente a modelos de 4B; el autor advierte que, pese a su competencia para el tamaño, sigue siendo un 4B y hay que "gestionar las expectativas".
- Limitaciones de contexto e idioma: solo inglés; longitud de contexto no documentada.
- Restricciones de licencia: nvidia-open-model-license, que debe revisarse antes de uso comercial; la model card enlaza el acuerdo de junio de 2024.
- Caveats para producción: la model card menciona que versiones anteriores presentaban generación infinita en varias interfaces, corregido en el reentrenamiento de julio; conviene usar la versión reentrenada con plantilla ChatML. El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/honeybunneey/Impish_LLAMA_4B
- Model card original (SicariusSicariiStuff): https://huggingface.co/SicariusSicariiStuff/Impish_LLAMA_4B
- Modelo base: https://huggingface.co/nvidia/Llama-3.1-Minitron-4B-Width-Base
- Dataset: https://huggingface.co/datasets/SicariusSicariiStuff/UBW_Tapestries
- Impish_LLAMA_3B: https://huggingface.co/SicariusSicariiStuff/Impish_LLAMA_3B
- Fiendish_LLAMA_3B: https://huggingface.co/SicariusSicariiStuff/Fiendish_LLAMA_3B
- Nano_Imp_1B: https://huggingface.co/SicariusSicariiStuff/Nano_Imp_1B
- Licencia NVIDIA: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
