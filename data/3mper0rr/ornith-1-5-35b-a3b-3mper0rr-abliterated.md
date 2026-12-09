# 3MPER0RR/Ornith-1.5-35B-A3B-3MPER0RR-abliterated

## Resumen

Ornith-1.5-35B-A3B-3MPER0RR-abliterated es un modelo de lenguaje de tipo mezcla de expertos (MoE) derivado de Huihui-Ornith-1.5-35B-A3B-abliterated, que a su vez procede de la familia Ornith 1.5. El autor de esta variante, 3MPER0RR, aplica un proceso de "abliteration" en varias rondas, una tecnica de modificacion de pesos orientada a eliminar los mecanismos de rechazo aprendidos durante el ajuste de alineamiento. El resultado es un modelo de 35.107.181.936 parametros totales con arquitectura declarada qwen3_5_moe, publicado bajo licencia MIT.

El modelo resuelve el problema de los rechazos y respuestas excesivamente cautelosas en tareas de investigacion, generacion creativa sin restricciones y estudios de seguridad de modelos. Al estar construido sobre una base MoE con aproximadamente 3.000 millones de parametros activos por token (segun la convencion de nomenclatura A3B), ofrece un coste de inferencia muy inferior al de un modelo denso de 35.000 millones, lo que lo hace atractivo para despliegues con recursos limitados.

Es relevante ahora porque combina tres tendencias del ecosistema abierto: arquitecturas MoE eficientes, publicacion de pesos completos en safetensors y variantes sin censura para investigacion. No obstante, la informacion publicada por el autor es minima: no hay model card detallada, no se declaran idiomas soportados ni se aportan resultados de benchmarks, lo que limita la evaluacion rigurosa de su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (mezcla de expertos, segun tag del repositorio) |
| Parametros totales | 35.107.181.936 |
| Parametros activos | aproximadamente 3.000 millones (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos en safetensors; no se listan variantes GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos etiquetada como qwen3_5_moe, lo que sugiere un diseno de transformer con capas MoE y enrutamiento por token, con 35.100 millones de parametros totales y una fraccion activa de aproximadamente 3.000 millones por token. El repositorio declara compatibilidad con text-generation-inference y text-only, aunque los tags de Hugging Face incluyen image-text-to-text, lo que apunta a que la familia base podria tener capacidades multimodales que esta variante no conserva o no documenta.

El entrenamiento original de la familia Ornith 1.5 no esta documentado en la informacion disponible: no se especifican tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Lo unico documentado es el post-procesado de esta variante: un proceso de abliteration en multiples rondas aplicado sobre Huihui-Ornith-1.5-35B-A3B-abliterated, que a su vez ya era una version abliterada. No se detalla la metodologia exacta (direcciones de rechazo calculadas, capas afectadas, hiperparametros) ni se publican evaluaciones del impacto de la modificacion sobre el rendimiento general.

## Capacidades

- Generacion de texto conversacional multi-turno, segun los tags conversational y text-generation.
- Razonamiento y generacion de codigo: capacidades heredadas de la familia base, no verificadas de forma independiente en esta variante.
- Soporte de tool calling y function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion publicada.
- Capacidades multilingues: no disponibles; el autor no declara idiomas.
- Modo thinking o etiquetas think: no disponible en la informacion publicada.
- Vision: el tag image-text-to-text aparece en el repositorio, pero la model card declara text-only; existe ambiguedad no resuelta.
- Ausencia de rechazos por alineamiento como consecuencia del proceso de abliteration, orientada a investigacion.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar como la abliteration afecta a la distribucion de respuestas y a los mecanismos de rechazo, comparando sus salidas con las del modelo base alineado en conjuntos de prompts controlados.
- Generacion creativa sin restricciones: util para escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde los modelos alineados suelen declinar o suavizar el contenido.
- Red teaming y evaluacion de filtros: sirve como generador adversarial para probar clasificadores de contenido, moderadores y sistemas de deteccion de toxicidad en pipelines de produccion.
- Analisis de sesgos: al eliminar la capa de rechazo, facilita la elicitacion de sesgos latentes para su medicion y documentacion en estudios academicos.
- Prototipado de asistentes conversacionales internos: con 3.000 millones de parametros activos estimados, el coste por token es reducido, lo que permite desplegar un asistente multi-turno en infraestructura modesta para pruebas internas.
- Generacion de codigo en entornos controlados: para tareas de autocompletado y explicacion de codigo en herramientas internas donde la licencia MIT facilita la integracion sin obligaciones de atribucion complejas.
- Fine-tuning posterior: al publicarse pesos completos en safetensors y con licencia MIT, sirve como base para ajustes especificos de dominio cuando se necesita un modelo sin sesgo de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 70 GB solo para pesos, mas cache KV y activaciones; requiere multiples GPU o una GPU de 80 GB con cuantizacion parcial.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 35-40 GB, viable en una A100 40 GB o H100.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 18-22 GB, viable en una RTX 4090 (24 GB) o RTX 3090.
- GPU recomendadas: A100 80 GB o H100 para precision completa; A100 40 GB o L40S para 8 bits; RTX 4090, RTX 3090 o RTX 5090 para 4 bits.
- Despliegue: transformers con accelerate para sharding, vLLM y TGI (el repositorio declara compatibilidad con text-generation-inference). No se confirman pesos GGUF para llama.cpp u Ollama; seria necesario convertir los safetensors.
- Latencia y throughput: no disponibles. Al ser MoE con aproximadamente 3.000 millones de parametros activos, el throughput por token deberia ser considerablemente superior al de un denso de 35.000 millones, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-3MPER0RR-abliterated | 35.100 M | ~3.000 M (inferido) | no disponible | MIT | Variante abliterada en multiples rondas |
| Huihui-Ornith-1.5-35B-A3B-abliterated | 35.100 M | ~3.000 M (inferido) | no disponible | no disponible | Modelo base directo, una ronda de abliteration |
| Qwen3-30B-A3B | 30.500 M | 3.300 M | 32.768 tokens (extensible) | Apache 2.0 | Referencia MoE de tamano comparable; contexto y benchmarks publicados |
| Mixtral 8x7B | 46.700 M | 12.900 M | 32.768 tokens | Apache 2.0 | MoE mas antiguo y con mayor coste por token |

La comparacion con Qwen3-30B-A3B es la mas pertinente por tamano y filosofia MoE, pero conviene senalar que no hay datos que permitan afirmar equivalencia de rendimiento entre ambos.

## Limitaciones y advertencias

- La abliteration elimina los rechazos aprendidos, por lo que el modelo puede generar contenido ofensivo, ilegal o peligroso sin filtros; no es apto para aplicaciones de cara al publico sin moderacion externa.
- No se han publicado evaluaciones del impacto de la abliteration sobre el rendimiento general; es probable cierta degradacion en tareas de razonamiento e instruccion, pero no esta cuantificada.
- Riesgo elevado de alucinacion: no hay benchmarks que permitan estimar su fiabilidad factual.
- Longitud de contexto e idiomas no declarados; no se puede garantizar soporte de castellano ni de contextos largos.
- Ambiguedad sobre capacidades multimodales: el tag image-text-to-text contradice la declaracion text-only de la model card.
- La model card es extremadamente escasa (sin metodologia, sin datos de entrenamiento, sin evaluaciones) y el modelo tiene 380 descargas y 0 likes, lo que indica ausencia de validacion por la comunidad.
- Aunque la licencia es MIT, los pesos derivan de una cadena de modelos cuyo origen y terminos no estan documentados en esta ficha; conviene verificar la licencia de la familia Ornith 1.5 original antes de un uso comercial.
- El repositorio ocupa 70,2 GB, lo que implica requisitos de almacenamiento y transferencia considerables.
- Fecha de creacion declarada en 2026-09-16, posterior a la actualizacion de 2026-12-08; verificar la coherencia de metadatos antes de confiar en ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3MPER0RR/Ornith-1.5-35B-A3B-3MPER0RR-abliterated
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Aviso del autor: https://huggingface.co/3MPER0RR/Ornith-1.5-35B-A3B-3MPER0RR-abliterated/blob/main/Disclaimer.md
- Perfil del autor: https://huggingface.co/3MPER0RR
