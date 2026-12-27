# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA es un adaptador LoRA de rango 3 publicado por abliter8-ai que aplica una edicion proyectiva de "abliteration" (eliminacion de la direccion de rechazo) sobre el checkpoint cuantizado EXL3 a 2,18 bits por peso de NemoChonk Nano 95B, un modelo MoE de Mistral. El adaptador pesa 2.325.184 bytes (2,22 MiB) y sustituye a una copia completa "uncensored" de 28-39 GiB: en lugar de duplicar el modelo, se acopla al pack EXL3 y reproduce la edicion sobre 72 matrices de salida de los bloques decodificadores logicos 8 a 35 (`mixer.o_proj`, `ffn.shared_w2`, `ffn.routed_expert_up_proj`).

El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, con 95.200 millones de parametros totales, unos 6.700 millones activos por token, 512 expertos enrutados por capa (10 seleccionados por token mas 1 experto compartido), entrada de texto e imagen y una ventana de contexto de 1.048.576 tokens. El adaptador esta entrenado especificamente contra la matriz cuantizada `W` del pack de 2,18 bpw, por lo que no es intercambiable con otras tasas de bits.

Su relevancia practica es de ingenieria: permite alternar entre comportamiento alineado y "abliterado" adjuntando o desacoplando 2,3 MB de PEFT sin recompilar pesos, con un error absoluto medio de 0,000651 (maximo 0,001341) frente a la edicion abliterada de referencia. La ficha se centra en el adaptador; las capacidades y requisitos del modelo base se detallan cuando la informacion esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, rango 3) sobre un transformer MoE de Mistral; adaptador de abliteracion para EXL3 / ExLlamaV3 |
| Parametros totales | 2.325.184 bytes (2,22 MiB) en `adapter_model.safetensors`; el modelo base tiene 95.200 millones |
| Parametros activos | El modelo base activa unos 6.700 millones por token; el adaptador no aplica |
| Longitud de contexto | 1.048.576 tokens (modelo base) |
| Tipos de cuantizacion | EXL3 a 2,18 bits por peso (solo compatible con ese pack); adaptador en BF16 |
| Idiomas soportados | en, fr, de, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (`license: other`) |
| Formato de pesos | safetensors (PEFT LoRA); el pack base usa formato EXL3 (`trellis`, `mul1`) |

## Arquitectura y entrenamiento

El adaptador codifica un subespacio de direccion de rechazo de rango 3 extraido de `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` (sha256 `29b6c8b38d933396...`) y lo aplica como actualizacion proyectiva en el espacio de salida `dW = -B diag(s) B^T W`. Se despliega sobre las 72 matrices de escritura de salida de los bloques 8..35. Como la actualizacion depende de la matriz `W` cuantizada concreta del checkpoint, existe un adaptador emparejado por tasa de bits: este es el de 2,18 bpw y hay otro separado para 3,02 bpw.

El modelo base emplea 512 expertos enrutados por capa con 10 activos por token, mas un experto compartido, y admite texto e imagen. Mistral incluye una cabeza de prediccion multi-token (MTP) que borra 3 tokens por adelantado; abliter8-ai entrenado ademas una cabeza propia, `s125`, que borra hasta 5 tokens. Como drafter externo opcional existe `TensorFold/NemoChonk-Nano-95B-A7B-DFlash2`. No hay informacion disponible sobre el dataset de entrenamiento, tokens, RLHF/DPO ni proceso de calibracion del adaptador mas alla de la mencion al script `mtp_train_v2.py` y al proceso de decodificacion bit-exacta de las matrices EXL3 `mul1`.

## Capacidades

- Generacion de texto en el modelo base, con soporte declarado de ingles, frances, aleman y chino.
- Entrada multimodal de texto e imagen (segun la model card del base de Mistral).
- Reduccion de rechazos mediante la edicion de abliteracion al cargar el adaptador sobre el pack EXL3 de 2,18 bpw.
- Alternativa a una copia full "uncensored" con coste de almacenamiento de 2,22 MiB.
- Inferencia con EXL3 / ExLlamaV3 / TabbyAPI y use con los servidores `basalt` y `Crucible` (`--ablate` sidecar de 1,03 MB para cambio por peticion).
- Decodificacion especulativa con cabeza MTP del base (3 tokens) o la entrenada `s125` (hasta 5 tokens).
- Tool calling, function calling y modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de 95B en una sola GPU consumer: el adaptador permite servir el pack EXL3 de 2,18 bpw en una RTX 3090 (configuracion probada), evitando duplicar el modelo.
- Investigacion sobre alineacion y rechazo: permite alternar por peticion entre comportamiento alineado y abliterado para estudiar diferencias de respuesta sin reinstanciar el modelo.
- Pipelines de evaluacion comparativa de seguridad: cargando el LoRA y luego descartandolo se comparan ambas versiones bajo el mismo backend, ahorrando 28-39 GiB por checkpoint.
- Servidores de inferencia con EXL3/ExLlamaV3 o TabbyAPI: el formato PEFT del adaptador encaja en el flujo de carga de LoRA de esos motores.
- Contexto masivo: tareas sobre documentos largos (hasta 1.048.576 tokens) que en el base requieren KV cache extensa; el adaptador no anade coste de contexto.
- Investigacion multimodal: el base acepta imagen y texto, por lo que el adaptador hereda esa entrada para analisis de documentos escaneados.
- Reduccion de latencia en produccion: sirviendose con la cabeza MTP propia `s125` o la del base se reduce el numero de pasos autoregresivos sin un drafter adicional.
- Abliteration por peticion en entornos multi-tenant: el sidecar `--ablate` de `basalt`/`crucible` permite activar y desactivar sin VRAM adicional ni interferencia en KV.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se reporta la fidelidad de la edicion: error absoluto medio de 0,000651 y maximo de 0,001341 frente a la proyeccion abliterada completa, medido sobre las 72 matrices `mul1` decodificadas de EXL3 a 2,18 bpw. Existe un unico registro de ejecucion sobre Nvidia GeForce RTX 3090 con Ubuntu 26.04 LTS, kernel 7.0.0-28-generic y `Strata EXL3 v2`, sin cifras de throughput ni latencia publicadas.

## Requisitos de hardware

- VRAM estimada: no disponible; los pesos del base a 2,18 bpw ocupan entorno a 26 GB, mas KV cache de 1.048.576 tokens de contexto, que domina el consumo.
- GPU recomendadas: RTX 3090 (unica configuracion documentada con `Strata EXL3 v2`); el SoC Strix Halo se menciona via `Crucible` (`crucible-strix-halo`).
- Consumer GPU: si, el pack de 2,18 bpw esta pensado para GPUs de 24 GB como la RTX 3090, condicionado por la longitud de contexto usada.
- Opciones de despliegue: ExLlamaV3, TabbyAPI (carga nativa de LoRA PEFT), y los servidores propios `abliter8-ai/basalt` y `Crucible` con el sidecar `--ablate`.
- Latencia y throughput: no disponibles; el respaldo MTP y el drafter `DFlash2` pueden mejorar la velocidad de generacion pero no hay cifras publicadas.
- Espacio de almacenamiento: 2,22 MiB para el adaptador frente a 28-39 GiB para una copia uncensored completa.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Edicion de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este LoRA sobre pack EXL3 2,18 bpw | Adaptador PEFT | 2,22 MiB sobre 95B | 1.048.576 | Por proyeccion, fidelidad 0,000651 MAE | mistral-5-ecosystem-open-weight-license | HF (69 descargas) |
| `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` | Checkpoint completo | 95B | 1.048.576 | Abliteracion completa | no disponible | HF |
| `abliter8-ai/...-EXL3-3.02bpw-Abliteration-LoRA` | Adaptador PEFT | ~2 MB sobre 95B | 1.048.576 | Solo para pack de 3,02 bpw | misma licencia | HF |
| `TensorFold/NemoChonk-Nano-95B-A7B-DFlash2` | Drafter | no disponible | no disponible | No aplica | no disponible | HF |

La ventaja diferencial de este adaptador frente a la copia uncensored es el coste de almacenamiento y la posibilidad de activarlo y desactivarlo; frente al LoRA de 3,02 bpw, la incompatibilidad es funcional y no de calidad.

## Limitaciones y advertencias

- Acoplamiento exacto al pack de 2,18 bpw: usarlo con otro checkpoint EXL3 o con otra tasa de bits produce una edicion incorrecta, ya que `dW` depende de la `W` cuantizada. Para 3,02 bpw existe un adaptador distinto.
- No funciona solo: sin el pack base cargado el adaptador no tiene efecto.
- Bypass deliberado de los rechazos de seguridad: puede producir contenido que el modelo alineado rechazaria, con implicaciones legales y de politica que el operador debe asumir.
- Licencia `mistral-5-ecosystem-open-weight-license`: hay que revisar `LICENSE.md` y las condiciones de redistribucion antes de uso comercial o de distribucion del modelo con el adaptador.
- Idioma y cobertura: el base declara en, fr, de, zh; el rendimiento fuera de esos idiomas no esta documentado y el adaptador no aporta informacion.
- Contexto: la ventana declarada de 1.048.576 tokens no implica atencion efectiva a la longitud maxima; no hay datos de degradacion por posicion.
- Evidencia empirica limitada: una sola ejecucion registrada (RTX 3090, `Strata EXL3 v2`), con 69 descargas y 0 likes; no hay benchmarks publicados ni pruebas de reproducibilidad con otras GPUs.
- Detalles del proceso de extraccion de la direccion de rechazo (dataset, tokens, criterios) no disponibles; tareas de alineacion y seguridad deben validarse con mediciones propias.
- El almacenamiento del repo es de 0,00 GiB con un fichero grande gestionado por LFS; la cuantizacion EXL3 requiere decodificacion `mul1` bit-exacta, por lo que motores que no soporten ExLlamaV3 no son validos.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA
- Pack base EXL3 a 2,18 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw
- Adaptador equivalente para 3,02 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA
- Modelo base de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint uncensored de referencia: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Drafter externo DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Copia EXL3 de 8 bits del drafter: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Repositorio de entrenamiento y scripts: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Servidor basalt: https://github.com/abliter8-ai/basalt
- Servidor Crucible para Strix Halo: https://github.com/abliter8-ai/crucible-strix-halo
