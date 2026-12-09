# karwin7664/VX-P6-Uncensored-FITQ-2.2bpw

## Resumen

VX-P6-Uncensored-FITQ-2.2bpw es una cuantización GGUF nativa de tipo FITQ-128 (Hadamard-trellis) del modelo Qwen3.8-Flash-Next-Uncensored, un MoE derivado de Qwen/Qwen3.8-Flash-Next. La publica el usuario karwin7664 y está diseñada específicamente para el motor de inferencia VoltaXceed, que decodifica de forma nativa los tipos de tensor FITQ_T2..FITQ_T5 (identificadores 58..63) del formato GGUF. No es un modelo entrenado desde cero, sino un artefacto de cuantización: el modelo subyacente es el citado Qwen3.8-Flash-Next en su variante sin censura.

El objetivo del artefacto es doble: por un lado, ofrecer una cuantización de muy baja precisión (2,38 bpw en los shards de núcleo, 37,43 GB) sin necesidad de dataset de calibración (zero-imatrix), preservando las proyecciones densas en Q8_0 sin pérdida y el router en BF16; por otro, empaquetar un drafter universal mtp.vxd de 1,89 GB para decodificación especulativa. Con 176.943.899.520 parámetros totales (unos 177 mil millones), el modelo completo no cabe en GPUs de consumo, pero esta variante está pensada para caber en configuraciones de 48 GB de VRAM (por ejemplo, 3× V100-16GB) o en configuraciones con offload parcial a RAM.

La relevancia actual del artefacto es que demuestra una ruta de cuantización extrema (2,38 bpw) con pérdida de calidad medida y acotada: KL_mean de 0,03682 frente a la referencia Q8_0 sobre 307 posiciones, con un 95,4% de coincidencia en argmax. Además, incluye un drafter MTP que multiplica el throughput en V100 (de 68,39 tok/s sin MTP a 126,30 tok/s en modo estricto). Es, por tanto, un artefacto muy específico para hardware Volta antiguo y para el motor VoltaXceed, no para llama.cpp estándar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Qwen3.8-Flash-Next, tag qwen4exp); cuantización FITQ-128 Hadamard-trellis |
| Parametros totales | 176.943.899.520 (≈177 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la tabla de tiers menciona "128K f16 KV" para el tier 3.4bpw, no confirmado para este tier) |
| Tipos de cuantizacion | FITQ_T2 (gate/up/down) a 2,38 bpw; Q8_0 sin pérdida en proyecciones densas; BF16 en router; IQ4_NL en PLE (28,80 GB residente en RAM) |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0); motor VoltaXceed bajo MIT |
| Formato de pesos | GGUF (shards FITQ-128, 3 partes: 00001-of-00003); drafter mtp.vxd incluido |
| Tamano del repo | 68,1 GB |
| Tamano del nucleo GPU | 37,43 GB (2,38 bpw) |
| PLE en RAM | 28,80 GB (IQ4_NL) |
| Drafter incluido | mtp.vxd universal, 1,89 GB |
| Hardware objetivo | 48 GB VRAM (3× V100-16GB, 16+32 GB, o 1×/2× con offload a RAM) |
| Motor de inferencia | VoltaXceed >= v0.1.8 (rama feat/qfn-fitq-2p5-4p5) |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE transformer de la familia Qwen3.8-Flash-Next, con unos 177 mil millones de parámetros totales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; la model card del artefacto de cuantización no los detalla. El artefacto en sí no entrena pesos: aplica una receta de cuantización denominada FITQ_T2 sobre las matrices gate, up y down del MoE, mantiene las proyecciones densas en Q8_0 sin pérdida y conserva el router en BF16 con un SQNR reportado de 10,48 dB. La cuantización es "calibration-free" (zero-imatrix): no requiere dataset de calibración, lo que simplifica la reproducibilidad.

La innovación técnica principal es el uso de tipos de tensor GGUF nativos FITQ-128 (Hadamard-trellis), decodificados únicamente por VoltaXceed; llama.cpp estándar no los soporta. Además, el paquete incluye un drafter MTP universal (mtp.vxd) para decodificación especulativa, con modos estricto (--no-relax) y relajado (--relax 0.30). El autor reporta que esta variante es 9 GB más pequeña que la referencia NL3-XXS (46,5 GB, KL_mean 0,05716) y logra un KL 1,55× menor sin calibración. También es compatible con drafters auxiliares externos (vx-p6-ko-dmtp y vx-p6-ko-dflash2-gen3) gracias al soporte Q8_0 de embedding/head de VoltaXceed.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generación de código heredados del modelo base Qwen3.8-Flash-Next (no verificados de forma independiente en esta ficha).
- Decodificación especulativa nativa mediante el drafter MTP incluido (mtp.vxd), con modos estricto y relajado.
- Compatibilidad con drafters auxiliares externos (dmtp, dflash2-gen3) a través del soporte Q8_0 de embedding/head del motor.
- Servidor HTTP compatible con OpenAI y Ollama mediante el comando `vx serve` de VoltaXceed.
- Capacidades multilingües limitadas a inglés, coreano y chino según los metadatos de la model card.
- Variante "uncensored": el modelo base es la versión sin censura de Qwen3.8-Flash-Next, orientada a reducir rechazos en generación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en clústeres legacy de V100: el artefacto está calibrado para 3× V100-16GB (48 GB) con más de 10 GB de margen para KV, lo que permite reutilizar hardware Volta que de otro modo quedaría fuera de juego para modelos de 177B. El throughput medido (126,30 tok/s en modo estricto) lo hace viable para servicios de chat internos.
- Servicio de chat compatible con OpenAI: mediante `vx serve` se expone un endpoint HTTP compatible con OpenAI y Ollama, lo que permite integrarlo en aplicaciones existentes sin reescribir el cliente.
- Generación de texto sin censura para investigación: la variante Uncensored del modelo base permite estudiar comportamientos del modelo en dominios donde la versión alineada rechaza peticiones; útil en evaluación de sesgos y robustez.
- Inferencia con offload parcial a RAM: en configuraciones de 16+32 GB o 1×/2× GPU con offload, el PLE de 28,80 GB reside en RAM y el núcleo de 37,43 GB en VRAM, lo que permite desplegar el modelo en estaciones de trabajo con una o dos GPUs y mucha memoria del sistema.
- Decodificación especulativa de alto rendimiento: el drafter MTP incluido y los drafters auxiliares permiten acelerar la generación en entornos con latencia crítica, con la opción de modo estricto (sin pérdida) o relajado (mayor throughput, 139,71 tok/s).
- Evaluación comparativa de cuantizaciones: el artefacto forma parte de una escalera de 7 tiers FITQ-128 con métricas KL y argmax publicadas, lo que permite a un equipo elegir el punto de compromiso calidad/tamaño adecuado para su presupuesto de VRAM.
- Reproducibilidad de cuantización sin calibración: al ser zero-imatrix, un equipo puede reproducir el artefacto sin disponer de un dataset de calibración, lo que simplifica auditorías y despliegues en entornos aislados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL_mean vs Q8_0 (307 posiciones) | 0,03682 |
| KL_med vs Q8_0 | 0,00261 |
| Coincidencia argmax | 293/307 (95,4%) |
| Throughput sin MTP (3× V100-16GB, PP-3, 1.053 MHz) | 68,39 tok/s |
| Throughput MTP estricto (--no-relax) | 126,30 tok/s |
| Throughput MTP relajado (--relax 0.30) | 139,71 tok/s |
| Comparación con NL3-XXS (46,5 GB, KL_mean 0,05716) | 9 GB más pequeño y KL 1,55× menor |
| SQNR del router BF16 | 10,48 dB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible; las métricas anteriores son de fidelidad de cuantización y de rendimiento del motor, no de calidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: 48 GB para el núcleo GPU (37,43 GB) más margen de KV (más de 10 GB según el autor); el PLE de 28,80 GB reside en RAM.
- GPUs recomendadas: 3× V100-16GB (configuración de referencia), 16+32 GB, o 1×/2× GPU con offload a RAM.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB o menos; requiere al menos 48 GB de VRAM agregada o offload parcial.
- Opciones de despliegue: VoltaXceed >= v0.1.8 (rama feat/qfn-fitq-2p5-4p5), con comandos `vx chat` y `vx serve`. llama.cpp estándar no soporta los tipos FITQ-128; para esa ruta existe el tier alternativo VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Latencia y throughput: 68,39 tok/s sin MTP, 126,30 tok/s con MTP estricto y 139,71 tok/s con MTP relajado, medidos en 3× V100-16GB a 1.053 MHz con PP-3 y 0 misses.
- Verificación de integridad: el autor incluye SHA256SUMS.txt para comprobar los shards antes de la carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano nucleo | KL_mean vs Q8_0 | Licencia | Motor |
|---|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-2.2bpw (este) | ≈177B (MoE) | no disponible | 37,43 GB (2,38 bpw) | 0,03682 | qwen-community-1.0 | VoltaXceed |
| VX-P6-Uncensored-FITQ-2.8bpw | ≈177B (MoE) | no disponible | 47,50 GB (3,02 bpw) | 0,03070 | qwen-community-1.0 | VoltaXceed |
| VX-P6-Uncensored-FITQ-3.4bpw | ≈177B (MoE) | 128K f16 KV (según tabla) | 55,04 GB (3,50 bpw) | 0,01124 | qwen-community-1.0 | VoltaXceed |
| NL3-XXS (referencia con imatrix 300K) | ≈177B (MoE) | no disponible | 46,5 GB (2,97 bpw) | 0,05716 | no disponible | no disponible |
| T4-IQ4XS (GGUF estándar) | ≈177B (MoE) | no disponible | 70,6 GB (4,36 bpw) | 0,00743 | no disponible | llama.cpp |

La comparativa se limita a los tiers del mismo autor y a las referencias incluidas en la model card; no se dispone de datos de benchmarks de tarea para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor FITQ_T2..FITQ_T5 solo los decodifica VoltaXceed; llama.cpp estándar, Ollama estándar y la mayoría de motores no pueden cargar estos shards.
- Dependencia de hardware Volta: el rendimiento medido corresponde a V100-16GB; no hay datos de throughput en Ampere, Hopper o Ada.
- Idiomas limitados: solo inglés, coreano y chino; el rendimiento en castellano no está verificado y probablemente sea inferior.
- Riesgo de alucinación: no se han publicado evaluaciones de tarea (MMLU, HumanEval, GSM8K) para este artefacto, por lo que la calidad real de razonamiento y código no está cuantificada más allá de la fidelidad de cuantización.
- Variante sin censura: el modelo base es la versión Uncensored, lo que implica mayor probabilidad de generar contenido sensible; requiere filtros y políticas de uso en producción.
- Licencia: Qwen Community License 1.0, no una licencia permisiva tipo Apache o MIT; conviene revisar las restricciones de uso comercial antes de desplegar.
- Calidad a 2,38 bpw: aunque el KL_mean es bajo en términos relativos, la coincidencia de argmax es del 95,4%, lo que implica un 4,6% de discrepancias frente a Q8_0; para tareas sensibles a la precisión se recomienda un tier superior (3.4bpw o 4.2bpw).
- El PLE reside en RAM (28,80 GB en IQ4_NL), por lo que el rendimiento depende del ancho de banda de memoria del sistema y no solo de la VRAM.
- No se dispone de información sobre sesgos específicos del modelo base ni sobre evaluaciones de seguridad del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia del modelo sin censura: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Tier alternativo compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Tiers de la escalera FITQ-128: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.8bpw, https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.4bpw, https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.7bpw, https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.2bpw, https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.5bpw, https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-5.1bpw
