# karwin7664/VX-P6-Uncensored-T6-Q6K-Q80

## Resumen

VX-P6-Uncensored-T6-Q6K-Q80 es una cuantización GGUF de clase Q6/Q7 (7,21 bits por peso, sin contar el módulo PLE) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, a su vez derivado de Qwen/Qwen3.8-Flash-Next. El autor es karwin7664 y el resultado es un paquete de unos 143 GB repartidos entre 114,18 GB de shards en GPU y 28,80 GB de pesos PLE en formato IQ4_NL residentes en RAM. Se publica el 1 de diciembre de 2026 y se actualizó el 30 de diciembre de 2026, con 1.190 descargas en el Hub.

El modelo resuelve el problema de ejecutar un modelo MoE de gran tamaño (176.943.899.520 parámetros en metadatos del Hub) con cuantización casi sin pérdida usando únicamente tipos GGUF estándar: las proyecciones gate/up en Q6_K y down en Q8_0, con todos los tensores 2D F32 promovidos a BF16. La etiqueta de idiomas declarada es inglés, coreano y chino.

Su relevancia ahora radica en que incluye un borrador especulativo de una capa (`mtp.vxd`, 1,89 GB) y soporte nativo en los motores de la familia CUDAXceed/VoltaXceed, con cifras verificadas de 95,02 tok/s de decodificación en 4× V100-16GB NVLink y un prefill S4 de 659,9 tok/s a 32K con 6× V100-16GB. Es, por tanto, una propuesta orientada a servidores con GPU Volta ampliadas por offload en RAM, no a equipos de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (etiquetas moe, qwen4exp, speculative-decoding, mtp); detalles de capas no disponibles |
| Parámetros totales | 176.943.899.520 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (se reportan rendimientos de prefill a 4K, 16K y 32K) |
| Tipos de cuantización | GGUF Q6_K (gate/up), Q8_0 (down), IQ4_NL (PLE), BF16 (tensores 2D); 7,21 bpw |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (campo license: other) |
| Formato de pesos | GGUF en 7 shards, más borrador `mtp.vxd` de 1,89 GB |

## Arquitectura y entrenamiento

Se trata de un modelo MoE cuantizado a partir de una versión "uncensored" del base Qwen/Qwen3.8-Flash-Next (según la cadena de base_model: Qwen/Qwen3.8-Flash-Next → orcarouter/Qwen3.8-Flash-Next-Uncensored → mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF). El autor indica que la cuantización se ha rehecho desde cero con tipos GGUF estándar y un esquema mixto: gate y up en Q6_K, down en Q8_0, y los tensores 2D F32 convertidos a BF16, lo que da un promedio de 7,21 bpw sin el PLE. No se publica información sobre datos de entrenamiento, número de tokens, composición del dataset ni si se aplicaron RLHF o DPO en el modelo base.

La innovación práctica está en el plano de la inferencia: se incluye un borrador especulativo de una capa (`mtp.vxd`, huella 5a393b88a1ee86be, declarado con 0 discrepancias) que actúa como modelo de decodificación especulativa, y el paquete está optimizado para los motores de la familia CUDAXceed (VoltaXceed ≥ v0.1.4 con offload AVX2 de Q6_K a 11,96×, prefill T64 Q6_K/Q8_0 en Volta y 192 MB de margen de crecimiento multietapa). Compatibilidad anunciada con llama.cpp estándar.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Modo "uncensored": el ajuste del modelo base está orientado a reducir rechazos; no se detalla el proceso.
- Decodificación especulativa integrada mediante el borrador `mtp.vxd` de una capa.
- Multilingüe en inglés, coreano y chino (declarados en la model card).
- Ejecución compatible con offload de pesos a RAM (PLE en IQ4_NL).
- Soporte de API servidor (`vx serve` con endpoint HTTP en el puerto indicado).
- No se mencionan tool calling, function calling, capacidades de visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Servicio conversacional en producción sobre clústeres Volta antiguos: un V100 de 16 GB con offload en RAM y decodificación especulativa permite ofrecer respuestas a 87-95 tok/s sin adquirir GPU Hopper, lo que alarga la vida útil del parque existente.
- Procesamiento de documentos largos con prefill por fases: el motor reporta 273,6 tok/s a 4K, 560,0 tok/s a 16K y 659,9 tok/s a 32K, adecuado para indexado o resumen de lotes de textos largos en inglés, coreano o chino.
- Chat multi-turno con contexto amplio: el coste de prefill crece de forma moderada con la longitud, de modo que sesiones largas de asistencia no penalizan tanto la latencia inicial.
- Generación creativa sin filtros editoriales: el ajuste "uncensored" y la licencia comunitaria permiten usos de escritura que el modelo base rechazaría, siempre que se cumplan los términos de la licencia qwen-community-1.0.
- Evaluación de cuantizaciones casi sin pérdida: el esquema Q6_K/Q8_0 con BF16 en tensores 2D sirve como referencia para medir degradación frente a pesos originales.
- Experimentación con decodificación especulativa MTP: el borrador `mtp.vxd` de una capa permite probar el impacto de la especulación sobre la tasa de tokens por segundo sin entrenar un drafter propio.
- Despliegue heterogéneo con offload: al separar 114,18 GB en GPU y 28,80 GB en RAM, se puede ajustar el número de GPUs (4 o 6 V100) en función del presupuesto y de la latencia objetivo.

## Benchmarks y rendimiento

Cifras verificadas por el autor en V100-SXM2-16GB a 1.053 MHz, conjunto de 12 prompts de 512 tokens, KV en f16, relajación 0,30:

| Hardware y modo | Decodificación (+ mtp.vxd) | Prefill S4 4K / 16K / 32K (pf_hi) |
|---|---:|---:|
| 4× V100-16GB NVLink (64 GB RAM offload, PP-4) | 95,02 tok/s (64,53 s) | — |
| 6× V100-16GB (96 GB, 2 PIX x8 + 4 NV2, offload en RAM, PP-6) | 87,28 tok/s (70,25 s) | 273,6 / 560,0 / 659,9 tok/s (49,7 s) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: las cifras del autor son 114,18 GB en shards de GPU y 28,80 GB de PLE en RAM (142,98 GB totales). Con 4× V100-16GB se emplean 64 GB de offload en RAM; con 6× V100-16GB, 96 GB.
- GPU recomendadas: las pruebas son sobre V100-16GB (SXM2) con NVLink. La documentación de la familia soporta Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200) y Blackwell (B200, RTX 50, DGX Spark), aunque no hay cifras de rendimiento publicadas para esas arquitecturas.
- GPU de consumo: no cabe en una RTX 4090 ni en tarjetas de 24-48 GB sin offload masivo; el propio empaquetado está pensado para 4-6 GPUs de 16 GB más RAM.
- Despliegue: VoltaXceed (≥ v0.1.4) mediante `vx chat` o `vx serve`; otros motores de la familia CUDAXceed según arquitectura; también llama.cpp estándar para el GGUF. Se ofrecen plantillas de despliegue en Vast.ai y RunPod.
- Latencia y throughput: 95,02 tok/s de decodificación (4× V100) y 87,28 tok/s (6× V100); prefill de 273,6, 560,0 y 659,9 tok/s a 4K, 16K y 32K respectivamente. Verificación de integridad con SHA256SUMS.txt incluida en el repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-T6-Q6K-Q80 | 176,94 B (MoE) | no disponible | qwen-community-1.0 | GGUF 7 shards + mtp.vxd | 1.190 descargas, 0 likes |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible en la información | pesos del Hub | base del modelo |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible en la información | no disponible | versión sin censura previa |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | no disponible en la información | GGUF | cuantización previa |

No hay datos comparativos de rendimiento entre estas variantes en la información proporcionada: las cifras de decodificación y prefill corresponden únicamente a este paquete con el motor VoltaXceed y el borrador `mtp.vxd`.

## Limitaciones y advertencias

- Al tratarse de una cuantización Q6_K/Q8_0, existe una degradación no medida frente a los pesos originales; el autor la califica de "casi sin pérdida" pero no aporta métricas de perplejidad ni de benchmarks de calidad.
- El modelo deriva de una variante "uncensored": reduce los mecanismos de rechazo del base, lo que incrementa el riesgo de generar contenido inapropiado o inseguro si se despliega sin filtros propios.
- Riesgo de alucinación no caracterizado: no hay datos de evaluación factual en la información disponible.
- Idiomas limitados a inglés, coreano y chino; el rendimiento en castellano no está evaluado y previsiblemente será inferior.
- Licencia qwen-community-1.0 con campo `license: other`: las condiciones exactas están en el archivo LICENSE del repositorio, y su uso comercial debe revisarse antes de producción.
- Longitud de contexto oficial no declarada: aunque se reportan latencias de prefill hasta 32K, no se confirma el máximo soportado.
- Requisitos de despliegue exigentes: 114 GB en GPU y 28,8 GB en RAM, o bien offload a RAM de 64-96 GB en configuraciones de 4-6 GPUs; no es desplegable en una sola GPU de consumo.
- El ecosistema de ejecución anunciado pertenece en gran medida al mismo autor (CUDAXceed y forks por arquitectura); la compatibilidad con llama.cpp estándar se anuncia, pero las cifras verificadas corresponden solo a VoltaXceed.
- El acceso y los parámetros activos del MoE no se detallan, lo que dificulta estimar costes al escalar el despliegue.
- La model card contiene material promocional y enlaces de afiliado (Vast.ai, RunPod) que no deben interpretarse como aval técnico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-T6-Q6K-Q80
- Repositorio de la familia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinios: https://github.com/sponsors/wjsghk7664
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Plantillas de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cuantización GGUF previa: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
