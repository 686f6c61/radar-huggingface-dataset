# felirami/qwen4-halo-round7

## Resumen

Qwen4-halo-round7 es un checkpoint derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario felirami para la competición White Circle Halo (pista `ft-hf`). No es un modelo entrenado desde cero, sino un paquete de ajuste fino orientado a un objetivo muy concreto: ejecutar flujos de trabajo de solo lectura en los que el modelo debe seleccionar un registro, copiar argumentos exactos entre llamadas sucesivas y devolver únicamente el valor solicitado. El paquete combina una base cuantizada en GGUF con dos adaptadores LoRA en FP16 que deben cargarse de forma conjunta.

El modelo base es un MoE de Qwen con 35B de parámetros totales y 3B activos, según la nomenclatura del identificador. La contribución del autor consiste en una cuantización selectiva por capas (IQ4_XS ponderada por activaciones en la matriz de salida), un ajuste supervisado previo y un entrenamiento con GRPO offline (Halo 1.3.1) sobre 587 grupos, incluyendo 160 repeticiones intencionadas. El resultado es un delta de rango 8 que cubre 70 proyecciones en 40 capas, más un adaptador de formulación de rango 2 que corrige dos filas de tokens de paréntesis de apertura.

La relevancia del checkpoint es acotada y muy específica: demuestra que un ajuste fino ligero sobre una base cuantizada puede recuperar y superar la precisión de secuencias de herramientas del modelo BF16 original en un conjunto sintético de 164 flujos, a costa de degradar el recuerdo factual abierto. Es un artefacto de investigación para evaluación de tool calling exacto, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) |
| Parametros totales | 35B (según identificador del modelo base; recuento no verificado) |
| Parametros activos | 3B (según identificador del modelo base) |
| Longitud de contexto | 4096 tokens en la configuración de referencia (`--ctx-size 4096`) |
| Tipos de cuantizacion | IQ4_XS con mezcla por capas; adaptadores en F16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (base + 2 adaptadores LoRA GGUF); safetensors en el repositorio |

## Arquitectura y entrenamiento

La base es un transformer con mezcla de expertos (MoE) de Qwen, con 35B de parámetros totales y 3B activos. La lineage de cuantización combina decisiones por capa: la matriz de salida final usa IQ4_XS ponderada por activaciones, y las proyecciones de expertos reutilizan tensores de ISTA-DASLab GSQ-RCO. El paquete de inferencia son tres archivos GGUF que deben cargarse juntos: la base cuantizada (13,63 GB), un adaptador de herramientas (`joint40-step70.f16.gguf`, 13,28 MB) a escala 1.0 y un adaptador de formulación (`concise-r3-paren-only.f16.gguf`, 1,50 MB) a escala 1.5.

El entrenamiento partió del adaptador supervisado joint +96, fusionado en el modelo BF16, y aplicó GRPO offline con Halo 1.3.1 sobre 587 grupos (160 repeticiones intencionadas). El delta resultante es de rango 8 y cubre 70 proyecciones en 40 capas. El adaptador de formulación añade una dirección aprendida para dos filas de tokens de paréntesis de apertura sobre un predecesor de rango 2. Los tensores compuestos usan rangos mixtos y un único alpha GGUF, por lo que cargarlos como un adaptador PEFT uniforme produce escalados incorrectos. La inferencia de referencia usa llama.cpp build b13004, decodificación greedy, plantilla de chat embebida y un límite de 192 tokens generados por turno.

## Capacidades

- Tool calling exacto: selección de registros y copia literal de argumentos entre llamadas sucesivas en flujos de solo lectura.
- Encadenamiento multi-paso de llamadas a herramientas con devolución del valor solicitado.
- Generación de texto en inglés con formulación concisa (el adaptador de paréntesis suprime calificadores).
- Razonamiento de tipo tool use bajo decodificación greedy y plantilla fija.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido; la configuración de referencia desactiva el razonamiento (`--reasoning off`).
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Automatización de consultas a APIs de solo lectura: el modelo selecciona el registro correcto y copia identificadores exactos entre llamadas, lo que encaja en pipelines de consulta de catálogos o inventarios donde la precisión literal importa más que la fluidez.
- Extracción de valores de sistemas de registro: dado un flujo de herramientas con argumentos anidados, devuelve únicamente el campo solicitado, útil para integrar en orquestadores que consumen la respuesta de forma programática.
- Evaluación de agentes de tool calling: sirve como referencia para medir precisión estricta (llamada más respuesta final) frente a bases cuantizadas y BF16 en suites sintéticas.
- Enrutamiento de peticiones en asistentes internos: con contexto de 4096 tokens y greedy decoding, puede gestionar turnos cortos de selección de herramienta en atención interna de bajo riesgo.
- Pruebas de regresión de adaptadores LoRA: el paquete documenta la convención de composición de rangos mixtos, útil para validar pipelines de conversión GGUF y carga de adaptadores escalados.
- Investigación sobre cuantización selectiva: permite estudiar el impacto de IQ4_XS ponderada por activaciones en la precisión de secuencias de herramientas frente al modelo BF16.

## Benchmarks y rendimiento

Resultados sobre 164 flujos sintéticos en inglés, una H100, llama.cpp b13004, greedy, tres semillas:

| Configuracion | Semilla 42 | Semilla 43 | Semilla 44 | Media exacta | Secuencia de herramientas correcta |
|---|---:|---:|---:|---:|---:|
| BF16 sin adaptar | 105 | 105 | 105 | 105 | 137 |
| Base comprimida | 55 | 55 | 55 | 55 | 143 |
| Round 7 | 138 | 138 | 138 | 138 | 138 |

Entre las secuencias correctas, la respuesta final falló en 32 tareas para BF16, 88 para la base comprimida y 0 para Round 7. En una muestra separada de PopQA, el paquete obtuvo 52/320 exactas frente a 57/320 del paquete joint +96 anterior.

## Requisitos de hardware

- VRAM estimada: el paquete de inferencia suma 13,65 GB en disco; con overhead de contexto y servidor, se recomienda al menos 16-18 GB de VRAM libre en GPU.
- GPU recomendadas: H100 (configuración de referencia del autor); A100 40/80 GB; RTX 4090 (24 GB) debería ser suficiente para la configuración documentada.
- GPU de consumo: cabe en RTX 4090 y previsiblemente en RTX 3090 (24 GB); en tarjetas de 16 GB el margen es ajustado y no está validado por el autor.
- Despliegue: llama.cpp build b13004 con `llama-server`, carga de los dos adaptadores con `--lora-scaled`, `--jinja`, `--reasoning off`, `--ctx-size 4096`, `--parallel 1`, `--ubatch-size 512`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión exacta (164 flujos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-halo-round7 | 35B totales / 3B activos | 4096 | 138/164 | Apache 2.0 | GGUF + LoRA en HF |
| Qwen4-35B-A3B BF16 sin adaptar | 35B / 3B | no disponible | 105/164 | Apache 2.0 | HF |
| Base comprimida (IQ4_XS) | 35B / 3B | 4096 | 55/164 | Apache 2.0 | GGUF en HF |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación es sintético, en inglés y reutilizado; las repeticiones greedy miden estabilidad sobre esas mismas peticiones, no generalización.
- El recuerdo factual abierto es débil: 52/320 en PopQA frente a 57/320 del paquete anterior.
- La corrección de formulación puede suprimir calificadores útiles en la respuesta.
- Es imprescindible validar nombres de herramientas y argumentos antes de despachar llamadas; el modelo no aporta comprobaciones de autorización ni permisos de ejecución.
- Round 7 completó 5 secuencias de herramientas correctas menos que la base comprimida, aunque con 0 fallos de respuesta final entre las correctas.
- Los tensores compuestos requieren la convención de composición y exportación del autor; cargarlos como PEFT uniforme da escalados erróneos.
- Solo se documenta soporte de inglés; no hay evidencia de capacidades multilingües.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Uso comercial permitido por Apache 2.0, pero sin garantías del autor sobre robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felirami/qwen4-halo-round7
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Informe técnico (Space): https://huggingface.co/spaces/felirami/qwen4-35b-a3b-halo
- Código y puntuaciones: https://github.com/felirami/halo/tree/work/competition/qwen4
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/felirami/qwen4-halo-round7-training
- Puntuaciones por semilla: https://github.com/felirami/halo/blob/work/competition/qwen4/round7_scores.json
- Guía de evaluación: https://github.com/felirami/halo/tree/work/competition/qwen4#score-the-models
- GSQ-RCO (proyecciones de expertos): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/0742705378427bf2655f4cfbbfa4cc1a03d37a97
- Conversión BF16 de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c
- Framework Halo: https://github.com/whitecircle/halo/commit/b9da225f323f6deb8153d9db6b7fc401abca8b73
- llama.cpp: https://github.com/ggml-org/llama.cpp/commit/a105b192467c08611c1a00aec4f322bb947275ee
