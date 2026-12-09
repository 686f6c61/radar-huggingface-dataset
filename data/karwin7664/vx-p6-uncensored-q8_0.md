# karwin7664/VX-P6-Uncensored-Q8_0

## Resumen

VX-P6-Uncensored-Q8_0 es un repack cuantizado en formato GGUF de 8 bits del modelo Qwen3.8-Flash-Next-Uncensored, una variante sin censura del modelo Qwen3.8-Flash-Next de Qwen. Lo publica el usuario karwin7664 bajo el paraguas de su familia de modelos VoltaXceed, orientada a explotar al máximo GPUs antiguas de NVIDIA (arquitectura Volta, como la Tesla V100) mediante su propio motor de inferencia. El modelo es de tipo MoE y cuenta con 176.943.899.520 parámetros totales (unos 177.000 millones).

El problema que resuelve es doble: por un lado, ofrece una versión sin censura del modelo base para casos de uso que requieren menos restricciones de rechazo; por otro, empaqueta los pesos en cuantización Q8_0 (8,50 bits por peso) fragmentada en ocho shards de menos de 20 GB, lo que facilita la descarga fiable y la precarga en memoria mediante mmap. Incluye además un drafter especulativo de una capa (`mtp.vxd`, 1,89 GB) que acelera la decodificación.

Es relevante ahora porque demuestra que un modelo de casi 177.000 millones de parámetros puede ejecutarse en hardware Volta (V100) con rendimiento medido y verificable, algo poco habitual en el ecosistema. El contexto máximo no está indicado en la información disponible; los benchmarks mencionan prefill a 32K tokens, lo que sugiere una ventana de al menos 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con decodificación especulativa MTP |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (benchmarks de prefill hasta 32K) |
| Tipos de cuantizacion | Q8_0 (8,50 bpw), PLE en IQ4_NL, matrices 2D densas en BF16 |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | GGUF (8 shards, <20 GB cada uno; total 162,49 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), según las etiquetas de la model card (`moe`, `qwen4exp`). El repack conserva la estructura del modelo original pero reorganiza los pesos: convierte las matrices densas 2D de F32 a BF16, separa la tabla PLE (28,80 GB) en un shard independiente residente en RAM y fragmenta el resto en siete shards de menos de 20 GB. Esta reorganización reduce el tamaño total en 25,7 GB respecto a un Q8_0 monolítico de 188,2 GB.

La innovación técnica destacable es la inclusión de un drafter especulativo universal (`mtp.vxd`, 1,89 GB) de una sola capa, con huella verificada (fingerprint 5a393b88a1ee86be, 0 discrepancias), que se puede usar como drop-in para acelerar la decodificación. El modelo está optimizado para el motor VoltaXceed (v0.1.3 o superior), que implementa prefill Q8_0 en Volta T64 y offload AVX2 a 4,06 GB/s por núcleo, aunque mantiene compatibilidad total con llama.cpp estándar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento y generación de código, heredados del modelo base Qwen3.8-Flash-Next.
- Variante sin censura: reduce los rechazos ante peticiones que el modelo base podría declinar.
- Decodificación especulativa mediante el drafter MTP incluido, que acelera la generación.
- Compatibilidad con el motor VoltaXceed y con llama.cpp estándar.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en infraestructura Volta heredada: el modelo está optimizado para Tesla V100, con rendimiento medido de 30,60 tok/s en una V100-16GB y 88,14 tok/s en cuatro V100-16GB, lo que permite reutilizar hardware antiguo para inferencia de un modelo de 177.000 millones de parámetros.
- Generación de texto conversacional multilingüe (inglés, coreano, chino): útil para asistentes o chatbots dirigidos a esos mercados, con la ventana de contexto suficiente para conversaciones multi-turno.
- Investigación sobre modelos sin censura: permite estudiar el comportamiento de un modelo grande con menos restricciones de rechazo en tareas de análisis de texto sensible.
- Servicio de inferencia local con llama.cpp: al ser GGUF estándar, se puede integrar en pipelines existentes basados en llama.cpp sin adaptaciones.
- Aceleración de decodificación con drafter especulativo: el `mtp.vxd` incluido permite experimentar con decodificación especulativa en producción para reducir latencia.
- Evaluación comparativa de cuantizaciones: la familia VoltaXceed ofrece variantes desde 2,96 bpw hasta 8,50 bpw, lo que permite medir el compromiso entre calidad y velocidad en el mismo hardware.
- Prefill de contextos largos: con 742,3 tok/s de prefill a 32K en cuatro V100, es adecuado para tareas de resumen o análisis de documentos extensos.

## Benchmarks y rendimiento

Resultados verificados en Tesla V100 con 12 prompts de 512 tokens, KV en f16 y relax 0.30:

| Hardware y topología | Decodificación (+ mtp.vxd) | Prefill S4 (pf_hi) |
|---|---:|---:|
| 4× V100-16GB (PP-4, multi-root PCIe x8, 877,5 MHz) | 88,14 tok/s | 32K: 742,3 tok/s |
| 4× V100-16GB NVLink (single-PLX Gen3 x16, 1.053 MHz) | 78,69 tok/s | 4K: 206,2 / 16K: 376,8 tok/s |
| 1× V100-32GB (PCIe x16, 877,5 MHz) | 49,93 tok/s | 32K: 494,3 tok/s |
| 1× V100-16GB (PCIe x8, 877,5 MHz) | 30,60 tok/s | 32K: 392,3 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 162,49 GB (133,69 GB en shards de pesos más 28,80 GB de PLE residente en RAM). Con offload a RAM, la VRAM necesaria se reduce a la parte de pesos cargada en GPU.
- GPU recomendadas: Tesla V100 en configuraciones de 16 GB o 32 GB, en una o varias unidades. Los benchmarks cubren desde una V100-16GB hasta cuatro V100-16GB.
- Cabe en GPU de consumo: no disponible; el tamaño del modelo y la orientación a Volta sugieren que no es viable en GPUs de consumo convencionales.
- Opciones de despliegue: VoltaXceed (motor propio, v0.1.3 o superior) y llama.cpp estándar. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: decodificación de 30,60 a 88,14 tok/s según configuración; prefill de 206,2 a 742,3 tok/s según contexto y topología.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-Q8_0 | 176,9 B (MoE) | Q8_0 (8,50 bpw) | no disponible | qwen-community-1.0 | GGUF en HF |
| VX-P6-Uncensored-NL3-CNY256 | no disponible | 3,55 bpw | no disponible | qwen-community-1.0 | GGUF en HF |
| VX-P6-Uncensored-T6-Q6K-Q80 | no disponible | 6,50 bpw aprox. | no disponible | qwen-community-1.0 | GGUF en HF |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | qwen-community-1.0 | HF |

Las variantes de la misma familia VoltaXceed permiten comparar el compromiso entre tamaño y velocidad: la NL3-CNY256 alcanza 297,48 tok/s en 4× V100 frente a los 88,14 tok/s del Q8_0, a costa de una cuantización mucho más agresiva. No se dispone de datos de calidad comparativa entre variantes.

## Limitaciones y advertencias

- Modelo sin censura: puede generar contenido que el modelo base rechazaría; requiere filtrado y moderación adicional en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Idiomas limitados a inglés, coreano y chino; el castellano no está soportado oficialmente.
- Licencia qwen-community-1.0: es necesario revisar sus términos para uso comercial, ya que puede imponer restricciones.
- Tamaño muy elevado (162,49 GB): requiere infraestructura con suficiente VRAM y RAM, y descarga de ocho shards.
- Dependencia del drafter `mtp.vxd` para el rendimiento de decodificación indicado; sin él, la velocidad será menor.
- El motor VoltaXceed está optimizado para hardware Volta; en otras arquitecturas el rendimiento puede diferir.
- No se dispone de información sobre sesgos específicos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Variante compacta 48 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Variante 64 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Variante 80 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Variante 96-128 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-T6-Q6K-Q80
- Drafter coreano: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
