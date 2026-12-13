# davetha/Swift-Qwen4-35B-A3B-Radiance-MX3.2-DFlash2

## Resumen

Swift-Qwen4-35B-A3B-Radiance-MX3.2-DFlash2 es un contenedor de cuantizacion publicado por el usuario davetha en Hugging Face, construido sobre el modelo base ukisai/Swift-Qwen4-35B-A3B. Se trata de una variante de precision mixta que combina expertos cuantizados a 3 y 4 bits mediante el esquema IQR-V4 de Radiance, e incorpora un modelo drafter de decodificacion especulativa (RadixArk/Qwen4-35B-A3B-Dflash2) fusionado en el propio contenedor. El objetivo declarado es facilitar la ejecucion de un modelo MoE de gran tamano en GPUs de consumo y en hardware CDNA2/RDNA4.

El repositorio se encuentra en estado "in progress": la model card indica explicitamente que el fichero del modelo aun no esta disponible y que la configuracion de servicio y los resultados medidos se anadiran cuando la compilacion se haya realizado y probado. Por tanto, la informacion tecnica verificable es muy limitada y se reduce a los metadatos del repositorio y a la descripcion del autor.

La relevancia de esta ficha es principalmente documental: registra la existencia de un intento de empaquetar cuantizacion mixta por capas y decodificacion especulativa en un unico artefacto para inferencia local. No obstante, al no existir pesos publicados ni benchmarks, no es posible evaluar su rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) segun tags del repositorio; detalles no disponibles |
| Parametros totales | 35B nominales (segun nombre del modelo); no confirmado en model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta por capas: expertos a 3 bits y 4 bits con esquema IQR-V4 (Radiance MX3.2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance con drafter DFlash2 fusionado; formato exacto no disponible |

## Arquitectura y entrenamiento

El modelo base es ukisai/Swift-Qwen4-35B-A3B, del que no se proporcionan detalles de arquitectura, datos de entrenamiento ni proceso de alineacion. Por el nombre y las etiquetas se infiere una arquitectura de mezcla de expertos con aproximadamente 35 mil millones de parametros totales y 3 mil millones activos por token, pero esta cifra no esta confirmada en la informacion disponible.

La contribucion tecnica de este repositorio es la cuantizacion: se aplica un esquema de precision mixta por capas (Radiance MX3.2) que asigna 3 o 4 bits a los expertos segun criterios de sensibilidad, usando el formato IQR-V4. Ademas, se fusiona un modelo drafter de decodificacion especulativa (Dflash2) para acelerar la generacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base, no documentadas en esta ficha.
- Codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible; la model card no menciona etiquetas think.
- Decodificacion especulativa: si, mediante el drafter DFlash2 fusionado, orientada a reducir latencia.

## Casos de uso

- Inferencia local en GPUs de consumo: el esquema de cuantizacion mixta a 3 y 4 bits busca reducir la huella de memoria de un MoE de 35B para que quepa en GPUs consumer; se usaria con runtimes compatibles con el contenedor Radiance.
- Despliegue en hardware AMD RDNA4: las etiquetas rocm y rdna4 indican que el artefacto esta pensado para GPUs AMD con ROCm, un nicho con menos alternativas cuantizadas.
- Evaluacion de decodificacion especulativa: util para investigadores que quieran medir la ganancia de throughput al fusionar un drafter DFlash2 en un MoE cuantizado.
- Pruebas de precision mixta por capas: sirve como caso de estudio de como afecta asignar 3 bits a unos expertos y 4 a otros en la calidad final.
- Experimentacion en CDNA2: la comunidad Launch80 esta orientada a GPUs de consumo y CDNA2, por lo que el modelo encaja en laboratorios con ese hardware.
- Benchmarking de contenedores Radiance: permite comparar el rendimiento de este formato frente a GGUF o safetensors en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados medidos se anadiran tras la compilacion y las pruebas.

## Requisitos de hardware

- VRAM estimada: no disponible; dependeria de la cuantizacion mixta final, pero un MoE de 35B a 3-4 bits podria situarse en el rango de 15-25 GB, cifra no confirmada.
- GPU recomendadas: no disponible; las etiquetas apuntan a ROCm y RDNA4 (AMD).
- Compatibilidad con GPU consumer: presumiblemente si, dado el objetivo declarado de ejecucion en GPUs de consumo, pero sin confirmar.
- Opciones de despliegue: contenedor Radiance; compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Radiance-MX3.2-DFlash2 | 35B (nominal) | no disponible | Mixta 3/4 bits IQR-V4 | Apache 2.0 | En progreso, sin pesos |
| ukisai/Swift-Qwen4-35B-A3B | 35B (nominal) | no disponible | Original (sin cuantizar) | no disponible | Modelo base |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | Drafter | no disponible | Componente de decodificacion especulativa |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio no contiene el fichero del modelo; no es utilizable en produccion en su estado actual.
- No hay benchmarks, configuracion de servicio ni resultados medidos publicados.
- La cuantizacion a 3 bits en parte de los expertos puede degradar la calidad respecto al modelo base; no se ha documentado la perdida.
- No se especifican idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion: no evaluado en esta variante.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base y el drafter compartan esa licencia, dato no confirmado.
- El soporte de ROCm/RDNA4 puede implicar limitaciones de compatibilidad con toolchains de inferencia habituales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Radiance-MX3.2-DFlash2
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Proyecto Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
