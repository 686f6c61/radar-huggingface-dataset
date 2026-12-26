# karwin7664/vx-p6-ko-dmtp-b16

## Resumen
`vx-p6-ko-dmtp-b16` es un drafter de decodificación especulativa (MTP, multi-token prediction) de tipo DMTP ("Diffusion-MTP"), destilado de forma personalizada y entrenado para el modelo objetivo Qwen3.8-Flash-Next (125.7B MoE). Su función no es generar texto final, sino proponer bloques paralelos de tokens candidatos que el modelo objetivo verifica, acelerando la generación en motores compatibles con el ecosistema Xceed.

Arquitectura de 5 capas con `block_size = 16`, estado condicionado por el primer token propuesto (`T1`), atención con 32 cabezas y 8 cabezas KV, dimensión oculta H = 2560 e intermedio 7680. Toma como entrada los estados ocultos de la capa MTP del modelo objetivo (`target_layer_ids = [5, 15, 25, 35, 45]`) y produce en una sola pasada las propuestas `T2..T15`.

Es relevante para despliegues en producción de Qwen3.8-Flash-Next en entornos bilingües coreano-inglés, donde reduce el coste por token generado, y se distribuye como un único archivo `mtp.vxd` con cuantizaciones compatibles con GGUF FITQ del modelo principal. El entrenamiento se orienta a alta tasa de aceptación de propuestas en coreano e inglés, con 82 descargas y 0 valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DMTP (Diffusion-MTP), transformer de 5 capas, block_size 16, condicionado por `T1` |
| Parametros totales | 616.177.920 (metadatos Hub) |
| Parametros activos | No disponible (no es un drafter MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16 según model card; motor destino soporta GGUF FITQ de 2.2–5.1 bpw para el modelo principal) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | qwen-community-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | `safetensors` (84 tensores BF16) y `mtp.vxd` para motores Xceed |
| Dimension oculta | 2560 |
| Capas | 5 |
| Cabezas de atencion / KV | 32 / 8 |
| Directorio de salida | `intermediate = 7680` |
| Target layer IDs | [5, 15, 25, 35, 45] |
| Modelo base | Qwen/Qwen3.8-Flash-Next (125.7B MoE) y karwin7664/vx-p6-ko-dmtp |
| Tamano del repo | 1.2 GB |

## Arquitectura y entrenamiento
El modelo es un drafter paralelo DMTP: una red de 5 capas que condiciona toda la predicción en el estado del modelo objetivo cuando acepta la primera propuesta (`T1`), y genera en una sola pasada las posiciones `T2..T15`. Integra un módulo `mtp_prefix_conditioner` que fusiona las propuestas `T1` producidas por el archivo `mtp.vxd` del modelo principal con los estados ocultos `h_MTP` extraídos de las capas [5, 15, 25, 35, 45] de Qwen3.8-Flash-Next. La configuración `B = 16` (frente a `B = 8` de la versión previa `vx-p6-ko-dmtp`) aumen­ta la ventana de propuestas y reduce el número de verificaciones por tokens aceptados.

Se distribuye con dos vocabularios auxiliares: `qwen38fn_enko_vocab128k_ids.txt` (128K tokens EN+KO) y `vocab64k_ko_en.txt` (64K KO+EN), de modo que el motor pueda seleccionar automáticamente una cabeza compacta según la configuración del modelo objetivo. Los detalles de composición del dataset de destilación, número de tokens de entrenamiento y si se aplicó RLHF/DPO no están publicados en la model card. El entrenamiento se presenta como "custom-distilled": se destila el comportamiento de generación especulativa de Qwen3.8-Flash-Next hacia una red auxiliar ligera, orientada a un idioma coreano-inglés con alta tasa de aceptación. No se ha publicado información sobre técnicas como decodificación especulativa combinada con atención lineal y sobre el tamaño de la cola MTP.

## Capacidades
- Generación especulativa paralela de bloques de 16 tokens candidatos para verificación por el modelo objetivo.
- Condicionamiento sobre propuestas `T1` y estados ocultos `h_MTP` del modelo objetivo (integración con Capas [5, 15, 25, 35, 45]).
- Soporte bilingüe coreano-inglés con dos vocabularios seleccionables (128K y 64K).
- Compatible con co-localización Zero-Copy en la misma GPU, GPU auxiliar dedicada, NVLink TP/EP y Pure-PCIe Auto-TP (AmpereXceed v0.3.0+).
- Pensado para servir como componente auxiliar de un motor de inferencia, no para generación final de texto.

## Casos de uso
- Servicio de inferencia de baja latencia con Qwen3.8-Flash-Next en cargas coreano-inglés: el drafter propone bloques de 16 tokens que el modelo principal verifica, reduciendo el tiempo por token en motores compatibles (AmpereXceed v0.3.0+).
- Chat multilingüe en producción: al mantener alta tasa de aceptación en coreano e inglés, el precio por petición baja sin cambiar el modelo objetivo ni la calidad final (que depende del verificador).
- Despliegue en GPUs Ampere (A100, CMP 170HX, RTX 30) con Pure-PCIe Auto-TP: el drafter cabe en `mtp.vxd` y permite acelerar en configuraciones sin NVLink.
- Auto-hospedaje con una sola GPU: gracias a la co-localización Zero-Copy, el drafter se mantiene en memoria junto al modelo principal sin duplicar transferencias de KV.
- Integración en pipelines de generación con cuantizaciones GGUF FITQ (2.2–5.1 bpw) del modelo principal: combina un objetivo comprimido con un drafter BF16 de 1.23 GB para un equilibrio de velocidad y calidad.
- Experimentación en decodificación especulativa para investigadores: sirve como base para comparar `B = 8` frente a `B = 16` y medir latencias y tasas de aceptación en un entorno de código abierto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona discusions y benchmarks en el repositorio CUDAXceed ([github.com/wjsghk7664/CUDAXceed/discussions](https://github.com/wjsghk7664/CUDAXceed/discussions)), pero no se ofrecen cifras concretas de tasa de aceptación, speedup ni latencia.

## Requisitos de hardware
- VRAM estimada para inferencia: el drafter ocupa ~1.23 GB en BF16 (84 tensores). Debe sumarse al modelo objetivo Qwen3.8-Flash-Next (125.7B MoE) y a su KV cache; no se dispone de cifras oficiales de memoria total.
- GPU recomendadas: familia Ampere en CUDAXceed/AmpereXceed (A100, CMP 170HX, RTX 30). El ecosistema compatible también incluye Volta (V100, Titan V), Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark) mediante los forks correspondientes.
- Cabe en GPU de consumo: el drafter sí, en cualquier GPU con ~1.5 GB libres (RTX 3060 en adelante). El modelo completo (125.7B MoE en GGUF FITQ) depende de la cuantización y del número de GPUs.
- Opciones de despliegue: motores Xceed (CUDAXceed, AmpereXceed, VoltaXceed, TuringXceed, AdaXceed, BlackwellXceed), con `mp.vxd` y `vx serve`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles (no se publican cifras de speedup). El diseño apunta a `B = 16` para reducir verificaciones respecto a `B = 8`.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `vx-p6-ko-dmtp-b16` | Drafter especulativo para Qwen3.8-Flash-Next | 616,2 M (5 capas, B=16) | No disponible | qwen-community-1.0 | Hugging Face | Versión B=8 anterior: `vx-p6-ko-dmtp` |
| `vx-p6-ko-dmtp` | Drafter especulativo para Qwen3.8-Flash-Next | No disponible (B=8) | No disponible | qwen-community-1.0 | Hugging Face | Misma familia; ventana de propuestas menor |
| MTP nativo (`mtp.vxd` de Qwen3.8-Flash-Next) | Cabeza MTP incluida en el modelo | No disponible | No disponible | Qwen (misma licencia) | Incluido en el flujo del modelo | Se usa junto al drafter, no como alternativa |
| Otros drafters especulativos de código abierto (p. ej. EAGLE, Medusa) | Decodificación especulativa | No disponible | No disponible | Varias | Varias | No se dispone de comparativas oficiales en la información proporcionada |

## Limitaciones y advertencias
- El drafter está entrenado específicamente para Qwen3.8-Flash-Next; usarlo con otros modelos invalida su funcionalidad.
- No genera texto final; la calidad de la salida depende del modelo objetivo. Un drafter con baja tasa de aceptación puede degradar el throughput en lugar de mejorarlo.
- Solo se documenta soporte para coreano e inglés; no hay datos de rendimiento en otros idiomas.
- No se han publicado benchmarks de tasa de aceptación, speedup ni latencia, por lo que las mejoras de rendimiento no pueden validarse a priori.
- La licencia `qwen-community-1.0` (etiquetada como "other") imprime restricciones específicas de uso; debe revisarse el archivo `LICENSE` antes de uso comercial.
- El modelo está vinculado a la infraestructura CUDAXceed y sus forks; no se documenta compatibilidad con otros motores de inferencia comunes.
- La model card está redactada parcialmente en coreano e inglés; no hay información sobre datasets de destilación ni sesgos conocidos.
- Riesgo de deriva con cuantizaciones extremas del modelo objetivo (2.2 bpw) que pueden reducir la tasa de aceptación del drafter.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/vx-p6-ko-dmtp-b16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Versión previa del drafter: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador y guía de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
