# karwin7664/Qwen4-35B-A3B-KO-DMTP-v3

## Resumen

Qwen4-35B-A3B-KO-DMTP-v3 es un drafter especulativo (modelo auxiliar de borrador) destilado de forma personalizada para acelerar la inferencia de Qwen4-35B-A3B. No es un modelo generativo autónomo: es un componente de decodificacion especulativa que predice tokens futuros para que el modelo objetivo los verifique en paralelo. Lo desarrolla el usuario karwin7664 y se distribuye bajo licencia Apache-2.0.

Tecnicamente implementa lo que el autor denomina DMTP (Diffusion-MTP), un drafter bidireccional de 5 capas condicionado por el token T1 que produce el cabezal MTP embebido del modelo objetivo. Genera borradores para T2..T7 en una sola pasada paralela, con un vocabulario reducido de 64K tokens orientado a coreano, ingles, codigo y matematicas, y un selector de candidatos de dos etapas (248K a top-16).

Su relevancia es acotada pero concreta: esta disenado para el motor VoltaXceed sobre GPUs V100, un escenario de hardware legacy donde las tecnicas modernas de aceleracion escasean. El repositorio pesa 0,8 GB y el checkpoint contiene 403.551.488 parametros segun los safetensors, muy lejos de los 35B del nombre (que hacen referencia al modelo objetivo, no al drafter).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de 5 capas (drafter DMTP condicionado por T1, tap_mode attn_mix) |
| Parametros totales | 403.551.488 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | sliding_window de 2048; block_size de 8 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; tamano de repo 0,8 GB) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Parametros adicionales de arquitectura declarados por el autor: H = 2048, intermediate = 6144, 16 cabezales de atencion, target_layer_ids = [20, 24, 28, 32, 36], tap_mode = attn_mix, tamano 770 MiB / 807 MB.

## Arquitectura y entrenamiento

El drafter es un transformer bidireccional de 5 capas que se condiciona con el token T1 generado por el cabezal MTP embebido de Qwen4-35B-A3B. El flujo es el siguiente: se ejecuta la pasada Pass-0 del MTP nativo para predecir T1, se transmite de forma asincrona su estado oculto post-norm (h_MTP) a una V100 auxiliar mediante VX_DMTP_P2P, y se fusiona [T1_embedding, h_MTP] a traves de un mtp_prefix_conditioner. Con esa condicion, el drafter produce T2..T7 en una unica pasada bidireccional paralela, apoyandose en un CandidateSelector de dos etapas que reduce 248K candidatos a un top-16. Los taps de atencion se toman de las capas 20, 24, 28, 32 y 36 del modelo objetivo con modo attn_mix, detectado automaticamente por VoltaXceed cuando H == 2048.

El entrenamiento se realizo en dos etapas segun metrics_dmtp.json. La etapa 1 (5 epocas, 88% Soft-KL + 12% CE, pos_lambda = 0.18, l2_anchor = 0.001, inicializado desde DMTP-v2, t_match = 92,80%) alcanzo VAL loss 2,6493, KL 2,6142, p1 = 70,08% y E[τ_dmtp] = 1,4932, con precision por posicion de [70,1%, 60,4%, 51,6%, 44,9%, 39,7%, 33,2%, 28,5%]. La etapa 2 (3 epocas, CandidateSelector 248K a top-16) redujo VAL loss de 1,2698 a 0,7661, mejoro la precision de rerank del 66,24% al 75,90% (+9,66 pp), con top16_cov = 72,72% y net top-1 del 48,17% al 55,20% (+7,02 pp). Incluye un vocabulario de borrador de 64K tokens (qwen4_ko_vocab64k_ids.txt) con cobertura completa de Hangul y cobertura de ingles, codigo y matematicas.

## Capacidades

- Decodificacion especulativa: predice hasta seis tokens futuros (T2..T7) por pasada para que el modelo objetivo los verifique.
- Condicionamiento T1: consume el estado oculto del cabezal MTP nativo del modelo objetivo para alinear el borrador.
- Seleccion de candidatos en dos etapas con reduccion 248K a top-16.
- Soporte bilingue coreano-ingles, con cobertura adicional de codigo y matematicas en el vocabulario.
- Integracion con VoltaXceed mediante deteccion automatica de taps y modo attn_mix.
- Compatibilidad con prefill fragmentado en Tensor Cores (VX_DFLASH2_S4_PREFILL=1).
- Servicio concurrente por lotes (hasta N = 4 peticiones simultaneas con dmtp_batch_min_cap = 3).
- No es un modelo de proposito general: no genera respuestas por si mismo, no soporta tool calling ni razonamiento multi-paso de forma autonoma.

## Casos de uso

- Aceleracion de inferencia de Qwen4-35B-A3B en produccion: el drafter incrementa el throughput del modelo objetivo de 141,46 a 254,27 tok/s en modo estricto y a 269,60 tok/s en modo relax sobre el suite bench12, lo que justifica su despliegue como componente fijo del pipeline.
- Servicio concurrente en entornos con V100: con cuatro V100-16GB NVLink mas una V100 auxiliar se alcanzan 421,60 tok/s sostenidos con N = 4 y TTFT de 228 ms, adecuado para APIs internas con hardware legacy.
- Despliegue de asistentes en coreano: el vocabulario de 64K con cobertura completa de Hangul y el lang-guard auto permiten atender conversaciones en coreano con la aceleracion del drafter.
- Generacion de codigo y matematicas: el vocabulario incluye cobertura especifica de codigo y matematicas, por lo que el drafter mantiene tasas de aceptacion razonables en tareas de programacion asistida sobre el modelo objetivo.
- Reduccion de coste en infraestructura antigua: al mejorar la tasa de aceptacion (τ = 2,559 estricto, 3,269 relax) se reduce el numero de pasadas del modelo grande, lo que baja el coste por token en clusters con V100.
- Investigacion en decodificacion especulativa: el repositorio incluye telemetria completa de entrenamiento (metrics_dmtp.json) y checksums, lo que facilita reproducir y comparar variantes del drafter.
- Prefill de contextos largos: con VX_DFLASH2_S4_PREFILL activado, el drafter participa en el prefill fragmentado en Tensor Cores, util para cargas con prompts extensos.

## Benchmarks y rendimiento

Resultados verificados por el autor sobre 4x V100-16GB NVLink + 1 V100 auxiliar a 877,5 MHz, sin fallos:

| Modelo objetivo | Suite | Sin MTP (S1) | @embedded estricto | DMTP-v3 estricto | DMTP-v3 relax 0.30 |
|---|---|---:|---:|---:|---:|
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw | bench12 (256t) | 141,46 tok/s | 223,38 tok/s | 254,27 tok/s (τ = 2,559; 1,80x) | 269,60 tok/s (τ = 3,269; 1,91x) |
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw | calib4 (256t) | no disponible | no disponible | 286,69 tok/s (τ = 3,045) | 281,89 tok/s (τ = 3,878) |
| VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw | bench12 (256t) | 134,97 tok/s | 220,94 tok/s | 257,42 tok/s (τ = 2,604; 1,91x) | 262,66 tok/s (τ = 2,928; 1,95x) |

Servicio concurrente (FITQ-4.5bpw, bench12-serve, 128 tokens, sin relax): N=1 212,63 tok/s con TTFT 84 ms; N=2 353,89 tok/s con TTFT 113 ms; N=4 421,60 tok/s sostenidos (446,04 tok/s en solapamiento de decodificacion) con TTFT 228 ms.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un drafter y no un generador evaluable en esas pruebas.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 0,8 GB en safetensors (770 MiB); el checkpoint completo cabe holgadamente en cualquier GPU moderna.
- Hardware de referencia del autor: 4x V100-16GB NVLink para el modelo objetivo mas 1 V100 auxiliar para el drafter.
- GPU recomendadas: V100-16GB (entorno validado), con soporte previsto para A100 y H100 a traves de VoltaXceed; no se documentan pruebas en estas ultimas.
- Cabe en GPU consumer: el drafter por si solo si, pero el modelo objetivo de 35B-A3B requiere cuantizacion agresiva (FITQ 3.4-4.5 bpw) y multiples GPUs.
- Opciones de despliegue: VoltaXceed (unico motor soportado explicitamente). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 84 ms con N=1 y 228 ms con N=4; throughput de 212,63 a 446,04 tok/s segun configuracion.
- El motor aplica un modelo de coste calibrado para Qwen4 con buckets de 6,65 / 7,55 / 10,20 y 13,90 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-DMTP-v3 | 403,5 M | 2048 (sliding) | Drafter DMTP para V100 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-KO-DMTP-v4 | no disponible | no disponible | Re-destilado sobre FITQ-5.1bpw + MTP e45bb95; +13,27 tok/s en relax chain7c0.5 | Apache-2.0 | Hugging Face |
| Drafter MTP embebido de Qwen4-35B-A3B | no disponible | no disponible | Cabezal MTP nativo de 1 capa | Apache-2.0 (modelo base) | Incluido en el modelo objetivo |

No se dispone de datos sobre otros drafters especulativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: solo funciona como drafter de Qwen4-35B-A3B y no produce respuestas utiles por si mismo.
- Dependencia total de VoltaXceed: no se documenta soporte para otros motores de inferencia, lo que limita la portabilidad.
- El autor recomienda migrar a DMTP-v4 para los GGUF oficiales de MTP del 7 de diciembre (e45bb95); v3 queda como version anterior para configuraciones especificas.
- Cobertura linguistica limitada a coreano e ingles; el rendimiento en otros idiomas no esta documentado.
- Ventana deslizante de 2048 tokens en el drafter, que puede limitar la calidad de los borradores en contextos muy largos.
- Riesgo de alucinacion: aunque el modelo objetivo verifica los tokens, una tasa de aceptacion baja degrada el throughput y puede introducir artefactos si la verificacion no es estricta (de ahi los modos estricto y relax).
- Validado unicamente en V100 a 877,5 MHz; el comportamiento en A100, H100 o GPUs consumer no esta verificado.
- El checkpoint contiene 403,5 M de parametros frente a los 35B que sugiere el nombre, lo que puede inducir a confusion en el despliegue.
- Sin descargas ni likes significativos (130 descargas, 0 likes) y creado en diciembre de 2026: madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Version posterior DMTP-v4: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v4
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo objetivo cuantizado FITQ-4.5bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
- Modelo objetivo cuantizado FITQ-3.4bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
