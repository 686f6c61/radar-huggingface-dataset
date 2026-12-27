# karwin7664/VX-Gemma-4-12B-it-VTQ

## Resumen

VX-Gemma-4-12B-it-VTQ es una cuantización nativa en formato GGUF del modelo google/gemma-4-12B-it, publicada por el usuario karwin7664 bajo el ecosistema VoltaXceed-Dense, un motor de inferencia CUDA orientado a GPUs NVIDIA Volta y arquitecturas posteriores. El modelo conserva el peso completo del original (11.907.350.320 parámetros) y se distribuye en dos precisiones vectoriales de la herramienta VTQ 1.0 (VTQ_T4 y VTQ_T5), junto con un drafter de decodificación especulativa DFlash de 5 capas.

La relevancia de esta publicación radica en que empaqueta un modelo de 12B en pesos de 5,73 GiB (VTQ_T4) y 7,12 GiB (VTQ_T5), lo que permite ejecutarlo íntegramente en VRAM en GPUs de 16 GB como la V100, con soporte nativo de decodificación especulativa que multiplica el rendimiento en tareas estructuradas y de código. Es, por tanto, una alternativa de despliegue para entornos con hardware Volta, Turing, Ampere, Ada o Blackwell que no pueden asumir el coste de cuantizaciones más convencionales en el mismo margen de memoria.

La arquitectura subyacente es un transformer denso (sin mezcla de expertos) heredado del Gemma 4 12B instruct de Google, con contexto declarado en las pruebas del autor de al menos 32K tokens con caché KV. La licencia es la Gemma License, por lo que todo uso comercial queda sujeto a sus términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base google/gemma-4-12B-it) |
| Parametros totales | 11.907.350.320 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; las pruebas del autor mencionan 32K KV |
| Tipos de cuantizacion | VTQ_T4 (~4,13 bpw, SQNR 22,31 dB) y VTQ_T5 (~5,13 bpw, SQNR 28,37 dB) |
| Idiomas soportados | No disponibles en la model card; verificación de coherencia en inglés y coreano |
| Licencia | Gemma (Google Gemma License) |
| Formato de pesos | GGUF v3 (quantized, lectura nativa por VoltaXceed-Dense) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 12B instruct original de Google: un transformer denso de 12B parámetros. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden a la model card del modelo base, no incluida en la información proporcionada. Tampoco se especifican innovaciones de atención (lineal, deslizante o híbrida) más allá de lo que pueda contener el modelo original.

La innovación técnica de esta publicación es doble. Por un lado, la cuantización VTQ 1.0 de la herramienta VTQ, descrita por el autor como "calibration-free" y basada en cuantización vectorial / de retículo, con dos niveles de precisión (T4 con ~4,13 bits por peso y T5 con ~5,13 bpw). Por otro, el empaquetado de un drafter DFlash (5 capas, Block-16) que actúa como modelo de borrador para decodificación especulativa sin pérdida de calidad, acelerando la generación mediante la verificación en paralelo de propuestas del drafter por parte del modelo principal. Los pesos están verificados extremo a extremo en GPU física con sumas SHA256.

## Capacidades

- Generación de texto en inglés y coreano según las verificaciones del autor; el inventario completo de idiomas del modelo base no está detallado en la model card.
- Generación de código, incluyendo algoritmos concretos como búsqueda binaria y estructuras tipo hash-map (se citan en las pruebas).
- Generación de JSON estructurado y formateado libre.
- Razonamiento de tipo "prose" (generación de prosa con estructura compleja) documentado en el conjunto sparkDash EN Prose.
- Decodificación especulativa con DFlash integrada, con tasas de aceptación E[τ] entre 3,11 y 10,20 según la tarea.
- Capacidades conversacionales (variante instruct de Gemma 4).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni razonamiento multi-paso con etiquetas think.

## Casos de uso

- Inferencia en GPUs Volta (V100 16 GB) y equipos similares que no pueden ejecutar el modelo en BF16: el archivo VTQ_T4 de 5,73 GiB cabe con caché KV de 32K y drafter, manteniendo coherencia verificada en inglés y coreano.
- Generación de código en entornos con presupuesto de VRAM ajustado: el modo VTQ_T4 + DFlash reporta 358,98 tokens por segundo en la tarea binary_search, lo que permite integrarlo en asistentes de autocompletado con latencia baja.
- Generación de JSON estructurado para pipelines de datos: 220,85 tok/s en tarea Free JSON con E[τ]=5,20, adecuado para tareas de extracción y anotación por lotes.
- Traducción o asistencia multilingüe en inglés y coreano: las pruebas sparkDash-KO muestran 430,72 tok/s en tareas estructuradas y 314,10 tok/s en código.
- Despliegue de modelos de 12B en servidores con RTX 2080 Ti, Quadro RTX o T4 mediante las bifurcaciones TuringXceed-Dense, gracias al formato GGUF y la cuantización de 4-5 bits.
- Investigación sobre decodificación especulativa: el repositorio incluye el drafter DFlash separado (358 MiB), lo que facilita experimentar con distintos valores de Block-16 y medir el impacto de E[τ].
- Distribución en entornos de borde con RTX 40/50 o Blackwell mediante las bifurcaciones AdaXceed-Dense y BlackwellXceed-Dense, con soporte nativo CUDA para sm_89 y sm_120a/121a.

## Benchmarks y rendimiento

Resultados publicados por el autor en su hardware (V100 16 GB, sparkDash EN y sparkDash-KO, mejor de 3 ejecuciones, temperatura 0,0):

| Configuracion | Conjunto | Temp | Throughput (tok/s) | E[tau] |
|---|---|---|---|---|
| V100 16 GB · VTQ_T4 (AR puro) | sparkDash EN Code | 0,0 | 72,51 | 1,00 (baseline) |
| V100 16 GB · VTQ_T4 + DFlash | sparkDash EN Structured (1→200) | 0,0 | 434,05 | 10,20 |
| V100 16 GB · VTQ_T4 + DFlash | sparkDash EN Code (binary_search) | 0,0 | 358,98 | 8,50 |
| V100 16 GB · VTQ_T4 + DFlash | sparkDash EN Prose (hash-map) | 0,0 | 133,25 | 3,11 |
| V100 16 GB · VTQ_T4 + DFlash | sparkDash EN Free JSON | 0,0 | 220,85 | 5,20 |
| V100 16 GB · VTQ_T4 + DFlash | sparkDash-KO Structured | 0,0 | 430,72 | 10,20 |
| V100 16 GB · VTQ_T4 + DFlash | sparkDash-KO Code | 0,0 | 314,10 | 7,50 |

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: VTQ_T4 ocupa 5,73 GiB de pesos; VTQ_T5 ocupa 7,12 GiB; el drafter DFlash añade 358 MiB (aproximadamente 597 MiB totales con overhead). Con 32K de caché KV cabe en GPUs de 12 GB o más.
- GPUs recomendadas: V100 16 GB (objetivo primario), Titan V, Quadro RTX 6000/8000, RTX 2080 Ti, T4 (Turing), A100 y RTX 30 (Ampere), RTX 40 y L40S (Ada), RTX PRO 6000 y RTX 50 (Blackwell). Cada arquitectura tiene su bifurcación con soporte nativo CUDA (sm_70, sm_75, sm_80/86, sm_89, sm_120a/121a).
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090, RTX 5070/5080/5090) mediante las bifurcaciones AmpereXceed-Dense, AdaXceed-Dense o BlackwellXceed-Dense.
- Opciones de despliegue: VoltaXceed-Dense (vxd) como motor principal para Volta, CUDAXceed como hub unificado, y las bifurcaciones TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed según la arquitectura. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; el modo AR puro en V100 genera 72,51 tok/s y el modo especulativo escala hasta 434,05 tok/s en tareas estructuradas y 358,98 tok/s en código.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Motor | Licencia |
|---|---|---|---|---|---|
| VX-Gemma-4-12B-it-VTQ | 11,9B | No disponible (32K en pruebas) | GGUF VTQ_T4 / VTQ_T5 | VoltaXceed-Dense / CUDAXceed | Gemma |
| google/gemma-4-12B-it (base) | 12B | No disponible en la informacion | safetensors original | Transformers, TGI u otros | Gemma |
| z-lab/gemma4-12B-it-DFlash | Drafter de 5 capas | N/A | Drafter especulativo | Cualquiera compatible con DFlash | no disponible |

Esta publicación es específica del formato GGUF de VoltaXceed-Dense, por lo que no es directamente sustituible por cuantizaciones GGUF estándar (Q4_K_M, Q5_K_M) en llama.cpp. La única alternativa comparable en el mismo ecosistema es el modelo base en safetensors o el drafter DFlash independiente.

## Limitaciones y advertencias

- Licencia Gemma: restringe el uso comercial y exige el cumplimiento de los términos de Google Gemma License, incluidas restricciones de uso prohibido y condiciones de redistribución.
- El modelo hereda los sesgos y el riesgo de alucinación del Gemma 4 12B original; no se han publicado evaluaciones de sesgo ni de seguridad para esta cuantización.
- La cuantización VTQ_T4 (4,13 bpw, SQNR 22,31 dB) implica pérdida de precisión frente al modelo original; VTQ_T5 (5,13 bpw, SQNR 28,37 dB) reduce la pérdida pero consume 7,12 GiB.
- El inventario de idiomas no está documentado en la model card más allá de inglés y coreano; no se debe asumir cobertura multilingüe superior.
- La lectura de los pesos requiere el motor VoltaXceed-Dense o CUDAXceed; no se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- El autor reporta verificaciones en GPU física, pero no se incluyen evaluaciones académicas estándar ni una comparativa con cuantizaciones de otros esquemas.
- El drafter DFlash está empaquetado y acoplado a esta versión; su uso con versiones distintas del modelo principal no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Gemma-4-12B-it-VTQ
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Drafter especulativo: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Motor VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Herramienta de cuantizacion VTQ: https://github.com/wjsghk7664/VTQ
- Bifurcaciones por arquitectura: https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
- Configuracion interactiva y simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
