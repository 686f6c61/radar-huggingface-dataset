# jsilberg/PostProt-DPLM-650M

## Resumen

PostProt-DPLM-650M es un modelo de lenguaje de proteinas derivado de DPLM-650M (desarrollado originalmente por ByteDance) y publicado por el usuario jsilberg. Se trata de un modelo de difusion discreta para diseno y generacion de secuencias de proteinas, sometido a un proceso de post-entrenamiento en dos etapas: primero un ajuste fino de autocorreccion (ProSeCo) y despues un aprendizaje por refuerzo con REINFORCE y aumentacion de recompensa anclada a modas (MARA).

La relevancia del modelo reside en su eficiencia en inferencia: genera secuencias de proteinas en 20 pasos de difusion en lugar de los 500 pasos que requiere el modelo base DPLM-650M, lo que reduce drasticamente el coste computacional de la generacion. Ademas, el post-entrenamiento busca mitigar la repetitividad de las secuencias generadas, un problema conocido en modelos de difusion discreta aplicados a proteinas.

El modelo se distribuye en dos ficheros de pesos que deben usarse conjuntamente: los pesos completos de la primera etapa (`postprot_n.pt`, 7,28 GiB) y un adaptador LoRA de MARA (`postprot_lora.pt`, 46,6 MiB). La licencia es Apache-2.0, heredada de DPLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje de proteinas con difusion discreta (DPLM) |
| Parametros totales | 650M (segun el identificador del modelo base DPLM-650M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias de proteinas, no de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`): pesos completos + adaptador LoRA |

## Arquitectura y entrenamiento

PostProt-DPLM-650M parte de DPLM-650M, un modelo de lenguaje de proteinas basado en difusion discreta que genera secuencias mediante un proceso iterativo de denoising sobre el espacio discreto de aminoacidos. Sobre este modelo base se aplica un post-entrenamiento en dos fases descrito en el articulo "Making Generative Protein Language Models Faster and Less Repetitive with Post-Training":

1. **ProSeCo (self-correction fine-tuning)**: ajuste fino de autocorreccion que da lugar a los pesos completos de la etapa 1 (`postprot_n.pt`).
2. **MARA (mode-anchored reward augmentation)**: optimizacion con REINFORCE y aumentacion de recompensa anclada a modas, que produce el adaptador LoRA (`postprot_lora.pt`) aplicado sobre los pesos de la etapa 1.

La innovacion principal es la reduccion del numero de pasos de difusion necesarios para generar una secuencia: de 500 pasos en DPLM-650M a 20 pasos en PostProt, manteniendo (segun el autor) la calidad de las secuencias y reduciendo la repetitividad. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas adicionales como RLHF o DPO.

## Capacidades

- Generacion de secuencias de proteinas mediante difusion discreta en 20 pasos.
- Diseno de proteinas condicionado (segun la formulacion de DPLM; no se detalla en la model card).
- Autocorreccion de secuencias generadas gracias al ajuste fino ProSeCo.
- Reduccion de repetitividad en las secuencias generadas gracias a MARA.
- No es un modelo de lenguaje natural: no soporta conversacion, tool calling, agentes ni capacidades multilingues.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- **Diseno de proteinas de novo**: el modelo puede generar secuencias candidatas en 20 pasos de difusion, lo que permite explorar un espacio mucho mayor de disenos en el mismo presupuesto de computo que con DPLM-650M a 500 pasos.
- **Generacion rapida en pipelines de diseno iterativo**: al reducir el coste de inferencia en un factor de 25 en numero de pasos, PostProt es adecuado para bucles de optimizacion donde se generan y filtran muchas secuencias por iteracion.
- **Generacion de librerias de variantes**: la menor repetitividad de las secuencias generadas lo hace util para construir librerias diversas de variantes de una proteina de interes.
- **Investigacion en modelos de difusion discreta para proteinas**: como punto de partida para experimentos de post-entrenamiento (ProSeCo, MARA) sobre DPLM-650M, con codigo disponible en el repositorio del autor.
- **Evaluacion comparativa de metodos de post-entrenamiento**: el modelo permite reproducir y comparar los resultados del articulo frente al DPLM-650M original.
- **Prototipado en entornos academicos**: la licencia Apache-2.0 y la disponibilidad de pesos en Hugging Face facilitan su uso en investigacion sin restricciones comerciales adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo genera en 20 pasos de difusion en lugar de 500 y que el post-entrenamiento reduce la repetitividad, pero no se proporcionan cifras concretas de metricas (por ejemplo, pLDDT, diversidad, tasa de repetitividad) ni comparaciones numericas con DPLM-650M.

## Requisitos de hardware

- **VRAM estimada para inferencia**: los pesos completos ocupan 7,28 GiB en precision de la etapa 1, mas el adaptador LoRA de 46,6 MiB. En fp16/bf16 se estima un consumo de VRAM de aproximadamente 14-16 GB para cargar el modelo completo, sin contar overhead de activaciones; no se dispone de cifras oficiales.
- **GPU recomendadas**: no disponible en la informacion proporcionada. Por tamano de pesos, una GPU con 16-24 GB de VRAM (por ejemplo, RTX 4090, A10, L4) seria el minimo razonable para cargar el modelo completo en precision media; GPUs de datacenter como A100 o H100 permitirian mayor throughput.
- **Cabe en consumer GPU**: probablemente si en GPUs de 24 GB (RTX 3090/4090) con cuantizacion o precision reducida; no confirmado en la informacion disponible.
- **Opciones de despliegue**: no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI. El autor indica que el codigo, la instalacion y el uso estan en https://github.com/jsilbergDS/PostProt.
- **Latencia y throughput estimados**: no disponible. El unico dato relevante es la reduccion de 500 a 20 pasos de difusion por generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pasos de difusion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PostProt-DPLM-650M | 650M | no disponible | 20 | Apache-2.0 | Hugging Face (`jsilberg/PostProt-DPLM-650M`) |
| DPLM-650M (modelo base) | 650M | no disponible | 500 | Apache-2.0 (segun DPLM) | Hugging Face (`airkingbd/dplm_650m`) |
| Otros modelos de proteinas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente a su modelo base DPLM-650M: mismo tamano (650M) y misma arquitectura de difusion discreta, pero PostProt reduce los pasos de generacion de 500 a 20 y anade post-entrenamiento para reducir la repetitividad. No se dispone de datos de rendimiento numerico para comparar con otros modelos de lenguaje de proteinas.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponible en la informacion proporcionada.
- **Riesgo de alucinacion**: como modelo generativo de secuencias de proteinas, puede producir secuencias no plausibles biologicamente; no se aportan metricas de validacion estructural en la model card.
- **Limitaciones de contexto o idioma**: no aplica en el sentido habitual; es un modelo de secuencias de proteinas, no de lenguaje natural. La longitud maxima de secuencia generada no se especifica.
- **Restricciones de licencia**: Apache-2.0, como derivado de DPLM (© ByteDance Ltd.); se permite uso comercial con las obligaciones de la licencia (atribucion, inclusion del aviso de licencia). Consultar el fichero `LICENSE` del repositorio.
- **Dependencia de dos ficheros**: el modelo requiere cargar tanto `postprot_n.pt` como `postprot_lora.pt`; usar solo uno de ellos no reproduce el modelo publicado.
- **Madurez**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una publicacion reciente sin validacion comunitaria extensa.
- **Datos incompletos**: no se publican benchmarks, requisitos de hardware oficiales ni detalles de entrenamiento en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/jsilberg/PostProt-DPLM-650M
- Articulo: https://arxiv.org/abs/2612.06694
- Codigo y uso: https://github.com/jsilbergDS/PostProt
- Modelo base DPLM-650M: https://huggingface.co/airkingbd/dplm_650m
- Repositorio DPLM (ByteDance): https://github.com/bytedance/dplm
