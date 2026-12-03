# karwin7664/VX-P6-Uncensored-Q8_0

## Resumen

VX-P6-Uncensored-Q8_0 es una recuantización GGUF de 8 bits de un modelo de lenguaje de gran tamano derivado de la familia Qwen3.8-Flash-Next. El autor, karwin7664, parte de la variante sin censura publicada por orcarouter y genera un repack optimizado en ocho shards, pensado para ejecutarse en GPUs antiguas de clase Volta (Tesla V100) mediante su propio motor de inferencia, VoltaXceed, aunque mantiene compatibilidad con llama.cpp estándar.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 177 000 millones de parámetros totales, según los pesos en safetensors. El repositorio ocupa 164,4 GB y se distribuye en formato GGUF cuantizado a 8,50 bits por peso, con una tabla PLE (parameter-level embedding) separada en cuantización IQ4_NL de 28,80 GB que reside en RAM. Incorpora además un drafter especulativo de una capa (mtp.vxd) de 1,89 GB para acelerar la decodificación.

Su relevancia actual es doble: por un lado, demuestra que es posible servir un modelo MoE de gran tamano en hardware Volta sin soporte nativo de BF16 mediante kernels específicos; por otro, ofrece una variante "uncensored" orientada a usos donde los filtros del modelo base resultan restrictivos. La licencia Apache-2.0 facilita su uso comercial, si bien el modelo solo declara soporte para inglés, coreano y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, derivada de Qwen3.8-Flash-Next |
| Parametros totales | 176 943 899 520 (~177 000 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se documentan pruebas de prefill a 4K, 16K y 32K) |
| Tipos de cuantizacion | Q8_0 (8,50 bpw) para matrices densas; IQ4_NL para la tabla PLE; BF16 para matrices 2D residuales |
| Idiomas soportados | Ingles, coreano, chino |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (8 shards, cada uno < 20 GB) + mtp.vxd (drafter especulativo) |

## Arquitectura y entrenamiento

La informacion disponible no detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es la arquitectura MoE del modelo Qwen3.8-Flash-Next subyacente y las modificaciones introducidas en esta recuantizacion: conversion de todas las matrices densas 2D remanentes de F32 a BF16, separacion de la tabla PLE de 28,80 GB en un shard independiente y division del resto en siete shards de menos de 20 GB para permitir descargas fiables y prefetch mmap en paralelo.

La innovacion tecnica mas destacable es la inclusion del drafter especulativo universal mtp.vxd (1,89 GB, huella 5a393b88a1ee86be, cero discrepancias), que actua como modelo auxiliar de una capa para decodificacion especulativa. El motor VoltaXceed implementa kernels Q8_0 para prefill en Volta T64 y offload AVX2 con 4,06 GB/s por nucleo. El modelo base pertenece a la familia qwen4exp, y la variante sin censura procede de orcarouter, que a su vez fue cuantizada por mradermacher antes de este repack.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, coreano y chino.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.8-Flash-Next.
- Generacion de codigo y matematicas (capacidad inferida del modelo base, no verificada en la informacion disponible).
- Decodificacion especulativa mediante el drafter mtp.vxd incluido, que acelera la generacion.
- Modo sin censura: la variante Uncensored relaja los filtros de rechazo del modelo original.
- Compatibilidad con endpoints estilo OpenAI a traves del servidor `vx serve`.
- No se documenta soporte explicito de tool calling, function calling, vision ni audio en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia en infraestructura Volta heredada: el modelo esta optimizado para Tesla V100 de 16 y 32 GB, lo que permite reutilizar clusters antiguos con 88,14 tok/s en configuracion de 4 GPUs y prefill de 742,3 tok/s a 32K.
- Despliegue conversacional de alta fidelidad: al emplear cuantizacion Q8_0 (8,50 bpw), la perdida de calidad respecto a BF16 es minima, adecuada para asistentes donde la precision del texto importa.
- Generacion de contenido en coreano e ingles: el modelo declara soporte nativo para ambos idiomas, con un drafter especifico para coreano disponible en la familia (vx-p6-ko-dflash2-gen3).
- Investigacion sobre alineacion y censura: al ser una variante Uncensored, sirve para estudiar comportamientos del modelo sin filtros y comparar con la version base.
- Procesamiento por lotes offline: el formato GGUF con shards permite cargar el modelo en llama.cpp o VoltaXceed para tareas de generacion masiva sin requisitos de baja latencia.
- Pruebas de decodificacion especulativa: el drafter mtp.vxd incluido permite medir el impacto de la especulacion en throughput sobre hardware Volta.
- Desarrollo de herramientas compatibles con GGUF: al ser 100 % compatible con llama.cpp estandar, sirve como banco de pruebas para nuevas implementaciones de kernels.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de velocidad en Tesla V100 con 12 prompts de 512 tokens, KV en f16 y relax 0.30:

| Hardware y topologia | Decodificacion (+ mtp.vxd) | Prefill S4 |
|---|---:|---:|
| 4x V100-16GB (PP-4, PCIe x8 multi-root, 877,5 MHz) | 88,14 tok/s | 32K: 742,3 tok/s |
| 4x V100-16GB NVLink (single-PLX Gen3 x16, 1.053 MHz) | 78,69 tok/s | 4K: 206,2 / 16K: 376,8 tok/s |
| 1x V100-32GB (PCIe x16, 877,5 MHz) | 49,93 tok/s | 32K: 494,3 tok/s |
| 1x V100-16GB (PCIe x8, 877,5 MHz) | 30,60 tok/s | 32K: 392,3 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 133,69 GB para los siete shards en GPU mas 28,80 GB de tabla PLE en RAM, con un total de 162,49 GB de huella.
- GPU recomendadas: Tesla V100 de 16 o 32 GB en configuraciones de 1 a 4 unidades; el modelo esta optimizado especificamente para arquitectura Volta.
- No cabe en GPUs de consumo: el tamano total de 162,49 GB excede la VRAM de cualquier RTX consumer actual.
- Opciones de despliegue: VoltaXceed (>= v0.1.3) con `vx chat` o `vx serve`, y llama.cpp estandar.
- Latencia y throughput: entre 30,60 tok/s (1x V100-16GB) y 88,14 tok/s (4x V100-16GB) en decodificacion; prefill de hasta 742,3 tok/s a 32K.
- Requiere verificar integridad con SHA256SUMS.txt antes de cargar los shards.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| VX-P6-Uncensored-Q8_0 | ~177 000 M | Q8_0 (8,50 bpw) | no disponible | Apache-2.0 | Maxima fidelidad, hardware Volta |
| VX-P6-Uncensored-NL3-CNY256 | no disponible | 3,55 bpw | no disponible | Apache-2.0 | Flagship 64 GB VRAM, 297,48 tok/s |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | no disponible | 4,36 bpw | no disponible | Apache-2.0 | Clase Q4 para 80 GB VRAM, 183,22 tok/s |
| VX-P6-Uncensored-T6-Q6K-Q80 | no disponible | 6-8 bpw | no disponible | Apache-2.0 | 114,2 GB, 95,02 tok/s en 4x |

Dentro de la propia familia VoltaXceed, este modelo es la opcion de mayor fidelidad (8,50 bpw) a costa de mayor huella y menor throughput que las variantes de 3,55 y 4,36 bpw. No se dispone de datos para comparar con modelos externos de la misma categoria.

## Limitaciones y advertencias

- Solo declara soporte para ingles, coreano y chino; el rendimiento en castellano no esta verificado.
- Al ser una variante Uncensored, puede producir contenido que el modelo base rechazaria; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- La huella de 162,49 GB limita el despliegue a servidores con multiples GPUs o configuraciones de memoria unificada.
- El rendimiento optimizado depende del motor VoltaXceed; en llama.cpp estandar el throughput puede diferir.
- No se documentan parametros activos del MoE, por lo que no es posible estimar el coste computacional por token.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y las variantes intermedias pueden tener condiciones adicionales no detalladas.
- El repositorio tiene pocas descargas (242) y cero likes, lo que limita la validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cuantizaciones GGUF intermedias: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Variante compacta 48 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Variante flagship 64 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Variante Q4 80 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Variante Q5/Q6: https://huggingface.co/karwin7664/VX-P6-Uncensored-T5-Q5K-Q51
- Variante Q6/Q8: https://huggingface.co/karwin7664/VX-P6-Uncensored-T6-Q6K-Q80
- Drafter coreano: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
