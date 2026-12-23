# goodmai/MiniCPM5-15B-A2.5B-PV-MACaQ-3bit-Affine-MLX

## Resumen

MiniCPM5-15B-A2.5B-PV-MACaQ-3bit-Affine-MLX es un checkpoint cuantizado del modelo base `openbmb/MiniCPM5-15B-A2.5B` (arquitectura MoE con 15B parámetros totales y 2,5B activos) preparado por el usuario goodmai para ejecutarse en Apple Silicon mediante MLX. La cuantización emplea el esquema PV-MACaQ, una técnica de cuantización post-entrenamiento con asignación mixta de bits: 3 bits para los expertos MoE, 4 bits para las capas densas y 6 bits para embeddings y cabeza de salida, con `group_size=64` y `hadamard_block=64`.

El resultado es un checkpoint de 6,93 GB que reduce de forma sustancial el peso del modelo original para hacerlo viable en equipos con memoria unificada de Apple Silicon. La model card reporta una SQNR media de 19,86 dB en 277 módulos PV-MACaQ, con 15,45 dB en los expertos MoE de 3 bits y 33,00 dB en embeddings/cabeza de 6 bits. Está pensado para servir localmente a través de la herramienta Basalt, que expone APIs compatibles con OpenAI, Anthropic y MCP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), formato MLX |
| Parametros totales | 15B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | 2,5B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit MoE experts / 4-bit dense / 6-bit embed+head, group_size=64, hadamard_block=64 (PV-MACaQ Affine) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica que cada repositorio lleva su propia licencia de pesos) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es `openbmb/MiniCPM5-15B-A2.5B`, un modelo de mezcla de expertos con 15B parámetros totales y 2,5B activos por token. Este checkpoint concreto no ha sido reentrenado: es una cuantización post-entrenamiento del modelo base realizada con el esquema PV-MACaQ (Affine) implementado en la herramienta Basalt. La asignación de bits es heterogénea por tipo de módulo: los expertos MoE se cuantizan a 3 bits, las capas densas a 4 bits y los embeddings junto con la cabeza de salida a 6 bits, con bloques Hadamard de 64 y grupos de cuantización de 64.

La model card reporta métricas de fidelidad de la cuantización: SQNR media de 19,86 dB sobre 277 módulos PV-MACaQ, con 15,45 dB en MoE 3-bit, 21,55 dB en densas 4-bit, 33,00 dB en embed/head 6-bit y un mínimo de 15,44 dB. No se ha publicado información sobre el dataset de entrenamiento del modelo base, ni sobre procesos de RLHF/DPO, ni sobre innovaciones técnicas adicionales en esta información.

## Capacidades

- Generación de texto y razonamiento (capacidades heredadas del modelo base MiniCPM5-15B-A2.5B; no detalladas en la información disponible).
- Ejecución local en Apple Silicon mediante MLX.
- Servido local con API compatible con OpenAI (`/v1/*`), API compatible con Anthropic (`/v1/messages`) y soporte MCP mediante Basalt.
- Capacidad de tool calling / function calling a través de la capa de servido MCP de Basalt (no se detallan capacidades nativas del modelo).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión, audio o modo thinking: no disponibles.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el checkpoint de 6,93 GB cabe en equipos con memoria unificada de 16 GB o superior, permitiendo ejecutar un MoE de 15B en local sin GPU dedicada.
- Prototipado de agentes con MCP: Basalt expone un servidor MCP (`basalt serve --mcp`), lo que permite conectar el modelo a herramientas locales en flujos de agentes multi-paso.
- Sustitución local de APIs OpenAI/Anthropic: la compatibilidad con `/v1/*` y `/v1/messages` permite apuntar clientes existentes al servidor local sin cambiar el código de integración.
- Evaluación de cuantización: útil como caso de estudio para medir el impacto de PV-MACaQ con asignación mixta de bits (3/4/6) sobre un MoE, usando las métricas SQNR publicadas como referencia.
- Inferencia offline en entornos sin conectividad: al ejecutarse completamente en local, sirve para escenarios con requisitos de privacidad o sin acceso a red.
- Desarrollo y pruebas de pipelines de servido: el comando `basalt serve --model ... --rest` facilita levantar un endpoint REST local para pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la fidelidad de cuantización (SQNR) descrita en la sección de arquitectura.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 6,93 GB en disco; la inferencia requiere además la caché KV y buffers de activación, por lo que se recomienda al menos 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M-series) con MLX. No está diseñado para GPUs NVIDIA/AMD.
- Cabe en consumer GPU: sí, en equipos Apple Silicon con memoria unificada suficiente (16 GB o más).
- Opciones de despliegue: Basalt (`basalt serve --model goodmai/MiniCPM5-15B-A2.5B-PV-MACaQ-3bit-Affine-MLX --rest`) sobre Apple Silicon con Swift 6.4 / MLX. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/MiniCPM5-15B-A2.5B-PV-MACaQ-3bit-Affine-MLX | 15B totales / 2,5B activos (no verificado) | no disponible | no disponible | safetensors MLX (cuantizado 3/4/6-bit) | Hugging Face, 134 descargas |
| openbmb/MiniCPM5-15B-A2.5B (modelo base) | 15B totales / 2,5B activos | no disponible | no disponible | no disponible | Hugging Face |
| Otros checkpoints cuantizados del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas de terceros en cuanto a rendimiento, contexto o licencia.

## Limitaciones y advertencias

- La cuantización a 3 bits en los expertos MoE introduce pérdida de precisión (SQNR de 15,45 dB), lo que puede degradar la calidad de generación frente al modelo base sin cuantizar.
- El checkpoint está restringido a Apple Silicon y a la librería MLX; no es portable a otros backends sin reconversión.
- La licencia de los pesos no está especificada en este repositorio; la model card advierte de que cada repositorio lleva su propia licencia, por lo que debe verificarse la del modelo base antes de uso comercial.
- El recuento de parámetros no está verificado en la información proporcionada; no deben inferirse tamaños de pesos o VRAM a partir de él.
- No hay datos sobre sesgos, idiomas soportados, longitud de contexto ni riesgo de alucinación.
- La herramienta de servido (Basalt) está en versión v0.23.0, por lo que su madurez para producción no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/MiniCPM5-15B-A2.5B-PV-MACaQ-3bit-Affine-MLX
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
