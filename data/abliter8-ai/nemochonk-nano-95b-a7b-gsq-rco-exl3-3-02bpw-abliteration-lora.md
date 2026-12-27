# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA

## Resumen

`NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA` es un adaptador LoRA de rango 3 publicado por abliter8-ai para el repositorio de pesos cuantizados EXL3 a 3.02 bits por peso (bpw) de NemoChonk Nano 95B, un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Mistral. El modelo base cuenta con 95.200 millones de parametros totales, de los cuales aproximadamente 6.700 millones se activan por token, acepta texto e imagenes como entrada y dispone de una ventana de contexto de 1.048.576 tokens. El adaptador ocupa exactamente 2.325.184 bytes (2,22 MiB) y su proposito es reducir el comportamiento de rechazo del modelo base cuando se carga junto al checkpoint EXL3 de 3.02 bpw.

El adaptador empaqueta un subespacio de direccion de rechazo de rango 3 extraido de `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` y lo aplica como una proyeccion sobre el flujo residual en las 72 matrices de escritura de salida de los bloques decodificadores logicos 8 a 35 (`mixer.o_proj`, `ffn.shared_w2` y `ffn.routed_expert_up_proj`). Segun la model card, la actualizacion es equivalente a una ablacion proyectiva completa hasta un error absoluto medio de 0.000680 respecto a las matrices `mul1` decodificadas del checkpoint EXL3.

Su relevancia practica reside en el ahorro de almacenamiento y de memoria: en lugar de mantener una segunda copia completa del modelo de 95B (que ocuparia entre 28 y 39 GiB), el adaptador permite activar o desactivar el comportamiento ablacionado cargando o descargando un fichero de 2,3 MB. No obstante, el adaptador esta calibrado especificamente para el checkpoint de 3.02 bpw y no es intercambiable con las variantes de 2.18 bpw ni de 8 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre transformer, con cabezal de prediccion multi-token (MTP); el repositorio es un adaptador LoRA PEFT sobre un checkpoint cuantizado EXL3 |
| Parametros totales | 95.200 millones (modelo base) |
| Parametros activos | Aproximadamente 6.700 millones por token (512 expertos enrutados por capa, 10 seleccionados por token mas 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 a 3.02 bpw (checkpoint objetivo); el adaptador se almacena en BF16 |
| Idiomas soportados | Ingles, frances, aleman y chino |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en el repositorio) |
| Formato de pesos | `adapter_model.safetensors` (PEFT / LoRA), compatible con exllamav3 y TabbyAPI |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE con 512 expertos enrutados por capa de expertos, de los cuales se seleccionan 10 por token junto con un experto compartido. Mistral entrega el checkpoint con su propio cabezal de prediccion multi-token que redacta 3 tokens por adelantado, lo que permite decodificacion especulativa sin un modelo borrador externo. abliter8-ai ha entrenado ademas un cabezal MTP propio denominado `s125` que redacta hasta 5 tokens, y existe un borrador opcional independiente, `DFlash2`, de TensorFold.

El adaptador LoRA es de rango 3 y se obtuvo mediante una actualizacion de ablacion proyectiva en el espacio de salida, expresada en la model card como `dW = -B diag(s) B^T W`. Dicha actualizacion depende directamente de la matriz de pesos cuantizada `W` de cada checkpoint, razon por la cual el adaptador se genero a medida contra el pack EXL3 de 3.02 bpw. La model card no proporciona detalle sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset ni etapas de RLHF o DPO), ni sobre el proceso concreto de extraccion del subespacio de rechazo.

## Capacidades

- Generacion de texto multilingue en ingles, frances, aleman y chino.
- Entrada multimodal de texto e imagenes en el modelo base.
- Ventana de contexto de 1.048.576 tokens, apta para documentos muy extensos y conversaciones de largo alcance.
- Decodificacion especulativa mediante cabezal MTP propio, con redaccion de hasta 5 tokens (variante `s125` entrenada por abliter8-ai, frente a los 3 tokens del cabezal de Mistral).
- Reduccion del comportamiento de rechazo mediante adaptacion estrecha de rango 3 sobre las capas de salida, sin sustituir el checkpoint cuantizado.
- Posibilidad de alternar entre comportamiento alineado y ablacionado cargando o descargando el adaptador, o bien mediante un sidecar en tiempo de ejecucion `--ablate` en los motores `basalt` y `Crucible`.
- Compatibilidad con el ecosistema exllamav3 y TabbyAPI al cargarse sobre el pack EXL3 exacto.

## Casos de uso

- Evaluacion de seguridad y robustez: los equipos de investigacion pueden comparar el comportamiento del modelo alineado frente al ablacionado sobre el mismo checkpoint de 3.02 bpw, cambiando solo un adaptador de 2,3 MB y sin duplicar el almacenamiento de un modelo de 95B.
- Servicio autoalojado con conmutacion por peticion: en motores que soportan el sidecar `--ablate` de abliter8-ai (`basalt` o `Crucible`), el operador puede activar o desactivar la ablacion por peticion con coste cero de VRAM y sin contaminacion de la cache KV.
- Procesamiento de documentos largos: la ventana de mas de un millon de tokens permite resumir, extraer y razonar sobre libros completos, expedientes o bases de codigo extensas sin troceado.
- Analisis de imagenes con texto asociado: la entrada multimodal del modelo base permite describir capturas, diagramas tecnicos o graficos dentro de flujos documentales.
- Generacion asistida con decodificacion especulativa: el cabezal MTP de hasta 5 tokens puede acelerar la inferencia en ecosistemas EXL3 sobre GPU de consumo o de gama alta con memoria insuficiente para el modelo completo en precision alta.
- Ocupacion reducida en nodos con memoria limitada: al trabajar sobre un pack de 3.02 bpw y no necesitar una segunda copia sin censura, encaja mejor en una unica GPU de 24-48 GB o en configuraciones divididas en varias GPU.
- Investigacion sobre direcciones de rechazo: el error absoluto medio documentado (0.000680) frente a la edicion proyectiva completa permiten reproducir estudios de mecanicismo interpretativo sobre el efecto de la ablacion en modelos MoE grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de seguridad o de tasa de rechazo; ademas, el autor indica explicitamente que no hay ejecuciones registradas de este repositorio en su registro y que las cifras proceden de una revision anterior de la ficha. La unica metrica tecnica publicada es de fidelidad de la adaptacion: error absoluto medio de 0.000680 y error absoluto maximo de 0.001323 sobre las 72 matrices `mul1` decodificadas del checkpoint EXL3 de 3.02 bpw.

## Requisitos de hardware

- El adaptador LoRA es de 2,22 MiB (2.325.184 bytes) en BF16 de rango 3: su huella en memoria es despreciable frente a la del checkpoint base.
- El requisito dominante es el del checkpoint EXL3 de 3.02 bpw de 95B: la VRAM necesaria depende del reparto de tipos del pack y de la cache KV para un contexto de hasta 1.048.576 tokens; la model card no publica cifras de VRAM.
- El modelo base no cabe en una GPU de consumo en precision alta; con un pack de 3.02 bpw y contexto moderado, los despliegues tipicos requieren GPU de gama alta (A100, H100, H200) o configuraciones multi-GPU (por ejemplo, 2-4 GPU de 24-48 GB), sin cifras confirmadas por el autor.
- Motores compatibles citados: exllamav3 y TabbyAPI, ademas de los servidores propios de abliter8-ai `basalt` y `Crucible`, que soportan el sidecar `--ablate` de 1,03 MB.
- No se indica compatibilidad directa con llama.cpp, Ollama, vLLM o TGI para este conjunto cuantizado EXL3.
- Latencia y throughput: no disponibles. La model card menciona los cabezales MTP (3 tokens del modelo base, hasta 5 tokens con `s125`) como mecanismo de aceleracion, pero no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este adaptador sobre el pack de 3.02 bpw | 95,2B totales / ~6,7B activos | 1.048.576 | EXL3 3.02 bpw + LoRA BF16 rango 3 | `mistral-5-ecosystem-open-weight-license` | Adaptador de 2,22 MiB; solo compatible con el pack de 3.02 bpw |
| `abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA` | 95,2B totales / ~6,7B activos | 1.048.576 | EXL3 2.18 bpw + LoRA | `mistral-5-ecosystem-open-weight-license` | Adaptador equivalente para el pack de 2.18 bpw; no intercambiable con el de 3.02 bpw |
| `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` | 95,2B totales / ~6,7B activos | 1.048.576 | Checkpoint completo sin cuantizar | No disponible | Origen del subespacio de rechazo; ocupa entre 28 y 39 GiB |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95,2B totales / ~6,7B activos | 1.048.576 | Checkpoint original de Mistral | `mistral-5-ecosystem-open-weight-license` | Modelo base alineado, con cabezal MTP propio de 3 tokens |
| `TensorFold/NemoChonk-Nano-95B-A7B-DFlash2` (y su copia EXL3 8 bpw) | No disponible | 1.048.576 | EXL3 8 bpw en la variante de abliter8-ai | No disponible | Borrador opcional para decodificacion especulativa |

## Limitaciones y advertencias

- El adaptador no funciona por si solo: requiere cargarse junto al checkpoint exacto `abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw`. No esta emparejado con otras tasas de bits (2.18 bpw u 8 bpw), segun indica la propia model card.
- La ablacion reduce los rechazos por construccion, lo que incrementa el riesgo de generar contenido sensible, danino o inapropiado sin filtro previo; debe valorarse el despliegue en produccion con moderacion externa.
- La model card advierte de que no hay ejecuciones registradas de este repositorio en el registro del autor, de modo que las propiedades descritas provienen de la revision anterior de la ficha.
- No se publican datos de sesgos, composicion de entrenamiento ni evaluaciones de alucinacion del modelo base.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones especificas para uso comercial; es necesario revisar el fichero `LICENSE.md` del repositorio antes de desplegar el modelo.
- La cuantizacion a 3.02 bpw introduce perdida de precision en los pesos; aunque el adaptador reproduce la edicion proyectiva con error absoluto medio de 0.000680, el rendimiento del modelo cuantizado frente al checkpoint original no se documenta.
- Los idiomas soportados declarados son solo ingles, frances, aleman y chino; no hay indicacion de calidad en castellano ni en otros idiomas.
- El contexto de 1.048.576 tokens no viene acompanado de cifras de VRAM ni de rendimiento para ventanas extremas.
- La compatibilidad se limita al ecosistema exllamav3 y TabbyAPI (y a los motores `basalt` y `Crucible` de abliter8-ai); no se garantiza en otros runtimes.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA
- Revision concreta del adaptador: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA/tree/bcb08d06be0e
- Pesos del adaptador: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA/blob/bcb08d06be0e3fe7a895770a798c4015578c087a/adapter_model.safetensors
- Checkpoint base EXL3 de 3.02 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw
- Adaptador equivalente para 2.18 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA
- Modelo de origen de la ablacion: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/001e8a39c5a0
- Parametros del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/001e8a39c5a0/params.json
- Borrador opcional DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Copia EXL3 8 bpw del borrador: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Repositorio de entrenamiento MTP y scripts: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Motor `basalt`: https://github.com/abliter8-ai/basalt
- Motor `crucible-strix-halo`: https://github.com/abliter8-ai/crucible-strix-halo
- Licencia: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA/blob/main/LICENSE.md
- Referencia tecnica arXiv citada en las etiquetas: https://arxiv.org/abs/2406.11235
