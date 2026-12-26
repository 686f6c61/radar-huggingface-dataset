# karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-2.2bpw

## Resumen

VX-Qwen4-35B-A3B-Uncensored-VTQ-2.2bpw es una cuantización GGUF v3 de tipo VTQ 1.0 (trellis quantization) a 2,2 bits por peso del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de Qwen/Qwen4-35B-A3B. Lo publica el usuario karwin7664 y está pensado para ejecutarse en el stack VoltaXceed / CUDAXceed, con soporte explícito para GPUs Volta (sm_70) y Turing (sm_75). La conversión se hizo directamente desde los safetensors de Hugging Face, sin depender de llama.cpp.

El modelo base es un transformer MoE de 56.376.626.816 parámetros totales en el checkpoint, con 40 capas de cuerpo (30 GDN y 10 QSA), 256 expertos enrutados con 8 activos, una tabla PLE de n-gramas en la capa 1 y una capa MTP embebida (blk.40) para decodificación especulativa. La ventana de contexto anunciada es de 1M tokens. La versión "Uncensored" del upstream implica que se ha reducido el rechazo del modelo base.

La relevancia actual de esta ficha es acotada: se trata de un artefacto de cuantización muy agresiva (2,2 bpw nominales, 2,8323 bpw efectivos en el tronco) orientado a hardware antiguo, con licencia Apache-2.0 y una huella de 24,5 GB en dos shards. Es útil para quien necesite servir un MoE de ~56B en GPUs de 12-16 GB de VRAM sacrificando calidad, pero exige verificar la calidad empírica antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas de cuerpo (30 GDN + 10 QSA) + 1 capa MTP embebida (blk.40), con tabla PLE de n-gramas en la capa 1 |
| Parámetros totales | 56.376.626.816 (metadatos del Hub) |
| Parámetros activos | No disponible (arquitectura 256 expertos enrutados / 8 activos) |
| Longitud de contexto | 1M tokens (según la model card) |
| Tipos de cuantización | VTQ 1.0 VTQ_T2 (bloques canónicos de 128 elementos) en capas MoE; Q8_0 en proyecciones densas y output.weight; IQ4_NL en expertos de la capa MTP y en la tabla PLE; BF16 en token_embd, HyperConnection (hc_*), router (ffn_gate_inp) e indexer.{q,k}_proj; F32 en normas, ssm_a, ssm_conv1d, ssm_dt.bias, ssm_{alpha,beta} y ffn_gate_inp_shexp |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 en 2 shards (00001-of-00002 y 00002-of-00002), más manifest.json y SHA256SUMS.txt |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea un diseño MoE con 40 capas de cuerpo que alternan dos tipos de atención: 30 capas GDN (atención lineal de tipo gated delta network) y 10 capas QSA, más una capa MTP embebida identificada como blk.40 para decodificación especulativa. El enrutamiento usa 256 expertos con 8 activos por token, lo que sitúa el cómputo por token muy por debajo de lo que sugeriría el total de parámetros. En la capa 1 hay una tabla PLE (per-layer token embedding) de n-gramas, que en esta cuantización se separa en el segundo shard en IQ4_NL (11,520 GB). El checkpoint incluye además HyperConnection (hc_*) y un router ffn_gate_inp que se mantienen en BF16.

Esta versión concreta no es un reentrenamiento: es una conversión de cuantización sin calibración ("calibration-free") a VTQ 1.0 con modo VTQ_T2. Las 40 capas MoE (10.240 expertos enrutados) se codificaron en bloques canónicos de 128 elementos mediante libvtq_enc.so sobre GPU, con un SQNR medido frente al BF16 original de 10,216 dB en gate/up y 10,215 dB en down. Las proyecciones densas y output.weight pasaron a Q8_0 con un SQNR medio de 43,499 dB. El tronco ocupa 12.405 GB (11,553 GiB) con 2,8323 bpw efectivos, y el shard PLE añade 11,520 GB. No se documenta en la información disponible el dataset de entrenamiento del modelo original, ni si hubo RLHF, DPO u otra fase de alineamiento; el upstream "Uncensored" indica que se eliminaron o redujeron los mecanismos de rechazo, pero no se detalla el método.

## Capacidades

- Generación de texto conversacional multilingüe en inglés, coreano, chino y japonés.
- Razonamiento multi-paso y composición de respuestas largas gracias a la ventana de contexto anunciada de 1M tokens.
- Capacidad de decodificación especulativa por MTP embebido (blk.40), que puede acelerar la generación en runtimes compatibles.
- Comportamiento "uncensored": menor probabilidad de rechazo ante peticiones que el modelo base filtraría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o uso en bucle con herramientas: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Generación de texto en japonés, coreano y chino en entornos con GPUs antiguas (Volta/Turing): la cuantización a 2,2 bpw reduce la huella a ~12 GB de tronco, permitiendo servir el modelo en tarjetas como Tesla V100 o Quadro RTX 6000/8000 donde un BF16 de 56B sería inviable.
- Investigación sobre cuantización extrema: el artefacto publica SQNR medido por componente (10,2 dB en MoE, 43,5 dB en densas), lo que permite comparar VTQ_T2 contra otros esquemas trellis o IQ a bits similares en tareas de evaluación controladas.
- Prototipado de decodificación especulativa: la capa MTP embebida se puede usar para medir ganancias de throughput en VoltaXceed/CUDAXceed frente a generación autoregresiva pura.
- Servido de un MoE de gran contexto (1M tokens anunciados) en máquinas de 24-32 GB de VRAM total: los dos shards suman 24,5 GB en disco, de modo que caben en un nodo con 2x16 GB o una GPU de 32 GB con offload parcial.
- Evaluación de impacto de la cuantización en un modelo "uncensored": útil para medir si el SQNR de 10 dB en los expertos provoca degradación notable en razonamiento, coherencia y seguimiento de instrucciones frente al BF16 de referencia.
- Experimentación con tablas PLE de n-gramas en IQ4_NL: al estar en un shard separado (00002-of-00002), permite estudiar el efecto de sustituir solo esa pieza por una versión de mayor precisión sin recuantizar el tronco.
- Desarrollo y benchmarking del runtime: la librería cudaxceed permite ejecutar con `vx serve`; el artefacto sirve como caso de prueba para validar inspección de cabeceras GGUF v3 y comprobación de integridad con SHA256SUMS.txt en pipelines de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| SQNR gate/up (MoE, vs BF16) | 10,216 dB |
| SQNR down (MoE, vs BF16) | 10,215 dB |
| SQNR densas Q8_0 (medio) | 43,499 dB |
| Bits por peso efectivos (tronco) | 2,8323 bpw |
| Verificación de integridad | `vx inspect`: 0 unknown, 0 missing; MTP presente |

## Requisitos de hardware

- VRAM estimada para inferencia: entorno a 12,05 GiB para el shard del tronco y 10,74 GiB para el shard PLE; ~22,8 GiB de pesos en total más la caché KV, cuyo tamaño depende del contexto configurado (a 1M tokens el coste de la caché es significativo y no está cuantificado en la información disponible).
- GPU recomendadas: el artefacto declara soporte explícito para Volta (sm_70) y Turing (sm_75), por lo que apunta a Tesla V100, Quadro RTX, T4, RTX 20xx. No declara soporte para Ampere/Ada/Blackwell; para esos casos el autor remite a los checkpoints FITQ.
- Cabe en GPU de consumo: parcialmente; el total de pesos ronda los 23 GiB, de modo que necesita una RTX 3090/4090 de 24 GB muy justa o, preferiblemente, offload parcial o dos tarjetas. Una RTX 2080 Ti o T4 de 16 GB solo puede cargar el tronco si se descarga o se gestiona el shard PLE aparte.
- Opciones de despliegue: runtime cudaxceed/VoltaXceed (`vx serve`, `vx inspect`), librería cudaxceed. No hay confirmación de compatibilidad con llama.cpp, Ollama, vLLM o TGI en la información disponible; el autor indica que la conversión se hizo sin depender de llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-Uncensored-VTQ-2.2bpw | 56,4B (MoE 256/8) | 1M (anunciado) | VTQ 1.0 VTQ_T2 + Q8_0 + IQ4_NL + BF16/F32 | Apache-2.0 | Hugging Face (repo cudaxceed), 2 shards GGUF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,4B (MoE 256/8) | 1M (anunciado) | BF16 original | Apache-2.0 | Hugging Face, safetensors |
| Qwen/Qwen4-35B-A3B | 56,4B (MoE 256/8) | 1M (anunciado) | BF16 original | Apache-2.0 | Hugging Face, safetensors |
| karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-* | 56,4B (MoE 256/8) | 1M (anunciado) | FITQ (.fitq) para Ampere/Ada/Blackwell/Metal | Apache-2.0 | Hugging Face, repos mencionados en la model card |

La comparativa de rendimiento frente a estos modelos no está disponible: no hay benchmarks publicados en la información proporcionada.

## Limitaciones y advertencias

- El SQNR de ~10,2 dB en las capas MoE indica una cuantización muy agresiva: es previsible una pérdida apreciable de calidad frente al BF16, especialmente en tareas de razonamiento y matemáticas. No hay evaluación empírica publicada que lo confirme.
- El modelo es "uncensored": no aplica los filtros del modelo base, por lo que puede generar contenido que el Qwen4 original rechazaría. Debe gestionarse con salvaguardas en la aplicación.
- Solo se declaran cuatro idiomas (en, ko, zh, ja). No hay soporte declarado de castellano.
- La ventana de contexto de 1M tokens es la del modelo base; en esta cuantización el shard PLE de n-gramas está en IQ4_NL, lo que puede afectar al comportamiento en contextos largos. No hay datos publicados.
- Compatibilidad limitada: el formato GGUF v3 con bloques VTQ requiere el runtime cudaxceed/VoltaXceed. No se confirma compatibilidad con llama.cpp ni con servidores estándar.
- Restricción de hardware: orientado a Volta y Turing; en Ampere, Ada o Blackwell el autor redirige a los checkpoints FITQ.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento con las condiciones del modelo base Qwen4 si se redistribuye.
- La model card está redactada en inglés, coreano, chino y japonés; la documentación técnica en castellano es inexistente.
- El artefacto registra 0 descargas y 0 likes en el momento de la ficha: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-2.2bpw
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VTQ: https://github.com/wjsghk7664/VTQ
- Checkpoints FITQ alternativos (mencionados en la model card): karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-* (sin URL directa en la información disponible)
