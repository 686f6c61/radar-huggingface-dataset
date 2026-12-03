# karwin7664/VX-P6-Uncensored-T6-Q6K-Q80

## Resumen

VX-P6-Uncensored-T6-Q6K-Q80 es una cuantización GGUF de alta precisión (clase Q6/Q7, 7,21 bits por peso) del modelo Qwen3.8-Flash-Next-Uncensored, una variante sin censura del Qwen3.8-Flash-Next de Alibaba. El trabajo lo publica el usuario karwin7664 bajo el paraguas de su proyecto VoltaXceed, un motor de inferencia orientado específicamente a GPUs Volta (V100), y está pensado para ejecutarse en configuraciones multi-GPU con offload parcial a RAM.

El modelo base es una arquitectura Mixture of Experts (MoE) de aproximadamente 176.900 millones de parámetros totales, con capacidades conversacionales y de generación de texto en inglés, coreano y chino. La cuantización emplea exclusivamente tipos estándar de GGUF (Q6_K para las proyecciones gate/up y Q8_0 para down), lo que garantiza compatibilidad tanto con VoltaXceed como con llama.cpp estándar, e incluye un drafter especulativo de una capa (mtp.vxd) para acelerar la decodificación.

Su relevancia actual radica en que permite desplegar un modelo MoE de gran tamaño en hardware Volta de segunda mano (V100 de 16 GB) mediante sharding y offload, con velocidades de decodificación medidas de 87-95 tokens por segundo en configuraciones de 4 a 6 GPUs. Es una opción orientada a entornos de investigación y despliegue autoalojado donde el control sobre el contenido generado (sin censura) y el aprovechamiento de hardware antiguo son prioritarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; base Qwen3.8-Flash-Next |
| Parametros totales | 176.943.899.520 (~176,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (benchmarks de prefill hasta 32K) |
| Tipos de cuantizacion | Q6_K (gate/up), Q8_0 (down), F32 2D convertido a BF16; PLE en IQ4_NL; 7,21 bpw |
| Idiomas soportados | en, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (7 shards, 114,18 GB GPU + 28,80 GB PLE en RAM = 142,98 GB total) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con arquitectura Mixture of Experts, según indican las etiquetas de la model card (moe, qwen4exp). La variante Uncensored procede de orcarouter/Qwen3.8-Flash-Next-Uncensored, que a su vez deriva del modelo original de Qwen. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la model card proporcionada.

La innovación técnica destacable de esta publicación es el proceso de cuantización: se parte de una versión Q8_0 y se recuantiza íntegramente a tipos estándar GGUF, con las proyecciones bidimensionales F32 promovidas a BF16. Además, se incluye un drafter especulativo universal de una capa (mtp.vxd, 1,89 GB, fingerprint 5a393b88a1ee86be) que actúa como decodificador especulativo drop-in, y el modelo está optimizado para el motor VoltaXceed con kernels AVX2 inline para Q6_K (11,96× de aceleración en offload) y prefill Volta T64 para Q6_K/Q8_0.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, coreano y chino.
- Razonamiento y respuesta a instrucciones (modelo conversacional, pipeline text-generation).
- Variante sin censura: el modelo base ha sido modificado para eliminar restricciones de contenido, orientado a investigación y generación sin filtros.
- Decodificación especulativa mediante el drafter mtp.vxd incluido, que acelera la generación.
- Compatibilidad con tool calling y function calling: no disponible en la información proporcionada (las etiquetas no lo mencionan explícitamente).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo de texto).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y censura: el modelo permite estudiar el comportamiento de un LLM sin filtros de contenido, comparando sus respuestas con la versión censurada del mismo modelo base en experimentos controlados.
- Despliegue autoalojado en clústeres Volta: aprovecha V100 de 16 GB en configuraciones de 4 a 6 GPUs con offload a RAM, ideal para laboratorios con hardware de segunda mano que necesitan un MoE grande a bajo coste.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o material editorial donde los filtros de seguridad del modelo base limitarían la producción, en un entorno controlado por el operador.
- Atención al cliente multilingüe en coreano, inglés y chino: el modelo soporta conversaciones multi-turno en los tres idiomas, adecuado para mercados de Asia Oriental.
- Servicio de inferencia de alto throughput: con prefill medido de 273-660 tok/s en 4K-32K, es viable para procesar documentos largos o prompts extensos en pipelines por lotes.
- Prototipado de motores de inferencia: sirve como banco de pruebas para VoltaXceed y llama.cpp, validando kernels Q6_K/Q8_0 y decodificación especulativa en hardware Volta.
- Evaluación comparativa de cuantizaciones: al existir versiones desde 2,96 bpw hasta 8,50 bpw en la misma familia, permite medir el impacto de la precisión de cuantización en calidad y velocidad.

## Benchmarks y rendimiento

Resultados medidos por el autor en V100-SXM2-16GB a 1.053 MHz, con 12 prompts de 512 tokens, KV en f16 y relax 0.30:

| Hardware y modo | Decodificación (+ mtp.vxd) | Prefill S4 4K / 16K / 32K |
|---|---:|---:|
| 4× V100-16GB NVLink (64 GB offload RAM, PP-4) | 95,02 tok/s (64,53 s) | no disponible |
| 6× V100-16GB (96 GB offload RAM, PP-6) | 87,28 tok/s (70,25 s) | 273,6 / 560,0 / 659,9 tok/s (49,7 s) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 114,18 GB en shards GPU más 28,80 GB de PLE residente en RAM (142,98 GB totales). Configuración mínima práctica de 64 GB de VRAM con offload a RAM, o 96-128 GB de VRAM para carga completa.
- GPUs recomendadas: NVIDIA V100 de 16 GB o 32 GB en configuraciones multi-GPU (4× a 6×); el motor VoltaXceed está optimizado para Volta. Para GPUs más modernas (A100, H100) se puede usar llama.cpp estándar, aunque no hay mediciones publicadas.
- ¿Cabe en GPU consumer? No en una sola unidad; requiere múltiples GPUs o offload masivo a RAM. No es viable en RTX 4090 (24 GB) sin offload extremo y latencias muy altas.
- Opciones de despliegue: VoltaXceed (>= v0.1.4, recomendado, con `--stages auto`), llama.cpp estándar (compatible al 100% por usar tipos GGUF estándar).
- Latencia y throughput: 95,02 tok/s en 4× V100 y 87,28 tok/s en 6× V100 para decodificación; prefill de 273,6 tok/s (4K), 560,0 tok/s (16K) y 659,9 tok/s (32K) en 6× V100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VX-P6-Uncensored-T6-Q6K-Q80 | ~176,9 B (MoE) | no disponible | Apache-2.0 | GGUF Q6_K/Q8_0 | 7,21 bpw, 95 tok/s en 4× V100 |
| VX-P6-Uncensored-T5-Q5K-Q51 (misma familia) | ~176,9 B (MoE) | no disponible | Apache-2.0 | GGUF Q5_K | 5,72 bpw, 90,8 GB, 151,89 tok/s en 6× |
| VX-P6-Uncensored-Q8_0 (misma familia) | ~176,9 B (MoE) | no disponible | Apache-2.0 | GGUF Q8_0 | 8,50 bpw, 133,7 GB, 88,14/78,69 tok/s en 4× |
| VX-P6-Uncensored-NL3-CNY256 (misma familia) | ~176,9 B (MoE) | no disponible | Apache-2.0 | GGUF (NL3) | 3,55 bpw, 64 GB VRAM, 297,48/315,47 tok/s |

No se dispone de datos de benchmarks de calidad que permitan comparar con modelos de otros desarrolladores de la misma categoría.

## Limitaciones y advertencias

- Modelo sin censura: la eliminación de filtros de seguridad implica riesgo de generar contenido dañino, ofensivo o ilegal; requiere supervisión y políticas de uso en producción.
- Riesgo de alucinación: inherente a los LLM; no se han publicado evaluaciones de fiabilidad factual para esta variante.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen, puede heredar sesgos del corpus original.
- Idiomas limitados a inglés, coreano y chino; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Longitud de contexto oficial no documentada; los benchmarks de prefill llegan a 32K, pero no se confirma el máximo soportado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la naturaleza uncensored puede incumplir políticas de plataformas o normativas locales; el operador asume la responsabilidad legal.
- Requisitos de hardware elevados: 143 GB totales entre VRAM y RAM; no apto para entornos con menos de 64 GB de VRAM más offload.
- Compatibilidad: aunque usa tipos GGUF estándar, el rendimiento óptimo depende de VoltaXceed >= v0.1.4; en llama.cpp estándar el rendimiento puede diferir.
- El drafter mtp.vxd está vinculado a un fingerprint concreto; su uso con otros pesos puede no funcionar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-T6-Q6K-Q80
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Versión compacta 48 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Versión flagship 64 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Versión Q4 80 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Versión Q5 96 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-T5-Q5K-Q51
- Versión Q8 completa: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Drafter coreano: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
