# karwin7664/VX-P6-Uncensored-T5-Q5K-Q51

## Resumen

VX-P6-Uncensored-T5-Q5K-Q51 es una cuantización GGUF de clase Q5 (5,72 bits por peso) del modelo Qwen3.8-Flash-Next-Uncensored, publicada por el usuario karwin7664 bajo el paraguas del proyecto VoltaXceed. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 176.943.899.520 parámetros totales, derivado de la familia Qwen3.8-Flash-Next, y orientado a generación de texto conversacional sin los filtros de alineación del modelo original. Su relevancia radica en que empaqueta un modelo de gran tamaño en un formato estándar GGUF que cabe en configuraciones de 6 GPUs de 16 GB (96 GB) con una residencia en VRAM del 99,1 %, algo poco habitual en modelos de esta escala.

La ficha técnica del autor está centrada en el rendimiento de inferencia sobre hardware Volta (V100), con métricas verificadas de decodificación y prefill, e incluye un drafter especulativo de una capa (`mtp.vxd`) que acelera la generación. El modelo está pensado para despliegues multi-GPU en entornos con GPUs antiguas pero abundantes, y mantiene compatibilidad con llama.cpp estándar además del motor propietario VoltaXceed.

El modelo cubre tres idiomas (inglés, coreano y chino) y se distribuye con licencia Apache-2.0. No se han publicado datos sobre la composición del dataset de entrenamiento, el proceso de alineación ni resultados de benchmarks de calidad tipo MMLU o HumanEval; la información disponible se limita a métricas de throughput y latencia medidas por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer; etiqueta `qwen4exp` en la model card |
| Parámetros totales | 176.943.899.520 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (se miden prefills de 4K, 16K y 32K, pero no se declara la ventana máxima) |
| Tipos de cuantización | Q5_K (gate/up), Q5_1 (down), IQ4_NL para PLE; 5,72 bpw; 2D F32 convertidos a BF16 |
| Idiomas soportados | inglés (en), coreano (ko), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (6 shards GPU + PLE en RAM), drafter `mtp.vxd` |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, una arquitectura de mezcla de expertos etiquetada como `qwen4exp` en la model card. La cuantización parte de la versión Uncensored en Q8_0 publicada por orcarouter y se recalibra con una imatrix de 300.000 tokens de contenido sin censura. Los tensores gate/up se cuantizan a Q5_K y los down a Q5_1, mientras que los tensores 2D en F32 se promueven a BF16; el componente PLE (probablemente capas de embedding o proyección) se mantiene en IQ4_NL y reside en RAM (28,80 GB), separado de los shards de GPU (90,76 GB). El total empaquetado es de 119,56 GB.

La innovación técnica destacable es la inclusión de un drafter especulativo universal de una capa (`mtp.vxd`, 1,89 GB, huella `5a393b88a1ee86be`) que se acopla al modelo sin producir discrepancias (0 mismatches según el autor). El motor VoltaXceed implementa decodificación especulativa y aceleración de prefill mediante Tensor Cores de Volta, además de una ruta de offload AVX2 para Q5_K que multiplica por 5,48 la velocidad de descarga en configuraciones con menos VRAM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, coreano y chino.
- Razonamiento y respuesta sin los filtros de alineación del modelo original (variante Uncensored).
- Decodificación especulativa integrada mediante el drafter `mtp.vxd`, que acelera la generación sin cambios en el prompt.
- Compatibilidad con llama.cpp estándar y con el motor VoltaXceed (v0.1.3 o superior).
- Soporte de servidor HTTP mediante `vx serve`, con endpoints compatibles según los tags del repositorio.
- Prefill eficiente en contextos largos: 481,4 tok/s a 4K, 986,3 tok/s a 16K y 1.185,5 tok/s a 32K en 6× V100.
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Despliegue conversacional sin censura en infraestructura Volta: el modelo permite servir un chatbot de gran tamaño en 6× V100 de 16 GB con el 99,1 % de los pesos en VRAM, lo que evita el coste de GPUs más modernas y mantiene 151,89 tok/s de decodificación.
- Investigación sobre alineación y seguridad: al ser una variante Uncensored, sirve para estudiar el comportamiento del modelo ante prompts que el original rechazaría, comparando respuestas entre la versión base y la liberada.
- Generación de contenido en coreano e inglés: el modelo declara soporte nativo de ambos idiomas, adecuado para redacción, traducción asistida y resumen en entornos bilingües.
- Procesamiento de documentos largos: con prefills medidos a 32K a 1.185,5 tok/s, es viable analizar contratos, informes o hilos de conversación extensos en una sola pasada.
- Servicio de inferencia autoalojado: el comando `vx serve` expone un endpoint HTTP compatible, lo que permite integrar el modelo en aplicaciones internas sin depender de APIs externas.
- Experimentación con decodificación especulativa: el drafter `mtp.vxd` incluido permite medir el impacto de la generación especulativa sobre el throughput en hardware Volta, útil para trabajos de optimización de inferencia.
- Prototipado en configuraciones de 4× V100: con 64 GB y offload a RAM se obtienen 65,50 tok/s, suficiente para entornos de desarrollo y pruebas antes de escalar a 6 GPUs.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de inferencia medidas por el autor sobre V100-SXM2-16GB a 1.053 MHz, con 12 prompts de 512 tokens, KV en f16 y relax 0,30. No hay resultados de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

| Hardware y modo | Residencia en VRAM | Decodificación (con `mtp.vxd`) | Prefill S4 4K / 16K / 32K |
|---|---:|---:|---:|
| 6× V100-16GB (96 GB, PP-6) | 99,1 % | 151,89 tok/s (2,32×) | 481,4 / 986,3 / 1.185,5 tok/s (27,7 s) |
| 4× V100-16GB NVLink (64 GB, PP-4, offload a RAM) | ~66 % | 65,50 tok/s | 380,0 / 719,9 / 829,6 tok/s (39,5 s) |

## Requisitos de hardware

- VRAM estimada: 90,76 GB en shards de GPU más 28,80 GB de PLE en RAM; total empaquetado de 119,56 GB.
- Configuración recomendada: 6× V100-16GB (96 GB) para residencia casi total en VRAM.
- Configuración mínima viable: 4× V100-16GB NVLink (64 GB) con offload parcial a RAM (~66 % de residencia).
- GPUs recomendadas: V100-SXM2-16GB, que es el hardware sobre el que se publican las mediciones; no se documentan pruebas en A100, H100 ni RTX 4090.
- No cabe en GPUs de consumo individuales; requiere un nodo multi-GPU.
- Opciones de despliegue: VoltaXceed (`vx chat`, `vx serve`) y llama.cpp estándar.
- Throughput: 151,89 tok/s de decodificación en 6× V100 y 65,50 tok/s en 4× V100 con offload.
- Latencia de prefill: 27,7 s para 32K en 6× V100 y 39,5 s para 32K en 4× V100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Residencia |
|---|---|---|---|---|---|
| VX-P6-Uncensored-T5-Q5K-Q51 | 176,9 B (MoE) | no disponible | Q5_K / Q5_1 (5,72 bpw) | Apache-2.0 | 96–128 GB |
| karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL | mismo base | no disponible | IQ4_XS / IQ4_NL (4,36 bpw) | Apache-2.0 | 80 GB |
| karwin7664/VX-P6-Uncensored-NL3-CNY256 | mismo base | no disponible | 3,55 bpw | Apache-2.0 | 64 GB |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | pesos originales | no disponible | no disponible |

Las alternativas directas son otras cuantizaciones del mismo modelo base publicadas por el mismo autor, que sacrifican bits por peso a cambio de menor huella de VRAM: la variante de 80 GB (4,36 bpw) alcanza 183,22 tok/s en 5 GPUs y la de 64 GB (3,55 bpw) llega a 295,50–318,64 tok/s. No se dispone de datos de calidad comparada entre estas variantes.

## Limitaciones y advertencias

- El modelo es una variante Uncensored: no incorpora los filtros de alineación del original y puede generar contenido sensible, ofensivo o inseguro sin restricciones.
- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) ni comparaciones con el modelo base, por lo que el impacto de la cuantización Q5 sobre el rendimiento real es desconocido.
- Las métricas de throughput proceden exclusivamente de V100; no hay datos para A100, H100 ni GPUs de consumo, y el rendimiento en otras arquitecturas puede diferir sustancialmente.
- La ventana de contexto máxima no está declarada; solo se documentan prefills de hasta 32K.
- El soporte lingüístico se limita a inglés, coreano y chino; el rendimiento en castellano no está evaluado.
- El drafter `mtp.vxd` está vinculado a una huella concreta (`5a393b88a1ee86be`); cambios en el modelo o en el motor pueden invalidar la decodificación especulativa.
- El motor VoltaXceed es un proyecto del mismo autor y su madurez en producción no está contrastada fuera de los benchmarks publicados.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el contenido generado ni sobre el cumplimiento normativo en jurisdicciones con restricciones sobre contenido sin censura.
- La fecha de creación del repositorio (2026-11-30) y el reducido número de descargas (290) sugieren un modelo reciente y con poca validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-T5-Q5K-Q51
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante Uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Variante compacta 48 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Variante 64 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Variante 80 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Variante Q6: https://huggingface.co/karwin7664/VX-P6-Uncensored-T6-Q6K-Q80
- Variante Q8_0: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Drafter coreano DFlash2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
