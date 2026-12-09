# KindredSpirit/Qwen4-35B-A3B-abliterated-Strata

## Resumen

Qwen4-35B-A3B-abliterated-Strata es una variante "abliterated" (con los mecanismos de rechazo atenuados) del modelo Qwen4-35B-A3B, publicada por el usuario KindredSpirit. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros nominales y unos 3.000 millones activos por token, segun indica la model card, aunque el dato real de safetensors del repositorio refleja 20.480.395.008 parametros. El modelo base es Qwen/Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba, y esta publicado bajo licencia Apache 2.0.

La publicacion aplica una tecnica de "tensor transplant" sobre el formato nativo Strata v1.2: solo se modifican 52 tensores densos de escritura y 6.656 bloques `down_proj` de expertos enrutados en las capas L8-L33, mientras que el resto de tensores del tronco y los ficheros auxiliares permanecen identicos al modelo oficial. El resultado se reencoda en bloques FWHT-128 con cuantizaciones S8_K, S6_K, S5_K, S4_K, S2_E8P y S1.5.

El modelo esta pensado para tareas de red-teaming, generacion sin restricciones y experimentacion con modelos abliterated, e incorpora vision (pipeline image-text-to-text), atencion de contexto largo, modo de razonamiento y decodificacion multi-token prediction (MTP), segun la informacion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con vision, MTP y PLE por capa; formato nativo Strata v1.2 |
| Parametros totales | 35B nominales segun model card; 20.480.395.008 reales en safetensors |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | 1M (segun referencia "Strata Vision/MTP/1M" en la model card); no confirmado de forma explicita |
| Tipos de cuantizacion | Formato nativo Strata: S8_K, S6_K, S5_K, S4_K, S2_E8P, S1.5; releases complementarios en UD-GGUF (8 niveles, IQ2_XS a Q8_K_XL) y GSQ-RCO-GGUF (IQ3_XXS, IQ2_S) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata nativo (.strata); GGUF en releases complementarios |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. Segun la model card, incorpora ademas un modulo PLE (per-layer n-gram) de 20.500 millones de parametros por capa, vision, decodificacion multi-token prediction (MTP) y un mecanismo de bucle (Loop). No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

La variante abliterated se genera mediante un transplante de tensores in-place sobre el modelo Strata oficial: se abliteran los 52 tensores densos de escritura (seccion 1) y los 6.656 bloques `down_proj` de expertos enrutados (seccion 4) en las capas L8-L33, partiendo de BF16 sin perdida y aplicando la receta bloqueada P3. Los tensores resultantes se reencodan en bloques FWHT-128 con escalas de suavizado WSP por experto preservadas byte a byte. Los 842 de 894 tensores del tronco restantes, los 3.584 expertos no objetivo y todos los ficheros auxiliares permanecen identicos al modelo oficial.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think) segun la model card.
- Comprension de imagenes y texto (pipeline image-text-to-text).
- Generacion de codigo y matematicas (capacidad esperada del modelo base Qwen4, no verificada de forma explicita en la informacion).
- Soporte de contexto largo, con referencia a 1M tokens en los releases complementarios.
- Decodificacion multi-token prediction (MTP) para acelerar la generacion.
- Capacidades multilingues limitadas a ingles y chino.
- Modelo abliterated: sin los mecanismos de rechazo habituales, orientado a red-teaming y generacion sin restricciones.
- No se confirma en la informacion disponible el soporte de tool calling o function calling.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas sin filtros para probar la robustez de sistemas de moderacion y clasificadores de contenido en pipelines de auditoria.
- Investigacion sobre abliteration: util para estudiar como el transplante selectivo de tensores (52 writers y 6.656 down_proj) afecta al comportamiento del modelo sin alterar el resto de pesos.
- Analisis de documentos con imagenes: gracias a la capacidad image-text-to-text y al contexto largo, puede procesar informes escaneados, capturas o diagramas junto con texto extenso.
- Generacion de codigo en entornos controlados: el modelo base Qwen4 esta orientado a codigo; esta variante puede usarse en pipelines internos donde no se requieran salvaguardas.
- Experimentacion con cuantizaciones Strata: sirve para comparar el rendimiento de los bloques FWHT-128 (S8_K a S1.5) frente a GGUF en tareas de inferencia local.
- Prototipado de asistentes bilingues ingles-chino: adecuado para demos y pruebas de concepto en esos dos idiomas, no para otros.
- Investigacion academica sobre alineacion: permite contrastar el comportamiento del modelo abliterated frente al original en benchmarks de sesgo y toxicidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 97,3 GB en formato Strata nativo; las cuantizaciones GGUF complementarias permiten rangos desde aproximadamente 12-16 GB (IQ3_XXS e IQ2_S) hasta Q8_K_XL.
- GPU recomendadas: para el formato nativo completo se requiere hardware de clase A100 80 GB o H100; para cuantizaciones bajas, RTX 4090 (24 GB) o RTX 3090 son suficientes.
- Cabe en GPU de consumo: si, en las cuantizaciones IQ2_S e IQ3_XXS (12-16 GB) y en niveles UD intermedios.
- Opciones de despliegue: llama.cpp (modo GGUF y modo Strata GGUF), motor Strata nativo, releases UD-GGUF y GSQ-RCO-GGUF; Basalt NVFP4 para Blackwell.
- Latencia y throughput: la model card advierte de que los packs `.strata` nativos tienen un preprocesado de prompt (prefill) notablemente mas lento en algunas plataformas; se recomienda el release UD-GGUF para velocidad nativa. No se proporcionan cifras concretas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Strata | 35B MoE / ~3B activos | 1M (segun model card) | Apache 2.0 | Strata nativo, GGUF | Abliterated, vision, MTP |
| Qwen4-35B-A3B (base) | 35B MoE / ~3B activos | no disponible | Apache 2.0 | safetensors, GGUF | Modelo original con salvaguardas |
| Qwen4-35B-A3B-Strata (oficial) | 35B MoE / ~3B activos | 1M (segun model card) | Apache 2.0 | Strata nativo | Version oficial sin abliteration |

No se dispone de datos de benchmarks para comparar el rendimiento relativo entre estas variantes.

## Limitaciones y advertencias

- Modelo abliterated: elimina los mecanismos de rechazo, por lo que puede generar contenido toxico, sesgado o inapropiado; no es apto para produccion orientada al usuario final sin moderacion externa.
- Riesgo elevado de alucinacion, especialmente en modo de razonamiento y en contextos largos.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado.
- El formato `.strata` nativo presenta prefill mas lento y limitaciones de funcionalidad en algunas plataformas; se recomienda usar el release UD-GGUF para despliegues en produccion.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated puede conllevar riesgos legales y reputacionales segun la jurisdiccion y el caso de uso.
- El dato de parametros totales de la model card (35B) no coincide con el recuento real de safetensors (20,48B); conviene verificar el tamano efectivo antes de dimensionar hardware.
- No se confirma el soporte de tool calling ni de function calling en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/KindredSpirit/Qwen4-35B-A3B-abliterated-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Strata oficial: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Release UD-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Release GSQ-RCO-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Release Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata/blob/main/README.zh-CN.md
