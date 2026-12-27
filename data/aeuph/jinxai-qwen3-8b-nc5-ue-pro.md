# AEUPH/jinxai-qwen3-8b-nc5-ue-pro

## Resumen

JINXAI NC5-UE-Pro es una cuantización agresiva de Qwen/Qwen3-8B publicada por el usuario AEUPH. Reduce el peso original en FP16 de 15,26 GB a 6,07 GB (factor 2,51x) mediante un esquema propio denominado "NC5-UE-Pro": mantiene un 2 % de pesos "super-borde" sin cuantizar en FP16 y empaqueta el resto de capas lineales en 4 bits, con una media de 4,645 bits por peso (bpw) en capas lineales. El objetivo es ofrecer el modelo de 8.000 millones de parámetros de Qwen3 en un formato más manejable para GPU de consumo, con pérdida de calidad medida (coseno medio de 0,9953 frente al FP16).

El release incluye los pesos en `model.nc5ue_pro.safetensors` y un script de carga (`nc5_ue_pro_loader.py`) necesario para desempaquetar la cuantización, ya que el formato no es compatible con librerías estándar como transformers o llama.cpp sin ese loader. La model card solo documenta métricas de perplejidad en un corpus fijo de seis textos, no benchmarks de tareas como MMLU o HumanEval.

Es relevante para desarrolladores que necesiten ejecutar Qwen3-8B con menor huella de VRAM o disco y estén dispuestos a integrar un formato de cuantización no estándar y con verificación limitada. El proyecto se enmarca en una familia de publicaciones de AEUPH (jinxai, eisen-nc7, gateway MCP) y la licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-8B) |
| Parametros totales | ~8.000 millones (modelo base Qwen3-8B; cifra exacta no disponible) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen3-8B suele soportar contexto largo, pero no se documenta aqui) |
| Tipos de cuantizacion | NC5-UE-Pro: 2 % de pesos en FP16 sin cuantizar (edges) + 4 bits empaquetados en capas lineales (4,645 bpw medio) |
| Idiomas soportados | no disponible (la model card no lista idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con empaquetado propio, requiere `nc5_ue_pro_loader.py` |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es un derivado cuantizado de Qwen/Qwen3-8B, un transformer decoder-only de aproximadamente 8.000 millones de parámetros. La contribución de AEUPH es el esquema de compresión NC5-UE-Pro, que selecciona un 2 % de pesos "borde" (super-pesos) según el criterio `|w|` y los mantiene en FP16 sin recortar (retención de outliers del 100 %, medida como 1,0), mientras que el resto de pesos de capas lineales se empaqueta en 4 bits. El `lm_head` no se cuantiza.

El procedimiento de medición documentado usa RTN zero-shot con selección de edges ponderada por `|w| * activation_L2` en un corpus de seis textos fijos (2.837 bytes UTF-8, 423 tokens, sin plantilla de chat, en NVIDIA A16). La propia model card advierte de que los pesos publicados empaquetan los edges solo por `|w|`, por lo que el rendimiento desplegado puede diferir ligeramente del medido en perplejidad. No se documenta entrenamiento adicional, RLHF, DPO ni datos de ajuste.

## Capacidades

- Generacion de texto en el pipeline `text-generation`, con etiqueta `conversational`.
- Hereda las capacidades del modelo base Qwen3-8B, pero la model card no enumera tareas concretas verificadas en este derivado.
- Soporte de MCP declarado en las etiquetas (`mcp`), con enlaces a un gateway MCP y un Agent Studio del autor; no se detalla el mecanismo de integracion.
- No se documentan capacidades de vision, audio, tool calling o modo de razonamiento (etiquetas think) en la informacion proporcionada.
- Capacidades multilingues no documentadas.

## Casos de uso

- Inferencia local en GPU de consumo: con 6,07 GB de pesos, el modelo cabe en tarjetas de 8-12 GB de VRAM y permite ejecutar un Qwen3-8B comprimido en equipos domésticos, siempre que se integre el loader de desempaquetado.
- Prototipos de agentes conversacionales: la etiqueta `conversational` y la integracion MCP documentada permiten conectar el modelo a un gateway MCP para pruebas de agentes en un entorno de desarrollo.
- Experimentos de investigación sobre cuantización: el repositorio sirve como referencia reproducible de un esquema de cuantización no uniforme con outliers en FP16, con métricas de coseno y perplejidad publicadas.
- Evaluación comparativa de derivados de Qwen3-8B: útil para investigadores que quieran medir la degradación de un modelo de 8B cuantizado a ~4,6 bpw frente a formatos estándar.
- Despliegue en entornos con disco limitado: el paquete de 6,5 GB del repositorio reduce el coste de almacenamiento y transferencia frente a los 15,26 GB en FP16.
- Estudios de robustez a la cuantización: la retención del 100 % de outliers permite analizar cómo afecta el recorte de pesos a tareas sensibles a los super-pesos.
- Integración en un Agent Studio para demos: el Space del autor apunta a un uso demostrativo de agentes con este modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card (perplejidad en corpus de seis textos, FP16, 423 tokens, NVIDIA A16, sin plantilla de chat):

| Regimen | bpw | PPL | BPB | Top-1 vs FP16 | Top-5 vs FP16 | KL vs FP16 |
|---|---:|---:|---:|---:|---:|---:|
| FP16 baseline | 16,00 | 53,12 | 1,525 | 100,0 % | 100,0 % | 0,000 |
| NC5_UE_Pro_2pctEdge_4bBulk_4.64b | 4,64 | 57,64 | 1,556 | 82,0 % | 98,6 % | 0,128 |

Métricas adicionales declaradas: similitud coseno media de 0,995336, retención de outliers de 1,0 (100 %) y reducción de tamaño de 15,26 GB a 6,07 GB (2,51x). No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6-7 GB solo para los pesos (6,07 GB en disco) más caché KV y overhead; el modelo base Qwen3-8B en FP16 requiere unos 16 GB.
- GPU recomendadas: NVIDIA A16 fue la usada en las mediciones de perplejidad; también es viable en GPUs consumer de 8-12 GB o superiores (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) si el loader permite cargar los pesos.
- Cabe en GPU consumer de 8 GB o más con margen ajustado; en 6-8 GB conviene verificar el overhead de activaciones y contexto.
- Opciones de despliegue: el loader proporcionado (`nc5_ue_pro_loader.py`) no garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI; no se documenta soporte para esas herramientas.
- Latencia y throughput: no disponibles.
- Requiere hardware NVIDIA y el script de desempaquetado para ejecutar el modelo, según la documentation del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEUPH/jinxai-qwen3-8b-nc5-ue-pro | ~8B, cuantizado a 4,645 bpw | no disponible | PPL 57,64 (vs 53,12 FP16) en corpus de 6 textos | Apache 2.0 | HF, requiere loader propio |
| Qwen/Qwen3-8B (FP16) | ~8B | no disponible en la info | PPL 53,12 en el mismo protocolo | Apache 2.0 (segun tag del derivado) | HF, formatos estándar |
| Otros derivados cuantizados de Qwen3-8B | ~8B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Formato de cuantización no estándar: requiere el script `nc5_ue_pro_loader.py` y no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni con la librería transformers por sí sola.
- Advertencia del autor: el cálculo de perplejidad empaquetó los edges ponderados por activación, mientras que los pesos publicados usan solo `|w|`, por lo que el rendimiento real puede diferir del reportado.
- Degradación medible: PPL de 57,64 frente a 53,12 en FP16 y Top-1 del 82,0 % frente a FP16, lo que implica pérdida de precisión en predicciones top-1.
- Corpus de evaluación muy pequeño (6 textos, 423 tokens, sin plantilla de chat), por lo que las métricas no son extrapolables a tareas reales.
- No hay benchmarks de tareas (MMLU, HumanEval, GSM8K), ni datos de idiomas, ni pruebas de alucinación o sesgos.
- La licencia Apache 2.0 se declara en las etiquetas, pero conviene verificar la licencia del modelo base Qwen3-8B antes de uso comercial.
- Riesgo de alucinación y sesgos heredados de Qwen3-8B, no evaluados en este release.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia comunitaria de uso.
- Verificar el checksum SHA-256 (`8ab45d21fc5fdefbd20bb03e6d28f4e30a213f9df897a779978bc64e3699b0c1`) tras la descarga del archivo `model.nc5ue_pro.safetensors`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AEUPH/jinxai-qwen3-8b-nc5-ue-pro
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Agent Studio (Space): https://huggingface.co/spaces/AEUPH/jinxai-nc5-ue-pro-agent-studio
- Benchmarks GPU verificados: https://mcp.dubwarz.live/benchmarks
- Gateway MCP 2.0: https://mcp.dubwarz.live/MCP
