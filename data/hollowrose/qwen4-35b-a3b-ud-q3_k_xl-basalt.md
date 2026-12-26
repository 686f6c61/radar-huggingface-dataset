# HollowRose/Qwen4-35B-A3B-UD-Q3_K_XL-Basalt

## Resumen

Qwen4-35B-A3B UD-Q3_K_XL (Basalt) es un empaquetado en un unico archivo del modelo Qwen4-35B-A3B de la familia Qwen, creado por el usuario HollowRose a partir de la cuantizacion dinámica UD-Q3_K_XL publicada por unsloth en formato GGUF. El modelo subyacente es un transformer de arquitectura MoE (mixture of experts) con vision y decodificacion especulativa, pensado para cargas multimodales de imagen y texto.

La relevancia de este paquete reside en que agrupa en un solo fichero de 30,79 GiB los pesos cuantizados en Q3_K_XL, el drafter DFlash 2 para decodificacion especulativa sin perdida y la torre de vision, todo en el formato propietario Basalt. No se ha recuantizado nada: los tensores proceden del GGUF original de unsloth y las secciones de drafter y vision se copian byte a byte del paquete NVFP4 oficial de jesdga. Su proposito es ofrecer una alternativa mas ligera que los packs de 8 bits y 6 bits de la misma familia para equipos con menos memoria.

El paquete solo carga en Basalt, no en llama.cpp ni en otros runtimes GGUF, y no dispone de mediciones de calidad propias en la informacion disponible; se recomienda ejecutar `basalt-bench --quality` contra la referencia BF16 si se necesitan cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); pesos derivados de Qwen4-35B-A3B |
| Parametros totales | 35B (indicado en el nombre del modelo) |
| Parametros activos | 3B (indicado en el nombre del modelo) |
| Longitud de contexto | configurable hasta 262.144 en Basalt (`--max-context 262144`) |
| Tipos de cuantizacion | UD-Q3_K_XL (GGUF, sin recuantizacion); KV cache int8 opcional |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (`.basalt`, formato propietario) |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un modelo MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, segun el nombre del modelo. El paquete Basalt conserva los tensores del GGUF `UD-Q3_K_XL` de unsloth, que a su vez es una cuantizacion dinamica de la family de cuantizaciones UD. No se ha realizado recuantizacion: expertos enrutados, proyecciones y tablas son los bloques propios del GGUF, movidos al layout de Basalt mediante `tools/convert/convert.py` del repositorio basalt (commit `a4576accf`).

El empaquetado aniade dos secciones clave: el drafter DFlash 2, procedente de RadixArk/Qwen4-35B-A3B-Dflash2 y copiado tal cual desde el NVFP4 de jesdga, que proporciona decodificacion especulativa sin perdida; y la torre de vision, copiada byte a byte del mismo paquete de referencia. La verificacion posterior (`convert.py --verify`) confirma 1022 tensores comprobados, 0 diferencias y todos los SHA-256 de seccion correctos. No se aportan datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en formato multimodal imagen-texto (`pipeline: image-text-to-text`).
- Capacidad de vision incorporada mediante torre de vision copiada del paquete NVFP4 de referencia.
- Decodificacion especulativa sin perdida mediante el drafter DFlash 2, que se carga automaticamente al servir el fichero en Basalt.
- Contexto configurable hasta 262.144 tokens con KV cache int8, lo que faculta conversaciones y documentos largos.
- Ejecucion en modo directo de PLE (`--ple-io direct`) y vision dinamica (`--vision dynamic`).
- Soporte de etiquetas think segun la referencia de la familia Qwen, si bien no se detalla explicitamente en la model card.
- Capacidades de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas figuran como "no disponibles").

## Casos de uso

- Atencion al cliente multimodal: el modelo admite entrada de imagen y texto, por lo que puede gestionar conversaciones multi-turno con capturas, facturas o fotos de productos, aprovechando la ventana configurable hasta 262.144 tokens para mantener contexto extenso entre turnos.
- Analisis documental con imagenes: combinando la torre de vision con un contexto de 262.144 tokens, es adecuado para extraer informacion de contratos, formularios escaneados o capturas de pantalla en flujos de clasificacion y resumen.
- Servidores de inferencia con memoria limitada: al estar en un unico fichero de 30,79 GiB y con cuantizacion Q3_K_XL, encaja en escenarios donde los packs Q6/Q8 no caben y el operador puede asumir la perdida de calidad asociada a la cuantizacion.
- Decodificacion especulativa de baja latencia: al incorporar el drafter DFlash 2 sin perdida, es idoneo para aplicaciones interactivas que req uieren reducir la latencia de generacion manteniendo la salida identica a la del modelo base cuantizado.
- Investigacion y evaluacion de cuantizaciones: sirve para comparar el comportamiento de Q3_K_XL frente a Q6_K_XL y Q8_K_XL en el mismo runtime, ejecutando `basalt-bench --quality` contra la referencia BF16.
- Integracion en pipelines de procesamiento de imagenes y texto: al ser un paquete unico con vision y pesos, simplifica despliegue en entornos donde Basalt es el runtime de referencia.
- Prototipado de agentes multimodales: el modelo puede recibir imagenes junto a texto como entrada, util para demos donde se requiere inspeccion visual previa a una respuesta textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la calidad no se ha medido para este pack y que la verificacion solo demuestra que los tensores son identicos al GGUF de origen; sugiere ejecutar `basalt-bench --quality` contra la referencia BF16 si se necesitan numeros. Se espera una calidad equivalente a la del GGUF UD-Q3_K_XL de unsloth, inferior a la de los packs Q6 y Q8 de la misma familia.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 30,79 GiB, por lo que al menos 32 GB de memoria en GPU o en memoria unificada para cargar los pesos completos; con KV cache int8 y contexto largo (hasta 262.144 tokens) la necesidad de memoria crece de forma considerable.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, se corresponde con GPU de gama alta de 32-40 GB o superiores, pero la model card no menciona modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: depende de la configuracion; con pesos de 30,79 GiB no cabe en GPUs de 16-24 GB, por lo que no es adecuado para consumidor salvo en configuraciones de memoria unificada o con VRAM superior a 32 GB.
- Opciones de despliegue: exclusivamente Basalt (`bin/basalt serve Qwen4-35B-A3B-UD-Q3_K_XL.basalt --kv int8 --max-context 262144 --ple-io direct --vision dynamic`). No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa con DFlash 2 reduce latencia de forma teorica al permitir varias predicciones por paso sin perdida, pero no se han publicado cifras.
- Tiempo de conversion a Basalt: 49 segundos en una maquina con 16 vCPU; la verificacion tardo 15 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Formato | Licencia |
|---|---|---|---|---|---|
| HollowRose/Qwen4-35B-A3B-UD-Q3_K_XL-Basalt | 35B totales / 3B activos | hasta 262.144 (Basalt) | UD-Q3_K_XL | Basalt | Apache-2.0 |
| lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT | 35B totales / 3B activos | no disponible | UD-Q8_K_XL | Basalt | Apache-2.0 |
| infboras/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt | 35B totales / 3B activos | no disponible | UD-Q6_K_XL | Basalt | Apache-2.0 |
| jesdga/Qwen4-35B-A3B-Basalt (NVFP4) | 35B totales / 3B activos | no disponible | NVFP4 | Basalt | Apache-2.0 |

Los tres primeros son variantes de cuantizacion del mismo modelo base Qwen4-35B-A3B en Basalt; el pack Q3_K_XL ofrece menor huella de memoria (30,79 GiB) a cambio de calidad inferior frente a Q6 y Q8. El pack NVFP4 de jesdga es la referencia oficial de la que se han copiado las secciones de drafter y torre de vision.

## Limitaciones y advertencias

- El fichero solo carga en Basalt; no es compatible con llama.cpp, Ollama ni otros runtimes GGUF, lo que restringe su adopcion.
- No se han publicado datos de calidad ni benchmarks para este pack; el autor reconoce que la calidad es inferior a la de los packs Q6 y Q8 de la misma familia.
- La cuantizacion Q3_K_XL implica una perdida de calidad apreciable frente a cuantizaciones mayores; el usuario debe validar el comportamiento en su carga antes de llevar el modelo a produccion.
- Los idiomas soportados figuran como no disponibles, por lo que no se puede garantizar cobertura linguistica.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto concretas en la informacion disponible.
- Licencia Apache-2.0 heredada del modelo base, sin restricciones comerciales conocidas; aun asi, se recomienda revisar los terminos del modelo base Qwen4-35B-A3B original.
- El tamano del repo (33,1 GB) y del fichero (30,79 GiB) exige almacenamiento y memoria considerables; no es adecuado para entornos con menos de 32 GB disponibles.
- El empaquetado depende del repositorio basalt (commit `a4576accf`) para su conversion; cambios en el formato o en la herramienta pueden afectar la carga.

## Enlaces

- [Hugging Face: HollowRose/Qwen4-35B-A3B-UD-Q3_K_XL-Basalt](https://huggingface.co/HollowRose/Qwen4-35B-A3B-UD-Q3_K_XL-Basalt)
- [GGUF base: unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Paquete NVFP4 de referencia: jesdga/Qwen4-35B-A3B-Basalt](https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt)
- [Repositorio Basalt](https://github.com/jesdga95/basalt)
- [Drafter DFlash 2: RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- [Pack hermano Q8_K_XL: lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT](https://huggingface.co/lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT)
- [Pack hermano Q8 abliterado: lukyjay/Huihui-Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-abliterated-BASALT](https://huggingface.co/lukyjay/Huihui-Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-abliterated-BASALT)
- [Pack hermano Q6_K_XL: infboras/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt](https://huggingface.co/infboras/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt)
- [Pack hermano Q4_K_XL: HollowRose/Qwen4-35B-A3B-UD-Q4_K_XL-Basalt](https://huggingface.co/HollowRose/Qwen4-35B-A3B-UD-Q4_K_XL-Basalt)
- [Pack abliterado Q3_K_XL: HollowRose/Huihui-Qwen4-35B-A3B-abliterated-UD-Q3_K_XL-Basalt](https://huggingface.co/HollowRose/Huihui-Qwen4-35B-A3B-abliterated-UD-Q3_K_XL-Basalt)
- [Modelo base original: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
