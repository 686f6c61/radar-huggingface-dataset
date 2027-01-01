# luxfi/zen6-nano-4b

## Resumen

Zen 6 Nano 4B · Lux Edition es una redistribución cuantizada del modelo multimodal `zenlm/zen6-nano-4b`, publicada por luxfi para su uso en nodos L0/L1 de Lux Network, con atestación post-cuántica e inferencia verificable on-chain. El paquete se distribuye en formato GGUF e incluye el modelo de lenguaje, dos proyectores de visión alternativos y un drafter especulativo BF16 (DFlash2). El modelo es conversacional y acepta entradas de imagen y texto (`image-text-to-text`).

El núcleo es un modelo de aproximadamente 782 millones de parámetros reales almacenados (pese a la denominación comercial «4B», que corresponde al modelo base), cuantizado con el formato ternario PTQ1_0 a 1,75 bits por peso. De los 426 tensores del modelo de lenguaje, 201 están en PTQ1_0 y los 225 restantes permanecen en FP32, lo que explica el tamaño total del repositorio de 3,6 GB. El repositorio también incluye un informe de evaluación (`eval_report.json`), aunque la model card no reproduce resultados numéricos.

La relevancia de esta edición está en su orientación a despliegue en red soberana y agentes: los tags incluyen `mcp`, `tool-calling` y `agentic`, y el runtime debe soportar obligatoriamente el formato PTQ1_0 para cargar el modelo de lenguaje. La licencia Apache-2.0 permite su integración en producción sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + proyector de visión); detalles internos no disponibles |
| Parametros totales | 782.004.736 (metadatos del Hub); denominación comercial «4B» del modelo base |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 ternario (1,75 bpw) para 201 tensores; FP32 para 225 tensores; BF16 y Q8_0 en el proyector de visión; BF16 en el drafter especulativo; MLX 4-bit en el paquete separado `zenlm/zen6-nano-4b-mlx` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (LLM, mmproj BF16 y Q8_0, drafter BF16) |

## Arquitectura y entrenamiento

El modelo de lenguaje se distribuye como GGUF cuantizado de forma mixta: 201 tensores en formato ternario PTQ1_0 (aproximadamente 1,75 bits por peso) y 225 tensores en FP32, con un tamaño de 949.550.144 bytes para el fichero del LLM. El componente de visión usa un proyector multimodal (mmproj) disponible en dos variantes, BF16 (675.569.344 bytes) y Q8_0 (366.894.784 bytes). Adicionalmente se incluye un drafter especulativo DFlash2 en BF16 (1.575.278.432 bytes) para acelerar la decodificación mediante decodificación especulativa.

El modelo del que deriva es `zenlm/zen6-nano-4b` (relación `finetune`), del ecosistema Zen LM de Hanzo AI. No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, las técnicas de alineamiento (RLHF, DPO u otras) ni las innovaciones arquitectónicas internas en la información disponible. La model card indica que la certificación de formato emparejado («paired-format certification») permanece sin verificar.

## Capacidades

- Generación de texto conversacional multi-turno con pipeline `image-text-to-text`.
- Comprensión de imágenes mediante el proyector de visión (mmproj), disponible en dos precisiones para ajustar memoria y calidad.
- Tool calling y function calling, con tags explícitos `tool-calling` y `mcp`.
- Soporte para flujos agenticos de varios pasos (`agentic`), integrable con servidores MCP.
- Decodificación especulativa opcional mediante el drafter BF16 DFlash2, que acelera la generación al reducir el número de pasos del modelo principal.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Modo de razonamiento explícito: no disponible en la documentación.
- Verificación e integridad: el repositorio incluye SHA256SUMS para validar cada fichero descargado.

## Casos de uso

- Agentes con herramientas (tool calling) en entornos MCP: el modelo está etiquetado explícitamente como `mcp` y `tool-calling`, por lo que puede servir como núcleo de un agente que invoque APIs, funciones locales o herramientas del protocolo MCP en arquitecturas de varios pasos.
- Atención al cliente multimodal: el soporte `image-text-to-text` permite que el agente reciba capturas, fotos de producto o documentos escaneados junto con el texto de la conversación, con un coste de memoria de aproximadamente 1 GB para el LLM.
- Inferencia verificable en nodos L0/L1 de Lux Network: la redistribución está pensada para ser ejecutada por nodos con atestación post-cuántica y verificación on-chain, con la lista SHA256SUMS como garantía de integridad del paquete.
- Despliegue en dispositivos de borde o entornos con memoria limitada: el LLM en PTQ1_0 ocupa menos de 1 GB, y el proyector Q8_0 añade unos 367 MB, lo que permite ejecutar el conjunto en GPUs de consumo modestas o en CPU con GGUF en llama.cpp.
- Aceleración de latencia con decodificación especulativa: el drafter DFlash2 BF16 permite reducir la latencia en producción cuando el tiempo de primera respuesta o los tokens por segundo son críticos.
- Prototipado rápido de asistentes de visión: el modelo puede integrarse en pipelines de extracción de información de imágenes (facturas, tickets, capturas de pantalla) para clasificación o respuesta estructurada mediante function calling.
- Validación de linaje y reproducibilidad de modelos: la inclusión de `base_model`, SHA256SUMS y la referencia al commit permiten auditar la procedencia del modelo en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio adjunta un `eval_report.json` con la evaluación, pero los valores numéricos no están reproducidos en la model card.

## Requisitos de hardware

- LLM (PTQ1_0): ~950 MB en disco; con los tensores FP32 incluidos, la VRAM residente estimada es ligeramente superior al tamaño del fichero, en torno a 1 GB.
- Proyector de visión Q8_0: ~367 MB adicionales; versión BF16: ~676 MB.
- Drafter especulativo DFlash2 BF16: ~1,58 GB adicionales (opcional, solo si se activa decodificación especulativa).
- Conjunto completo (LLM + mmproj Q8_0 + drafter): ~2,9 GB; sin drafter: ~1,3 GB.
- GPU recomendadas: coincide en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 y en GPU de datacenter (A100, H100) sin problemas; también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y runtimes GGUF compatibles con el formato PTQ1_0 (requisito obligatorio del runtime). El paquete MLX separado cubre Apple Silicon.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de compatibilidad: el runtime debe soportar PTQ1_0; vLLM, TGI u Ollama solo funcionan si la versión instalada reconoce ese formato.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks del modelo ni de datos de modelos comparables en la información proporcionada. La única comparación documentada es con el propio modelo base `zenlm/zen6-nano-4b` (FP original) y con el paquete MLX de 4 bits (`zenlm/zen6-nano-4b-mlx`), que ofrece mayor precisión a costa de ocupar más memoria.

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| luxfi/zen6-nano-4b (esta edición) | 782 M reales; 1,75 bpw en PTQ1_0 | no disponible | GGUF + mmproj + drafter | Apache-2.0 |
| zenlm/zen6-nano-4b (base) | no disponible | no disponible | no disponible | Apache-2.0 |
| zenlm/zen6-nano-4b-mlx | no disponible | no disponible | MLX 4-bit | no disponible |

## Limitaciones y advertencias

- La cuantización ternaria PTQ1_0 (1,75 bpw) implica una pérdida de precisión significativa frente al modelo base; no hay métricas publicadas que cuantifiquen la degradación.
- El runtime debe soportar el formato PTQ1_0; herramientas que no lo reconozcan no podrán cargar el fichero del LLM.
- La certificación de formato emparejado no está verificada según la model card, lo que limita la garantía de correspondencia exacta con el modelo base.
- No se han publicado benchmarks, contexto máximo ni idiomas soportados; la evaluación empírica recae en el usuario.
- Riesgo de alucinación no cuantificado: al no haber datos de evaluación, conviene validar en dominios sensibles.
- La redistribución está orientada a nodos Lux Network; aunque la licencia es Apache-2.0, la integración con la infraestructura de verificación y atestación de Lux Network puede requerir software específico no incluido en el repositorio.
- Los modelos cuantizados de pequeño tamaño suelen presentar sesgos heredados del dataset de entrenamiento original; no hay documentación sobre composición de datos ni mitigaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luxfi/zen6-nano-4b
- Modelo base: https://huggingface.co/zenlm/zen6-nano-4b
- Paquete MLX 4-bit: https://huggingface.co/zenlm/zen6-nano-4b-mlx
- Checksums SHA256: https://huggingface.co/zenlm/zen6-nano-4b/raw/main/SHA256SUMS
- Licencia Apache-2.0: https://huggingface.co/zenlm/zen6-nano-4b/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen6-nano-4b/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Lux Network: https://lux.network
- Zoo Labs Foundation: https://zoo.ngo
