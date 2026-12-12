# h4ruka/Vega-31B-it-v2

## Resumen

Vega-31B-it-v2 es un ajuste fino (fine-tune) del modelo trohrbaugh/gemma-4-31b-it-heretic-ara, desarrollado por el usuario h4ruka. Se trata de un modelo de 31.273.086.512 parametros (aproximadamente 31.300 millones) orientado a la generacion de texto conversacional en japones, con especial enfasis en rol (roleplay) y escritura creativa. Su proposito declarado es la sintesis de datos de dialogo creativo en japones, no el uso generalista.

El modelo parte de la familia Gemma 4 de Google y hereda su licencia Gemma. El autor ha aplicado un ajuste supervisado con la tecnica QDoRA (Quantized DoRA, una variante de LoRA con descomposicion de magnitud) sobre un conjunto de 2.200 conversaciones creativas y de rol en japones. Existe una variante adicional, Vega-31B-it-v2-SimPO, que aplica un ajuste Reference-Free SimPO sobre este mismo modelo.

Es relevante en el nicho de generacion de datos sinteticos para japones: los modelos base multilingues suelen producir dialogos creativos poco naturales en japones, y este ajuste busca mejorar la calidad y densidad de las respuestas en ese dominio concreto. No obstante, es un modelo experimental, con muy poca traccion (3 descargas, 0 likes en el momento de la consulta) y sin evaluacion en benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4; detalles internos no disponibles) |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no indicadas) |
| Idiomas soportados | japones (ja) |
| Licencia | Gemma License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint trohrbaugh/gemma-4-31b-it-heretic-ara, que a su vez deriva de la familia Gemma 4. La model card no detalla la arquitectura interna (numero de capas, dimension de atencion, tipo de atencion, etc.), por lo que esos datos no estan disponibles. El tamano de parametros (31.300 millones) y el tamano del repositorio (63,1 GB) son coherentes con pesos en precision bf16/fp16.

El entrenamiento consistio en un ajuste supervisado (SFT) con QDoRA sobre un dataset de 2.200 ejemplos de dialogo creativo y de rol en japones, construidos a partir de rol y novela. No se menciona uso de RLHF, DPO ni SimPO en esta version (el SimPO se reserva para la variante -SimPO). Tampoco se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros. La innovacion tecnica destacable es el uso de QDoRA, que reduce el coste de memoria del ajuste manteniendo la descomposicion de magnitud de DoRA.

## Capacidades

- Generacion de texto conversacional en japones, con enfasis en dialogos de rol y escritura creativa.
- Sintesis de datos: generacion de conversaciones y narraciones para construir datasets de entrenamiento.
- Estilo de escritura creativa: descripciones y dialogos orientados a ficcion y rol.
- Capacidades multilingues limitadas: el modelo esta ajustado y etiquetado unicamente para japones (ja).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades especiales (vision, audio, modo thinking): no disponible (no documentado).

## Casos de uso

- Sintesis de datos de rol en japones: generar conversaciones sinteticas de personajes para ampliar datasets de entrenamiento de modelos conversacionales en japones, que es el proposito declarado del modelo.
- Generacion de dialogos para novelas y ficcion interactiva: producir intercambios multi-turno con estilo narrativo japones, aprovechando el ajuste sobre datos de novela y rol.
- Prototipado de videojuegos o novelas visuales: crear respuestas de personajes no jugadores (NPC) en japones para pruebas de concepto.
- Aumento de datos para ajuste de modelos mas pequenos: usar las salidas del modelo como material de destilacion o SFT en modelos de menor tamano.
- Creacion de contenido creativo asistido: redaccion de escenas, dialogos y descripciones en japones para autores que trabajan en ese idioma.
- Investigacion sobre ajuste eficiente: servir como referencia practica de QDoRA SFT sobre un modelo de 31.000 millones de parametros para estudiar su efecto en estilo y calidad.
- Evaluacion comparativa de variantes: contrastar este modelo con la version -SimPO para analizar el impacto de SimPO en la densidad de las descripciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han evaluado benchmarks estandar de LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, los 31.300 millones de parametros requieren aproximadamente 62-63 GB de VRAM solo para pesos, mas memoria para KV cache y activaciones; en cuantizacion de 8 bits, en torno a 32-35 GB; en 4 bits, aproximadamente 17-20 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: para bf16, A100 80 GB, H100 80 GB o multiples GPU; para cuantizacion de 4 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) podria ser suficiente en teoria, aunque no hay confirmacion.
- Cabe en GPU de consumo: probablemente en 4 bits en GPUs de 24 GB, pero no esta verificado ni se publican pesos cuantizados.
- Opciones de despliegue: al publicarse solo en safetensors, seria necesario convertirlo a GGUF para llama.cpp/Ollama o usar vLLM/TGI con los pesos originales; no se proporcionan recetas de despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vega-31B-it-v2 | 31.300 M | no disponible | Rol y escritura creativa en japones | Gemma License | Hugging Face (3 descargas) |
| Vega-31B-it-v2-SimPO | 31.300 M (presumible) | no disponible | Igual, con SimPO adicional | Gemma License | Hugging Face |
| trohrbaugh/gemma-4-31b-it-heretic-ara | 31.300 M (presumible) | no disponible | Base heretic de Gemma 4 | Gemma License | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo experimental orientado a sintesis de datos personales; no se ha evaluado en benchmarks generales.
- Riesgo de alucinacion y de contenido inapropiado: al derivar de un checkpoint "heretic" (sin los filtros de seguridad habituales del modelo original), puede generar contenido sensible o no alineado.
- Sesgos: no documentados por el autor; al entrenarse con datos sinteticos y creativos en japones, puede reproducir sesgos de ese corpus.
- Limitacion de idioma: ajustado y etiquetado solo para japones; su rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: se rige por la Gemma License, que impone condiciones de uso (incluidas obligaciones de atribucion y restricciones de uso comercial segun sus terminos); conviene revisarla antes de un uso en produccion.
- Traccion minima: 3 descargas y 0 likes, sin comunidad de validacion ni reportes de calidad.
- Sin datos de contexto maximo, cuantizaciones ni recetas de despliegue, lo que complica su integracion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/h4ruka/Vega-31B-it-v2
- Variante SimPO: https://huggingface.co/h4ruka/Vega-31B-it-v2-SimPO
- Modelo base: https://huggingface.co/trohrbaugh/gemma-4-31b-it-heretic-ara
