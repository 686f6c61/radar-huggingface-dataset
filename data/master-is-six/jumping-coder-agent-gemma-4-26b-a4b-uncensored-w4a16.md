# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16 es una cuantizacion oficial de tipo W4A16 INT4 (grupo 32, simetrica, MSE-optima, esquema `pack-quantized` de `compressed-tensors`) del modelo Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored, publicado por el usuario master-is-six. Se trata de un modelo de arquitectura MoE derivado de la familia Gemma 4, con 25.805.936.206 parametros totales y aproximadamente 4.000 millones de parametros activos por token, orientado a generacion de codigo, uso de herramientas y tareas de agente multimodal (entrada imagen-texto).

El modelo base declara resultados de HumanEval del 96,3 %, Tool-Call JSON del 80,0 %, 0/12 de rechazos y 0 de "AI-Slop", y se presenta como una variante "uncensored" post-entrenada. La cuantizacion reduce el peso total a 16,01 GiB en 4 shards de safetensors (35.743 tensores), lo que permite inferencia en una unica GPU de 24 GB (RTX 3090, RTX 4090, L4) con margen para cache KV.

La relevancia actual reside en que combina un MoE de 26B con solo 4B activos, vision preservada al 100 % y compatibilidad bit-exacta con el esquema de `cyankiwi/gemma-4-26B-A4B-it-AWQ-4bit`, lo que facilita su despliegue en vLLM y SGLang en hardware de consumo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4), multimodal image-text-to-text |
| Parametros totales | 25.805.936.206 (25,8B) |
| Parametros activos | Aproximadamente 4B (variante A4B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 32768`) |
| Tipos de cuantizacion | W4A16 INT4, grupo 32, simetrica MSE-optima, `compressed-tensors` `pack-quantized` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 35.743 tensores, 16,01 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) de la familia Gemma 4, con 25,8B parametros totales y aproximadamente 4B activos por token, lo que reduce el coste computacional de inferencia respecto a un denso de tamano equivalente. Mantiene torre de vision (`vision_tower`, `embed_vision`) y proyector multimodal, por lo que acepta entradas de imagen y texto. La cuantizacion W4A16 aplica INT4 simetrico con grupo 32 y criterio MSE-optimo sobre las capas `mlp.*` y `router.proj`, mientras que `vision_tower`, `embed_vision`, `embed_tokens` y `lm_head` se preservan en BF16 completo; el autor reporta una similitud coseno minima (`min_cos`) de 0,99351 frente al modelo original.

El modelo base se describe como "post-trained" y "uncensored", es decir, sometido a un ajuste posterior que elimina o reduce los mecanismos de rechazo (el autor reporta 0/12 rechazos). No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF, DPO u otras tecnicas de alineamiento. Tampoco se especifican innovaciones de decodificacion (especulativa, atencion lineal, etc.). La cuantizacion conserva el esquema exacto de `compressed-tensors` `pack-quantized` compatible con vLLM y SGLang.

## Capacidades

- Generacion de texto y razonamiento general en un modelo MoE de 26B con 4B activos.
- Generacion de codigo: el modelo base declara 96,3 % en HumanEval.
- Uso de herramientas (tool calling / function calling): 80,0 % en Tool-Call JSON segun el autor; el ejemplo de despliegue activa `--enable-auto-tool-choice` y `--tool-call-parser gemma4`.
- Razonamiento multi-paso y modo agente: el nombre del modelo ("Agent") y el parser de razonamiento `gemma4` sugieren soporte de cadenas de razonamiento con etiquetas think.
- Capacidades multimodales: pipeline `image-text-to-text`, con torre de vision preservada en BF16.
- Multilingue: no disponible (no se enumeran idiomas en la informacion).
- Modo "uncensored": el autor reporta 0/12 rechazos y 0 de "AI-Slop".
- Compatibilidad de despliegue con vLLM y SGLang mediante `compressed-tensors`.

## Casos de uso

- Generacion de codigo en produccion: el modelo base declara 96,3 % en HumanEval y soporta tool calling, por lo que puede integrarse en pipelines de CI/CD para autocompletar, refactorizar o generar tests con validacion mediante herramientas externas.
- Agentes de codigo multi-paso: con 4B parametros activos y soporte de parser de razonamiento `gemma4`, es adecuado para bucles de agente que planifican, invocan herramientas y verifican resultados en una unica GPU de 24 GB.
- Asistente de atencion al cliente con vision: al aceptar entradas image-text-to-text, puede procesar capturas de pantalla o imagenes de productos junto con texto en conversaciones multi-turno.
- Despliegue en hardware de consumo: al ocupar 16,01 GiB en INT4, cabe en RTX 3090, RTX 4090 o L4 con cache KV para contextos de hasta 32K segun el ejemplo de despliegue, lo que habilita prototipado y demos locales.
- Procesamiento de documentos con imagenes: extraccion y razonamiento sobre formularios, facturas o diagramas combinando la torre de vision con generacion de texto estructurado.
- Automatizacion de tareas con function calling: integracion en orquestadores que requieren salida JSON de llamadas a herramientas (80,0 % declarado en Tool-Call JSON).
- Investigacion sobre modelos sin rechazo: variante uncensored util para estudiar comportamiento de modelos post-entrenados sin mecanismos de refusal, con las cautelas eticas correspondientes.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los declarados por el autor para el modelo base, no verificables de forma independiente:

| Benchmark | Resultado declarado |
|---|---|
| HumanEval | 96,3 % |
| Tool-Call JSON | 80,0 % |
| Refusal | 0/12 |
| AI-Slop | 0 |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) ni comparativas con otros modelos en la informacion disponible. No se dispone de datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: 16,01 GiB de pesos en INT4; con cache KV y overhead de runtime, encaja en una GPU de 24 GB con `--gpu-memory-utilization 0.90`.
- GPU recomendadas: RTX 3090, RTX 4090, L4 (24 GB) para una sola tarjeta; A100 y H100 para mayor throughput o contextos mas largos.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 de 24 GB.
- Opciones de despliegue: vLLM y SGLang (esquema `compressed-tensors` `pack-quantized`). El autor proporciona el comando `vllm serve ... --gpu-memory-utilization 0.90 --max-model-len 32768 --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|---|
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16 | 25,8B | ~4B | No disponible (ejemplo 32K) | W4A16 INT4 | Apache 2.0 | Variante uncensored, vision preservada |
| cyankiwi/gemma-4-26B-A4B-it-AWQ-4bit | 26B (familia) | ~4B | No disponible | AWQ 4-bit | No disponible | Esquema compatible segun el autor; variante "it" |
| master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored (base) | 25,8B | ~4B | No disponible | BF16 | Apache 2.0 | Modelo sin cuantizar del que deriva esta ficha |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la ausencia de mecanismos de rechazo (0/12 declarado) implica riesgo de generar contenido inapropiado, danino o no alineado con politicas; requiere moderacion externa en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de calibracion; los benchmarks declarados (HumanEval, Tool-Call JSON) no cubren veracidad.
- Idiomas: no se especifican los idiomas soportados, lo que limita la evaluacion de calidad multilingue.
- Contexto: la longitud de contexto no se declara en la model card; el ejemplo de despliegue usa 32K, pero no se confirma como maximo oficial.
- Cuantizacion: aunque el autor reporta `min_cos` de 0,99351, la perdida de precision INT4 puede afectar a tareas sensibles; conviene validar en el caso de uso concreto.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas; verificar antes de produccion.
- Procedencia: autor individual (`master-is-six`), sin publicacion de paper ni evaluacion independiente; los resultados son autodeclarados.
- Fecha de creacion futura (2026-12-09) en los metadatos de Hugging Face, lo que sugiere posible inconsistencia en la informacion del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16
- Modelo base: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- Modelo de referencia de esquema: https://huggingface.co/cyankiwi/gemma-4-26B-A4B-it-AWQ-4bit
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
