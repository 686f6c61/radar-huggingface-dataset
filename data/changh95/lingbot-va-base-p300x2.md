# changh95/lingbot-va-base-p300x2

## Resumen

LingBot-VA base P300x2 es un paquete de ejecución optimizado (megakernel en Tensor Parallel) para el modelo de robótica LingBot-VA, publicado por changh95 sobre el checkpoint base de robbyant. Su propósito es permitir la inferencia de un modelo de 5B parámetros (DiT Wan2.2 con VAE causal 3D) sobre hardware Tenstorrent Blackhole, mediante una implementación de bajo nivel en tt-metal y ttnn.

El paquete incluye el megakernel persistente para los chips QuietBox 2 en configuraciones multi-chip 1x2 (p300c) y 1x4 (p300x2), con un mecanismo propio de AllReduce sobre fabric L1-a-L1 sin DRAM. En las pruebas de libero_10, el modelo alcanza una tasa de éxito del 95% (19/20) con un tiempo real de extremo a extremo de 15.59 ms por acción en la configuración de 4 chips.

Es relevante ahora porque demuestra que modelos robóticos generativos de 5B pueden ejecutarse en aceleradores Tenstorrent con latencia inferior a 20 ms por paso, lo que abre la puerta al despliegue en entornos embebidos y a la integración en bucles de control en tiempo real sin depender de GPUs de gran tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Wan2.2) + VAE causal 3D en dispositivo |
| Parámetros totales | ~5B (modelo base LingBot-VA) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfp8 en la fabricación de paquetes del AllReduce |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | punteros a robbyant/lingbot-va-base; no se especifica formato de archivo |

## Arquitectura y entrenamiento

El modelo base es LingBot-VA, un modelo robótico generativo que combina un Vanilla Transformer DIffusion (DiT) de la familia Wan2.2 con un VAE causal 3D que opera en el propio dispositivo. El paquete de changh95 no reentrena el modelo sino que reemplaza el runtime de inferencia: implementa un megakernel persistente con 5 anillos RISC ELF (< 128 KiB) para el DiT (109.48 KiB) y el VAE (84.86 KiB), ejecutando la inferencia íntegramente en los núcleos Tensix de Tenstorrent Blackhole.

La innovación clave es un AllReduce de fabric L1-a-L1 sin paso por DRAM, con paquetes bfp8 exactos de 2 × 4.352 B por propietario y un digest de kernel 8026d694d193541e. Sobre la topología FABRIC_2D_TORUS_X en 1x4 p300x2, este AllReduce alcanza 330.46 GB/s agregados por Ethernet del fabric, con un digest b0098676ad66fd1a. El VAE causal 3D paralelizado reduce su tiempo a 19.61 ms (frente a 35.40 ms en un solo chip) manteniendo un coeficiente de correlación de Pearson de 1.0000 respecto al baseline. No se han revelado detalles del preentrenamiento del modelo base (tokens, composición del dataset, ni si hubo RLHF/DPO).

## Capacidades

- Generación de acciones robóticas en bucle cerrado para tareas manipulativas (evaluado en libero_10).
- Planificación con DiT Wan2.2 de 5B parámetros para chunks de acción de diferentes longitudes (kv=14 y kv=79).
- Codificación y decodificación de observaciones visuales mediante VAE causal 3D en el propio dispositivo.
- Ejecución multi-chip en Tensor Parallel con reproducción numérica estable: PCC de acciones 0.999986 / 0.999937 / 0.999880 en los tres canales del controlador y determinismo exacto (det = 0.0).
- Soporte de rangos de evaluación mediante la utilidad eval_libero del repositorio tt-lerobot.
- Compatibilidad con checkpoints de LingBot-VA y con el demo lerobot/lingbot_va_libero_long.
- No se indica soporte de tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Despliegue de manipulación robótica en bucle cerrado en laboratorio: el modelo consume observaciones y genera acciones a 15.59 ms por paso en 4 chips, lo que permite un lazo de control con latencia inferior a 20 ms y una tasa de éxito de 95% en libero_10.
- Evaluación de políticas en entornos simulados libero_10: la utilidad eval_libero permite reproducir los 20 episodios con --episodes-per-task 2, lo que sirve para comparar checkpoints de LingBot-VA sin infraestructura GPU.
- Prototipado en hardware Tenstorrent: el megakernel persistente y los cinco anillos RISC permiten experimentar con cambios en el DiT o el VAE sin recompilar el runtime desde cero, reduciendo el ciclo de iteración en robótica.
- Investigación en AllReduce de bajo nivel: el paquete incluido en tt_lerobot/megakernel/fabric_tp/ sirve como referencia para construir comunicaciones L1-a-L1 sin DRAM en Blackhole con topologías 2D torus.
- Validación numérica de modelos paralelizados: las métricas de PCC y determinismo (det = 0.0) son útiles como banco de pruebas para verificar que la paralelización multi-chip no altera las acciones generadas.
- Integración en estaciones de trabajo con QuietBox 2: el despliegue se realiza con cuatro chips y una línea de comandos sencilla, adecuado para equipos que quieren inferencia robótica local sin GPUs de datacenter.
- Benchmarking de escalado de inferencia: el paquete proporciona datos comparativos 1x1, 1x2 y 1x4 (aceleración de hasta 1.74x en v20_a50_full_chunk y reducción de DRAM por chip de 6.7 GB a 2.39 GB), aplicable a estudios de rendimiento en sistemas embebidos.

## Benchmarks y rendimiento

Datos publicados en la model card para el rendimiento de inferencia y la evaluación libero_10:

| Benchmark | 1 chip (1x1) | 2 chips (1x2 p300c) | 4 chips (1x4 p300x2) | Mejora vs 1 chip |
|---|---|---|---|---|
| v5_a10_denoise (kv=14) | 299.65 ms | 205.57 ms | 177.61 ms | 1.69x |
| v5_a10_full_chunk (kv=14) | 339.93 ms | 234.61 ms | 203.96 ms | 1.67x |
| v5_a10_full_chunk (kv=79) | 388.45 ms | 263.09 ms | 228.50 ms | 1.70x |
| v20_a50_full_chunk (kv=14) | 1.322.55 ms | 889.62 ms | 758.08 ms | 1.74x |
| VAE causal 3D en dispositivo (f16) | 35.40 ms | 19.61 ms | 19.61 ms (PCC=1.0) | 1.81x |
| DRAM por chip | ~6.7 GB | 3.81 GB | 2.39 GB | 2.80x menos |
| libero_10, 20 episodios | 19/20 (95%) | 19/20 (95%) | 19/20 (95%), 238.27 ms mediana en dispositivo | 1.70x |

Métricas de fidelidad en 4 chips: PCC de acciones 0.999986 / 0.999937 / 0.999880 en los tres canales, PCC del VAE 1.0000, determinismo det = 0.0. Latencia real extremo a extremo: 249.45 ms (15.59 ms por acción), 7.1x más rápido que el baseline original de CPU-VAE (1.775 ms).

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Requiere aceleradores Tenstorrent Blackhole; no está pensado para GPU NVIDIA/AMD.
- Configuración mínima validada: 1x2 QuietBox 2 (p300c), con 3.81 GB de DRAM por chip y 281.81 ms de latencia real extremo a extremo.
- Configuración recomendada: 1x4 QuietBox 2 (p300x2), con 2.39 GB de DRAM por chip, 249.45 ms extremo a extremo y 15.59 ms por acción.
- También existe una variante de un solo chip (changh95/lingbot-va-base-p150) con ~6.7 GB de DRAM.
- Variable de entorno TT_VISIBLE_DEVICES=0,1,2,3 y descriptor de malla bh_1_4_line_ring.textproto para el arranque.
- No cabe en GPU de consumo (no hay soporte CUDA/ROCm documentado).
- Opciones de despliegue: tt-metal, ttnn y el paquete tt_lerobot en Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Ancho de banda del AllReduce: 330.46 GB/s agregados por Ethernet del fabric en 1x4 FABRIC_2D_TORUS_X.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| changh95/lingbot-va-base-p300x2 | ~5B (base) | no disponible | Apache-2.0 | Tenstorrent Blackhole 1x2 / 1x4 | Hugging Face |
| changh95/lingbot-va-base-p150 | ~5B (base, variante 1 chip) | no disponible | Apache-2.0 | Tenstorrent Blackhole 1x1 | Hugging Face |
| robbyant/lingbot-va-base | ~5B | no disponible | no disponible | no disponible | Hugging Face |
| lerobot/lingbot_va_libero_long | ~5B (checkpoint demo) | no disponible | no disponible | no disponible | Hugging Face |

No hay modelos comparables adicionales identificados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos del modelo ni del dataset de entrenamiento.
- Riesgo de alucinación en generación de acciones: no se evalúa explícitamente; las métricas se centran en tasa de éxito y fidelidad numérica frente al baseline.
- El idioma soportado no está indicado, aunque el pipeline es robótico y no de texto.
- Licencia Apache-2.0 en el paquete, pero los pesos provienen de robbyant/lingbot-va-base, cuyas condiciones deben verificarse antes de uso comercial.
- El paquete está fuertemente acoplado al hardware Tenstorrent Blackhole; no es portable a GPU sin reescritura del megakernel.
- El repo tiene 0.0 GB, por lo que el peso real reside en el checkpoint base referenciado; la descarga efímera y la ausencia de pesos empaquetados pueden complicar la reproducibilidad.
- El modelo no ha sido probado más allá de libero_10 en la información disponible; el rendimiento en otras tareas robóticas o en chunks con kv distinto de 14 y 79 no está verificado.
- La paralelización reproduce numéricamente el baseline (PCC ~1.0, det = 0.0), pero no hay comparación con otras configuraciones de Tensor Parallel.
- Los mensajes de la model card sobre la topología FABRIC_2D_TORUS_X reflejan únicamente la configuración validada; otras topologías no están cubiertas.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/lingbot-va-base-p300x2
- Modelo base: https://huggingface.co/robbyant/lingbot-va-base
- Checkpoint demo: https://huggingface.co/lerobot/lingbot_va_libero_long
- Variante de un solo chip: https://huggingface.co/changh95/lingbot-va-base-p150
- Repositorio de port: https://github.com/changh95/tt-lerobot
- Demo (vídeo): https://huggingface.co/changh95/lingbot-va-base-p300x2/resolve/main/demo/lingbot_va_tp4_libero_10.mp4
- Demo (póster): https://huggingface.co/changh95/lingbot-va-base-p300x2/resolve/main/demo/lingbot_va_tp4_libero_10_poster.png
