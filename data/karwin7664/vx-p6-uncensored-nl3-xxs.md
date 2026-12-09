# karwin7664/VX-P6-Uncensored-NL3-XXS

## Resumen

VX-P6-Uncensored-NL3-XXS es una cuantización de 3 bits no lineal (NL3_32) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, publicada por el usuario karwin7664 bajo el paraguas de su familia de modelos "VoltaXceed". El modelo base es una variante sin censura (abliterated) del Qwen3.8-Flash-Next de Qwen, una arquitectura de mezcla de expertos (MoE) con 176.943.899.520 parámetros totales según los safetensors del repositorio. La cuantización está diseñada específicamente para el motor de inferencia VoltaXceed (versión >= v0.1.1), un fork/herramienta propia del autor orientada a hardware Volta (V100) y a decodificación especulativa con MTP (multi-token prediction).

La relevancia de esta versión radica en su perfil de despliegue: un shard de GPU de 46,52 GB más 28,80 GB de PLE (probablemente "parallel layer experts" o módulo residente en RAM con cuantización IQ4_NL), lo que permite ejecutar un modelo MoE de casi 177.000 millones de parámetros en un nodo de 48 GB de VRAM (3× V100-16GB NVLink) con decodificación de unos 187 tok/s y prefill de 32K en torno a 3.528 tok/s. La versión "CNY256" de la misma familia, con mayor precisión, requiere 64 GB.

El modelo se distribuye como GGUF (dos shards) con tipos de cuantización personalizados (NL3_32, tipo 51) que no son compatibles con llama.cpp estándar; requiere el binario `vx` de VoltaXceed. La licencia efectiva es la Qwen Community License 1.0, y los idiomas declarados son inglés, coreano y chino. La model card está mayoritariamente en inglés y coreano, con benchmarks medidos exclusivamente en V100-SXM2-16GB a 1.053 MHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, derivada de Qwen3.8-Flash-Next (tag `moe`) |
| Parametros totales | 176.943.899.520 (dato de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como cifra explícita; los benchmarks cubren prefill de 4K, 16K y 32K |
| Tipos de cuantizacion | NL3_32 (3 bits no lineal, tipo 51, L4-packed) para expertos en GPU; IQ4_NL para el módulo PLE residente en RAM; peso medio 2.96 bpw |
| Idiomas soportados | en, ko, zh |
| Licencia | Qwen Community License 1.0 (etiqueta `license: other`, `license_name: qwen-community-1.0`) |
| Formato de pesos | GGUF (dos shards, tipo NL3_32 personalizado; no compatible con llama.cpp estándar) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-Flash-Next: un transformer con mezcla de expertos (MoE) de aproximadamente 177.000 millones de parámetros totales. La model card no detalla el número de parámetros activos por token, el número de expertos ni la dimensión de las capas, por lo que esos datos no están disponibles. La variante "Uncensored" procede de orcarouter/Qwen3.8-Flash-Next-Uncensored, un ajuste abliterated que elimina los mecanismos de rechazo del modelo original; no se documenta en la información proporcionada qué técnica exacta de abliteración se aplicó ni qué datos adicionales se usaron.

La innovación principal de esta ficha es la cuantización, no el entrenamiento. El autor afirma que la cuantización es 100% nueva (`copied_from_base_models_bytes = 0`) partiendo de una fuente Q8_0, con un esquema no lineal de 3 bits (`NL3_32`) empaquetado en formato L4 y decodificado de forma nativa por VoltaXceed. El repositorio incluye un borrador de decodificación especulativa (`mtp.vxd`, "universal") y soporte de multi-token prediction (MTP) en el motor. También se menciona una variante de drafter específica para coreano (`vx-p6-ko-dflash2-gen3`, 1,20 GB, B=16), aunque no está claro si forma parte de este repositorio o es un artefacto separado.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado `text-generation` y tag `conversational`.
- Razonamiento y generación de código heredados del modelo base Qwen3.8-Flash-Next (no se documentan evaluaciones específicas en esta ficha).
- Capacidades multilingües en inglés, coreano y chino; el autor publica un drafter específico para coreano, lo que sugiere un énfasis en ese idioma.
- Modo sin censura (abliterated): el modelo no aplica los filtros de rechazo del Qwen original, lo que permite respuestas sin restricciones temáticas (con los riesgos asociados).
- Decodificación especulativa con MTP (`mtp.vxd`) integrada en VoltaXceed, que acelera la generación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; la model card solo declara text-generation.

## Casos de uso

- Despliegue en clústeres legacy de V100: el perfil de 48 GB (3× V100-16GB NVLink) permite servir un MoE de ~177.000 M en hardware Volta que de otro modo quedaría fuera de juego para modelos de este tamaño; el prefill de 32K a ~3.528 tok/s hace viable la carga de contextos largos.
- Investigación sobre cuantización extrema: útil para estudiar la degradación de calidad de un MoE a 2,96 bpw frente al Q8_0 de origen, con métricas de decodificación y prefill publicadas.
- Generación de texto sin restricciones para investigación de seguridad: la variante abliterated permite estudiar comportamientos del modelo sin los rechazos del original, en entornos controlados.
- Atención al cliente en coreano e inglés: el soporte nativo de ko/en y el drafter específico de coreano lo hacen adecuado para conversaciones multi-turno en esos idiomas, siempre que se acepte el riesgo de contenido sin filtrar.
- Procesamiento de documentos largos en chino: con contexto de al menos 32K verificado en benchmarks, puede resumir o extraer información de documentos extensos en zh.
- Prototipado de pipelines de decodificación especulativa: el `mtp.vxd` universal y el motor VoltaXceed permiten experimentar con MTP y medir ganancias de throughput (187 vs 272 tok/s según el número de GPUs).
- Servicio de inferencia en producción con `vx serve`: la model card documenta un endpoint HTTP (`--host 0.0.0.0 --port 8080`), lo que facilita integrarlo como backend compatible con clientes conversacionales.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de throughput del autor en V100-SXM2-16GB a 1.053 MHz, con 12 prompts de 512 tokens, KV en f16, relax 0.30 y 0 mismatches. No hay resultados de MMLU, HumanEval, GSM8K ni similares.

| Hardware y modo | Decode (+ mtp.vxd) | Prefill S4 4K / 16K / 32K |
|---|---:|---:|
| 3× V100-16GB NVLink (48 GB, PP-3, 97,9% VRAM con MTP) | 187,24 tok/s (32,75 s) | 1.421,7 / 2.965,2 / 3.528,2 tok/s (9,29 s) |
| 4× V100-16GB NVLink (64 GB, TP-4+EP-4, todo en VRAM) | 272,70 tok/s (chain7c0.5; c3: 257,67) | 4.511,9 / 5.863,5 / 5.841,5 tok/s (5,61 s) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: 46,52 GB de shard en GPU más 28,80 GB de PLE en RAM (IQ4_NL); en total, un nodo con 48 GB de VRAM y al menos 32 GB de RAM para el PLE.
- Configuración mínima verificada: 3× V100-16GB NVLink (48 GB, PP-3), con 97,9% de VRAM ocupada incluyendo MTP.
- Configuración recomendada: 4× V100-16GB NVLink (64 GB, TP-4+EP-4) para mantener todo en VRAM y alcanzar 272,70 tok/s de decode.
- GPUs consumer: no cabe en ninguna GPU consumer actual (RTX 4090 tiene 24 GB; el shard de GPU solo ya requiere 46,52 GB). No hay datos de despliegue en consumer.
- Motor de despliegue: exclusivamente VoltaXceed >= v0.1.1 (binario `vx`). No es compatible con llama.cpp estándar, vLLM, TGI ni Ollama, ya que el tipo NL3_32 no está soportado por esas herramientas.
- Latencia y throughput: decode de 187,24 tok/s en 3× V100 y 272,70 tok/s en 4× V100; prefill de 32K entre 3.528 y 5.841 tok/s según configuración.
- Alternativa de mayor precisión: VX-P6-Uncensored-NL3-CNY256 (55,5 GB de GPU, 3,55 bpw) para nodos de 64 GB o más.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Notas |
|---|---|---|---|---|---|
| VX-P6-Uncensored-NL3-XXS (este) | 176.943.899.520 | no disponible (benchmarks hasta 32K) | NL3_32 2,96 bpw, GGUF, solo VoltaXceed | Qwen Community 1.0 | 48 GB VRAM, 187 tok/s en 3× V100 |
| VX-P6-Uncensored-NL3-CNY256 | mismo base | no disponible | 3,55 bpw, 55,5 GB GPU | Qwen Community 1.0 | 64 GB VRAM, 297,48 tok/s según model card |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | mismo base | no disponible | 4,36 bpw, GGUF estándar | Qwen Community 1.0 | 80 GB VRAM, 183,22 tok/s en 5× híbrido |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | safetensors / GGUF estándar | Qwen Community 1.0 | Modelo original sin cuantización extrema ni abliteración |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de modelos competidores en la información proporcionada. No se dispone de cifras de calidad (benchmarks académicos) para ninguno de ellos.

## Limitaciones y advertencias

- Compatibilidad restringida: el tipo NL3_32 no funciona en llama.cpp estándar ni en la mayoría de motores; obliga a usar VoltaXceed y a verificar los SHA256SUMS antes de ejecutar.
- La cuantización a 2,96 bpw puede degradar la calidad respecto al Q8_0 de origen; el autor no publica evaluaciones de calidad, solo throughput.
- Modelo abliterated: elimina los rechazos de seguridad del Qwen original, por lo que puede generar contenido dañino, ilegal o sesgado sin filtro. No apto para aplicaciones orientadas al público sin moderación adicional.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan mitigaciones ni evaluaciones de factualidad en esta ficha.
- Idiomas limitados a en, ko y zh; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Licencia Qwen Community License 1.0: conviene revisar sus restricciones de uso comercial y de redistribución antes de desplegar en producción; el motor VoltaXceed es MIT, pero el modelo no.
- Sin datos de benchmarks de calidad ni de parámetros activos: difícil estimar el coste real por token más allá de las mediciones de throughput del autor.
- El repositorio es de un autor individual (karwin7664) con 0 likes y 515 descargas; no hay garantías de mantenimiento ni de soporte a largo plazo.
- La model card mezcla inglés y coreano y contiene afirmaciones no verificables de forma independiente (por ejemplo, "100% fresh quantization" y "0 mismatches").

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Modelo base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF del modelo base sin censura: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Variante base de la familia: https://huggingface.co/karwin7664/VX-P6-NL3-XXS
- Variante de 64 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Variante IQ4 estándar: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Variante NL4: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL4
- Variante Q5: https://huggingface.co/karwin7664/VX-P6-Uncensored-T5-Q5K-Q51
- Variante Q6: https://huggingface.co/karwin7664/VX-P6-Uncensored-T6-Q6K-Q80
- Variante Q8_0: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Drafter coreano: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
