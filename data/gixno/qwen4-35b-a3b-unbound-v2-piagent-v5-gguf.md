# gixno/Qwen4-35B-A3B-Unbound-v2-PiAgent-v5-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-v2-PiAgent-v5-GGUF es un GGUF publicado por el usuario gixno que resulta de fusionar in-place un adaptador LoRA (Pi-Agent v5.0, rango 8) sobre el modelo base Qwen4-35B-A3B-Unbound v2.0, ambos de la familia Qwen4 en arquitectura MoE. El repositorio solo distribuye la primera de las dos shards del Q4_K_S (21,71 GB); la segunda (tabla PLE / n-gram, 38,15 GB en BF16) debe descargarse de los repositorios oficiales de unsloth o nokeepai.

La fusión se aplica sobre 250 tensores densos (220 en Q8_0 y 30 en F32) mediante parcheo binario exacto con el escalado de llama-export-lora, mientras que los 256 expertos enrutados Q4_K, los embeddings, la cabeza MTP (blk.40) y los metadatos de particionado en dos shards permanecen idénticos byte a byte al modelo base. El objetivo declarado es añadir capacidades de agente de programación (Pi/MCP, tool calling) sin coste adicional de VRAM. Es relevante como ejemplo de pipeline de merge LoRA sobre GGUF cuantizado y de validación A/B reproducible en hardware consumer, aunque el modelo no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4, con GDN linear attention, GQA full attention y shared experts); no se detalla la arquitectura exacta más allá de la model card |
| Parametros totales | 35B (según nomenclatura del modelo) |
| Parametros activos | 3B (según nomenclatura estándar Qwen MoE; no confirmado en la model card) |
| Longitud de contexto | no disponible (se menciona "PolyStrata 131K BasinKV" en las pruebas, no confirmado como límite oficial) |
| Tipos de cuantizacion | Q4_K_S (GGUF, shard 1); expertos enrutados en Q4_K; tensores densos objetivo en Q8_0/F32; shard 2 BF16 (PLE / n-gram) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (shard 1 de 2, 21,71 GB); requiere una shard 2 separada de 38,15 GB en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de la familia Qwen4 con 35B parámetros totales y 3B activos, que combina GDN linear attention, GQA full attention y shared experts, además de una cabeza MTP (Multi-Token Prediction) en la capa blk.40. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF/DPO.

La variante PiAgent v5.0 se obtiene mediante un merge LoRA in-place de rango 8 (r=8, alpha=16, "spectral-denoising soup" en F16) aplicado a 250 tensores densos con escalado exacto de llama-export-lora (2,0 para proyecciones no fusionadas y 1,0 para las fusionadas GDN). El resultado verificado presenta una mediana de `||dW|| / ||W|| = 0,79 %` (rango 0,29 %–2,04 %), 0 NaN/Inf, layout de cabeza GDN alineado con la base (fila 37 == 0,0) y una tasa de aceptación del draft MTP de 75,8 % frente al 70,6 % del original en PolyStrata.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 35B con 3B activos, adecuado para ejecución local con cuantización Q4.
- Tool calling y function calling, orientado a agentes de programación Pi y servidores MCP.
- Razonamiento multi-paso y uso de agentes, con soporte de decodificación especulativa mediante la cabeza MTP del modelo base.
- Capacidad multilingüe no documentada; las pruebas mencionan casos en árabe (saudí/baha) y aviación FAA ATA, pero no se ofrece una lista oficial de idiomas.
- Herramientas de seguridad "Unbound", según los casos de prueba A/B mencionados en la model card.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Agente de programación integrado en herramientas Pi/MCP: el modelo acepta tool calling y function calling, y las pruebas reportadas cubren 5/5 casos Pi+MCP, por lo que puede usarse como agente de edición y ejecución de código.
- Asistente de desarrollo en terminal o IDE con contexto medio-largo: la arquitectura MTP acelera la decodificación (~49–58 tok/s en RTX A3000) y reduce tokens de razonamiento, lo que resulta útil para ciclos interactivos de refactorización.
- Generación de código en pipelines CI/CD con validación determinista: con temperatura 0 y 10/10 de tasa de aprobación en los casos de prueba, es viable en tareas reproducibles de generación de tests o parches.
- Atención técnica multilingüe en árabe y contextos de aviación (normativa FAA ATA), aprovechando los casos A/B reportados; requiere validación adicional por no haber lista oficial de idiomas.
- Investigación en seguridad y red-teaming con las herramientas Unbound incluidas en el nombre del modelo; útil para evaluación local de agentes en entornos controlados.
- Evaluación de pipelines de merge LoRA sobre GGUF cuantizado: el modelo sirve como banco de pruebas para comparar estrategias de fusión con métricas de norma relativa y aceptación MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una verificación A/B pareada (temperatura 0) en RTX A3000 de 6 GB con PolyStrata 131K BasinKV:

| Metrica | Stock | PiAgent v5.0 | Variacion |
|---|---|---|---|
| Tasa de acierto (10 casos, incl. 5 Pi+MCP) | 10/10 | 10/10 | = |
| Tokens de salida | 4.117 | 3.068 | -25,5 % |
| Tiempo de pared | 96,9 s | 78,2 s | -19,3 % |
| Velocidad de decodificacion | no detallada | ~49–58 tok/s | no disponible |
| Aceptacion MTP | 70,6 % | 75,8 % | +5,2 pp |
| Expertos en VRAM | 809 | 809 | idéntico |

## Requisitos de hardware

- VRAM: no se indica el total exacto; con shard 1 de 21,71 GB Q4_K_S y shard 2 BF16 de 38,15 GB, el consumo sería alto si la shard 2 se carga sin cuantizar. Los 809 expertos usando VRAM en el caso de prueba sugieren un esquema de offload con expertos en memoria de vídeo y el resto en RAM.
- GPU recomendada: probado en RTX A3000 de 6 GB con offload; para cargar ambos shards completos se necesitaría hardware con decenas de GB de VRAM (no especificado).
- Cabe en GPU consumer sólo con offload o esquemas mixtos muy ajustados; no se confirma un umbral mínimo de VRAM.
- Opciones de despliegue: llama.cpp / GGUF compatible con llama-export-lora y decodificación MTP; el autor menciona PolyStrata 131K BasinKV, pero no detalla integración con vLLM, Ollama o TGI.
- Latencia y throughput estimados: ~49–58 tok/s en RTX A3000 6 GB con el esquema probado por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gixno/Qwen4-35B-A3B-Unbound-v2-PiAgent-v5-GGUF | 35B total / 3B activos (MoE) | no disponible | A/B propio: 10/10 acierto, -19,3 % tiempo vs stock | apache-2.0 | 0 descargas, 0 likes; requiere shard 2 externa |
| nokeepai/Qwen4-35B-A3B-Unbound-GGUF (v2.0) | 35B/3B MoE | no disponible | referência stock de la comparación | no disponible en la model card | base declarado; disponible en HF |
| jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA v5.0 | adaptador LoRA (r=8) | no disponible | depende del base | no disponible | disponible en HF |
| unsloth/Qwen4-35B-A3B-GGUF (base Qwen4) | 35B/3B MoE | no disponible | no disponible | apache-2.0 (según el repositorio del modelo; no confirmado) | disponible en HF, proveedor recomendado de la shard 2 |

## Limitaciones y advertencias

- El repositorio solo contiene la shard 1; sin la shard 2 (PLE/N-gram) de nokeepai o unsloth el modelo no es funcional como archivo GGUF completo.
- Los datos de evaluación son del propio autor en un caso único (10 pruebas, temperatura 0) y no equivalen a benchmarks estandarizados.
- No se documentan los idiomas soportados ni el contexto máximo objetivo; el "131K BasinKV" corresponde al esquema de prueba, no a un dato oficial.
- Riesgo de alucinación propio de modelos sin RLHF/DPO documentado; la model card no indica alineamiento por retroalimentación humana.
- Sesgos y seguridad: el nombre "Unbound" y el caso de seguridad no aclaran si existen filtros; no se aportan detalles.
- Licencia apache-2.0 en el repositorio, sin confirmación de los términos de las piezas derivadas (base y LoRA) más allá de lo declarado.
- Repositorio sin descargas ni likes: sin validación de la comunidad, su uso productivo requiere pruebas propias.
- El comportamiento de "tool calling" y agente depende del runtime (Pi/MCP) y de la plantilla de chat; no documentada aquí.

## Enlaces

- Modelo: https://huggingface.co/gixno/Qwen4-35B-A3B-Unbound-v2-PiAgent-v5-GGUF
- Base (Unbound) GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Adaptador LoRA Pi-Agent: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Shard 2 base BF16 (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
