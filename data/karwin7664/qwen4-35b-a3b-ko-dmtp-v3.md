# karwin7664/Qwen4-35B-A3B-KO-DMTP-v3

## Resumen

Qwen4-35B-A3B-KO-DMTP-v3 es un drafter especulativo de tipo DMTP (Diffusion-MTP) desarrollado por el usuario karwin7664 para acelerar la inferencia del modelo Qwen4-35B-A3B mediante decodificación especulativa paralela. No es un modelo generativo generalista: es un componente auxiliar de 5 capas y 403,5 millones de parámetros que predice continuaciones de tokens (T2..T7) condicionadas por la salida del cabezal MTP embebido en el modelo objetivo (T1), con el fin de incrementar el throughput de decodificación.

El modelo está específicamente optimizado para el motor de inferencia VoltaXceed sobre GPUs V100, e incorpora un vocabulario de borrador de 64K tokens orientado a coreano (Hangul), inglés, código y matemáticas. Su relevancia radica en que demuestra una vía de aceleración de 1,8x a 1,95x sobre el modelo base en hardware Volta, un segmento habitualmente desatendido por los motores de inferencia modernos.

La ficha técnica disponible es inusualmente detallada en cuanto a benchmarks de rendimiento y telemetría de entrenamiento, pero escasa en lo relativo a datos del modelo base subyacente (Qwen4-35B-A3B), cuyas especificaciones completas no se detallan en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de 5 capas (drafter DMTP, Diffusion-MTP), condicionado por T1, con taps attn_mix en capas L20/24/28/32/36 del modelo objetivo |
| Parametros totales | 403.551.488 (drafter); el modelo objetivo Qwen4-35B-A3B no se detalla |
| Parametros activos | no disponible (el modelo objetivo es MoE A3B, pero el drafter es denso) |
| Longitud de contexto | sliding_window = 2048; block_size = 8; contexto de servicio configurable (ejemplo: 16384) |
| Tipos de cuantizacion | no disponible para el drafter; el modelo objetivo se sirve en FITQ-4.5bpw y FITQ-3.4bpw |
| Idiomas soportados | coreano (ko), inglés (en); cobertura de código y matemáticas en el vocabulario de borrador |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,8 GB; 770 MiB / 807 MB) |

## Arquitectura y entrenamiento

El drafter es una red de 5 capas con dimensión oculta H = 2048, intermediate = 6144 y 16 cabezales de atención, con ventana deslizante de 2048 y block_size = 8. Utiliza taps de atención mixta (attn_mix) sobre las capas 20, 24, 28, 32 y 36 del modelo objetivo Qwen4-35B-A3B. El mecanismo DMTP funciona en dos fases: primero se ejecuta el cabezal MTP embebido del modelo objetivo para predecir T1 y se transmite asíncronamente su estado oculto post-normalización (h_MTP) a una GPU V100 auxiliar mediante VX_DMTP_P2P; después se fusionan [T1_embedding, h_MTP] a través de un mtp_prefix_conditioner para borrador T2..T7 en paralelo en una única pasada bidireccional de 5 capas, con un CandidateSelector de dos etapas (248K a top-16).

El entrenamiento se realizó en dos etapas documentadas en metrics_dmtp.json. La etapa 1 (5 épocas, 88% Soft-KL + 12% CE, pos_lambda = 0.18, l2_anchor = 0.001, inicializado desde DMTP-v2, t_match = 92,80%) alcanzó loss de validación 2,6493, KL 2,6142, p1 = 70,08% y E[τ_dmtp] = 1,4932, con precisión por posición [70,1%, 60,4%, 51,6%, 44,9%, 39,7%, 33,2%, 28,5%]. La etapa 2 (3 épocas con CandidateSelector 248K a top-16) redujo la loss de validación de 1,2698 a 0,7661, elevó la precisión de reranking de 66,24% a 75,90% (+9,66 puntos) y el top-1 neto de 48,17% a 55,20% (+7,02 puntos), con top16_cov = 72,72%. Incluye un vocabulario de borrador de 64K tokens (qwen4_ko_vocab64k_ids.txt) con cobertura del 100% de Hangul más inglés, código y matemáticas.

## Capacidades

- Predicción especulativa paralela de tokens T2..T7 condicionada por T1 del modelo objetivo.
- Aceleración de decodificación mediante verificación estricta (--no-relax) o relajada (--relax 0.30).
- Soporte de prefill fragmentado en Tensor Cores (VX_DFLASH2_S4_PREFILL=1).
- Detección automática de taps attn_mix por parte del motor VoltaXceed (H == 2048).
- Cobertura de vocabulario orientada a coreano, inglés, código y matemáticas.
- Integración con el modelo objetivo Qwen4-35B-A3B (qwen4exp) mediante --drafter @embedded.
- Soporte de servicio concurrente con dmtp_batch_min_cap = 3 (entrada por lotes hasta N = 4 a R = 16).
- No es un modelo generativo autónomo: no produce respuestas por sí mismo, sino borradores verificados por el modelo objetivo.

## Casos de uso

- Aceleración de inferencia en producción sobre V100: desplegar el drafter junto a Qwen4-35B-A3B en configuraciones de 4 GPU V100 NVLink más 1 V100 auxiliar para elevar el throughput de 141,46 tok/s (sin MTP) a 254,27 tok/s en modo estricto, reduciendo coste por token en infraestructura Volta existente.
- Servicio concurrente de chat en coreano e inglés: con N=4 solicitudes concurrentes se alcanzan 421,60 tok/s sostenidos (446,04 tok/s en solapamiento) con TTFT de 228 ms, adecuado para endpoints de atención al usuario con múltiples sesiones.
- Generación de código asistida de baja latencia: el vocabulario de borrador cubre código y el drafter acelera la decodificación en pipelines de autocompletado o generación en IDE donde el TTFT y el throughput determinan la experiencia.
- Despliegue en clústeres heredados con V100: permite reutilizar hardware Volta (877,5 MHz verificados) que otros motores de inferencia modernos no soportan, evitando migraciones forzosas a Ampere o Hopper.
- Evaluación comparativa de técnicas de decodificación especulativa: sirve como referencia reproducible (métricas de τ, tasas de acierto por posición, telemetría de entrenamiento) para investigadores que estudian drafters condicionados.
- Servicio de inferencia con contexto medio (16K) y múltiples slots: la configuración de ejemplo (--ctx 16384 --slots 4) permite atender conversaciones multi-turno con caché de contexto gestionada por el motor.
- Investigación en destilación de drafters multilingües: el repositorio incluye métricas completas de entrenamiento y el vocabulario de 64K, útil para reproducir o extender el método DMTP.

## Benchmarks y rendimiento

Resultados verificados en V100 a 877,5 MHz (4x V100-16GB NVLink + 1x Aux V100, 0 fallos):

| Modelo objetivo | Suite | Sin MTP (S1) | @embedded estricto | DMTP-v3 estricto (--no-relax) | DMTP-v3 relajado (--relax 0.30) |
|---|---|---:|---:|---:|---:|
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw | bench12 (256t) | 141,46 tok/s | 223,38 tok/s | 254,27 tok/s (τ = 2,559; 1,80x) | 269,60 tok/s (τ = 3,269; 1,91x) |
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw | calib4 (256t) | no disponible | no disponible | 286,69 tok/s (τ = 3,045) | 281,89 tok/s (τ = 3,878) |
| VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw | bench12 (256t) | 134,97 tok/s | 220,94 tok/s | 257,42 tok/s (τ = 2,604; 1,91x) | 262,66 tok/s (τ = 2,928; 1,95x) |

Servicio concurrente (FITQ-4.5bpw, --no-relax, dmtp_batch_min_cap = 3, Server B con relojes mixtos):

| Concurrencia | Throughput | TTFT |
|---|---:|---:|
| N=1 | 212,63 tok/s | 84 ms |
| N=2 | 353,89 tok/s | 113 ms |
| N=4 | 421,60 tok/s sostenidos (446,04 tok/s en solapamiento) | 228 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el drafter no es un modelo generativo evaluable de forma independiente.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 0,8 GB (770 MiB) en precisión de entrenamiento; requiere una GPU auxiliar dedicada (V100 en la configuración de referencia).
- Configuración de referencia verificada: 4x V100-16GB con NVLink para el modelo objetivo más 1x V100 auxiliar para el drafter.
- GPU recomendadas: V100 (arquitectura Volta) es el objetivo principal y verificado; no se documenta soporte para A100, H100 ni RTX 4090.
- No cabe en consumer GPU como componente aislado del sistema completo: el modelo objetivo Qwen4-35B-A3B requiere múltiples GPUs de 16 GB o más.
- Opciones de despliegue: exclusivamente el motor VoltaXceed (repositorio wjsghk7664/VoltaXceed); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 84 ms (N=1) a 228 ms (N=4); throughput de 212,63 a 421,60 tok/s según concurrencia.
- Variables de entorno relevantes: VX_DFLASH2_MODEL, VX_DFLASH2_VOCAB, VX_DFLASH2_DEVICE, VX_DMTP_P2P, VX_DFLASH2_S4_PREFILL.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Aceleracion | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| Qwen4-35B-A3B-KO-DMTP-v3 | Drafter DMTP para Qwen4 | 403,5 M | 2048 (ventana) | 1,80x–1,95x sobre sin MTP | Apache-2.0 | Hugging Face |
| Cabezal MTP embebido (@embedded) de Qwen4-35B-A3B | MTP nativo | no disponible | no disponible | 223,38 tok/s vs 141,46 tok/s (1,58x) | Apache-2.0 (modelo base) | Incluido en el modelo objetivo |
| DMTP-v2 | Drafter DMTP previo | no disponible | no disponible | no disponible (usado como inicialización) | no disponible | no disponible |

No se dispone de datos de otros drafters especulativos comparables (EAGLE, Medusa, Lookahead) en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un drafter, no un generador: no puede usarse de forma autónoma para producir respuestas; requiere el modelo objetivo Qwen4-35B-A3B y el motor VoltaXceed.
- Dependencia exclusiva de VoltaXceed y de hardware V100: no hay soporte documentado para otras GPUs ni motores de inferencia, lo que limita su portabilidad.
- Cobertura lingüística restringida a coreano e inglés (más código y matemáticas en el vocabulario); el rendimiento en otros idiomas no está garantizado.
- Ventana deslizante de 2048 tokens en el drafter: contextos más largos dependen de la gestión del motor y pueden degradar la tasa de aceptación.
- El modo relajado (--relax 0.30) introduce un compromiso entre velocidad y fidelidad respecto al modo estricto; en producción debe evaluarse el impacto en la calidad de salida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-08) sin validación comunitaria independiente.
- Las métricas de rendimiento proceden del propio autor y de una configuración de hardware concreta (V100 a 877,5 MHz, relojes mixtos en el servidor B); la reproducibilidad en otros entornos no está verificada.
- Riesgo de alucinación heredado del modelo objetivo: el drafter no corrige errores semánticos, solo acelera la decodificación verificada.
- Aunque la licencia es Apache-2.0, el uso comercial depende también de la licencia del modelo objetivo Qwen4-35B-A3B, no detallada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Modelo objetivo cuantizado FITQ-4.5bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
- Modelo objetivo cuantizado FITQ-3.4bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw
