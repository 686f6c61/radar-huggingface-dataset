# davetha/Swift-Qwen4-35B-A3B-Radiance-IQ8R-V4-DFlash2

## Resumen

Swift-Qwen4-35B-A3B-Radiance-IQ8R-V4-DFlash2 es un contenedor de cuantizacion publicado por el usuario davetha en Hugging Face. Se trata de una version en pesos int8 (denominacion IQ8R-V4) del modelo base ukisai/Swift-Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, segun se deduce de la nomenclatura A3B. El contenedor incorpora ademas el drafter RadixArk/Qwen4-35B-A3B-Dflash2 fusionado, orientado a decodificacion especulativa.

El modelo se distribuye en formato Radiance, un formato de contenedor propio del proyecto Radiance alojado en Codeberg, pensado para el despliegue en GPUs de consumo y en hardware CDNA2 de AMD. Los tags incluyen referencias explicitas a ROCm y RDNA4, lo que indica que el objetivo de optimizacion son las GPUs AMD de arquitectura RDNA4 (serie RX 9000) y, en menor medida, aceleradores CDNA2 (MI200). La licencia declarada es Apache 2.0.

Es relevante advertir que, en el momento de redactar esta ficha, la model card indica explicitamente que el modelo esta "in progress" y que el archivo de pesos no esta publicado todavia. No hay descargas ni likes, y no se han publicado resultados medidos, configuracion de servido ni especificaciones detalladas mas alla de los metadatos. Todo lo que sigue se basa en la informacion disponible en los metadatos y en la model card, con las limitaciones que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, familia Qwen4 (inferido de la nomenclatura) |
| Parametros totales | 35.000 millones (35B, segun nomenclatura) |
| Parametros activos | 3.000 millones (3B, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (denominacion IQ8R-V4 del contenedor Radiance) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (no safetensors ni GGUF estandar) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es Mixture of Experts, segun la nomenclatura A3B del identificador y los tags del repositorio, que incluyen explicitamente "moe". Con 35.000 millones de parametros totales y 3.000 millones activos por token, el modelo sigue el patron de eficiencia computacional habitual en la familia Qwen, donde solo una fraccion de los expertos se activa en cada paso de inferencia. No se dispone de informacion sobre el numero de expertos, la estrategia de enrutamiento ni la composicion del dataset de entrenamiento.

El contenedor anade dos componentes tecnicos: por un lado, la cuantizacion int8 en formato Radiance IQ8R-V4, que reduce el peso en memoria respecto a los pesos originales en bf16 o fp16; por otro, la fusion del drafter DFlash2 de RadixArk, un modelo auxiliar de decodificacion especulativa que propone tokens candidatos que el modelo principal verifica en paralelo, con el objetivo de aumentar el throughput de generacion. No se han publicado datos sobre el numero de tokens de entrenamiento, si hubo RLHF o DPO, ni innovaciones adicionales mas alla de la decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base Qwen4, sin detalle publicado en la model card.
- Codigo y matematicas: presumiblemente soportadas por la familia Qwen4, si bien no se documentan en la informacion disponible.
- Decodificacion especulativa: el contenedor integra el drafter DFlash2, lo que habilita aceleracion de la generacion mediante verificacion especulativa de tokens.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados en los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPUs de consumo AMD RDNA4: el contenedor esta optimizado para ROCm y RDNA4, de modo que permitiria ejecutar un MoE de 35B en tarjetas como la serie RX 9000 aprovechando la cuantizacion int8 y la decodificacion especulativa para reducir latencia.
- Inferencia en aceleradores CDNA2: los tags y la comunidad asociada (Launch80, enfocada en CDNA2) sugieren su uso en aceleradores MI200 para servir el modelo con mayor ancho de banda de memoria.
- Servicio de generacion de texto de alto throughput: la combinacion de MoE con solo 3B activos y drafter especulativo apunta a escenarios donde prima el tokens por segundo sobre la calidad maxima, como chatbots de alta concurrencia.
- Experimentacion con decodificacion especulativa: util como banco de pruebas para evaluar el impacto del drafter DFlash2 sobre un modelo MoE cuantizado a int8.
- Prototipado local de asistentes de codigo: si el modelo base hereda las capacidades de codigo de Qwen4, el contenedor permitiria probar asistentes de programacion en hardware de consumo AMD.
- Evaluacion comparativa de formatos de cuantizacion: el contenedor Radiance IQ8R-V4 sirve para comparar el rendimiento de int8 frente a otros formatos (GGUF, AWQ, GPTQ) sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados medidos se anadiran una vez construido y probado el modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 35B en int8 requiere del orden de 35 GB solo para pesos, a lo que habria que sumar cache KV y overhead del runtime; el drafter anade consumo adicional. Esta cifra es una estimacion basada en el tamano, no un dato publicado.
- GPU recomendadas: el repositorio apunta a GPUs AMD RDNA4 (serie RX 9000) y CDNA2 (MI200) por los tags ROCm y RDNA4. No se mencionan GPUs NVIDIA.
- Cabe en GPU de consumo: probablemente no en tarjetas con 16 GB o menos; encajaria en modelos con 24 GB o mas solo si el offloading o la compresion adicional lo permiten, extremo no confirmado.
- Opciones de despliegue: el formato Radiance es propio del proyecto Radiance (Codeberg), por lo que el servido requeriria dicho runtime; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card no incluye mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Radiance-IQ8R-V4-DFlash2 | 35B | 3B | no disponible | Apache 2.0 | Radiance int8 | Pesos no publicados |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B | 3B | no disponible | no disponible | no disponible | Modelo de referencia |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | no disponible | no disponible | no disponible | Componente auxiliar |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El archivo de pesos no esta publicado: la model card indica "in progress" y que los archivos se anadiran mas adelante, por lo que el modelo no es usable actualmente.
- Ausencia total de benchmarks y mediciones: no hay evidencia publicada de calidad, latencia ni throughput.
- Formato propietario: el contenedor Radiance no es un formato estandar y requiere el runtime del proyecto Radiance, lo que limita la portabilidad frente a GGUF o safetensors.
- Compatibilidad de hardware restringida: la optimizacion para ROCm y RDNA4 implica que en GPUs NVIDIA el rendimiento o la compatibilidad pueden no estar garantizados.
- Idiomas no declarados: se desconoce el soporte multilingue real del modelo base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a cualquier modelo de lenguaje; deben evaluarse antes de un uso en produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base ukisai/Swift-Qwen4-35B-A3B y del drafter, cuyas licencias no se detallan en la informacion proporcionada.
- Madurez del proyecto: cero descargas y cero likes, con fecha de creacion y actualizacion el mismo dia, lo que indica un artefacto recien publicado y sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Radiance-IQ8R-V4-DFlash2
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Proyecto Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
