# exa-quants/Muse-Glimmer-30B-assistant-MLX-6bit

## Resumen

Muse-Glimmer-30B-assistant-MLX-6bit es la conversión a formato MLX del drafter DFlash de Meta para el modelo Muse Glimmer 30B, cuantizada a 6 bits afines con tamaño de grupo 64. No es un modelo de lenguaje autónomo, sino un modelo auxiliar de decodificación especulativa: propone bloques de tokens que el modelo objetivo verifica en paralelo, de modo que la salida final es idéntica a la que produciría el modelo objetivo por sí solo. La precisión del drafter solo afecta a la tasa de aceptación de propuestas, es decir, a la velocidad.

El modelo base es Muse-Glimmer-30B-assistant, un transformer causal denso de aproximadamente 29,6 mil millones de parámetros con un encoder de percepción de unos 1,8 mil millones (ViT-G/14), desarrollado por Meta Superintelligence Lab y publicado bajo licencia Apache 2.0. El drafter DFlash predice bloques completos de 16 tokens en un único forward pass, lo que permite acelerar la generación en hardware de consumo Apple Silicon.

Esta ficha describe el checkpoint cuantizado del drafter (2.555.985.152 parámetros reales en safetensors, 2,1 GB de repositorio), pensado para emparejarse con cualquier objetivo Muse Glimmer 30B en el runtime oMLX. Su relevancia actual radica en que permite acelerar aproximadamente 1,5 veces la decodificación de un modelo de 30B en local sin alterar la calidad de la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash (block-diffusion drafter) para decodificacion especulativa; transformer denso subyacente |
| Parametros totales | 2.555.985.152 (drafter cuantizado); modelo objetivo Muse Glimmer 30B: ~29,6B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para el drafter; modelo objetivo: 131.072+ tokens |
| Tipos de cuantizacion | Affine 6-bit, group size 64 (36 capas lineales); RMSNorm en BF16 |
| Idiomas soportados | no disponible en la informacion del drafter; modelo objetivo entrenado en mas de 100 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El drafter DFlash es un modelo de difusion por bloques que predice bloques completos de 16 tokens en un solo forward pass. El modelo objetivo verifica estas propuestas en paralelo, aceptando los tokens correctos y corrigiendo los erróneos, de forma que la salida es idéntica a la generacion estandar token a token. El checkpoint contiene 36 capas lineales (encoder.fc, atencion q/k/v/o, MLP gate/up/down) cuantizadas a 6 bits afines con grupo 64, mientras que los pesos RMSNorm se mantienen en BF16.

La fidelidad frente al drafter BF16, medida en estados ocultos de borrador sobre entradas sinteticas, es de similitud coseno 0,9986 y error relativo del 5,3%. El modelo objetivo Muse Glimmer 30B es un transformer causal denso de 52 capas, dimension oculta 6656, patron de atencion [Local, Local, Local, Global] con ventana deslizante de 2048, atencion con compuerta, GQA 32/2, FFN SwiGLU de dimension intermedia 19.968 y RoPE (theta 500.000) solo en capas locales. El encoder de percepcion es un ViT-G/14 de ~1,8B parametros, 50 capas, anchura 1536 y patch 14. El vocabulario es de 202.048 tokens (200.000 BPE + 2.048 especiales), con un maximo de 4.096 tokens visuales por imagen y un corte de conocimiento de enero de 2026. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Decodificacion especulativa: propone bloques de 16 tokens para verificacion paralela por el modelo objetivo, acelerando la generacion sin alterar la salida.
- Aceleracion en Apple Silicon: aproximadamente 1,5 veces mas rapido que sin especulacion en una sola peticion con DFlash en oMLX.
- Compatibilidad con objetivos Muse Glimmer 30B, incluidos los fine-tunes DarkGlimmer en oQ4e, oQ6e y oQ8e.
- No genera texto de forma autonoma: requiere un modelo objetivo que verifique sus propuestas.
- El modelo objetivo asociado soporta razonamiento multi-paso, tool calling, agentes, recuperacion de fallos y entrada multimodal texto+imagen; estas capacidades no residen en el drafter.
- Compatibilidad con scaffolds de agentes (OpenClaw, Hermes Agent) a traves del modelo objetivo.
- Control de esfuerzo de razonamiento en el modelo objetivo (no aplicable al drafter).

## Casos de uso

- Aceleracion de inferencia local en Mac: emparejar este drafter con un objetivo Muse Glimmer 30B en oMLX para reducir la latencia de decodificacion aproximadamente un 50% en peticiones individuales, manteniendo la salida identica.
- Despliegue de agentes en hardware de consumo: usar el drafter junto a DarkGlimmer-30B-oQ4e para tareas agenticas locales donde la velocidad de generacion es critica y no hay GPU dedicada.
- Prototipado de pipelines de decodificacion especulativa: servir como referencia para medir tasas de aceptacion y ganancias de throughput con distintos objetivos y cuantizaciones.
- Evaluacion de fine-tunes: comprobar como varia la tasa de aceptacion del drafter (entrenado sobre el modelo original) al emparejarlo con fine-tunes como DarkGlimmer, para decidir si la aceleracion compensa.
- Servicio de generacion de texto en produccion sobre Apple Silicon: integrar el par drafter+objetivo en un backend MLX para cargas de trabajo de texto donde se prioriza el coste por token sobre el hardware dedicado.
- Investigacion sobre decodificacion especulativa: analizar el impacto de la cuantizacion 6-bit del drafter (similitud coseno 0,9986, error relativo 5,3%) en la tasa de aceptacion y en la velocidad final.
- Despliegue sin conectividad: ejecutar el par en local para entornos sin red, aprovechando que el modelo objetivo esta disenado para funcionar sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es la aceleracion de aproximadamente 1,5 veces en decodificacion (single request) con DFlash en oMLX sobre Apple Silicon, y la fidelidad del drafter cuantizado frente al BF16 (similitud coseno 0,9986, error relativo 5,3%).

## Requisitos de hardware

- VRAM/almacenamiento del drafter: 2,1 GB en el repositorio; 1,9 GB para los pesos cuantizados a 6 bits.
- Memoria adicional: requiere cargar simultaneamente el modelo objetivo Muse Glimmer 30B (aproximadamente 29,6B parametros), lo que domina el consumo total de memoria.
- GPU recomendadas: Apple Silicon (el runtime oMLX y el formato MLX estan orientados a chips Apple); no se indica soporte para A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en hardware de consumo Apple Silicon siempre que la memoria unificada permita alojar el objetivo de 30B (dependiendo de la cuantizacion del objetivo, tipicamente en torno a 4, 6 u 8 bits).
- Opciones de despliegue: oMLX con DFlash activado; el drafter debe configurarse como modelo de borrador y la cuantizacion del borrador debe quedar desactivada (el checkpoint ya esta cuantizado).
- Latencia y throughput: aproximadamente 1,5 veces mas rapido que sin especulacion en una sola peticion; no se proporcionan cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-assistant-MLX-6bit (este) | 2,56B (drafter) | no disponible (objetivo 131.072+) | Decodificacion especulativa para Muse Glimmer 30B | Apache 2.0 | Hugging Face (MLX) |
| Muse-Glimmer-30B-assistant (base) | ~29,6B | 131.072+ | Modelo objetivo denso multimodal | Apache 2.0 | Hugging Face |
| DarkGlimmer-30B-oQ4e / oQ6e / oQ8e | ~29,6B | 131.072+ (heredado) | Fine-tunes del objetivo en cuantizacion oQ | no disponible | Hugging Face (exa-quants) |

No se dispone de informacion sobre otros drafters de decodificacion especulativa comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El drafter no es util por si solo: sin un modelo objetivo Muse Glimmer 30B que verifique las propuestas no genera salida valida.
- La tasa de aceptacion puede ser menor en fine-tunes como DarkGlimmer, ya que el drafter se entreno sobre el modelo original de Meta; la aceleracion de 1,5x corresponde a DarkGlimmer y podria variar segun el objetivo.
- La cuantizacion 6-bit introduce un error relativo del 5,3% en los estados ocultos del borrador; esto afecta a la velocidad (menos propuestas aceptadas), no a la calidad de la salida final.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o limitaciones idiomaticas especificas del drafter en la documentacion proporcionada; el modelo objetivo declara entrenamiento en mas de 100 idiomas pero no se detalla su cobertura.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo objetivo y de los fine-tunes asociados.
- Dependencia del runtime oMLX y del ecosistema MLX: el checkpoint no es directamente utilizable en vLLM, llama.cpp o TGI sin conversion.
- El modelo objetivo tiene un corte de conocimiento de enero de 2026; el drafter hereda las limitaciones temporales del objetivo al que acompana.

## Enlaces

- Hugging Face del drafter: https://huggingface.co/exa-quants/Muse-Glimmer-30B-assistant-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- Fine-tune DarkGlimmer-30B-oQ4e: https://huggingface.co/exa-quants/DarkGlimmer-30B-oQ4e
- Fine-tune DarkGlimmer-30B-oQ6e: https://huggingface.co/exa-quants/DarkGlimmer-30B-oQ6e
- Fine-tune DarkGlimmer-30B-oQ8e: https://huggingface.co/exa-quants/DarkGlimmer-30B-oQ8e
- Paper del encoder de percepcion (arxiv:2504.13181): https://arxiv.org/abs/2504.13181
- Referencia arxiv:2602.06036 (citada en los tags; contenido no disponible)
- Referencia arxiv:2610.24628 (citada en los tags; contenido no disponible)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
