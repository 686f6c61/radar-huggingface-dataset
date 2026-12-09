# karwin7664/VX-P6-Uncensored-FITQ-5.1bpw

## Resumen

VX-P6-Uncensored-FITQ-5.1bpw es una cuantización GGUF de 5,26 bits por peso (bpw) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, una variante sin censura del Qwen3.8-Flash-Next de Qwen. El trabajo lo firma el usuario karwin7664 y emplea el esquema propietario FITQ-128 (Hadamard-trellis, sin calibración ni imatrix) junto con el motor de inferencia VoltaXceed, también del mismo autor. El modelo base es un transformer de tipo MoE con 176.943.899.520 parámetros totales, orientado a generación de texto conversacional en inglés, coreano y chino.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de cuantización de bajo nivel (FITQ-128, tipos de tensor 58 a 63) que no es compatible con llama.cpp estándar y requiere el motor VoltaXceed. Por otro, demuestra que es posible ejecutar un MoE de casi 177.000 millones de parámetros en hardware Volta antiguo (V100) mediante sharding multi-GPU y offload parcial a RAM, algo poco habitual en el ecosistema.

El resultado declarado por el autor es una fidelidad cercana a Q8_0 con un SQNR de 27,95 dB, un KL medio de 0,00623 frente a la referencia Q8_0 sobre 307 posiciones y una coincidencia de argmax del 98,4%. El repositorio ocupa 113,4 GB e incluye un drafter especulativo universal (mtp.vxd) de 1,89 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3.8-Flash-Next, tag qwen4exp) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la tabla del autor menciona 128K f16 KV para el tier 3.4bpw, pero no se confirma para este tier) |
| Tipos de cuantizacion | FITQ-128 (FITQ_T5 en gate/up/down), Q8_0 sin perdida en proyecciones densas, BF16 en router, IQ4_NL para PLE residente en RAM |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0); motor VoltaXceed bajo MIT |
| Formato de pesos | GGUF nativo con tipos de tensor FITQ_T2..FITQ_T5 (IDs 58..63) |
| Bits por peso | 5,26 bpw (nucleo GPU de 82,73 GB) |
| Tamano del repositorio | 113,4 GB |
| Sharding | 6 shards (00001-of-00006) |
| Drafter incluido | mtp.vxd universal, 1,89 GB |
| VRAM objetivo | 96 GB (6x V100-16GB, 3x/4x V100-32GB, o 5x V100-16GB con offload ligero a RAM) |
| Motor de inferencia | VoltaXceed >= v0.1.8 (rama feat/qfn-fitq-2p5-4p5) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Qwen, identificado internamente como qwen4exp. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información corresponde al modelo original Qwen3.8-Flash-Next y no se reproduce aquí. Lo que sí documenta el autor es el proceso de cuantización: los tensores gate, up y down se cuantizan con el esquema FITQ_T5 (Hadamard-trellis de 128 estados), las proyecciones densas se mantienen en Q8_0 sin pérdida y el router se conserva en BF16, lo que da un SQNR global de 27,95 dB.

La innovación técnica principal es la cuantización sin calibración (zero-imatrix): no se necesita un dataset de calibración para generar los pesos, a diferencia de esquemas como IQ4_XS o los tiers NL3 del propio autor, que sí usan imatrix de 300K. Además, el paquete incluye un drafter especulativo universal (mtp.vxd) que permite decodificación especulativa con el flag --no-relax para garantizar un resultado estrictamente sin pérdida respecto a la distribución del modelo. El motor VoltaXceed implementa decodificación nativa de los tipos FITQ y soporte de embeddings y cabeza en Q8_0, lo que habilita el uso de drafters auxiliares como vx-p6-ko-dmtp y vx-p6-ko-dflash2-gen3.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, coreano y chino.
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen3.8-Flash-Next.
- Generación de código y matemáticas (capacidad del modelo base, no verificada de forma independiente en esta cuantización).
- Decodificación especulativa integrada mediante el drafter mtp.vxd incluido, con modo estricto sin relajación.
- Compatibilidad con drafters auxiliares (vx-p6-ko-dmtp, vx-p6-ko-dflash2-gen3) a través del soporte Q8_0 de embeddings y cabeza de VoltaXceed.
- Servidor HTTP compatible con OpenAI y Ollama mediante el subcomando `vx serve`.
- Variante sin censura: el modelo base orcarouter/Qwen3.8-Flash-Next-Uncensored relaja los filtros de rechazo del modelo original.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card; debe validarse contra el modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Despliegue de un MoE de 177.000 millones de parámetros en clústeres de V100 heredados: el sharding en 6x V100-16GB o 3x V100-32GB permite reutilizar hardware Volta que de otro modo quedaría fuera del soporte de modelos grandes, con el 100% de los expertos residentes en VRAM.
- Servicio conversacional en coreano, chino e inglés: el modelo cubre los tres idiomas de la model card y puede exponerse como API compatible con OpenAI mediante `vx serve`, integrándose en aplicaciones existentes sin cambios de cliente.
- Generación de contenido sin restricciones de rechazo: la variante Uncensored resulta adecuada para investigación en seguridad, red teaming y estudios de sesgo donde se necesita que el modelo no decline peticiones por política.
- Inferencia de baja latencia con decodificación especulativa: el drafter mtp.vxd incluido acelera la generación manteniendo fidelidad estricta con --no-relax, útil en entornos interactivos con presupuesto de latencia ajustado.
- Evaluación de técnicas de cuantización: el repositorio forma parte de una escalera de 7 tiers (2,2 a 5,1 bpw) con métricas KL y argmax publicadas, lo que permite comparar el impacto de la compresión en la calidad de salida sobre el mismo modelo base.
- Batch de alta concurrencia en V100: con 5x V100-16GB y offload ligero a RAM se declaran 81,09 tok/s con R=8 peticiones concurrentes y una tasa de acierto de expertos en VRAM del 99,1%, adecuado para servicios de moderación o resumen por lotes.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la cuantización frente a una referencia Q8_0 del mismo modelo sobre 307 posiciones:

| Metrica | Valor |
|---|---|
| KL_mean vs Q8_0 | 0,00623 |
| KL_med vs Q8_0 | 0,00006 |
| Coincidencia de argmax | 302/307 (98,4%) |
| SQNR | 27,95 dB |
| KL_mean en prose_ko_c47 | 0,000772 |
| Argmax en prose_ko_c47 | 35/35 (100%) |

Rendimiento en hardware declarado:

| Configuracion | Throughput | Notas |
|---|---|---|
| 5x V100-16GB (PP-5 + offload ligero a RAM) | 81,09 tok/s con R=8 | 99,1% de acierto de expertos en VRAM |
| 6x V100-16GB (96 GB) | no disponible | 100% residente en VRAM |
| 3x V100-32GB | no disponible | 100% residente en VRAM |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 96 GB para el núcleo completo en GPU (82,73 GB de shards FITQ más overhead de contexto y KV cache). Adicionalmente, 28,80 GB de PLE en IQ4_NL residen en RAM del sistema.
- GPU recomendadas: 6x V100-16GB, 3x o 4x V100-32GB para ejecución íntegra en VRAM; 5x V100-16GB con offload ligero a RAM como configuración mínima.
- GPU de consumo: no cabe en ninguna GPU consumer actual (RTX 4090 con 24 GB, RTX 5090 con 32 GB quedan muy lejos de los 96 GB requeridos).
- Opciones de despliegue: exclusivamente VoltaXceed >= v0.1.8 (rama feat/qfn-fitq-2p5-4p5). llama.cpp estándar no soporta los tipos FITQ-128; para ese ecosistema existe el tier alternativo VX-P6-Uncensored-T4-IQ4XS-IQ4NL del mismo autor.
- Latencia y throughput: 81,09 tok/s con batch concurrente de 8 peticiones en 5x V100-16GB. No se publican cifras para otras configuraciones.
- Almacenamiento: 113,4 GB para el repositorio completo más espacio para el drafter y los shards temporales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | bpw / tamano | Licencia | Motor |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-5.1bpw (este) | 176,9 B (MoE) | no disponible | 5,26 bpw / 82,73 GB | qwen-community-1.0 | VoltaXceed |
| VX-P6-Uncensored-FITQ-3.4bpw | 176,9 B (MoE) | 128K f16 KV (segun autor) | 3,50 bpw / 55,04 GB | qwen-community-1.0 | VoltaXceed |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | 176,9 B (MoE) | no disponible | 4,36 bpw / 70,6 GB | qwen-community-1.0 | llama.cpp estándar |
| NL3-CNY256 (referencia del autor) | 176,9 B (MoE) | no disponible | 3,53 bpw / 55,5 GB | qwen-community-1.0 | no disponible |

La comparativa directa con modelos de otros autores (por ejemplo, otros MoE de ~180.000 millones de parámetros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp estándar: los tipos de tensor FITQ_T2..FITQ_T5 (IDs 58..63) solo los decodifica VoltaXceed, lo que limita el despliegue a ese motor y a su cadena de herramientas.
- Requisito de hardware muy específico: 96 GB de VRAM en V100 o equivalente. No es viable en GPUs consumer ni en instancias cloud estándar sin configuración multi-GPU.
- Offload a RAM obligatorio en la configuración mínima de 5x V100-16GB, lo que añade 28,80 GB de PLE en memoria del sistema y puede degradar la latencia bajo carga.
- Modelo sin censura: la variante Uncensored elimina filtros de rechazo, por lo que puede generar contenido inapropiado, ofensivo o inseguro. No apto para producción orientada al público sin una capa de moderación externa.
- Riesgo de alucinación: inherente al modelo base; la cuantización a 5,26 bpw introduce además una desviación medible (KL_mean de 0,00623 frente a Q8_0) que puede acumularse en generaciones largas.
- Cobertura lingüística limitada a inglés, coreano y chino; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Licencia Qwen Community License 1.0: conviene revisar las restricciones de uso comercial y de redistribución antes de desplegar en productos.
- Sin datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de parámetros activos del MoE, lo que dificulta la comparación objetiva con alternativas.
- El repositorio tiene 381 descargas y 0 likes en el momento de la ficha, con una sola fuente de validación (el propio autor); la reproducibilidad independiente es baja.
- Fecha de creación del repositorio: 2026-12-06; última actualización: 2026-12-09.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-5.1bpw
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de la variante sin censura: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Tier 2.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw
- Tier 2.8bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.8bpw
- Tier 3.4bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.4bpw
- Tier 3.7bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.7bpw
- Tier 4.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.2bpw
- Tier 4.5bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.5bpw
