# karwin7664/Qwen4-35B-A3B-KO-DMTP-v4

## Resumen

Qwen4-35B-A3B-KO-DMTP-v4 es un drafter especulativo (modelo auxiliar de borrador) desarrollado por karwin7664 para acelerar la inferencia del modelo Qwen4-35B-A3B en el motor VoltaXceed. No es un modelo generativo completo, sino un componente de decodificación especulativa que propone continuaciones paralelas que el modelo objetivo valida después. Emplea una arquitectura DMTP (Diffusion-MTP) condicionada por T1, con solo 5 capas, dimensión oculta de 2048, ventana deslizante de 2048 y tamaño de bloque de 8.

El modelo está afinado específicamente para el par coreano-inglés y se distribuye como 84 tensores en BF16 dentro de un único archivo safetensors de aproximadamente 807 MB. Su propósito es reducir el coste de la decodificación autoregresiva del modelo base Qwen4-35B-A3B (un MoE de 35B parámetros totales con 3B activos) mediante propuestas especulativas que el modelo objetivo acepta o rechaza, logrando incrementos medidos de throughput de hasta un 5% en modo Relax sobre la versión anterior.

La relevancia de esta ficha radica en que documenta una técnica de optimización de inferencia poco habitual en el ecosistema abierto: destilación on-policy de un drafter contra un modelo cuantizado (FITQ-5.1bpw) con paridad exacta frente a la cabeza MTP oficial embebida en Qwen4-35B-A3B. Su licencia Apache 2.0 y su integración con VoltaXceed lo hacen desplegable en hardware Volta (V100), un segmento habitualmente desatendido por los motores de inferencia modernos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DMTP (Diffusion-MTP) condicionada por T1, transformer de 5 capas con atención de ventana deslizante |
| Parametros totales | 403.551.488 (dato real de safetensors) |
| Parametros activos | no disponible (no es un modelo MoE; el modelo objetivo Qwen4-35B-A3B sí lo es) |
| Longitud de contexto | ventana deslizante de 2048; block_size de 8; contexto de servicio del target hasta 16384 en el ejemplo de la model card |
| Tipos de cuantizacion | BF16 (pesos del drafter); el modelo objetivo se distribuye en FITQ-4.5bpw y FITQ-5.1bpw |
| Idiomas soportados | coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 84 tensores, ~807 MB) |
| Dimension oculta | 2048 |
| Dimension intermedia | 6144 |
| Cabezas de atencion | 16 |
| Capas objetivo (target_layer_ids) | [20, 24, 28, 32, 36] |
| Modo de captura (tap_mode) | attn_mix |
| Vocabulario de borrador | 64K IDs (qwen4_ko_vocab64k_ids.txt) |

## Arquitectura y entrenamiento

El drafter es un transformer de 5 capas con dimensión oculta de 2048, 6144 de dimensión intermedia y 16 cabezas de atención, que opera con atención de ventana deslizante de 2048 tokens y propone bloques de 8 tokens en paralelo. Se condiciona en la representación T1 del modelo objetivo y extrae activaciones de cinco capas concretas (20, 24, 28, 32 y 36) mediante un modo de captura mixto de atención (attn_mix). La integración se realiza a través del motor VoltaXceed, que gestiona las propuestas del drafter y su validación contra el modelo objetivo.

El entrenamiento consistió en destilación on-policy estricta con 3.500 secuencias emparejadas en coreano e inglés, capturadas en modo greedy (--no-relax --lang-guard auto) desde VoltaXceed. El profesor fue VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw (SQNR de 27,95 dB, con LoRA coreano de ratio m=0.15), parcheado con la cabeza MTP oficial embebida de Qwen4-35B-A3B en el commit e45bb95 (bloque 40). Se reporta una precisión de t_match del lm_head del profesor del 97,64% y una mtp_t1_acc del 78,12% en validación de humo. Respecto a la versión v3, la v4 reduce la Soft-KL de validación en 0,221 nats (de 3,3048 a 3,0838) y eleva la concordancia en posición 1 del 62,83% al 66,47%.

## Capacidades

- Generación de propuestas especulativas de continuación para el modelo objetivo Qwen4-35B-A3B, con bloques de 8 tokens.
- Decodificación especulativa en paralelo con validación exacta frente al modelo objetivo (paridad sin pérdida verificada).
- Cobertura bilingüe coreano-inglés, con vocabulario de borrador de 64K IDs que cubre el 100% del hangul y cobertura de inglés, código y matemáticas.
- Soporte de modo estricto (--no-relax) y modo relajado (--relax 0.30) para distintos compromisos de throughput y fidelidad.
- Integración con el motor VoltaXceed mediante variables de entorno (VX_DFLASH2_MODEL, VX_DFLASH2_VOCAB, VX_DFLASH2_DEVICE).
- Compatibilidad con decodificación superpuesta en serving multiusuario (N=1, 2 y 4 solicitudes).
- No soporta tool calling, agentes, visión ni audio por sí mismo: es un componente auxiliar de inferencia, no un modelo de propósito general.

## Casos de uso

- Aceleración de serving de Qwen4-35B-A3B en coreano: el drafter propone continuaciones que el modelo objetivo valida, reduciendo el número de pasadas MTP del objetivo en un factor de 3,1× (de 3.738 a 1.214) en modo estricto con cuatro GPUs más una auxiliar, lo que se traduce en menor latencia por token en cargas coreanas.
- Despliegue en infraestructura Volta (V100): permite servir Qwen4-35B-A3B cuantizado en FITQ-5.1bpw sobre 4× V100-SXM2-16GB NVLink más una V100 auxiliar, un hardware que otros motores de inferencia modernos no aprovechan.
- Serving multiusuario con decodificación superpuesta: en modo estricto con N=4 solicitudes se midieron 446,3 tok/s (459,8 tok/s con decodificación superpuesta y TTFT de 211 ms), adecuado para APIs de chat con concurrencia moderada.
- Generación de código y matemáticas en coreano: los incrementos medidos en bench12 estricto fueron de +20,1 tok/s en KO_Math y +14,4 tok/s en KO_Code frente a la v3, lo que lo hace útil en asistentes de programación para equipos coreanos.
- Evaluación e investigación en decodificación especulativa: el repositorio incluye telemetría completa (metrics_dmtp.json) y scripts de verificación de paridad (vx-spec check, VX_BENCH_GEN_HASH), útil para reproducir experimentos de destilación on-policy de drafters.
- Optimización de pipelines de inferencia existentes: al ser un componente enchufable en VoltaXceed con variables de entorno, se integra sin reentrenar el modelo objetivo en despliegues ya existentes de Qwen4-35B-A3B.

## Benchmarks y rendimiento

Resultados A/B verificados en 4× V100-SXM2-16GB NVLink más 1× V100 auxiliar, motor VoltaXceed fe1dae9, con vocabulario de borrador de 64K y ECC DBE = 0:

| Modelo objetivo | Suite / política | DMTP-v3 (τ / tok/s) | DMTP-v4 (τ / tok/s) | Delta |
|---|---|---:|---:|---|
| VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw | bench12 estricto (--no-relax, chain7c0.5) | 2,546 / 246,22 | 2,546 / 247,38 | +1,16 tok/s |
| VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw | bench12 relajado (--relax 0.30, chain7c0.5) | 2,802 / 266,18 | 2,977 / 279,45 | +0,175 τ (+6,2%), +13,27 tok/s (+5,0%) |
| VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw | bench12 relajado (--relax 0.30, chain7) | 3,197 / 265,92 | 3,204 / 269,12 | +0,007 τ, +3,20 tok/s |
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw | bench12 estricto (--no-relax, chain7c0.5) | 2,552 / 247,23 | 2,548 / 247,17 | Paridad (-0,06 tok/s) |
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw | vx bench estricto (N=1/2/4, 128t) | 203,4 / 350,5 / 450,8 | 202,2 / 341,5 / 446,3 | Superpuesta N=4: 459,8 tok/s, TTFT 211 ms |

Métricas de validación del drafter: Soft-KL de 3,0838 nats (frente a 3,3048 en v3), concordancia en posición 1 del 66,47% (frente a 62,83%), aceptación esperada DMTP de 1,261 (frente a 1,158). Paridad exacta verificada: 48/48 tokens idénticos frente a S1 T=1 en vx-spec check, 0 fallos, y 256/256 tokens bit-idénticos en vx-spec bench. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para el drafter: aproximadamente 0,8 GB en BF16 (84 tensores, 807 MB), desplegable en una GPU auxiliar independiente.
- VRAM para el modelo objetivo: Qwen4-35B-A3B cuantizado en FITQ-5.1bpw sobre 4× V100-SXM2-16GB NVLink (64 GB agregados) más 1× V100 auxiliar para el drafter.
- GPU recomendadas: 4× V100-SXM2-16GB con NVLink para el objetivo y 1× V100 para el drafter, según la configuración verificada por el autor. No se documentan configuraciones con A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; la configuración de referencia usa exclusivamente V100 de centro de datos.
- Opciones de despliegue: motor VoltaXceed (build-volta/vx serve) con las variables VX_DFLASH2_MODEL, VX_DFLASH2_VOCAB y VX_DFLASH2_DEVICE. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 247,38 tok/s en estricto y 279,45 tok/s en relajado con FITQ-5.1bpw; 459,8 tok/s con decodificación superpuesta a N=4 y TTFT de 211 ms.
- Contexto de servicio de referencia: 16.384 tokens con 4 slots (--ctx 16384 --slots 4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B-KO-DMTP-v4 | 403,5 M | ventana 2048, bloques de 8 | Drafter especulativo bilingüe ko/en | Apache 2.0 | Hugging Face, 173 descargas |
| Qwen4-35B-A3B-KO-DMTP-v3 | no disponible | no disponible | Versión anterior del drafter, destilada contra LoRA m=0.28 y cabeza MTP del 4 de diciembre | Apache 2.0 | Hugging Face |
| Cabeza MTP embebida de Qwen4-35B-A3B (e45bb95) | no disponible | no disponible | MTP oficial integrada en el modelo objetivo | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |

La comparación con drafters especulativos de otros ecosistemas (por ejemplo, EAGLE o Medusa) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: solo genera propuestas especulativas que el modelo objetivo Qwen4-35B-A3B debe validar; no produce respuestas finales por sí mismo.
- Dependencia estricta del motor VoltaXceed y de la versión concreta del modelo objetivo (FITQ-5.1bpw o FITQ-4.5bpw) y de la cabeza MTP oficial e45bb95; otros targets o motores no están soportados.
- Cobertura lingüística limitada a coreano e inglés; el vocabulario de borrador de 64K no cubre otros idiomas.
- Ventana de atención de 2048 tokens y bloques de 8: contextos muy largos dependen del modelo objetivo, no del drafter.
- Riesgo de alucinación heredado del modelo objetivo; el drafter no corrige sesgos del profesor.
- El rendimiento medido se obtuvo en hardware Volta (V100) con configuraciones concretas de frecuencia y NVLink; los resultados pueden variar en otros entornos.
- La paridad sin pérdida solo está verificada para las combinaciones de cuantización y políticas documentadas (estricto y relajado con chain7c0.5 y chain7); otras políticas no se han validado.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de VoltaXceed y del modelo base Qwen4-35B-A3B implica respetar también sus respectivas licencias y condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo objetivo cuantizado FITQ-5.1bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw
- Modelo objetivo cuantizado FITQ-4.5bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
- Repositorio del motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
