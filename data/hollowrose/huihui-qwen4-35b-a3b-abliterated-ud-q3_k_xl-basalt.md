# HollowRose/Huihui-Qwen4-35B-A3B-abliterated-UD-Q3_K_XL-Basalt

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-UD-Q3_K_XL-Basalt es un empaquetado en un unico archivo del modelo Qwen4-35B-A3B en su variante abliterated (sin direccion de rechazo) de huihui-ai, cuantizado con el metodo dinamico UD-Q3_K_XL de Unsloth y convertido al formato Basalt por HollowRose. El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) multimodal con 35 000 millones de parametros totales y 3 000 millones activos por token, capaz de procesar texto e imagenes.

El pack es relevante porque integra en un unico fichero tres componentes: los pesos cuantizados del modelo abliterated, el drafter DFlash 2 para decodificacion especulativa sin perdida y la torre de vision extraida del pack NVFP4 oficial de jesdga. El resultado cabe en 30,79 GiB y va dirigido a equipos con menos memoria que no pueden cargar los packs Q6_K_XL o Q8_K_XL.

La limitacion operativa principal es que el archivo solo puede cargarse en el runtime Basalt: no es compatible con llama.cpp, Ollama ni otros motores GGUF convencionales. Todo ello se distribuye con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision) con drafter especulativo DFlash 2 |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 262 144 tokens (configurado en el comando de servicio con `--max-context`) |
| Tipos de cuantizacion | UD-Q3_K_XL (GGUF dinamico de Unsloth); drafter y vision en NVFP4 empaquetados en Basalt |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (unico archivo, 30,79 GiB; tensor layout propio de Basalt) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 35B totales con 3B activos por token, con capacidad de vision (pipeline `image-text-to-text`). El checkpoint fue abliterado por huihui-ai, que elimino la direccion de rechazo en los pesos: el modelo se niega a contestar mucho menos que la version oficial. No consta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de RLHF/DPO del modelo base; todos esos datos son "no disponible".

El pack de HollowRose no requiere re-cuantizacion: los expertos enrutados, proyecciones y tablas de `UD-Q3_K_XL` de `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF` se colocan directamente en el layout Basalt, y la torre de vision y el drafter DFlash 2 se copian byte a byte de `Qwen4-35B-A3B-NVFP4.basalt` de jesdga. La verificacion documentada confirma 1022 tensores sin diferencias (0 differ, 0 copiados de `--sections-from`). El drafter DFlash 2 proporciona decodificacion especulativa sin perdida de calidad.

## Capacidades

- Generacion de texto multimodal: acepta texto e imagenes como entrada.
- Razonamiento y generacion de codigo (no se han publicado resultados que lo cuantifiquen en este pack).
- Decodificacion especulativa integrada con DFlash 2, activada automaticamente al cargar el modelo.
- Contexto de hasta 262 144 tokens configurable en `basalt serve`.
- Contexto KV en int8 (`--kv int8`) para reducir huella de memoria.
- Modo de vision dinamico (`--vision dynamic`) y E/S directa del motor de portafolio (`--ple-io direct`).
- Comportamiento "uncensored": al haberse eliminado la direccion de rechazo, puede producir contenido que el modelo original rechazaria.

## Casos de uso

- Despliegue local con memoria limitada: sirve como alternativa a los packs Q6/Q8 cuando el equipo solo dispone de ~32 GiB de VRAM/RAM, cargandose en Basalt con `--kv int8` y contexto reducido.
- Asistente multimodal en escritorio: analiza capturas y documentos escaneados junto a texto para tareas de resumen o extraccion.
- Procesamiento de documentos largos: el contexto de 262 144 tokens permite ingerir contratos, informes o libros completos en una sola llamada.
- Investigacion sobre alineacion y seguridad: el checkpoint abliterated es util para medir como el borrado de la direccion de rechazo afecta a tasas de negativa, sesgos y calidad.
- Generacion de codigo asistida: con 3B activos por token y drafter especulativo, se puede integrar en entornos de edicion de codigo autoalojados.
- Flujos de razonamiento multi-paso: al soportar ventanas muy largas, admite cadenas de razonamiento extendidas o debates entre agentes.
- Despliegue en clusters modestos: su tamano de 30,79 GiB permite instalarlo en una sola GPU de 40-48 GB o repartido entre dos GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este pack ni para el GGUF abliterated de origen. La model card indica expresamente que la calidad no se ha medido y que se espera la del `UD-Q3_K_XL` de huihui-ai, inferior a los packs Q6/Q8 por el menor peso de bits.

## Requisitos de hardware

- VRAM estimada: ~31 GiB solo para pesos; con KV en int8 y contexto completo la huella sube segun la longitud de contexto, por lo que conviene GPU de 40 GB o superior para contextos largos.
- GPU recomendadas: A100 40/80 GB, H100, L40S.
- GPU consumer: no cabe holgadamente en una RTX 4090 (24 GB) a 30,79 GiB de pesos; es viable con dos GPU compartiendo el archivo o en Apple Silicon con 32 GB unificados o mas.
- Motor de ejecucion: exclusivamente Basalt (`bin/basalt serve`), con `--kv int8`, `--max-context 262144`, `--ple-io direct` y `--vision dynamic`.
- No compatible con llama.cpp, Ollama, vLLM ni TGI por el formato propio.
- Conversion a Basalt documentada en 50 s con 16 vCPU; verificacion en 15 s.
- Latencia y throughput estimados: no disponibles (solo se indica que el drafter DFlash 2 aporta decodificacion especulativa sin perdida).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated UD-Q3_K_XL (Basalt) | 35B / 3B activos | 262 144 | Basalt (.basalt) | Apache-2.0 | Este pack; abliterated; solo Basalt |
| lukyjay/Huihui-Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-abliterated-BASALT | 35B / 3B activos | 262 144 | Basalt | Apache-2.0 | Misma base en Q8, mayor tamano y memoria |
| infboras/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt | 35B / 3B activos | 262 144 | Basalt | Apache-2.0 | Version no abliterated en Q6 |
| HollowRose/Qwen4-35B-A3B-UD-Q3_K_XL-Basalt | 35B / 3B activos | 262 144 | Basalt | Apache-2.0 | Hermano sin abliterar; recomendado si no se necesita |

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo, lo que rebaja la tasa de negativas pero deteriora la precision: la model card recomienda usar el pack no abliterated si no se requiere esta propiedad.
- Riesgo elevado de generar contenido inapropiado o peligroso que el modelo original rechazaria; la responsabilidad del uso recae en el usuario.
- Solo funciona en Basalt: no cargable en llama.cpp, Ollama ni otros runtimes GGUF.
- Calidad no medida en este pack; la cuantizacion Q3_K_XL tiene menor fidelidad que Q6/Q8.
- Idiomas soportados: no disponible.
- Sesgos heredados del modelo base y de los datos de entrenamiento: no disponible.
- Riesgo de alucinacion: no documentado en la informacion disponible; aplicable el de los transformers MoE de 3B activos.
- Licencia Apache-2.0 permite uso comercial, pero la abliteracion puede implicar restricciones adicionales en funcion del uso; verificar con el proveedor antes de produccion.
- Tags de la model card: `basalt`, `qwen4`, `qwen4-35b-a3b`, `moe`, `vision`, `dflash2`, `speculative-decoding`, `ud-q3_k_xl`, `abliterated`, `huihui`, `uncensored`.

## Enlaces

- Modelo: https://huggingface.co/HollowRose/Huihui-Qwen4-35B-A3B-abliterated-UD-Q3_K_XL-Basalt
- Pack hermano sin abliterar (UD-Q3_K_XL): https://huggingface.co/HollowRose/Qwen4-35B-A3B-UD-Q3_K_XL-Basalt
- Pack hermano en Q4: https://huggingface.co/HollowRose/Huihui-Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-Basalt
- Base abliterated GGUF: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack NVFP4 original (drafter y vision): https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Packs Q8 de referencia: https://huggingface.co/lukyjay/Huihui-Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-abliterated-BASALT
- Packs Q8 sin abliterar: https://huggingface.co/lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT
- Pack Q6: https://huggingface.co/infboras/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
- Commit del conversor: https://github.com/jesdga95/basalt/tree/a4576accf2380caf8e54a893931156ee2662a4b1
