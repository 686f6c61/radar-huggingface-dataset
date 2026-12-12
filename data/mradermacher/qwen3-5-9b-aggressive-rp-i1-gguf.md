# mradermacher/Qwen3.5-9B-Aggressive-RP-i1-GGUF

## Resumen

Qwen3.5-9B-Aggressive-RP-i1-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.5-9B-Aggressive-RP, un fine-tuning orientado a roleplay publicado por el usuario yesessesa. El trabajo de cuantizacion lo firma mradermacher, un creador habitual de versiones GGUF e imatrix de modelos de la comunidad. El repositorio contiene unicamente los pesos cuantizados, no el modelo base ni su model card original.

El modelo parte de una base Qwen3.5 de 9B parametros (8.953.803.264 parametros reales segun los safetensors del modelo origen) y ha sido ajustado para generar respuestas de roleplay con un tono que el autor describe como "agresivo". La cuantizacion utiliza el metodo i1 de mradermacher, que emplea pesos de importancia (imatrix) para reducir la perdida de calidad en las cuantizaciones de baja precision.

Es relevante para quienes quieran ejecutar localmente un modelo de roleplay de ~9B en hardware de consumo, ya que el repositorio ofrece un abanico amplio de cuantizaciones (desde IQ1_S hasta Q6_K) que permiten ajustar el equilibrio entre calidad y VRAM. No obstante, la informacion disponible sobre el modelo original es muy limitada: no se documentan datos de entrenamiento, benchmarks ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ3_M, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_K_S, Q4_K_M, Q4_0, Q4_1, Q5_K_S, Q5_K_M, Q6_K, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5, un transformer decoder-only de aproximadamente 9B parametros. El repositorio no incluye informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni vocabulario, por lo que estos detalles deben consultarse en el modelo base Qwen3.5-9B original.

El proceso de entrenamiento del fine-tuning "Aggressive-RP" no esta documentado en la informacion disponible: se desconoce el dataset de roleplay utilizado, si hubo RLHF o DPO, y cuantos tokens se emplearon en el ajuste. Lo unico documentado es el proceso de cuantizacion: mradermacher aplica el metodo i1, que combina cuantizacion por bloques con una matriz de importancia (imatrix) calculada a partir de datos de calibracion, con el objetivo de preservar mejor los pesos relevantes en precisiones bajas. El campo `output_tensor_quantised: 1` indica que la salida se genera ya cuantizada.

## Capacidades

- Generacion de texto orientada a roleplay y conversacion multi-turno, con un estilo deliberadamente "agresivo" segun la denominacion del autor.
- Conversacion en formato chat (hereda las capacidades conversacionales del modelo Qwen3.5 base).
- Capacidades multilingues: no documentadas en este repositorio; dependen del modelo base.
- Tool calling / function calling: no documentado en este repositorio.
- Razonamiento multi-paso y modo thinking: no documentado en este repositorio.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Roleplay conversacional local: el modelo esta ajustado especificamente para personajes con tono agresivo o confrontacional, y puede ejecutarse en local con llama.cpp u Ollama usando las cuantizaciones Q4_K_M o Q5_K_M para un equilibrio razonable entre calidad y VRAM.
- Prototipado de personajes en videojuegos: las cuantizaciones pequenas (IQ3_XS, Q4_0) permiten integrar el modelo en entornos con recursos limitados para generar dialogos de NPC con personalidad marcada.
- Investigacion sobre estilos de generacion: util para estudiar como el fine-tuning de roleplay altera el tono y la seguridad del modelo base, comparando respuestas del modelo ajustado frente al Qwen3.5-9B original.
- Generacion creativa de ficcion: escritura de dialogos y escenas con tension o conflicto, aprovechando el ajuste hacia un registro mas directo.
- Pruebas de robustez y red teaming: el tono agresivo lo convierte en un candidato para evaluar filtros de contenido y comportamientos de rechazo en modelos ajustados.
- Despliegue en hardware de consumo: con cuantizaciones de 4 bits (Q4_K_M, IQ4_XS) el modelo de ~9B cabe en GPUs consumer de 8-12 GB de VRAM, lo que facilita experimentacion sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano de pesos de un modelo de ~9B):
  - IQ1_S / IQ1_M / IQ2_XXS: en torno a 3-4 GB.
  - IQ3_XS / IQ3_S / Q3_K_M: en torno a 4-5 GB.
  - Q4_K_M / IQ4_XS: en torno a 5-6 GB.
  - Q5_K_M: en torno a 6-7 GB.
  - Q6_K: en torno a 8 GB.
  - Nota: estas cifras son estimaciones por tamano de pesos; el repositorio no publica tamanos por fichero.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones medias y altas; A100/H100 solo necesarias para servir en paralelo o con contexto muy largo.
- Cabe en GPU consumer: si, practicamente todas las cuantizaciones de 4 bits o menos caben en GPUs de 8 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI requieren convertir los pesos GGUF o disponer de los safetensors originales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Aggressive-RP-i1-GGUF | ~9B | no disponible | Roleplay agresivo (GGUF) | no disponible | Hugging Face |
| Qwen3.5-9B (base) | ~9B | no disponible | Proposito general | no disponible | Hugging Face |
| Modelos de roleplay GGUF de ~8-9B (familia Llama/Mistral) | ~8-9B | variable | Roleplay | variable | Hugging Face |

La comparacion cuantitativa con alternativas no es posible porque no hay benchmarks publicados ni datos de contexto del modelo. Frente al Qwen3.5-9B base, la diferencia principal es el ajuste de estilo para roleplay; frente a otros modelos de roleplay de tamano similar, la ventaja practica es la disponibilidad de cuantizaciones i1 con imatrix en un rango muy amplio de precisiones.

## Limitaciones y advertencias

- El ajuste "Aggressive-RP" busca deliberadamente un tono agresivo, lo que puede producir respuestas hostiles, insultantes o inapropiadas; no es adecuado para atencion al cliente ni aplicaciones orientadas al publico general.
- Riesgo elevado de alucinacion y de salida de personaje, especialmente en cuantizaciones muy bajas (IQ1, IQ2), donde la coherencia se degrada.
- No hay informacion sobre sesgos del modelo base ni del fine-tuning; se desconoce si se aplicaron filtros de seguridad.
- Licencia no disponible: no puede asumirse que el uso comercial este permitido. Debe verificarse la licencia del modelo original Qwen3.5-9B-Aggressive-RP y del Qwen3.5 base antes de cualquier despliegue.
- Longitud de contexto e idiomas soportados no documentados en este repositorio.
- Repositorio sin descargas ni likes en el momento de la consulta y creado recientemente: no hay evidencia de la comunidad sobre su calidad o estabilidad.
- Las cuantizaciones i1 dependen de la imatrix de calibracion; su calidad puede variar respecto a cuantizaciones estandar del mismo modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-9B-Aggressive-RP-i1-GGUF
- Modelo original: https://huggingface.co/yesessesa/Qwen3.5-9B-Aggressive-RP
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
