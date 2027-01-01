# karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ

## Resumen

BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ es una cuantización GGUF del modelo denso Muse-Glimmer-1.5-30B en su variante sin censura (abliterada), publicada por el usuario karwin7664 y construida sobre los repositorios OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4 y meta-models/Muse-Glimmer-1.5-30B-NVFP4. El objetivo es permitir la ejecución completa en VRAM de un modelo de 30B en una GPU consumer Blackwell de 12 GB (RTX 5070) bajo Windows con WDDM, sin desbordamiento a CPU ni PCIe.

La ficha se distribuye como un pack con dos variantes de 12 GB: `win12g`, orientada a decodificación autorregresiva pura (10,44 GiB en disco y 9,73 GiB en VRAM), y `win12g_dflash`, que añade un drafter de decodificación especulativa (`dflash2_vtq_t3`, 1,24 GiB) para un total de 10,57 GiB de VRAM con contexto de 4K. Utiliza el formato de cuantización NVFP4 y VTQ (cuantización vectorial/lattice sin calibración, GGUF v3) y está pensada para el motor de inferencia BlackwellXceed-Dense (CUDAXceed), con forks compatibles para Ada Lovelace y Hopper.

Su relevancia es doble: por un lado demuestra técnicas de cuantización mixta de bajo bit que caben en GPUs de gama media; por otro, parte de una ablación que reduce la tasa de rechazos de 99/100 a 5/100 manteniendo el MMLU en 87,7% según los datos declarados por el autor. Los idiomas declarados son inglés, coreano y multilingüe, con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (sin MoE), 52 capas con atención y FFN separados; decodificación especulativa opcional con drafter `dflash2_vtq_t3` |
| Parámetros totales | 30B nominales en el modelo base; 2.772.159.744 parámetros registrados en metadatos del Hub para este repo |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el autor menciona explícitamente 4K como escenario de prueba para la variante especulativa) |
| Tipos de cuantización | NVFP4, VTQ_T3 (atención y FFN), VTQ_T3P5 (cabeza de salida), embebidos en NVFP4; empaquetado GGUF v3 |
| Idiomas soportados | Inglés (en), coreano (ko), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenedor GGUF v3 con pesos vectoriales/lattice VTQ y NVFP4); repo de 22,8 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 30B del linaje Muse-Glimmer 1.5, con 52 capas. El autor no documenta detalles del dataset de preentrenamiento ni del proceso de ajuste (RLHF/DPO), pero sí detalla el linaje de la ablación: OpenUncensored aplicó una ablación de dirección de rechazo sobre la versión QAT NVFP4 oficial, obteniendo una reducción de rechazos de 99/100 a 5/100 en los niveles `low` y `xhigh` con MMLU estable en 87,7% y una divergencia KL de 0,017 en peticiones inofensivas.

Sobre esa base, este repo aplica una cuantización mixta: capas de atención y FFN en VTQ_T3, cabeza de salida en VTQ_T3P5 y embebidos en NVFP4 (alojados en RAM del host). El autor reporta una verificación directa del GGUF tras la conversión: SQNR medio de 16,18 dB y residuo en la dirección de rechazo de 14,66% en `o_proj` y 14,13%-14,86% en `down_proj`, nivel compatible con el suelo de ruido isotrópico de Hadamard. La cuantización VTQ es sin calibración ("calibration-free", GGUF v3). La variante especulativa añade un modelo drafter de 1,24 GiB que no forma parte de la arquitectura del modelo principal.

## Capacidades

- Generación de texto en inglés, coreano y otros idiomas (multilingüe declarado).
- Modelo base generalista de texto, sin capacidades de visión o audio documentadas.
- Comportamiento sin censura (abliterado): reduce rechazos según las métricas declaradas por el autor.
- Compatible con tool calling / function calling a nivel de infraestructura de inferencia (CUDAXceed), aunque el repo no documenta un formato específico de herramientas.
- Soporte de decodificación especulativa mediante el drafter incluido en `win12g_dflash`.
- Ejecución bajo Windows con WDDM sin desbordamiento a CPU, según las cifras del autor.
- No se documentan capacidades de agente, cadena de razonamiento extendida ni etiquetas think.

## Casos de uso

- Ejecución local en RTX 5070 12 GB bajo Windows: el objetivo declarado del repo es correr el modelo 30B íntegramente en VRAM sin spillover a CPU ni PCIe, algo útil para prototipado y privacidad de datos en escritorio.
- Generación y asistencia de código en local: con MMLU 87,7% declarado y soporte de inglés/coreano, se puede integrar en editores y pipelines locales sin conectar datos a la nube.
- Investigación sobre cuantización de bajo bit: el pack sirve como referencia reproducible para comparar VTQ/NVFP4 frente a GGUF convencionales y medir SQNR y deriva de comportamiento.
- Evaluación de modelos abliterados: útil para estudiar el efecto de la ablación de dirección de rechazo en calidad (MMLU estable, KL 0,017) y sesgos.
- Despliegue especulativo de baja latencia: la variante `win12g_dflash` permite probar decodificación especulativa en un presupuesto de VRAM de ~10,6 GiB con 4K de contexto.
- Portabilidad entre arquitecturas NVIDIA: los foros AdaXceed y HopperXceed documentados permiten ejecutar el mismo checkpoint en RTX 40, L40S, H100 o H200 con puentes NVFP4->FP8 o W4A8-FP8.
- Inferencia multiidioma (inglés/coreano) para atención o documentación local, si se asume el riesgo de alucinación y sesgo de un modelo abliterado.

## Benchmarks y rendimiento

El autor declara únicamente los siguientes datos derivados del linaje de ablación y de la verificación del GGUF:

| Métrica | Valor declarado | Contexto |
|---|---|---|
| Tasa de rechazo | 99/100 a 5/100 | Niveles `low` y `xhigh`, ablación del modelo base |
| MMLU | 87,7% a 87,7% | Sin pérdida tras ablación |
| KL en peticiones inofensivas | 0,017 | Divergencia respecto al modelo original |
| SQNR medio (GGUF) | 16,18 dB | Cuantización VTQ_T3 + VTQ_T3P5 |
| Residuo dirección de rechazo | 14,66% (`o_proj`), 14,13%-14,86% (`down_proj`) | Verificación post-conversión |

No se han publicado resultados de benchmarks de generación (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: `win12g` usa 9,73 GiB de VRAM (10,44 GiB en disco); `win12g_dflash` usa 10,57 GiB en total con drafter de 1,24 GiB a contexto 4K. Los embebidos NVFP4 se alojan en RAM del host.
- GPU objetivo: Blackwell `sm_120a`, específicamente RTX 5070 12 GB bajo Windows WDDM.
- GPUs compatibles (según repositorios del ecosistema): Ada Lovelace (`sm_89`, RTX 40, L40S, RTX 6000 Ada) con puente NVFP4->FP8; Hopper (`sm_90a`, H100 SXM5/PCIe/NVL, H200, GH200) con W4A8-FP8 WGMMA; Blackwell completa (`sm_100a/103a/120a/121a`, B200, B300 Ultra, RTX PRO 6000, DGX Spark).
- ¿Cabe en GPU consumer? Sí, es el diseño declarado: RTX 5070 12 GB con 0% de spill a CPU/PCIe.
- Opciones de despliegue: CUDAXceed (hub unificado), BlackwellXceed-Dense (principal), forks compatibles AdaXceed, HopperXceed, BlackwellXceed y variantes Dense; también se ofrecen plantillas 1-click en Vast.ai y RunPod.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Formato |
|---|---|---|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ (este) | 30B denso | No disponible (testeado a 4K) | 87,7% (declarado) | Apache 2.0 | GGUF VTQ/NVFP4 |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B denso | No disponible | 87,7% (declarado) | Apache 2.0 | Pesos base QAT NVFP4 |
| melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | 30B denso | No disponible | No disponible | Apache 2.0 | NVFP4 |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B denso | No disponible | No disponible | Apache 2.0 | NVFP4 |

## Limitaciones y advertencias

- Modelo abliterado: reduce mecanismos de seguridad por diseño, lo que supone un riesgo real de generar contenido inapropiado y limita su uso en entornos de producción expuestos a usuarios finales.
- El autor no documenta sesgos específicos; al eliminar la dirección de rechazo es esperable una mayor propensión a respuestas sesgadas o dañinas.
- Riesgo de alucinación no evaluado; MMLU 87,7% no garantiza fiabilidad factual en tareas abiertas.
- Contexto de longitud máxima no documentado (solo se cita un escenario de 4K para la variante especulativa).
- Idiosincrasia de ejecución: pensado para el ecosistema CUDAXceed/BlackwellXceed-Dense; fuera de esos motores no hay garantías de funcionamiento.
- Los embebidos en NVFP4 se alojan en RAM del host: requiere RAM del sistema suficiente, no solo VRAM.
- Licencia Apache 2.0: permisiva para uso comercial, pero el autor no aporta declaración de responsabilidad sobre contenido generado.
- Los números de SQNR y residuo de ablación provienen del autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Variante NVFP4 sin censura: https://huggingface.co/melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Modelo NVFP4 de Meta (base): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Motor principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Fork compatible AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork compatible HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork compatible BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Fork compatible AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork compatible HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Herramienta de cuantización VTQ: https://github.com/wjsghk7664/VTQ
- Simulador / setup interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Plantilla 1-click Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FBX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ
- Plantilla RunPod: https://runpod.io?ref=f5b5tjov
- Template y hardware gate: https://github.com/wjsghk7664/cudaxceed-cloud
- Cuenta X del autor del ecosistema: https://x.com/CudaXceed
