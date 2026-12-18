# centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-TH-GGUF es una cuantizacion GGUF derivada del modelo base ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, publicada por el usuario centillex. Se trata de una familia de cuatro builds cuantizados (IQ2_S, Q2_K_XL, IQ3_XXS e IQ3_S) sobre los que se ha aplicado un parche quirurgico denominado Wisp v3.7 que modifica un unico tensor (`output.weight`) para corregir fugas de script tailandes, tokens pegados y bucles de repeticion en modo thinking. El resto de los 910 tensores permanece bit-identico al modelo upstream.

El modelo subyacente es un Qwen4 de arquitectura Mixture-of-Experts con 35B parametros nominales y 3B activos (A3B), segun la nomenclatura del identificador. Los metadatos del Hub reportan 20.480.458.752 parametros en los pesos (aproximadamente 20,5B), lo que sugiere que la cifra "35B" del nombre no se corresponde con el conteo real de parametros almacenados. El contexto, el numero de tokens de entrenamiento y los datos de preentrenamiento no estan disponibles en la informacion proporcionada.

La relevancia practica de esta publicacion radica en que ofrece cuantizaciones de 2 y 3 bits con un parche de correccion para tailandes que, segun la model card, no degrada la perplejidad en ingles y codigo (delta de +0,25% y +0,39% en PPL sobre 10.240 tokens) y mantiene el tamano exacto en bytes de los ficheros upstream. Esta orientada a despliegues con memoria limitada que necesitan salida fiable en tailandes, ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Qwen4), segun nomenclatura del identificador; detalles de capas y atencion no disponibles |
| Parametros totales | 20.480.458.752 (metadatos del Hub); el nombre comercial indica "35B" |
| Parametros activos | 3B (segun sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S (mas shard n-gram compartido en Q8_0) |
| Idiomas soportados | Tailandes (th), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multishard, 2 ficheros por build) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 en configuracion Mixture-of-Experts, con aproximadamente 20,5B parametros totales almacenados y 3B activos por token segun el sufijo A3B. La model card no documenta el numero de capas, dimensiones ocultas, numero de expertos, funcion de activacion ni mecanismo de atencion. Tampoco se especifican el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o aprendizaje por refuerzo verificable.

La innovacion tecnica destacable de esta publicacion no reside en el entrenamiento del modelo base, sino en el post-procesado de pesos mediante Wisp v3.5/v3.7. El parche edita exclusivamente el tensor `output.weight` de forma `[248320, 2048]` mediante regresion ridge de rango 3 en forma cerrada (lambda = 16000), sin fine-tuning ni LoRA. Los tres canales ortogonales del parche son: `ch0`, que suprime fugas de hanzi, cirilico, japones, coreano y UTF-8 invalido en prosa tailandesa estricta; `ch1`, que relaja la restriccion dentro de traducciones entre parentesis y suprime subpalabras inglesas pegadas; y `ch2`, que evita fugas de cadena de pensamiento preservando nombres de empresa chinos y peticiones explicitas de traduccion al chino. Tras el parche, `output.weight` se recuantiza in-place a su tipo `ggml_type` original (Q5_K para IQ2_S; Q6_K para Q2_K_XL, IQ3_XXS e IQ3_S), de modo que el tamano en bytes y la velocidad de inferencia coinciden con los del modelo upstream. La version v3.7 anade un rompebucles anti-espiral de rango 1 sobre 11 filas de `output.weight`.

## Capacidades

- Generacion de texto en tailandes, ingles y chino con control de pureza de script en prosa tailandesa.
- Modo thinking con etiquetas think, con mitigacion de bucles de repeticion y de fugas de cadena de pensamiento segun las metricas de la model card.
- Preservacion de entidades en chino (nombres de empresa y terminos tecnicos) durante generacion en tailandes.
- Soporte de codigo y documentacion tecnica en ingles sin degradacion medible de perplejidad tras el parche.
- Traduccion y respuesta a peticiones explicitas en chino.
- Capacidades de razonamiento multi-paso derivadas del modelo base Qwen4 (no documentadas en detalle en la model card).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en tailandes: el parche `ch0` suprime fugas de hanzi y cirilico en respuestas tailandesas, lo que reduce la tasa de salida corrupta en produccion (100% de limpieza natural reportada en IQ3_XXS v3.5 sobre 500 muestras).
- Traduccion tecnica EN-TH con preservacion de terminos: el canal `ch1` relaja la restriccion dentro de parentesis, permitiendo mantener terminos ingleses entre parentesis sin provocar tokens pegados (tasa de pegado reportada del 0,78%).
- Procesamiento de documentos corporativos chinos: el canal `ch2` preserva nombres de empresa exactos como 深圳市华星光电技术有限公司, adecuado para extraccion de entidades en flujos bilingues.
- Despliegue en hardware con VRAM limitada: las cuantizaciones IQ2_S (13,4 GB por shard 1) e IQ3_S (16,6 GB por shard 1) permiten ejecutar un MoE de ~20,5B parametros en GPUs de 24 GB combinando ambos shards y el n-gram Q8_0 compartido.
- Generacion de codigo en pipelines de desarrollo: la prueba de perplejidad sobre 10.240 tokens de codigo y documentacion tecnica muestra un delta de +0,25% (IQ2_S) y +0,39% (IQ3_XXS), lo que respalda su uso en autocompletado y generacion de codigo sin penalizacion apreciable.
- Asistentes con modo thinking en entornos tailandeses: el rompebucles anti-espiral de v3.7 reduce las espirales de repeticion en cadenas de razonamiento, un fallo frecuente en cuantizaciones agresivas de 2 y 3 bits.
- Verificacion de integridad en produccion: los SHA-256 publicados por shard y el certificado `certificate.wisp` permiten auditar la correspondencia bit a bit de los 910 tensores no editados antes de desplegar.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los unicos datos numericos disponibles son metricas internas de perplejidad y de pureza de script:

| Metrica | IQ2_S upstream | IQ2_S Wisp v3.5 | IQ3_XXS upstream | IQ3_XXS Wisp v3.5 |
|---|---:|---:|---:|---:|
| Perplejidad EN/Code (10.240 tokens) | 3,8233 ± 0,1444 | 3,8328 ± 0,1449 (+0,25%, 0,06σ) | 3,2224 ± 0,1145 | 3,2350 ± 0,1152 (+0,39%, 0,11σ) |
| Tiempo de pared (s) | 12,39 | 11,36 | 13,08 | 12,00 |
| Thai natural clean (%) | no disponible | 100,00 | no disponible | 100,00 |
| Glued EN-TH (%) | no disponible | 0,78 | no disponible | 0,78 |
| Think glued (%) | no disponible | 1,00 | no disponible | 1,00 |
| Chinese request pass (%) | no disponible | 100,00 | no disponible | 100,00 |
| Chinese entity copy (%) | no disponible | 100,00 | no disponible | 100,00 |
| CoT leak (%) | no disponible | 0,00 | no disponible | 0,00 |
| Empty/error (%) | no disponible | 0,00 | no disponible | 0,00 |

Las metricas de pureza de script corresponden a IQ3_XXS v3.5 segun la tabla de certificacion; la model card no desglosa los mismos valores para las otras tres cuantizaciones.

## Requisitos de hardware

- VRAM estimada: IQ2_S ocupa 13,39 GB en el shard 1; Q2_K_XL 14,46 GB; IQ3_XXS 15,54 GB; IQ3_S 16,61 GB. El shard 2 n-gram compartido (Q8_0) anade 21,76 GB, por lo que el total por build ronda los 35-38 GB en disco y en memoria si se cargan ambos shards.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o dos RTX 4090 de 24 GB para cubrir el shard 1 mas el n-gram compartido.
- GPU de consumo: una RTX 4090 de 24 GB puede alojar el shard 1 de IQ2_S o IQ3_S, pero no el n-gram Q8_0 completo de 21,76 GB en la misma GPU; es necesario repartir entre dos GPUs o usar offload a RAM.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan conversion a safetensors.
- Latencia y throughput: no disponibles; la model card solo reporta tiempos de evaluacion de perplejidad (11-13 s para 10.240 tokens en el entorno de medida del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-TH-GGUF (este) | ~20,5B totales, 3B activos | no disponible | PPL EN/Code 3,83 (IQ2_S) / 3,24 (IQ3_XXS); pureza TH 100% | Apache 2.0 | Hugging Face, 6.160 descargas |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (upstream) | ~20,5B totales, 3B activos | no disponible | PPL EN/Code 3,82 (IQ2_S) / 3,22 (IQ3_XXS); sin parche TH | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B sin cuantizar (familia Qwen4) | ~20,5B totales, 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia familia Qwen4 porque la informacion proporcionada no incluye datos de modelos alternativos de otros desarrolladores. La diferencia clave frente al upstream es la aplicacion del parche Wisp v3.7 con coste nulo en perplejidad y en tamano de fichero.

## Limitaciones y advertencias

- El parche Wisp modifica `output.weight` mediante regresion ridge; aunque las metricas reportadas muestran degradacion minima en EN/Code, no se han publicado evaluaciones en benchmarks estandar que confirmen que el rendimiento general del modelo se mantiene.
- Las metricas de pureza de script y de anti-bucle proceden del propio autor del parche y no han sido verificadas de forma independiente en la informacion disponible.
- El modelo solo declara soporte para tailandes, ingles y chino; el comportamiento en otros idiomas no esta documentado.
- La cifra "35B" del nombre no coincide con los 20.480.458.752 parametros reportados por el Hub; conviene verificar el conteo real antes de dimensionar hardware.
- El shard n-gram Q8_0 compartido de 21,76 GB es obligatorio para los cuatro builds, lo que eleva sustancialmente los requisitos de memoria frente a lo que sugiere el tamano del shard 1.
- La cuantizacion a 2 y 3 bits implica perdida de precision inherente; el modelo base sin cuantizar no esta disponible en esta publicacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben conservar los avisos de atribucion correspondientes.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni comportamiento en contextos largos.
- La fecha de creacion del repositorio (2026-12-12) y el identificador "Qwen4" no permiten confirmar la disponibilidad publica del modelo base subyacente en el momento de redactar esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Documentacion de Wisp: https://centillex-labs.github.io/wisp/
- Certificado Wisp: ./certificate.wisp (relativo al repositorio)
- Parche Wisp v3.5: ./qwen4_thai_fix_v35.wisp (relativo al repositorio)
- Shard n-gram compartido: ./ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf (relativo al repositorio)
