# davetha/Swift-Qwen4-35B-A3B-Radiance-MX3.2-DFlash2-MultilingualFix

## Resumen

Swift-Qwen4-35B-A3B-Radiance-MX3.2-DFlash2-MultilingualFix es un contenedor de cuantizacion mixta publicado por el usuario davetha sobre el modelo base ukisai/Swift-Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token. El artefacto combina tres intervenciones: cuantizacion por capas en 3 y 4 bits con el esquema IQR-V4 sobre los expertos, fusion de un drafter de decodificacion especulativa (RadixArk/Qwen4-35B-A3B-Dflash2) y merge de una LoRA de correccion multilingue (LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA) en la capa de salida.

El objetivo declarado es doble: reducir la huella de memoria del modelo para hacerlo viable en GPUs de consumo y en hardware AMD CDNA2 y RDNA4 bajo ROCm, y mejorar el rendimiento en idiomas distintos del ingles gracias a la LoRA multilingue. La decodificacion especulativa con drafter integrado busca recuperar parte del throughput perdido por la cuantizacion agresiva.

Es importante senalar que, en el momento de redactar esta ficha, el repositorio esta marcado explicitamente como "in progress" y el autor indica que el archivo del modelo aun no esta subido. No hay pesos descargables, configuracion de servido ni resultados medidos publicados. La ficha se basa exclusivamente en la model card y en las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4), con drafter de decodificacion especulativa DFlash2 integrado |
| Parametros totales | 35B (heredado del nombre y del modelo base) |
| Parametros activos | 3B (MoE, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQR-V4 mixta por capas: 3 bits y 4 bits en los expertos; contenedor Radiance MX3.2 |
| Idiomas soportados | no disponible (incluye LoRA de correccion multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (contenedor Radiance; pesos aun no publicados) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que situa el coste computacional de inferencia en el rango de un modelo denso de 3B. Sobre esa base, davetha aplica una cuantizacion mixta por capas con el esquema IQR-V4, asignando 3 o 4 bits a los expertos segun su sensibilidad, dentro del formato de contenedor Radiance MX3.2. Este enfoque busca preservar la calidad de las capas mas criticas mientras comprime agresivamente el resto.

Adicionalmente, el artefacto integra el drafter RadixArk/Qwen4-35B-A3B-Dflash2 para decodificacion especulativa: un modelo auxiliar ligero que propone tokens candidatos que el modelo principal verifica en paralelo, aumentando el throughput en generacion autoregresiva. Tambien fusiona la LoRA LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA en la capa de salida, con el objetivo de corregir deficiencias del modelo base en idiomas no ingleses. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ni en esta ficha ni en la informacion disponible del modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Razonamiento multi-paso y soporte de agentes, presumiblemente por las capacidades del modelo base (no verificado en esta publicacion).
- Capacidad multilingue mejorada mediante la LoRA de correccion fusionada en la capa de salida.
- Decodificacion especulativa integrada (DFlash2) para acelerar la generacion.
- Ejecucion prevista en hardware AMD bajo ROCm (CDNA2 y RDNA4), segun las etiquetas del repositorio.
- No se documentan capacidades de vision, audio ni tool calling especificas en la informacion disponible.

## Casos de uso

- Despliegue en GPUs de consumo: la cuantizacion mixta de 3 y 4 bits reduce la huella de memoria del modelo de 35B, permitiendo ejecutarlo en tarjetas con VRAM limitada, aunque el repositorio aun no publica los pesos ni las mediciones reales.
- Inferencia en hardware AMD: las etiquetas rocm y rdna4 indican que el artefacto esta pensado para servirse en GPUs AMD (RDNA4 de consumo y CDNA2 de datacenter), un nicho con menos soporte de cuantizacion que el ecosistema NVIDIA.
- Generacion de texto a alta velocidad: el drafter DFlash2 integrado permite decodificacion especulativa, adecuada para aplicaciones interactivas donde la latencia de token importa, como asistentes en tiempo real.
- Aplicaciones multilingues: la LoRA de correccion busca mejorar la calidad en idiomas distintos del ingles, util para atencion al cliente o traduccion en mercados no angloparlantes.
- Prototipado e investigacion: al ser un contenedor experimental de cuantizacion, sirve para estudiar el impacto de esquemas mixtos IQR-V4 en la calidad del modelo frente a cuantizaciones uniformes.
- Razonamiento y agentes con coste contenido: los 3B parametros activos por token abaratan el coste por peticion en cargas de trabajo de razonamiento multi-paso, si el modelo base conserva esas capacidades tras la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las mediciones se anadiran una vez construido y probado el artefacto.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; un modelo MoE de 35B en 3-4 bits mixtos requeriria del orden de 15-20 GB de VRAM para los pesos, pero no hay cifras oficiales.
- GPU recomendadas: el autor apunta a hardware AMD con ROCm, incluyendo RDNA4 (consumo) y CDNA2 (datacenter); no se mencionan GPU NVIDIA.
- GPU de consumo: plausible en tarjetas con 16-24 GB de VRAM gracias a la cuantizacion, sin confirmacion del autor.
- Opciones de despliegue: el formato Radiance no es compatible directamente con vLLM, llama.cpp u Ollama; requiere el runtime Radiance (codeberg.org/StillDeadcode/radiance).
- Latencia y throughput: no disponibles; la decodificacion especulativa con DFlash2 deberia mejorar el throughput, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Radiance-MX3.2-DFlash2-MultilingualFix | 35B totales / 3B activos | no disponible | apache-2.0 | Pesos aun no publicados |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Publicado en Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | no disponible | Publicado en Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre 35B-A3B | no disponible | no disponible | Publicado en Hugging Face |

## Limitaciones y advertencias

- El repositorio esta marcado como "in progress": no contiene el archivo del modelo, ni configuracion de servido, ni resultados medidos. No es utilizable en produccion actualmente.
- La cuantizacion mixta de 3 bits en parte de los expertos puede degradar la calidad frente al modelo base; no hay evaluaciones publicadas que lo cuantifiquen.
- El formato Radiance no es estandar: requiere un runtime especifico y no funciona con las herramientas habituales (vLLM, llama.cpp, Ollama, TGI).
- La fusion de la LoRA multilingue en la capa de salida puede alterar el comportamiento general del modelo ademas de mejorar los idiomas objetivo; no se documenta el alcance del efecto.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base en la informacion proporcionada.
- La licencia apache-2.0 se declara en el repositorio, pero conviene verificar que el modelo base y los componentes fusionados (drafter y LoRA) permitan ese uso comercial.
- El soporte de ROCm para cuantizacion mixta y decodificacion especulativa es menos maduro que el de CUDA; pueden aparecer problemas de compatibilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Radiance-MX3.2-DFlash2-MultilingualFix
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
