# hanzoai/zen8

## Resumen

Zen 8 Genesis BF16 (repositorio `hanzoai/zen8`) es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Hanzo AI, Inc. (San Francisco) junto con la Zoo Labs Foundation (501(c)(3)), y distribuido como edición empresarial y agéntica derivada del checkpoint canónico `zenlm/zen8`. Se publica como checkpoint de entrenamiento en BF16 de 16 bits, con un total declarado de 56.823.261.843 parámetros en el Hub.

La arquitectura es un MoE híbrido multimodal con 256 expertos enrutados y 8 activos por token, más una capa PLE (`ple_layer_ids = [2]`), y declara hasta 1.048.576 posiciones máximas en su `config.json`. El peso total en disco es de 113,7 GB en el repositorio del Hub (105,86 GiB incluyendo el artefacto complementario de recurrencia `zen7_loop_weights.safetensors`), repartido en 33 shards `.safetensors`.

Su relevancia radica en que introduce un marco explícito de evaluación separada en tres pistas (`weight_only`, `system_track` y `adaptive_zen8`) y un esquema de evolución federada opcional sobre `zoo.network`, con atestación post-cuántica ML-DSA-65 y agregación tolerante a bizantinos, lo que lo sitúa en la intersección de modelos MoE grandes, aprendizaje continuo y entrenamiento distribuido verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido multimodal (256 expertos enrutados, 8 activos por token, `ple_layer_ids = [2]`) |
| Parametros totales | 56.823.261.843 (según metadatos del Hub) |
| Parametros activos | 8 expertos activos por token; número absoluto de parámetros activos no disponible |
| Longitud de contexto | 1.048.576 posiciones máximas declaradas en `config.json` |
| Tipos de cuantizacion | Checkpoint publicado en BF16; el autor referencia `zenlm/zen8-mlx-4bit` para Apple Silicon y despliegue cuantizado con `.plebank` y 1-bit `BitDelta` en la pista adaptativa |
| Idiomas soportados | Inglés (`en`), chino (`zh`) y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | `.safetensors` (33 shards indexados) + artefacto complementario de recurrencia `.safetensors` y `loop_manifest.json` |

## Arquitectura y entrenamiento

Zen 8 Genesis es un modelo de mezcla de expertos (MoE) híbrido con capacidad multimodal de entrada imagen-texto y salida texto. El checkpoint canónico se etiqueta como `qwen4_moe` en los tags del Hub y declara 256 expertos enrutados con 8 activos por token, además de una capa PLE (`ple_layer_ids = [2]`) y un máximo de 1.048.576 posiciones. El repositorio incluye un artefacto de bucle de recurrencia (`extras/zen7_loop_weights.safetensors` y `extras/loop_manifest.json`) que acompaña a los pesos principales y que se asocia a la pista adaptativa.

El entrenamiento declarado parte del linaje `zenlm/zen7-35b-a3b` (Zen 7 → Zen 8 Genesis) y el repositorio se presenta como un `finetune` sobre `zenlm/zen8`. Los tags incluyen `rlvr` y `federated-evolution`, lo que indica refuerzo con recompensas verificables y un mecanismo de evolución federada opcional. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; tampoco se especifican innovaciones como decodificación especulativa, aunque el autor menciona que las comparaciones emparejadas mantienen idénticos los ajustes de decodificación especulativa.

La evaluación se organiza en tres pistas no intercambiables según HIP-0311: `weight_only` (baseline estático sin herramientas externas, con `HMEM=OFF`, `PLE=OFF`, `TTT=OFF`), `system_track` (pesos estáticos más herramientas verificadas, MCP según HIP-0300 y recuperación) y `adaptive_zen8` (runtime adaptativo completo con `HMEM=ON`, `PLE=ON` y `TTT=ON`, más `.plebank` en NVMe-`mmap` y `BitDelta` de 1 bit, sin VRAM adicional declarada para los bancos de memoria adaptativos).

## Capacidades

- Generación de texto conversacional en inglés, chino y multilingüe.
- Entrada de imagen y texto con salida de texto (`image-text-to-text`), apropiado para tareas vision-language.
- Razonamiento de varios pasos y comportamiento agéntico, con pista de evaluación específica (`system_track`) para uso con herramientas.
- Integración con herramientas verificadas y MCP (HIP-0300) para evaluación aumentada por sistema.
- Capacidades de aprendizaje continuo en la pista adaptativa: memoria adaptativa (`HMEM`), `PLE` y `TTT` activables, con `.plebank` mapeado en NVMe.
- Participación opcional en evolución federada sobre `zoo.network` mediante el stack en Rust `hanzo-evo`, con atestación post-cuántica `ML-DSA-65`.
- Compatibilidad declarada con endpoints (`endpoints_compatible`) y con los runtimes `hanzo-engine` y vLLM.
- No se documenta en la información disponible soporte explícito de audio, ni modo de razonamiento con etiquetas think, ni function calling estándar fuera de la pista MCP.

## Casos de uso

- **Asistencia conversacional de largo alcance:** con hasta 1.048.576 posiciones declaradas, el modelo puede mantener conversaciones o documentos extensos (libros técnicos, expedientes) sin truncar el contexto, algo útil en atención al cliente empresarial con historial largo.
- **Análisis de documentos con imagen y texto:** al ser un modelo `image-text-to-text`, permite extraer información de capturas, diagramas o páginas escaneadas junto con texto asociado, por ejemplo en revisión de facturas o soporte técnico con capturas de pantalla.
- **Evaluación de agentes con herramientas:** la pista `system_track` con MCP y recuperación permite medir el comportamiento del modelo cuando debe invocar herramientas verificadas en flujos de automatización de back-office.
- **Investigación en aprendizaje continuo:** la pista `adaptive_zen8` (`HMEM`, `PLE`, `TTT` y `.plebank` en NVMe) está pensada para experimentar con memoria adaptativa sin añadir VRAM, por ejemplo en dominios privados donde el modelo debe adaptarse a corpus locales.
- **Investigación federada con privacidad:** mediante `hanzo-evo federate --opt-in`, un operador puede contribuir deltas comprimidos y firmados con `ML-DSA-65` sin que los prompts o el código local abandonen su hardware, escenario adecuado para organizaciones con requisitos de soberanía de datos.
- **Despliegue empresarial en la nube de Hanzo:** el modelo está empaquetado para `hanzo.ai`, `api.hanzo.ai` y `hanzo-engine`, lo que facilita servir la edición Hanzo en entornos gestionados con licencia Apache-2.0.
- **Reproducibilidad y auditoría de modelos:** el repositorio publica `SHA256SUMS` y permite fijar `--revision` por SHA de commit, útil para pipelines de validación y auditoría de artefactos en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor enlaza a `zenlm.io/benchmarks` (HIP-0311 SEI v1.0 y RSI Bench), `zenlm.io/witness` y `proofs.hanzo.ai`, pero no se incluyen cifras concretas en la ficha ni en los metadatos del repositorio.

## Requisitos de hardware

- **VRAM estimada en BF16:** los pesos suman 56.823.261.843 parámetros; en BF16 (2 bytes por parámetro) el peso base ronda 113,6 GB, lo que exige al menos 120-130 GB de memoria combinada de GPU para cargar los pesos principales, más overhead de KV cache para el contexto largo.
- **GPUs recomendadas:** no hay recomendaciones oficiales en la información disponible. Por tamaño de pesos BF16, el despliegue requiere nodos con varias A100/H100 (80 GB) o configuraciones equivalentes; no es viable en una única RTX 4090 (24 GB) en BF16.
- **Consumer GPU:** el autor menciona una ruta de inferencia en cuantizado con NVMe-`mmap` `.plebank` y offloading a RAM del host mediante `hanzo-engine` para GPUs con menos de 4 GB o menos de 8 GB de VRAM, pero el checkpoint publicado en este repositorio es BF16 y no es directamente servible en consumer GPU sin cuantizar.
- **Apple Silicon:** el autor remite a `zenlm/zen8-mlx-4bit` para servicio local en Apple Silicon.
- **Opciones de despliegue:** `hanzo-engine serve -m hanzoai/zen8 --port 36900` y `vllm serve hanzoai/zen8 --dtype bfloat16 --trust-remote-code`. No se documentan recetas para llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

No se recogen en la información proporcionada datos de modelos comparables de la misma categoría (MoE multimodal de ~56.000 millones de parámetros). A modo de referencia estructural, se compara únicamente con su propio linaje declarado:

| Modelo | Parámetros totales | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hanzoai/zen8` (Zen 8 Genesis BF16) | 56.823.261.843 | 1.048.576 posiciones máximas declaradas | Imagen-texto-a-texto | Apache-2.0 | HF Hub, hanzo-engine, vLLM |
| `zenlm/zen7-35b-a3b` (linaje declarado) | 35.000 millones con 3B activos según denominación | No disponible | No disponible | No disponible en la información dada | HF Hub |
| `zenlm/zen8` (modelo base canónico) | No disponible | No disponible | No disponible | Apache-2.0 (según el repositorio derivado) | HF Hub |
| `zenlm/zen8-mlx-4bit` | No disponible | No disponible | No disponible | No disponible | HF Hub (MLX 4-bit) |

## Limitaciones y advertencias

- La pista `weight_only` es un baseline estático; las capacidades agénticas y adaptativas que el autor resalta solo se activan con `system_track` o `adaptive_zen8`, por lo que las evaluaciones no son intercambiables entre configuraciones.
- No se han publicado cifras de benchmarks en el repositorio; hasta que se publiquen en `zenlm.io/benchmarks`, no es posible verificar el rendimiento frente a alternativas.
- La ficha describe un repositorio denominado «Public Live Research» con evolución federada opcional: los pesos pueden divergir de la versión canónica en entornos que activen deltas, lo cual afecta a la reproducibilidad si no se fija un `--revision` concreto.
- La evolución federada requiere opt-in y atestación `ML-DSA-65`, pero los detalles de seguridad dependen de la implementación `hanzo-evo` y de la infraestructura de `zoo.network`, no auditados en la información disponible.
- El contexto máximo declarado en `config.json` (1.048.576 posiciones) no implica que el modelo mantenga calidad efectiva en todo ese rango; no se han publicado datos de degradación por longitud.
- Idiomas declarados: inglés, chino y multilingüe; no hay evaluación cuantificada de cobertura multilingüe ni de idiomas distintos de inglés y chino.
- Licencia Apache-2.0 permita uso comercial con las condiciones habituales de atribución y NOTICE; conviene revisar el `NOTICE` para atribuciones de terceros.
- Las referencias del modelo card a diagnósticos (Satori Witness, `Cl(4,1)`, Cayley-Dickson), pruebas formales (`proofs.hanzo.ai`) y términos como «Satori», «HMEM» o «TTT» no están validadas por fuentes independientes en la información disponible y deben tratarse como afirmaciones del autor.
- El repositorio es de reciente creación, sin descargas ni likes registrados en el momento consultado, y con un número de interacciones públicas muy bajo; puede estar sujeto a cambios frecuentes del artefacto.
- No se documentan sesgos conocidos, tasa de alucinación ni métricas de seguridad en la información proporcionada.

## Enlaces

- [Repositorio del modelo en Hugging Face](https://huggingface.co/hanzoai/zen8)
- [Modelo base canónico zenlm/zen8](https://huggingface.co/zenlm/zen8)
- [SHA256SUMS del checkpoint](https://huggingface.co/zenlm/zen8/raw/main/SHA256SUMS)
- [Historial de commits](https://huggingface.co/zenlm/zen8/commits/main)
- [LICENSE](https://huggingface.co/zenlm/zen8/raw/main/LICENSE)
- [NOTICE](https://huggingface.co/zenlm/zen8/raw/main/NOTICE)
- [Zen 8 MLX 4-bit](https://huggingface.co/zenlm/zen8-mlx-4bit)
- [Zen 7-35b-a3b (linaje declarado)](https://huggingface.co/zenlm/zen7-35b-a3b)
- [Zen LM](https://zenlm.io)
- [Benchmarks](https://zenlm.io/benchmarks)
- [Satori Witness Explorer](https://zenlm.io/witness)
- [Pruebas formales](https://proofs.hanzo.ai)
- [Hanzo AI](https://hanzo.ai)
- [zoo.network](https://zoo.network)
- [hanzo.network](https://hanzo.network)
- [Zoo Labs Foundation](https://zoo.ngo)
