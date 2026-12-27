# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw-Abliteration-LoRA

## Resumen

NemoChonk Nano 95B es un modelo de lenguaje MoE (mixture-of-experts) de Mistral, con 95,2 mil millones de parámetros totales y unos 6,7 mil millones activos por token. Acepta texto e imágenes como entrada y ofrece una ventana de contexto de 1.048.576 tokens. La ficha se centra en una LoRA de rango 3 de "abliteration" (supresión de mecanismos de rechazo) publicada por abliter8-ai para ajustarse exactamente al pack cuantizado EXL3 de 3,16 bpw.

El adaptador no es un modelo autónomo: pesa 2.325.184 bytes (2,22 MiB) en BF16 y aplica una proyección de rango 3 sobre las 72 matrices de salida de los bloques lógicos del decodificador 8..35 (`mixer.o_proj`, `ffn.shared_w2` y `ffn.routed_expert_up_proj`). El objetivo es reproducir el efecto de un checkpoint completamente "uncensored" (uns ~39 GiB) con un parche de 2,3 MB, y sin duplicar el reparto completo de pesos.

Su relevancia es práctica: permite alternar el comportamiento alineado y el "abliterado" adjuntando o retirando el LoRA, algo útil para equipos que evalúan la seguridad de un modelo o necesitan reducir rechazos en entornos de investigación y red teaming, sin almacenar dos copias de un modelo de 95B. La licencia "mistral-5-ecosystem-open-weight-license" hereda las restricciones del modelo base de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (transformer) sobre Mistral; 512 expertos enrutados por capa, 10 seleccionados por token + 1 experto compartido; cabeza MTP nativa (3 tokens) y cabeza MTP propia `s125` (hasta 5 tokens) |
| Parametros totales | 95,2 mil millones (modelo base) |
| Parametros activos | aprox. 6,7 mil millones por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 (ExLlamaV3) a 3,16 bits por peso; el adaptador LoRA está en BF16 |
| Idiomas soportados | en, fr, de, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors`, 2.325.184 bytes); checkpoint base en formato EXL3 |
| Modalidad | texto e imágenes de entrada |
| Tamano del adaptador | 2,22 MiB (2.325.184 B), rango 3 |
| Libreria | peft / exllamav3 / TabbyAPI |
| Matriz de aplicacion | bloques 8..35 (72 matrices de salida) |

## Arquitectura y entrenamiento

El modelo base (`mistralai/NemoChonk-Nano-95B-A7B-Preview`) es un transformer MoE de Mistral. Cada capa de expertos contiene 512 expertos enrutados, de los cuales 10 se activan por token más 1 experto compartido. El checkpoint de Mistral incorpora una cabeza de multi-token prediction (MTP) que redacta 3 tokens por adelantado, lo que permite decodificación especulativa sin un drafter separado. abliter8-ai entrenó además su propia cabeza MTP (`s125`) con hasta 5 tokens, y ofrece un drafter opcional externo (`TensorFold/NemoChonk-Nano-95B-A7B-DFlash2`).

El adaptador LoRA se deriva de `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` (`sha256: 29b6c8b38d933396…`). La técnica es una abliteración proyectiva en el flujo residual: se extrae un subespacio de dirección de rechazo de rango 3 y se aplica la actualización `dW = -B diag(s) B^T W` a las matrices `W` cuantizadas del pack EXL3. La edición se reproduce en el LoRA con un error absoluto medio de 0,000677 sobre las 72 matrices `mul1` decodificadas y un error máximo de 0,001529. No hay información disponible sobre el volumen de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO.

## Capacidades

- Generación de texto en contexto largo (1.048.576 tokens): mantiene estado a través de historiales extensos o corpus completos.
- Entrada multimodal: el modelo base acepta texto e imágenes.
- Razonamiento multilingüe en inglés, francés, alemán y chino.
- Decodificación especulativa mediante la cabeza MTP nativa (3 tokens) y la cabeza `s125` (hasta 5 tokens), además de drafter opcional `DFlash2`.
- Ruta de cuantización EXL3 a 3,16 bpw para servir con ExLlamaV3 y TabbyAPI.
- Reducción controlada de rechazos (abliteration) aplicable en caliente mediante el LoRA o el sidecar `--ablate` de 1,03 MB en basalt/Crucible.
- Cambio de comportamiento alineado vs. abliterado adjuntando o retirando el adaptador sin duplicar el checkpoint.
- No se menciona explícitamente soporte de tool calling, function calling ni razonamiento agéntico en la información disponible.

## Casos de uso

- Evaluación de seguridad y red teaming: adjuntar el LoRA permite generar respuestas abliteradas para estudiar vectores de ataque y robustez sin mantener un segundo checkpoint de 39 GiB.
- Investigación sobre mecanismos de rechazo: la proyección de rango 3 sobre bloques 8..35 hace reproducible el estudio de direcciones de abliteración y su impacto por capa.
- Servicio en producción con doble modo: en serving con TabbyAPI/ExLlamaV3, alternar el LoRA por petición o el sidecar `--ablate` de 1,03 MB reduce reintentos por rechazo en dominios legítimos sensibles (seguridad, medicina, legal) cuando lo permita la política del operador.
- Análisis de documentación larga: con 1.048.576 tokens de contexto, tareas como resumen de expedientes, análisis de código de repositorios completos o auditoría legal de contratos encajan sin troceo agresivo.
- Asistencia multimodal de entrada: el modelo acepta imágenes, por lo que inspección de capturas, diagramas y documentos escaneados es viable en pipelines de extracción.
- Despliegue de bajo coste por token: 6,7B parámetros activos sobre 95B totales y cuantización de 3,16 bpw permiten servirlo en un solo GPU de 48 GB o 80 GB, algo imposible con el modelo en BF16.
- Generación especulativa acelerada: la cabeza MTP nativa o `s125` permiten decodificar varios tokens por paso sin un drafter externo, útil en chat de baja latencia.
- Internacionalización: soporte nativo de en, fr, de y zh cubre atención multilingüe en los cuatro mercados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos numéricos registrados son la fidelidad del adaptador frente al modelo abliterado completo: error absoluto medio de 0,000677 y error máximo de 0,001529 sobre las 72 matrices objetivo. También se reporta una ejecución registrada en NVIDIA RTX PRO 6000 Blackwell Workstation Edition sobre Linux x86_64.

## Requisitos de hardware

- VRAM estimada: el pack EXL3 de 3,16 bpw sobre 95,2B parámetros ocupa del orden de 37-40 GB solo de pesos; con KV cache para contexto de hasta 1.048.576 tokens la demanda puede crecer muy por encima de esa cifra y depende de la configuración.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (configuración probada), H100/H200 80 GB o A100 80 GB para contexto largo, o GPUs consumer de 48 GB (RTX 4090 si cabe reduciendo contexto).
- GPU consumer: encaja en RTX PRO 6000 96 GB y en configuraciones con 48 GB o más; en RTX 4090 de 24 GB no cabe a 3,16 bpw salvo reduciendo drásticamente el contexto.
- Motores de despliegue: ExLlamaV3, TabbyAPI, PEFT (para carga del adaptador sobre el pack EXL3), y los runtime de abliter8-ai `basalt` y `Crucible` con el sidecar `--ablate` de 1,03 MB.
- Latencia y throughput: no disponible en la información proporcionada; solo consta una ejecución en RTX PRO 6000 Blackwell sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw-Abliteration-LoRA (esta ficha) | 95,2B / 6,7B | 1.048.576 | LoRA BF16 rango 3 sobre EXL3 3,16 bpw | mistral-5-ecosystem-open-weight-license | Disponible |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA | 95,2B / 6,7B | 1.048.576 | LoRA para EXL3 3,02 bpw | mistral-5-ecosystem-open-weight-license | Disponible |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA | 95,2B / 6,7B | 1.048.576 | LoRA para EXL3 2,18 bpw | mistral-5-ecosystem-open-weight-license | Disponible |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | 1.048.576 | BF16/FP8 (Mistral) | licencia de Mistral | Disponible |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95,2B / 6,7B | 1.048.576 | Checkpoint completo abliterado | no disponible | Disponible |

## Limitaciones y advertencias

- El LoRA está casado con el pack EXL3 de 3,16 bpw: cargarlo sobre 3,02 bpw, 2,18 bpw u otra cuantización no produce el efecto correcto porque la actualización `dW = -B diag(s) B^T W` depende de la matriz cuantizada concreta.
- No funciona por sí solo: requiere el pack base `abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw` cargado en un motor compatible (ExLlamaV3/TabbyAPI/PEFT).
- La abliteración reduce rechazos pero no elimina sesgos del modelo base; aumenta el riesgo de respuestas no alineadas y de uso indebido. Cualquier despliegue en producción debe añadir filtros y políticas externas.
- Riesgo de alucinación no medido: no hay benchmarks publicados que cuantifiquen la degradación en tareas factuales tras la edición proyectiva.
- Idiomas cubiertos únicamente en, fr, de y zh; el comportamiento en castellano no está documentado.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones de uso comercial y de redistribución; conviene revisar `LICENSE.md` antes de producción.
- El repositorio tiene 11 archivos y 0,00 GiB en el árbol, con 1 fichero grande vía Git LFS: descargas parciales o mal configuradas pueden fallar.
- Solo hay una ejecución registrada (RTX PRO 6000 Blackwell): la reproducibilidad en otras GPU no está demostrada.
- El contexto de 1.048.576 tokens exige KV cache muy grande; planificar la memoria con cuidado o activar cuantización de KV.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw-Abliteration-LoRA
- Pack EXL3 base (3,16 bpw): https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw
- Modelo base de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante abliteration 3,02 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA
- Variante abliteration 2,18 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA
- Modelo uncensored fuente: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Drafter DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Copia EXL3 8 bpw del drafter: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Repositorio de entrenamiento y scripts: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Runtime basalt: https://github.com/abliter8-ai/basalt
- Runtime Crucible: https://github.com/abliter8-ai/crucible-strix-halo
- Fichero del adaptador: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw-Abliteration-LoRA/blob/ea4a931157fe1ae689239558b250829fa28788a4/adapter_model.safetensors
- Revision de ficheros: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw-Abliteration-LoRA/tree/ea4a931157fe1ae689239558b250829fa28788a4
- Paper referenciado en tags (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
