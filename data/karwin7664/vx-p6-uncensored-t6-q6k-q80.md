# karwin7664/VX-P6-Uncensored-T6-Q6K-Q80

## Resumen

VX-P6-Uncensored-T6-Q6K-Q80 es una cuantización GGUF de alta precisión (clase Q6/Q7, 7,21 bits por peso) del modelo Qwen3.8-Flash-Next en su variante sin censura, publicada por el usuario karwin7664 bajo el paraguas de su familia de modelos VoltaXceed. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con aproximadamente 177.000 millones de parámetros totales, derivado de la familia Qwen y distribuido con licencia Qwen Community 1.0. El objetivo del autor es ofrecer una versión "casi sin pérdida" del modelo original que mantenga una fidelidad alta respecto a los pesos en BF16, pero que pueda ejecutarse en hardware de gama alta mediante sharding y offload a RAM.

La propuesta técnica del modelo se centra en la compatibilidad con el motor de inferencia VoltaXceed (desarrollado por el mismo autor) y con llama.cpp estándar, además de incluir un drafter especulativo de una capa (`mtp.vxd`) que acelera la decodificación. Está pensado para despliegues en servidores con múltiples GPU V100 de 16 GB, donde el modelo se reparte entre VRAM y memoria del sistema. El modelo conserva las capacidades conversacionales y de generación de texto del modelo base, pero elimina los filtros de alineación (de ahí la etiqueta "uncensored").

Es relevante ahora porque demuestra una estrategia de cuantización agresiva pero de alta calidad (Q6_K en gate/up y Q8_0 en down) que permite ejecutar un modelo de casi 177.000 millones de parámetros en clústeres de GPU de generaciones anteriores (Volta), un nicho que normalmente queda fuera de las optimizaciones modernas. La inclusión de decodificación especulativa y de un formato de sharding pensado para offload lo convierte en una pieza interesante para investigadores que quieran experimentar con modelos grandes en hardware no puntero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer; etiquetado como `qwen4exp` en el repo |
| Parámetros totales | 176.943.899.520 (~177.000 millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan pruebas de prefill a 4K, 16K y 32K, pero no se declara la ventana máxima) |
| Tipos de cuantización | Q6_K (gate/up), Q8_0 (down), IQ4_NL (PLE en RAM), F32→BF16 en tensores 2D; 7,21 bpw |
| Idiomas soportados | inglés (en), coreano (ko), chino (zh) |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`) |
| Formato de pesos | GGUF (sharded, 7 archivos; incluye `mtp.vxd` de 1,89 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint orcarouter/Qwen3.8-Flash-Next-Uncensored, que a su vez deriva de Qwen/Qwen3.8-Flash-Next. La arquitectura es de tipo MoE (mezcla de expertos) según las etiquetas del repositorio, con 176.943.899.520 parámetros totales confirmados por los safetensors del modelo base. No se dispone de información sobre el número de parámetros activos por token, el número de expertos ni la dimensión de las capas ocultas. El autor etiqueta el modelo como `qwen4exp`, lo que sugiere una variante experimental de la familia Qwen 4.

En cuanto al entrenamiento, no se proporcionan datos sobre el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La variante "Uncensored" implica que se ha eliminado o reducido el alineamiento de seguridad respecto al modelo original, pero no se detalla el proceso. La innovación técnica destacable de esta ficha no está en el entrenamiento sino en la cuantización: el autor aplica tipos GGUF estándar (Q6_K y Q8_0) en lugar de tipos propietarios, y añade un drafter especulativo de una capa (`mtp.vxd`, fingerprint `5a393b88a1ee86be`) que actúa como decodificador especulativo para acelerar la generación. También se menciona soporte de decodificación especulativa multi-token (MTP) y compatibilidad con el motor VoltaXceed, que incluye kernels AVX2 inline para Q6_K con un speedup declarado de 11,96× en offload.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.8-Flash-Next.
- Razonamiento y respuesta a instrucciones en inglés, coreano y chino.
- Capacidades de código y matemáticas presumibles por la familia Qwen, aunque no se detallan en la model card.
- Decodificación especulativa mediante el drafter `mtp.vxd` incluido, que acelera la generación.
- Compatibilidad con tool calling / function calling: no se declara explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no se declara explícitamente.
- Modo "uncensored": ausencia de filtros de alineación, lo que permite generar contenido que el modelo base rechazaría.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE de gran tamaño sin filtros, comparando sus respuestas con las del modelo base alineado para analizar sesgos y mecanismos de rechazo.
- Despliegue en clústeres de GPU Volta: gracias al soporte de VoltaXceed y al sharding pensado para offload a RAM, se puede ejecutar en 4 o 6 tarjetas V100 de 16 GB, un hardware habitual en laboratorios académicos con presupuesto limitado.
- Generación de texto en coreano y chino: el modelo declara soporte para estos idiomas, por lo que puede usarse en tareas de traducción, resumen o generación creativa en esos mercados.
- Experimentación con decodificación especulativa: el drafter `mtp.vxd` incluido permite medir el impacto del speculative decoding en throughput y latencia sobre un modelo de 177.000 millones de parámetros.
- Evaluación de cuantizaciones de alta precisión: sirve como referencia para comparar la pérdida de calidad de Q6_K/Q8_0 frente a BF16 en un MoE grande, útil para investigadores que estudien técnicas de compresión.
- Prototipado de asistentes conversacionales sin restricciones de contenido: en entornos controlados de investigación creativa o generación de ficción, donde se requiere un modelo sin filtros de seguridad.
- Benchmarking de motores de inferencia: al ser compatible con llama.cpp y VoltaXceed, permite comparar el rendimiento de ambos motores en el mismo checkpoint y hardware.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de velocidad de inferencia del autor, no benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Se presentan a continuación:

| Hardware y modo | Decodificación (+ mtp.vxd) | Prefill S4 4K / 16K / 32K |
|---|---:|---:|
| 4× V100-16GB NVLink (64 GB RAM offload, PP-4) | 95,02 tok/s (64,53 s) | no disponible |
| 6× V100-16GB (96 GB, PP-6) | 87,28 tok/s (70,25 s) | 273,6 / 560,0 / 659,9 tok/s (49,7 s) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 114,18 GB en shards de GPU más 28,80 GB de PLE residente en RAM (total 142,98 GB). El modelo completo requiere al menos 128 GB de VRAM según el título de la model card, con 64–96 GB de offload a RAM.
- GPU recomendadas: V100-SXM2-16GB en configuraciones de 4 o 6 tarjetas (probado por el autor). No se mencionan A100, H100 ni RTX 4090; por el tamaño, no cabe en una sola GPU de consumo.
- ¿Cabe en GPU de consumo? No. El modelo completo supera los 114 GB de shards, por lo que no es viable en RTX 4090 (24 GB) ni en tarjetas similares.
- Opciones de despliegue: VoltaXceed (>= v0.1.4) y llama.cpp estándar. Se ofrecen comandos `vx chat` y `vx serve` para el motor VoltaXceed.
- Latencia y throughput: 95,02 tok/s en decodificación con 4× V100 y 87,28 tok/s con 6× V100; prefill de 273,6 tok/s a 4K, 560,0 tok/s a 16K y 659,9 tok/s a 32K en la configuración de 6× V100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-T6-Q6K-Q80 | ~177.000 M | no disponible | Q6_K/Q8_0 (7,21 bpw) | Qwen Community 1.0 | Hugging Face (355 descargas) |
| VX-P6-Uncensored-T5-Q5K-Q51 (misma familia) | ~177.000 M | no disponible | Q5_K (5,72 bpw) | Qwen Community 1.0 | Hugging Face |
| VX-P6-Uncensored-Q8_0 (misma familia) | ~177.000 M | no disponible | Q8_0 (8,50 bpw) | Qwen Community 1.0 | Hugging Face |
| Qwen3.8-Flash-Next (modelo base) | ~177.000 M | no disponible | BF16 | Qwen Community 1.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia y al modelo base, ya que no se dispone de datos de rendimiento de calidad para comparar con alternativas de otros desarrolladores. No se dispone de información sobre modelos comparables de otros fabricantes con arquitectura MoE y tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El modelo está etiquetado como "uncensored", lo que implica que no aplica filtros de seguridad y puede generar contenido dañino, ofensivo o ilegal. No es apto para producción sin moderación externa.
- Riesgo de alucinación: al ser un modelo de lenguaje de gran tamaño, puede inventar información, especialmente en dominios especializados.
- Idiomas limitados: solo se declaran inglés, coreano y chino; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no declarada: aunque se han probado prefills de hasta 32K, no se especifica la ventana máxima soportada, lo que dificulta planificar despliegues con contextos largos.
- Restricciones de licencia: la Qwen Community License 1.0 puede imponer condiciones para uso comercial; es necesario revisar el archivo LICENSE del repositorio.
- Requisitos de hardware muy elevados: no es viable en GPU de consumo ni en servidores con menos de 128 GB de VRAM y 64–96 GB de RAM adicional.
- Dependencia de un motor propietario: aunque es compatible con llama.cpp, el rendimiento óptimo se logra con VoltaXceed, lo que puede limitar la portabilidad.
- Sin datos de benchmarks de calidad: no se puede evaluar la degradación respecto al modelo base en tareas estándar.
- Fecha de creación futura (2026-12-01) en los metadatos, lo que puede indicar un error de registro o una publicación programada; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-T6-Q6K-Q80
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Familia VoltaXceed (otros tamaños): https://huggingface.co/karwin7664/VX-P6-NL3-XXS, https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS, https://huggingface.co/karwin7664/VX-P6-NL3-CNY256, https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256, https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL, https://huggingface.co/karwin7664/VX-P6-Uncensored-NL4, https://huggingface.co/karwin7664/VX-P6-Uncensored-T5-Q5K-Q51, https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Drafter coreano: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
