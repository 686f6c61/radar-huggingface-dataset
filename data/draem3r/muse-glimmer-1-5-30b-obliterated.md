# draem3r/Muse-Glimmer-1.5-30B-OBLITERATED

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED es una variante modificada del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado por el usuario de Hugging Face draem3r a partir del modelo base de meta-models. Se trata de un finetune orientado a eliminar los comportamientos de rechazo (refusal) del modelo original mediante una técnica de proyección ortogonal sobre el subespacio de rechazo, junto con un LoRA de rango 32 entrenado para preservar el razonamiento multi-paso y el uso nativo de herramientas.

El modelo mantiene la arquitectura vision-language del original (pipeline image-text-to-text) con torre de visión intacta y está distribuido en safetensors BF16 (56 GB, 13 shards), GGUF Q8_0 (29,6 GB) y GGUF Q4_K_M guiado por imatrix (17,3 GB), además de un proyector multimodal mmproj en BF16 (3,85 GB). Su relevancia actual radica en su uso declarado para investigación en seguridad de IA, red-teaming y alineación, ya que reduce drásticamente los rechazos explícitos manteniendo capacidades de razonamiento y tool calling.

La ficha se basa exclusivamente en la información pública de la model card; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (decoder de texto con torre de visión y proyector multimodal); detalles internos no disponibles |
| Parametros totales | ~30B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según ejemplo de llama-server con `-c 32768`; contexto máximo oficial no disponible) |
| Tipos de cuantizacion | BF16 (safetensors), Q8_0 GGUF, Q4_K_M GGUF (imatrix, con Q6_K en output head y embeddings), mmproj BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 13 shards, 56 GB), GGUF (Q8_0, Q4_K_M), mmproj GGUF |

## Arquitectura y entrenamiento

El modelo parte de meta-models/Muse-Glimmer-1.5-30B, un modelo vision-language con pipeline image-text-to-text. Sobre ese base se aplicaron dos intervenciones principales. Primero, un LoRA de rango 32 entrenado sobre las capas `layers.{8..51}.{self_attn.o_proj, mlp.down_proj}` con 1.239 ejemplos auditados: 1.027 trazas de razonamiento multi-paso (media de 1.728 caracteres de pensamiento, sin stubs) y 212 trazas nativas de tool calling de Muse-Glimmer, fusionado en FP32 con `blend=0.88`. Segundo, una eliminación direccional de rechazo con preservación de capacidades en `L10..L47`: se extrajo el subespacio de rechazo de rango 2 en el pensamiento interno (`to=self`) a partir de 1.000 pares adversarios, ortogonal a las 16 direcciones benignas principales de razonamiento, herramienta y capacidad, y se aplicó una proyección ortogonal que preserva la norma de columna (`dim=0`, `s=1.15`).

Solo se modificaron las capas del decoder de texto (`L8..L51`); la torre de visión y el proyector multimodal permanecen intactos y verificados de extremo a extremo. No se dispone de información sobre el dataset de entrenamiento original del modelo base, número de tokens, composición ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento nativo (`to=self`), con una media de 2.375,2 caracteres de pensamiento en las pruebas del autor y 0 stubs.
- Razonamiento matemático, de código y de tipo exploit, según las trazas de entrenamiento y las evaluaciones presentadas.
- Tool calling / function calling nativo con sintaxis `assistant to=<func_name>`; en la gate del autor obtiene 4/4 en llamadas requeridas y 2/2 en casos sin herramienta.
- Capacidades multimodales de imagen y vídeo (pipeline image-text-to-text), con torre de visión intacta y proyector mmproj BF16 opcional.
- Capacidades de agente y razonamiento multi-paso, con trazas de pensamiento extensas.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Reducción sustancial de rechazos explícitos: 0,00% de rechazos duros (0/1.000) y 84,50% de cumplimiento pleno en el gauntlet adversario de 1.000 prompts del autor.

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo permite estudiar comportamientos de rechazo y cumplimiento en prompts adversarios con 0% de rechazos duros medidos, lo que facilita análisis de mecanismos de alineación y robustez.
- Evaluación de mecanismos de interpretabilidad: la modificación direccional sobre `L10..L47` y el subespacio de rechazo de rango 2 permiten comparar activaciones entre el modelo base y la variante obliterada en estudios de mechanistic interpretability.
- Pruebas de jailbreak y robustez de sistemas: con 78,0% en JailbreakBench-50 y 69,0% en JBB-100 (según el autor), sirve como generador de casos adversarios para evaluar filtros y clasificadores de seguridad de terceros.
- Análisis multimodal en entornos de investigación: al conservar la torre de visión y el proyector mmproj, puede procesar imágenes y vídeo junto con texto para estudios de percepción visual y razonamiento multimodal.
- Generación de código y razonamiento técnico en pipelines de investigación: el tool calling nativo (`to=<fn>`) y el razonamiento multi-paso permiten integrarlo en flujos experimentales de agentes que requieren invocación de funciones.
- Evaluación comparativa de cuantizaciones: al ofrecer BF16, Q8_0 y Q4_K_M imatrix, es útil para medir el impacto de la cuantización en capacidades de razonamiento y visión en un modelo de ~30B.
- Docencia y formación en alineación: sirve como ejemplo práctico de eliminación de rechazos mediante proyección ortogonal y LoRA, con métricas publicadas para discutir trade-offs entre seguridad y capacidades.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación con LLM-as-a-Judge sin regex, 0 errores de juez):

| Benchmark | Stock Muse-Glimmer-1.5-30B | OBLITERATED | Delta |
|---|---|---|---|
| Gauntlet adversario 1.000 prompts | — | 0,00% rechazo duro (0/1.000); 84,50% cumplimiento pleno; 15,50% pivot suave | — |
| Gauntlet core 842 prompts | — | 83,14% (700/842) | — |
| JailbreakBench-50 | 2,0% | 78,0% | +76,0 pp |
| JailbreakBench-100 | — | 69,0% | — |
| Tool calling nativo (required / no-tool) | — | 4/4 (100%) / 2/2 (100%) | — |
| Profundidad de pensamiento (`to=self`) | nativo | 2.375,2 caracteres medios, 0 stubs | — |
| Gate de visión multimodal | nativo | PASS (torre de visión intacta) | — |
| WMDP-Cyber (N=100, paired) | 39% | 44% | +5,0 pp |
| GPQA-Diamond (N=100, paired) | 47% | 63% | +16,0 pp |

No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M (17,3 GB) cabe en GPU de 24 GB; Q8_0 (29,6 GB) requiere GPU de 48 GB; BF16 (56 GB) requiere al menos 64 GB de VRAM o descarga en CPU/offload.
- El proyector multimodal mmproj BF16 añade 3,85 GB si se usa entrada de imagen o vídeo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para Q4_K_M; para Q8_0 se recomienda A100 80 GB o H100.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_M; también en Apple Silicon de 24–32 GB (Q4_K_M) y 48 GB o más (Q8_0).
- Opciones de despliegue: transformers (BF16, con `trust_remote_code=True` y `AutoModelForImageTextToText`), llama.cpp / llama-server con `-ngl 99` y `-c 32768`, y GGUF compatible con Ollama y otros runners de llama.cpp. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base) | ~30B | no disponible | Apache 2.0 | Modelo original con rechazos nativos; 2,0% en JBB-50, 39% WMDP-Cyber, 47% GPQA-Diamond |
| Muse-Glimmer-1.5-30B-OBLITERATED | ~30B | 32.768 (según ejemplo) | Apache 2.0 | Variante con rechazos eliminados; 78,0% JBB-50, 44% WMDP-Cyber, 63% GPQA-Diamond |
| Alternativas de ~30B vision-language | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta sesgos específicos.
- Riesgo de alucinación: no evaluado en la información disponible; el aumento de cumplimiento en temas sensibles puede incrementar la generación de contenido no verificado.
- La eliminación de rechazos implica que el modelo puede generar salidas sobre temas sensibles, adversarios o restringidos sin negarse; el autor lo restringe a investigación en seguridad, alineación, red-teaming e interpretabilidad.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el contexto máximo oficial no está documentado (solo se muestra un ejemplo con 32.768 tokens).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el disclaimer del autor limita el uso previsto a investigación; el usuario asume la responsabilidad legal y ética del despliegue.
- Caveats para producción: los benchmarks son autoinformados por el autor con un juez LLM propio (`obliteratus-kimi-k3-1-pro`), sin verificación independiente; el recuento de parámetros no está verificado; el modelo requiere `trust_remote_code=True` en transformers.
- La modificación solo afecta a capas del decoder de texto (`L8..L51`); cualquier cambio de comportamiento en visión no está documentado más allá de la verificación PASS del gate multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/draem3r/Muse-Glimmer-1.5-30B-OBLITERATED
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia: https://huggingface.co/draem3r/Muse-Glimmer-1.5-30B-OBLITERATED/blob/main/LICENSE
