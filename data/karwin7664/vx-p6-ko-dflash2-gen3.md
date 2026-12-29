# karwin7664/vx-p6-ko-dflash2-gen3

## Resumen

`vx-p6-ko-dflash2-gen3` es un drafter especulativo de bloques paralelos DFlash2 de 5 capas, entrenado de forma personalizada por el usuario karwin7664 y publicado en Hugging Face. Su función no es generar texto final, sino acelerar la decodificación de su modelo objetivo, Qwen3.8-Flash-Next (y la variante orcarouter/Qwen3.8-Flash-Next-Uncensored), proponiendo hasta 16 tokens futuros simultáneamente en una sola pasada de denoising paralelo. Está optimizado para coreano, inglés, código y salida estructurada.

El modelo ocupa aproximadamente 1,2 GB en el repositorio y contiene 603.065.600 parámetros según los metadatos del Hub. Lee taps de estado oculto de cinco capas intermedias del modelo objetivo (capas 5, 15, 25, 35 y 45) para predecir bloques de tokens que luego se verifican exactamente contra el modelo objetivo, garantizando cero discrepancias. Forma parte del ecosistema VoltaXceed/CUDAXceed, orientado a GPUs antiguas como la V100 (Arquitectura Volta, sm_70), donde el drafter se ejecuta con cuantización en tiempo de ejecución Q8_0 y un vocabulario reducido de 64k tokens en coreano e inglés.

Su relevancia radica en que combina dos mecanismos de especulación: el MTP (multi-token prediction) oficial de una capa para pasos ultra cortos y DFlash2 para bloques largos, consiguiendo aceleraciones reportadas de hasta 2,77x o más sobre la inferencia sin especulación, en un escenario de hardware modesto (4+1 V100 NVLink).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2, drafter especulativo de bloques paralelos de 5 capas (paralelo a Qwen3.8-Flash-Next) |
| Parametros totales | 603.065.600 (~603 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo; bloque de predicción de 16 tokens) |
| Tipos de cuantizacion | Q8_0 en tiempo de ejecución (runtime quantization) con vocabulario reducido `vocab64k_ko_en.txt` |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | qwen-community-1.0 (`license: other`) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.8-Flash-Next, orcarouter/Qwen3.8-Flash-Next-Uncensored |
| Tamaño del repositorio | 1,2 GB |
| Tamaño de bloque | block_size = 16 |
| Capas objetivo de tap | [5, 15, 25, 35, 45] |
| Descargas (Hub) | 977 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo DFlash2, no un modelo generativo autónomo. Su arquitectura consta de 5 capas que consumen taps de estado oculto de las capas 5, 15, 25, 35 y 45 del modelo objetivo (Qwen3.8-Flash-Next) y producen una predicción paralela de hasta 16 tokens futuros en una sola pasada de denoising, en lugar de predecir token a token como hace el MTP de una capa (`mtp.vxd`). En VoltaXceed se combina con streaming de early-tap de la capa 45 que solapa la ingesta de contexto de DFlash2 con las capas 46-47 del objetivo, con un margen de aproximadamente 0,99 ms y una tasa de acierto del 100 % según el autor.

No se dispone de información pública sobre el volumen de tokens de entrenamiento, la composición exacta del dataset, ni sobre el uso de RLHF o DPO. El autor indica que se trata de un drafter "custom-trained", optimizado para coreano, inglés, código y salida estructurada, y que utiliza un vocabulario reducido de 64k tokens (`vocab64k_ko_en.txt`) para el runtime. La verificación exacta contra el modelo objetivo garantiza que no haya discrepancias (0 mismatches) en los experimentos reportados. La latencia de predicción del bloque de 16 tokens se cifra en torno a 1,4 ms en una V100 con cuantización Q8_0.

## Capacidades

- Predicción especulativa de bloques de hasta 16 tokens en paralelo (block_size = 16) sobre el modelo objetivo Qwen3.8-Flash-Next.
- Aceleración de decodificación en dominios de coreano, inglés, código y salida estructurada, según el autor.
- Combinación con MTP de una capa (hybrid speculation) para pasos cortos (d = 1..2) y transición automática a bloques largos cuando MTP coincide con DFlash2.
- Verificación exacta contra el modelo objetivo, con garantía de 0 mismatches en los benchmarks publicados.
- Ejecución con cuantización Q8_0 en tiempo de ejecución y vocabulario reducido de 64k tokens.
- Soporte en GPUs Volta (V100), Turing, Ampere, Ada, Hopper y Blackwell a través de CUDAXceed y sus forks por arquitectura.
- No es un modelo de chat ni de razonamiento autónomo: no genera respuestas finales por sí mismo ni soporta tool calling de manera independiente. Esas capacidades residen en el modelo objetivo.

## Casos de uso

- Aceleración de inferencia en producción para Qwen3.8-Flash-Next: se integra como drafter especulativo en VoltaXceed/CUDAXceed para incrementar el throughput de decodificación (hasta 2,77x reportados con MTP + DFlash2 en V100), manteniendo la salida exacta del modelo objetivo.
- Despliegue en GPUs Volta (V100) y infraestructura antigua: permite obtener ganancias de rendimiento sin cambiar de hardware, usando cuantización Q8_0 y el vocabulario reducido para ajustar el consumo de memoria.
- Chatbots y asistentes en coreano: el drafter está optimizado para coreano (promedio ko reportado), lo que acelera aplicaciones de conversación multi-turno cuando el modelo objetivo es Qwen3.8-Flash-Next.
- Generación de código y autocompletado en IDE: al estar optimizado para código, acelera tareas donde la salida estructurada y repetitiva es habitual, como code completion en pipelines de desarrollo.
- Pipelines de salida estructurada (JSON, plantillas): la especialización en salida estructurada reduce el coste de decodificación en sistemas que generan datos serializados a alta frecuencia.
- Servicios de traducción o generación bilingüe coreano-inglés: aprovecha el vocabulario reducido ko/en y la aceleración para cargas de trabajo bilingües.
- Investigación sobre decodificación especulativa: sirve como banco de pruebas reproducible para evaluar estrategias híbridas MTP + DFlash2 con verificación exacta y métricas comparadas (tok/s, speedup, mismatches).

## Benchmarks y rendimiento

Datos reportados por el autor (4+1 V100 NVLink @ 1.053 MHz, configuración `#120` 12-Prompt 512t, `relax 0.30`, 0 mismatches). La fila del drafter `vx-p6-ko-dflash2-gen3` aparece truncada en la información disponible, por lo que no se dispone de sus totales completos.

| Modelo objetivo (NL3-CNY256) | Drafter | Overall (tok/s) | Speedup | Korean Avg | English Avg | KO Prose | KO Code | KO Struct |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Base | Sin MTP (chain0) | 114,50 | 1,00x | 114,0 | 115,0 | 113,7 | 114,7 | 113,7 |
| Base | `mtp.vxd` oficial | 295,50 | 2,58x | 264,0 | 335,5 | 211,1 | 282,4 | 324,2 |
| Base | + `san-digital-dflash2` (B=16) público | 289,77 | 2,53x | 278,2 | 302,4 | 228,5 | 287,2 | 341,7 |
| Base | + `incoai-dflash2` (B=16) público | 317,38 | 2,77x | 284,8 | — | — | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para los pesos del drafter en safetensors; en Q8_0 el consumo efectivo es menor (en torno a 0,6-0,7 GB), además de la memoria del modelo objetivo Qwen3.8-Flash-Next.
- GPUs objetivo: Volta (V100, Titan V), Turing (T4, 2080 Ti, Quadro RTX), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200, GH200) y Blackwell (B200, RTX 50, DGX Spark) mediante CUDAXceed y sus forks.
- Cabe en GPU de consumo: sí, dado su tamaño reducido (603 M de parámetros), aunque el requisito real lo marca el modelo objetivo que acompaña.
- Opciones de despliegue: CUDAXceed (hub unificado) y forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: ~1,4 ms por bloque de 16 tokens en V100 con Q8_0; solapamiento de ~0,99 ms en early-tap streaming; hasta ~317 tok/s overall reportados con MTP + DFlash2 público en configuración V100 NVLink.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Block size | Licencia | Entrenamiento / Idiomas | Rendimiento reportado |
|---|---|---|---|---|---|---|
| `vx-p6-ko-dflash2-gen3` | DFlash2 drafter (5 capas) | 603 M | 16 | qwen-community-1.0 | Custom-trained; ko, en | Totales no disponibles (fila truncada) |
| `mtp.vxd` oficial | MTP drafter (1 capa) | no disponible | 1 (secuencial) | no disponible | Oficial de Qwen VoltaXceed | 295,50 tok/s overall; 2,58x |
| `san-digital-dflash2` | DFlash2 drafter público | no disponible | 16 | no disponible | Público | 289,77 tok/s overall; 2,53x |
| `incoai-dflash2` | DFlash2 drafter público | no disponible | 16 | no disponible | Público | 317,38 tok/s overall; 2,77x |

## Limitaciones y advertencias

- Depende estrictamente del modelo objetivo Qwen3.8-Flash-Next (o su variante Uncensored); no funciona de forma autónoma ni con otros modelos.
- La licencia `qwen-community-1.0` (etiquetada como `other`) impone condiciones comunitarias que deben revisarse antes de uso comercial; no es una licencia permisiva estándar.
- Solo soporta coreano e inglés; el vocabulario reducido de 64k tokens está restringido a esos idiomas.
- La información disponible no incluye detalles de entrenamiento (tokens, dataset, alineamiento), lo que dificulta auditar sesgos y comportamiento fuera de distribución.
- Los benchmarks publicados son del autor y con hardware concreto (V100 NVLink @ 1.053 MHz); no hay validación independiente ni resultados de terceros.
- La fila de resultados del propio drafter aparece truncada en la model card disponible, por lo que no se conocen sus cifras finales de rendimiento.
- El modelo tiene 0 likes y 977 descargas en el Hub: comunidad limitada y poca señal de uso real.
- Riesgo de alucinación reducido por diseño (verificación exacta contra el objetivo), pero el comportamiento final depende íntegramente del modelo objetivo.
- No se indican integraciones con motores estándar (vLLM, TGI, llama.cpp); requiere el ecosistema CUDAXceed.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Repositorio principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador y configuración GPU interactiva: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
