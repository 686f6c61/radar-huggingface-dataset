# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-BASALT

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-BASALT es un paquete de pesos cuantizados de tipo Mixture-of-Experts derivado de Mistral AI Nemochonk-Nano-95B-A7B-Preview. El autor, abliter8-ai, publica una cuantizacion FITQ 2.0 de 3.15 bits por peso media, orientada al runtime nativo Basalt con descarga de expertos a CPU y soporte CUDA SM120. El modelo conserva las capacidades del base, incluida vision, cabezal de prediccion multi-token y una LoRA de abliteracion ortogonal, reduciendo el repositorio a 45.9 GB.

La propuesta resuelve el problema de ejecutar un MoE de 95.000 millones de parametros totales con 7.000 millones activos en un solo GPU de consumo o profesional modesto mediante mezcla de precision selectiva: el tronco y las capas compartidas se mantienen a 4 bits o mas, `lm_head` a 6 bits y los expertos se cuantizan agresivamente segun sensibilidad. El resultado declarado por el autor es una reduccion de divergencia KL mediana del 1,9 por ciento frente a un control EXL3 de 3.16 bpw.

Es relevante porque demuestra un flujo de cuantizacion MoE de bajo bitrate con verificacion numerica detallada, aunque su ecosistema (formato `.basalt` propietario) y su licencia no definida limitan su adopcion directa en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts basada en transformer (base Mistral, etiqueta `mistral5`), con prediccion multi-token `s125` y LoRA residual de rango 3 |
| Parametros totales | 95B (según nombre del modelo base) |
| Parametros activos | 7B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 mixed-precision: 16 codigos (`fq0p5`-`fq6` + `plain8`), 4 niveles de expertos, tronco >= 4.0 bpw, `lm_head` 6.0 bpw, media 3.1452 bpw |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Bundle nativo Basalt (`.basalt`, 42.73 GiB) + parche `basalt_fitq2.patch`, safetensors para la LoRA de abliteracion |

## Arquitectura y entrenamiento

El paquete parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE de 95B totales y 7B activos. La cuantizacion aplica trellis dividido con convolucion de cola mordida (FITQ 2.0), escalas rotadas por fila en fp32 (`fitq_srow`) refinadas mediante refit de Hessian en FP64 y rotaciones Walsh-Hadamard Sylvester de 128x128 en proyecciones alineadas a 128. La asignacion de bits es ponderada por sensibilidad: los expertos se reparten en cuatro niveles, mientras atencion y capas compartidas quedan en 4.0 bpw o superior.

No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF/DPO). El autor declara verificacion numerica del port: paridad de motor con coseno 1.0000000 y error relativo L2 de 0.0006175, fidelidad de la LoRA de abliteracion con error medio absoluto maximo de 2,09e-06 y restauracion exacta de los 18 tensores BF16 del cabezal MTP `s125` (aceptacion en profundidad 2 del 56,96 por ciento, 2,139 tokens por ronda). Incluye una base de steering ortogonal separada (`abliteration_edit.safetensors`) en bloques 8 a 35.

## Capacidades

- Generacion de texto y razonamiento con presupuesto de pensamiento limitado (la evaluacion se hizo con 64 tokens de presupuesto y etiquetas think).
- Programacion en Python: 8/10 en la bateria `coding_10`.
- Function calling estricto: 16/16 nombres correctos y 14/16 argumentos estrictos.
- Cumplimiento de formato y JSON: 5/6 en `ifeval_json_6`.
- Capacidad de vision heredada del base, incluida en el bundle `.basalt`.
- Prediccion multi-token especulativa nativa (`s125`, profundidad 2) con aceptacion del 56,96 por ciento.
- LoRA de abliteracion ortogonal (`OpenUncensored`, pl2pcasub) para reducir rechazos.
- Completaciones limpias: 10/10 sin degeneracion; 0/94 loops de 8-gramos ni estancamientos.
- Rendimiento multilingue e idiomas concretos: no disponible.

## Casos de uso

- Asistente de programacion local: el modelo genera y revisa codigo Python con 8/10 en la bateria del autor y puede desplegarse en un solo GPU con descarga de expertos a CPU, adecuado para entornos con privacidad de datos.
- Automatizacion de agentes con tool calling: sus 16/16 nombres y 14/16 argumentos estrictos lo hacen viable para pipelines que invocan APIs o funciones internas con esquemas estrictos.
- Generacion de JSON estructurado: 5/6 en restricciones de formato lo permite en extraccion de entidades o rellenado de formularios, aunque conviene validar la salida.
- Inferencia especulativa de baja latencia: el cabezal `s125` con profundidad 2 y aceptacion del 56,96 por ciento reduce rondas de decodificacion en servidores con un solo GPU.
- Analisis de imagenes en local: la capacidad de vision incluida en el bundle permite tareas de descripcion o extraccion sobre capturas y documentos.
- Evaluacion de cuantizacion MoE extrema: sirve como referencia para investigadores que comparan bitrates de 3,15 bpw frente a EXL3 o formatos GGUF de baja precision.
- Despliegue en hardware de consumo o profesional limitado: la combinacion CUDA SM120 + offload a CPU esta pensada para equipos con VRAM insuficiente para los 95B completos.
- Prototipado de modelos sin filtros: la LoRA de abliteracion separada permite estudiar comportamientos sin censura manteniendo los pesos base intactos.

## Benchmarks y rendimiento

| Metrica | 3.15 bpw FITQ 2.0 | Control 3.16 bpw EXL3 | Referencia MXFP4/BF16 |
|---|---:|---:|---:|
| Perplejidad teacher-forced | 1.58817 | 1.58959 | 1.54897 |
| KL mediana (nats/tok) | 0.004062 | 0.004142 | suelo BF16: 0.00017 |
| KL media (nats/tok) | 0.025738 | 0.027074 | no disponible |
| Aceptacion MTP `s125` prof. 2 | 56.96% (2.139 tok/ronda) | no disponible | 18/18 tensores BF16 |
| Fidelidad LoRA abliteracion | error medio abs. max. 2.09e-06 | gate < 8.0e-4 | no disponible |
| Paridad numerica de motor | coseno 1.0000000, rel L2 0.0006175 | gate >= 0.9998, rel L2 < 0.003 | no disponible |

Bateria de 94 prompts con 64 tokens de presupuesto de pensamiento: programacion Python 8/10, tool calling 16/16 nombres y 14/16 argumentos estrictos, formato/JSON 5/6, Hermes ingles 10/10, 0/94 loops o estancamientos. Evaluacion pareada de 48 preguntas por 3 semillas: 137/144 (95,1%) empatado con el control EXL3 de 3.16 bpw.

## Requisitos de hardware

- VRAM estimada: el bundle nativo ocupa 42.73 GiB en disco; con descarga de expertos a CPU, la VRAM necesaria para tronco, atencion y `lm_head` es inferior, pero el autor no publica cifras exactas.
- GPU recomendadas: CUDA SM120 (Blackwell de consumo o profesional) segun el parche `basalt_fitq2.patch`; tambien hay variantes FLARE para Hopper/Blackwell, STRATA para Radeon, CRUCIBLE para Strix Halo `gfx1151` y SNAP-GGUF para Snapdragon Oryon.
- GPU de consumo: es el objetivo declarado del perfil Basalt (un solo GPU + offload de expertos a CPU), aunque no se indica modelo concreto compatible.
- Opciones de despliegue: runtime Basalt con el parche nativo, PyTorch de referencia en la variante canonica, ExLlamaV3 en la variante `-loaf` pre-fusionada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; solo se reporta la aceptacion MTP de 2,139 tokens por ronda como indicador indirecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este (3.15bpw-BASALT) | 95B totales / 7B activos | no disponible | FITQ 2.0, 3.15 bpw | no disponible | Basalt, CUDA SM120 + CPU offload |
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw | 95B / 7B | no disponible | FITQ 2.0, 3.15 bpw | no disponible | CUDA / PyTorch de referencia |
| Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-BASALT | 95B / 7B | no disponible | FITQ 2.0, 1.9 bpw | no disponible | Basalt, menor huella |
| Control EXL3 3.16 bpw | 95B / 7B | no disponible | EXL3 3.16 bpw | no disponible | Referencia del autor |
| Base mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible | MXFP4/BF16 | no disponible | Hugging Face |

La ventaja documentada frente al control EXL3 es de 1,9 por ciento menos KL mediana y perplejidad ligeramente inferior; frente a las variantes de 1.9 bpw no hay datos comparativos publicados.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial ni la redistribucion de los pesos.
- Formato propietario `.basalt` y dependencia de un parche concreto (`c8735bdad7a4`): no es compatible con runtimes estandar como vLLM, llama.cpp u Ollama, lo que limita portabilidad.
- La cuantizacion a 3.15 bpw introduce degradacion medible frente al BF16: perplejidad 1.58817 frente a 1.54897 y KL media 0.0257, con sensibilidad en la cola de distribucion.
- La LoRA de abliteracion modifica el comportamiento de seguridad y puede favorecer salidas no filtradas; debe considerarse un riesgo en despliegues publicos.
- El test externo `kittyCart` (recuperacion) queda excluido de los criterios de aptitud del modelo; no se garantiza el enrutamiento de memoria.
- No se publican idiomas soportados ni longitud de contexto; no se puede asumir cobertura multilingue ni ventanas largas.
- Riesgo de alucinacion de modelos MoE no cuantificado; las capacidades se evaluaron con presupuesto de pensamiento de solo 64 tokens.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta, sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-BASALT
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante canonica CUDA/PyTorch 3.15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw
- Variante Basalt 1.9 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-BASALT
- Variante Strata (Radeon/CUDA) 3.15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA
- Variante HyperFlare (Hopper/Blackwell) 3.15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE
- Variante Crucible (Strix Halo) 3.15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-CRUCIBLE
- Variante Snapdragon GGUF 1.9 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-SNAP-GGUF
- Variante pre-fusionada ExLlamaV3 `-loaf`: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-loaf
- Metricas de cualificacion: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-BASALT/blob/main/qualification.json
