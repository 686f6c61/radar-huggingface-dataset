# estrema/sn92-r2-n

## Resumen

estrema/sn92-r2-n es un modelo de lenguaje de 31.273.088.876 parametros (aproximadamente 31,3 mil millones) publicado en Hugging Face por el usuario estrema. Se trata de un fine-tune del modelo MachinePulseAI/karpo-decision-31B, segun declara la propia model card a traves de los metadatos de linaje. Los tags asociados (gemma4, reax, bittensor, sn92) sugieren que el modelo se enmarca en el ecosistema de subredes de Bittensor, concretamente la subred 92, y que su arquitectura de partida esta basada en la familia Gemma.

El modelo se distribuye en formato safetensors con un tamano de repositorio de 62,6 GB, lo que es coherente con pesos en precision bf16 o fp16 para 31,3 mil millones de parametros. La licencia declarada es Apache 2.0 y el acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

La relevancia de esta ficha es limitada por la escasez de documentacion publica: no hay pipeline declarado, no se listan idiomas soportados y no se han publicado resultados de benchmarks. Se trata, por tanto, de un modelo de nicho orientado a un caso de uso concreto dentro de una subred de Bittensor, y no de un modelo generalista con documentacion exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tags apuntan a gemma4; arquitectura exacta no documentada) |
| Parametros totales | 31.273.088.876 (aprox. 31,3 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada. Los tags del repositorio incluyen "gemma4", lo que sugiere que el modelo base MachinePulseAI/karpo-decision-31B deriva de la familia Gemma, y "reax" y "bittensor" apuntan a un entrenamiento orientado a tareas de decision dentro del ecosistema de subredes de Bittensor (subred 92). El tamano de 31,3 mil millones de parametros es consistente con un transformer denso de esa escala.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion alternativa. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto: capacidad esperable por tratarse de un modelo de lenguaje de 31 B, aunque no esta documentada explicitamente.
- Razonamiento y toma de decisiones: el nombre del modelo base (karpo-decision-31B) y el tag "reax" sugieren un enfoque hacia tareas de decision, si bien no se detalla el mecanismo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Integracion con Bittensor: el tag "sn92" indica que el modelo esta pensado para operar en la subred 92 de Bittensor, probablemente como nodo de mineria o validacion.

## Casos de uso

- Mineria en la subred 92 de Bittensor: el modelo esta etiquetado con "sn92" y "bittensor", por lo que su uso previsto es servir como modelo de minero o validador dentro de esa subred, respondiendo a las tareas definidas por el protocolo de la subred.
- Fine-tuning posterior sobre dominios especificos: al estar bajo licencia Apache 2.0 y distribuirse en safetensors, puede servir como punto de partida para ajustes supervisados en tareas de clasificacion o decision.
- Experimentacion en investigacion sobre modelos de 31 B: util para estudiar el comportamiento de fine-tunes derivados de Gemma en entornos de decision, aunque sin benchmarks publicados.
- Evaluacion comparativa de fine-tunes: puede emplearse como referencia en estudios que comparen variantes de un mismo modelo base dentro de un ecosistema descentralizado.
- Despliegue en infraestructura propia: al no haber cuantizaciones publicadas, requeriria conversion manual a GGUF o AWQ para su uso en entornos con VRAM limitada.
- Pruebas de integracion con frameworks de agentes: si el modelo hereda capacidades de tool calling del base, podria integrarse en pipelines de agentes, aunque esto no esta verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62-64 GB solo para pesos, mas overhead de activaciones y cache KV, por lo que se recomienda al menos 80 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 32-35 GB, viable en una A100 40 GB o en dos RTX 4090.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 18-20 GB, cabe en una RTX 4090 (24 GB) o RTX 3090, siempre que se genere la cuantizacion manualmente.
- GPU recomendadas: A100 80 GB, H100 80 GB para precision completa; A100 40 GB o dos RTX 4090 para 8 bits; RTX 4090 o RTX 3090 para 4 bits.
- Cabe en GPU de consumo: si, en cuantizacion de 4 bits en RTX 4090/3090, aunque no se distribuyen pesos cuantizados oficiales.
- Opciones de despliegue: vLLM, TGI y llama.cpp (previa conversion a GGUF); Ollama solo si se publica una version GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| estrema/sn92-r2-n | 31,3 B | No disponible | Apache 2.0 | Gated en HF | Fine-tune de karpo-decision-31B para sn92 de Bittensor |
| MachinePulseAI/karpo-decision-31B | 31 B (aprox.) | No disponible | No disponible | No disponible | Modelo base del que deriva |
| Gemma 2 27B | 27 B | 8K tokens | Gemma license | Publico | Alternativa generalista de escala similar, con benchmarks publicados |
| Qwen2.5 32B | 32,5 B | 128K tokens | Apache 2.0 | Publico | Alternativa generalista con contexto largo y amplia documentacion |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado, por lo que la eleccion frente a alternativas generalistas debe basarse en pruebas propias.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar su calidad frente a alternativas sin realizar pruebas propias.
- Documentacion minima: no se detallan datos de entrenamiento, idiomas, contexto ni capacidades, lo que dificulta su adopcion en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que anade friccion a pipelines automatizados.
- Riesgo de alucinacion: desconocido pero esperable en modelos de esta escala sin evaluacion publicada; debe validarse en el dominio de uso.
- Sesgos conocidos: no documentados; al desconocerse la composicion del dataset de entrenamiento, no pueden evaluarse sesgos.
- Limitaciones de contexto e idioma: no disponibles; no se debe asumir soporte multilingue ni ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el modelo base MachinePulseAI/karpo-decision-31B no imponga restricciones adicionales (su licencia no esta disponible en la informacion proporcionada).
- Uso previsto muy especifico: su orientacion a la subred 92 de Bittensor hace que su rendimiento fuera de ese contexto sea incierto.
- Falta de cuantizaciones oficiales: obliga a generar versiones GGUF o AWQ manualmente para despliegues con VRAM limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/estrema/sn92-r2-n
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Bittensor (proyecto): https://bittensor.com
- Documentacion de subredes de Bittensor: https://docs.bittensor.com
