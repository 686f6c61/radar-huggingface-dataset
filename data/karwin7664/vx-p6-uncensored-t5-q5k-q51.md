# karwin7664/VX-P6-Uncensored-T5-Q5K-Q51

## Resumen

VX-P6-Uncensored-T5-Q5K-Q51 es una cuantización GGUF de clase Q5 (5,72 bits por peso) del modelo Qwen3.8-Flash-Next-Uncensored, un transformer de tipo mixture-of-experts (MoE) con 176.943.899.520 parámetros totales derivado de Qwen3.8-Flash-Next. La publica el usuario karwin7664 bajo la familia VoltaXceed, orientada a servir modelos grandes en hardware Volta (V100) mediante sharding y decodificación especulativa. El paquete incluye un borrador especulativo de una capa (`mtp.vxd`, 1,89 GB) y está calibrado con una imatrix de 300.000 tokens sobre la variante sin censura.

El interés práctico del artefacto es de ingeniería de despliegue: demuestra cómo repartir un modelo de casi 177.000 millones de parámetros en 6 GPU V100 de 16 GB (96 GB totales) con un 99,1 % de residencia en VRAM, alcanzando 151,89 tok/s de decodificación frente a los 65,50 tok/s de una configuración de 4 GPU con offload a RAM. La cuantización usa tipos GGUF estándar (Q5_K en gate/up, Q5_1 en down, F32 bidimensionales promovidos a BF16) y una porción PLE de 28,80 GB residente en RAM en IQ4_NL.

Es relevante ahora porque combina tres piezas poco habituales: compatibilidad con llama.cpp estándar, un motor propio (VoltaXceed) optimizado para Tensor Cores de Volta, y decodificación especulativa con un drafter universal. El modelo está etiquetado como "uncensored", lo que implica que se ha reducido o eliminado el alineamiento de seguridad del modelo base, con las implicaciones que eso conlleva para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), derivado de Qwen3.8-Flash-Next |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (se documentan pruebas de prefill a 4K, 16K y 32K) |
| Tipos de cuantizacion | Q5_K (gate/up), Q5_1 (down), IQ4_NL (PLE), F32 2D promovido a BF16; 5,72 bpw |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (etiquetada como "other" en los metadatos) |
| Formato de pesos | GGUF (6 shards GPU de 90,76 GB + 28,80 GB PLE en RAM; 119,56 GB totales) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de Qwen (Qwen3.8-Flash-Next), del que no se detallan en la información disponible el número de expertos, la proporción de parámetros activos ni la composición del dataset de preentrenamiento. La variante "Uncensored" procede de orcarouter/Qwen3.8-Flash-Next-Uncensored, un ajuste que elimina o atenúa las capas de rechazo del modelo original; no se especifica si ese ajuste se hizo por fine-tuning supervisado, DPO u otra técnica.

La contribución técnica de esta ficha es la cuantización: se parte de la variante Q8_0 sin censura y se recuantiza desde cero con tipos GGUF estándar, usando una imatrix de calibración de 300.000 tokens. Los tensores bidimensionales en F32 se promueven a BF16 para preservar precisión. Se incluye un drafter especulativo de una sola capa (`mtp.vxd`, huella 5a393b88a1ee86be) que actúa como decodificador especulativo universal con cero discrepancias reportadas. El motor VoltaXceed (MIT) añade kernels AVX2 inline para Q5_K con aceleración de offload de 5,48× y prefill sobre Tensor Cores de Volta.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.8-Flash-Next.
- Capacidades multilingües limitadas a inglés, coreano y chino según la model card.
- Decodificación especulativa integrada mediante el drafter `mtp.vxd`, que acelera la generación sin cambiar la distribución objetivo.
- Compatibilidad con llama.cpp estándar y con el motor VoltaXceed (chat y serve con API HTTP en el puerto 8080).
- Variante sin censura: menor probabilidad de rechazo ante peticiones que el modelo base alineado rechazaría.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Despliegue de un MoE de gran tamaño en clústeres legacy de V100: la configuración de 6× V100-16GB con 99,1 % de residencia permite servir el modelo sin recurrir a A100/H100, aprovechando el soporte de Tensor Cores Volta del motor VoltaXceed.
- Generación de texto a alta velocidad en inglés, coreano y chino: con 151,89 tok/s de decodificación y prefill de 1.185,5 tok/s a 32K, es adecuado para asistentes conversacionales con prompts largos en esos tres idiomas.
- Investigación sobre decodificación especulativa: el drafter `mtp.vxd` de una capa y 1,89 GB sirve como banco de pruebas para medir el impacto de la especulación en un MoE de 177.000 millones de parámetros.
- Benchmarking de cuantización Q5: al usar tipos GGUF estándar (Q5_K, Q5_1) con imatrix de 300K tokens, permite comparar la pérdida de calidad frente a Q8_0 y Q6_K en la misma familia de shards.
- Escenarios que requieren baja tasa de rechazo: la variante sin censura encaja en investigación creativa, generación de ficción o análisis de contenido sensible donde el modelo alineado bloquearía respuestas, siempre con revisión humana.
- Evaluación de motores de inferencia: la portabilidad entre llama.cpp y VoltaXceed permite comparar throughput y latencia del mismo artefacto en dos stacks distintos sin recuantizar.

## Benchmarks y rendimiento

Datos de la model card medidos en V100-SXM2-16GB a 1.053 MHz, conjunto de 12 prompts de 512 tokens, KV en f16, relax 0,30.

| Hardware y modo | Residencia en VRAM | Decodificación (+ mtp.vxd) | Prefill S4 4K / 16K / 32K |
|---|---:|---:|---:|
| 6× V100-16GB (96 GB, PP-6) | 99,1 % | 151,89 tok/s (2,32×) | 481,4 / 986,3 / 1.185,5 tok/s (27,7 s) |
| 4× V100-16GB NVLink (64 GB, PP-4, offload a RAM) | ~66 % | 65,50 tok/s | 380,0 / 719,9 / 829,6 tok/s (39,5 s) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 90,76 GB en shards GPU más 28,80 GB de PLE residente en RAM (119,56 GB totales).
- Configuración mínima verificada: 6× V100-16GB (96 GB) con 99,1 % de residencia; alternativa de 4× V100-16GB (64 GB) con offload parcial a RAM (~66 % de residencia).
- También se indica compatibilidad con 4× 32 GB (128 GB).
- No cabe en GPU de consumo individuales (RTX 4090 de 24 GB, etc.); requiere multi-GPU de clase数据中心 o clúster de V100.
- Opciones de despliegue: VoltaXceed >= v0.1.3 (`vx chat`, `vx serve` con API HTTP) y llama.cpp estándar.
- Throughput: 151,89 tok/s de decodificación en 6× V100; 65,50 tok/s en 4× V100 con offload. Prefill de hasta 1.185,5 tok/s a 32K en la configuración de 6 GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VX-P6-Uncensored-T5-Q5K-Q51 | 176,9 B (MoE) | no disponible | qwen-community-1.0 | GGUF Q5 | 151,89 tok/s en 6× V100 |
| VX-P6-Uncensored-T6-Q6K-Q80 (misma familia) | 176,9 B (MoE) | no disponible | qwen-community-1.0 | GGUF Q6 | 114,2 GB, 95,02 tok/s en 4× / 87,28 en 6× |
| VX-P6-Uncensored-NL4 (misma familia) | 176,9 B (MoE) | no disponible | qwen-community-1.0 | GGUF NL4_16 | 173,58 tok/s en 5× PP-5 |
| VX-P6-Uncensored-Q8_0 (misma familia) | 176,9 B (MoE) | no disponible | qwen-community-1.0 | GGUF Q8_0 | 133,7 GB, 88,14 / 78,69 tok/s en 4× |

No se dispone de datos de modelos de otros autores para una comparación cruzada en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: se ha reducido el alineamiento de seguridad, por lo que puede producir contenido que el modelo base rechazaría; requiere filtros y revisión humana en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad en la información disponible.
- Cobertura lingüística limitada a inglés, coreano y chino; el rendimiento en castellano no está verificado.
- La licencia qwen-community-1.0 impone condiciones específicas para uso comercial que deben revisarse en el archivo LICENSE antes de desplegar.
- El artefacto está pensado para hardware Volta (V100); el rendimiento en otras arquitecturas de GPU no está documentado y puede degradarse.
- La configuración de 6 GPU requiere interconexión multi-GPU (2 PIX x8 + 4 NV2 en las pruebas); no se garantiza el mismo throughput con otras topologías.
- Las cifras de rendimiento provienen del autor y se midieron con un conjunto de 12 prompts; no son comparables directamente con benchmarks estándar.
- No se documentan parámetros activos del MoE ni longitud de contexto máxima, lo que dificulta planificar el dimensionamiento de KV cache.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-T5-Q5K-Q51
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Familia VoltaXceed (otros shards): https://huggingface.co/karwin7664/VX-P6-NL3-XXS, https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS, https://huggingface.co/karwin7664/VX-P6-NL3-CNY256, https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256, https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL, https://huggingface.co/karwin7664/VX-P6-Uncensored-NL4, https://huggingface.co/karwin7664/VX-P6-Uncensored-T6-Q6K-Q80, https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Drafter coreano DFlash2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
