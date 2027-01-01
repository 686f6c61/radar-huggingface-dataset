# karwin7664/Qwen4-35B-A3B-KO-DMTP-v4

## Resumen

`Qwen4-35B-A3B-KO-DMTP-v4` es un modelo *drafter* especulativo de tipo DMTP (Diffusion-MTP), publicado por el usuario `karwin7664`, diseñado para acelerar la decodificación de `Qwen/Qwen4-35B-A3B` (familia `qwen4exp`). No es un modelo generativo generalista: es un borrador paralelo de 5 capas y 84 tensores en BF16 (unos 807 MB, 770 MiB) que propone secuencias de tokens candidatas para que el modelo objetivo las verifique en un único paso, reduciendo el coste de la decodificación autoregresiva. Los metadatos del Hub declaran 403.551.488 parámetros y un tamaño de repositorio de 0,8 GB.

La versión v4 re-destila el drafter contra el checkpoint objetivo `VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw` (cuantizado a 5,1 bpw, con `KO-LoRA m=0.15` fusionado) parcheado con la cabeza MTP oficial de Qwen (`Qwen/Qwen4-35B-A3B@e45bb95`, bloque `blk.40`). El entrenamiento se hizo con 3.500 secuencias emparejadas coreano+inglés en modo greedy estricto, empleando trazas `D2TAP02` (5 taps `attn_mix` más `final_mixed`) y `MTPHID1`.

El interés práctico inmediato es el despliegue de Qwen4-35B-A3B en hardware Volta (V100/Titan V) y otras generaciones, donde la decodificación especulativa es la vía principal para aumentar el *throughput* sin cambiar el modelo objetivo. El autor reporta mejoras medibles frente a `DMTP-v3` (menor Soft-KL, mayor aceptación esperada y mayor tasa de tokens por segundo), aunque se trate de cifras autoinformadas y no verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo DMTP (Diffusion-MTP), 5 capas, `tap_mode = attn_mix`, `block_size = 8`, `sliding_window = 2048` |
| Parametros totales | 403.551.488 (según metadatos del Hub); 84 tensores BF16 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el modelo; ventana deslizante de atención de 2048 tokens en el drafter y vocabulario de borrador de 64K |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (BF16) |

## Arquitectura y entrenamiento

El modelo es un *drafter* paralelo de tipo Diffusion-MTP de 5 capas con dimensión oculta `H = 2048`, capa intermedia de 6144, 16 cabezas de atención y ventana deslizante de 2048. Toma características extraídas de las capas objetivo 20, 24, 28, 32 y 36 del modelo Qwen4-35B-A3B (`target_layer_ids = [20, 24, 28, 32, 36]`) mediante sondeos (`taps`) en modo `attn_mix`, y predice bloques de 8 tokens candidatos que el modelo objetivo valida después. El vocabulario propio del drafter está limitado a 64.000 entradas (`qwen4_ko_vocab64k_ids.txt`), con cobertura completa del hangul y cobertura de inglés, código y matemáticas.

El entrenamiento es una destilación on-policy en modo greedy estricto (`--no-relax --lang-guard auto`) sobre 3.500 secuencias coreano+inglés, con pares de trazas `D2TAP02` y `MTPHID1` (estado `h_MTP` post-normalización de la cabeza MTP oficial `e45bb95`). La `lm_head` se fusionó con el LoRA coreano `final KO-LoRA m=0.15`. El autor cita una coincidencia con la `lm_head` del profesor del 97,64 % (`t_match`) y una precisión en el primer token de la MTP del 78,12 % en una validación de humo.

## Capacidades

- Generación de borradores especulativos de tokens para Qwen4-35B-A3B: propone bloques de hasta 8 tokens por paso.
- Coincidencia de tokens de posición 1 del 66,47 % frente al profesor (frente al 62,83 % de DMTP-v3, según el autor).
- Aceptación esperada por paso de 1,261 tokens (frente a 1,158 de DMTP-v3).
- Soporte bilingüe coreano-inglés en el vocabulario de borrador, con cobertura adicional de tokens de código y matemáticas.
- Integración con los motores de inferencia del ecosistema Xceed (CUDAXceed, VoltaXceed y el resto de forks por arquitectura).
- No es un modelo de chat ni de razonamiento autónomo: no se le atribuyen capacidades de seguimiento de instrucciones, tool calling, visión ni audio.
- No se documenta ningún modo de razonamiento ni etiquetas think en la model card.

## Casos de uso

- Aceleración de la decodificación de Qwen4-35B-A3B en GPUs Volta: el drafter se carga junto al modelo objetivo en VoltaXceed y reduce el número de pasos de verificación necesarios; el autor reporta 279,45 tok/s en `bench12` con configuración Relax sobre `FITQ-5.1bpw`.
- Servicios de generación de texto en coreano trasladados a V100/Titan V: permite exprimir placas sin Tensor Cores de tipo BF16 usando el formato de cuantización FITQ y el drafter como ventaja de latencia.
- Despliegue de bajo coste para aplicaciones coreano-inglés: el *throughput* mejorado (~270-280 tok/s) reduce el coste por millón de tokens en entornos de alquiler de GPU (Vast.ai, RunPod), para los que el autor publica plantillas.
- Experimentación en investigación sobre decodificación especulativa: el diseño Diffusion-MTP con bloques de 8 tokens y 5 capas sirve como referencia reproducible para estudiar la relación entre aceptación y calidad de los borradores.
- Cadenas de generación con vocabulario reducido: el vocabulario de 64.000 entradas reduce el coste de la `lm_head` del drafter en servidores de inferencia, útil en sistemas con presupuesto de latencia estricto.
- Integración en pipelines internos de evaluación de modelos Qwen4: permite comparar el impacto de diferentes cuantizaciones (por ejemplo, FITQ de 5,1 bpw) sobre la tasa de aceptación del drafter.

## Benchmarks y rendimiento

Los únicos datos aportados son comparativas internas entre versiones del drafter, no benchmarks de terceros.

| Metrica | DMTP-v3 | DMTP-v4 | Variacion |
|---|---|---|---|
| Soft-KL en validacion (nats) | 3.3048 | 3.0838 | -0.221 |
| Acuerdo posicion 1 (%) | 62.83 | 66.47 | +3.64 pp |
| Aceptacion esperada por paso | 1.158 | 1.261 | +8.9 % |
| Throughput `bench12` Relax (tok/s) | 266.18 | 279.45 | +13.27 tok/s (+5.0 %) |
| `tau` en `bench12` Relax | 2.802 | 2.977 | +0.175 |
| `mtp_t1_acc` (validacion de humo, %) | No disponible | 78.12 | No disponible |
| `teacher lm_head t_match` (%) | No disponible | 97.64 | No disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: ~807 MB en BF16 para pesos más KV cache de contexto (ventana deslizante de 2048 tokens con 5 capas y 16 cabezas), muy inferior a 1,5 GB en práctica.
- VRAM total del sistema: debe sumarse a la del modelo objetivo Qwen4-35B-A3B cuantizado a 5,1 bpw (documentado por el autor en el espacio FITQ), que domina el presupuesto de memoria.
- GPUs objetivo declaradas: Volta (V100, Titan V, `sm_70`) como entorno principal vía VoltaXceed; también figuran forks para Turing (`sm_75`), Ampere (`sm_80/86`), Ada (`sm_89`), Hopper (`sm_90a`) y Blackwell (`sm_100a/103a/120a/121a`).
- Cabe en GPUs de consumo: el drafter por sí solo cabe en cualquier GPU con más de 1,5 GB libres (por ejemplo RTX 3060, RTX 4090); el conjunto con el modelo objetivo de 35B-A3B cuantizado no cabe en GPUs de 24 GB sin descarga a memoria del sistema.
- Opciones de despliegue: CUDAXceed (hub unificado), VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput estimados: 279,45 tok/s en `bench12` Relax sobre `FITQ-5.1bpw` en el hardware de referencia del autor (GPU no especificada); el resto de configuraciones no están detalladas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-DMTP-v4 | Drafter especulativo DMTP | 403.551.488 | Ventana deslizante de 2048 en el drafter | 279,45 tok/s en `bench12` Relax; aceptacion 1,261 | Apache 2.0 | Hugging Face (647 descargas) |
| Qwen4-35B-A3B-KO-DMTP-v3 | Drafter especulativo DMTP | No disponible | No disponible | 266,18 tok/s; aceptacion 1,158 | No disponible | Referenciado por el autor |
| Cabeza MTP oficial de Qwen4-35B-A3B (`e45bb95`) | Prediccion multi-token integrada | No disponible | No disponible | `mtp_t1_acc` de referencia 78,12 % (como profesor) | Segun el modelo base | Integrada en el checkpooint objetivo |
| Otros drafters especulativos (EAGLE, Medusa, ngram) | Drafter / cabezas auxiliares | No disponible | No disponible | No disponible en esta informacion | Variable | No disponible |

## Limitaciones y advertencias

- El modelo es exclusivamente un drafter: no genera respuestas útiles por sí mismo y requiere el modelo objetivo Qwen4-35B-A3B con las capas 20, 24, 28, 32 y 36 accesibles y la cabeza MTP oficial `e45bb95` parcheada.
- Las cifras de rendimiento son autoinformadas por el autor en `bench12` y no se han verificado de forma independiente; el hardware de referencia no se detalla en la información disponible.
- Idiomas limitados a coreano e inglés; no hay validación publicada para castellano ni para otras lenguas.
- El vocabulario de borrador de 64.000 entradas puede degradar la aceptación en dominios con tokens raros fuera de hangul, inglés, código y matemáticas.
- La ventana deslizante de 2048 tokens en el drafter puede reducir la aceptación en secuencias muy largas si los taps dependen de contexto lejano.
- Licencia Apache 2.0: permite uso comercial, pero el modelo objetivo (Qwen4-35B-A3B) y los checkpoints destilados (FITQ, LoRA coreano) tienen sus propias condiciones que deben verificarse antes de producción.
- Riesgo de alucinación en el drafter: los borradores incorrectos se rechazan en verificación, pero un drafter mal calibrado degrada el *throughput* sin avisar; conviene monitorizar la tasa de aceptación en producción.
- El ecosistema de ejecución depende de repositorios de un solo autor (CUDAXceed y forks); la madurez y el soporte a largo plazo no están garantizados.
- No hay publicación de sesgos ni de evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- X (Twitter) del autor: https://x.com/CudaXceed
